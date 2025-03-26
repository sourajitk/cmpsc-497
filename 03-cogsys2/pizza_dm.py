import python_actr
from python_actr.actr import *
from python_actr.actr.hdm import *


class PizzaBuilder_DM(ACTR):
    # Define the 'goal' buffer. This buffer holds the agent's current focus or objective.
    goal = Buffer()
    # Define the 'retrieval' buffer. This buffer will hold chunks retrieved from Declarative Memory.
    retrieval = Buffer()
    # Initialize the Declarative Memory module (HDM).
    # It's associated with the 'retrieval' buffer.
    # finst_size: Affects how many recently retrieved items are 'remembered' (fan effect).
    # finst_time: Duration for which items remain in the finst set (influences retrieval time).
    DM_module = HDM(retrieval, finst_size=22, finst_time=100.0)
    # A standard Python list to store the ingredients added to the pizza during the process.
    my_pizza = []

    def cook_pizza(self, pizza_ingred):
        return "_".join(pizza_ingred)

    # Initializes the declarative memory with pizza ingredient sequences.
    def init():
        # === Marinara Pizza Path ===
        # Add chunks representing the sequence of ingredients for a marinara-based pizza.
        # Each chunk links a 'previous' ingredient ('prev') to the 'next' ingredient ('next').
        DM_module.add("prev:crust next:marinara")       # After crust comes marinara
        DM_module.add("prev:marinara next:mozzarella")  # After marinara comes mozzarella
        DM_module.add("prev:mozzarella next:pepperoni") # After mozzarella comes pepperoni
        DM_module.add("prev:pepperoni next:onion")      # After pepperoni comes onion
        DM_module.add("prev:onion next:done")           # After onion, the sequence is done

        # === BBQ Pizza Path ===
        # Add chunks representing the sequence of ingredients for a BBQ-based pizza.
        DM_module.add("prev:crust next:bbq")            # After crust comes bbq sauce
        DM_module.add("prev:bbq next:cheddar")          # After bbq sauce comes cheddar
        DM_module.add("prev:cheddar next:bacon")        # After cheddar comes bacon
        DM_module.add("prev:bacon next:onion")          # After bacon comes onion
        DM_module.add("prev:onion next:done")           # After onion, this sequence is also done
        # Note: 'onion' leads to 'done' in both paths.

        # Set the initial state of the goal buffer.
        # This tells the agent to start the 'build_pizza' task.
        goal.set("build_pizza")

    # This production rule fires when the goal is 'build_pizza'.
    # It represents the starting action of the pizza building process.
    # Condition: The goal buffer must contain "build_pizza".
    def start_building(goal="build_pizza"):
        # Action 1: Add 'crust' as the first ingredient to our pizza list.
        my_pizza.append("crust")
        # Action 2: Update the goal buffer to query for the ingredient that comes after 'crust'.
        # '?last' will be implicitly bound to 'crust' in the next matching production.
        goal.set("query prev:crust")

    # Requests the next ingredient from declarative memory based on the previous ingredient.
    def request_next_ingredient(goal="query prev:?last"):
        DM_module.request("prev:?last next:?next")
        goal.set("retrieve prev:?last")

    # Adds the retrieved ingredient to the pizza and sets the goal to query for the next ingredient,
    # but only if the retrieved ingredient is not 'done'.
    def add_ingredient(goal="retrieve prev:?last", retrieval="prev:?last next:?next"):
        # We rely on the retrieval buffer.
        if next != "done":
            my_pizza.append(next)
            goal.set("query prev:?next")

    # Sets the goal to cook the pizza when the retrieved ingredient is 'done'.
    def finish_adding(goal="retrieve prev:?last", retrieval="prev:?last next:done"):
        goal.set("cook_pizza")

    # Handles retrieval failures by setting the goal to cook the pizza (as a fallback).
    def retrieval_failed(
        goal="retrieve prev:?last", DM_module="error:True"
    ):  # Keep this condition format for error checking
        # Action (Fallback): If retrieval fails (e.g., no matching chunk found),
        # proceed directly to the 'cook_pizza' state as a fallback/error handling step.
        goal.set("cook_pizza")

    # This production rule fires when the goal is 'cook_pizza'.
    # It represents the final step of the process.
    # Condition: The goal buffer contains "cook_pizza".
    def cook_pizza_step(goal="cook_pizza"):
        # Let's call the helper and use its result in the print statement directly.
        my_pizza = self.cook_pizza(my_pizza)
        print("Mmmmmm my " + my_pizza + " pizza is gooooood!")
        self.stop()


class EmptyEnvironment(python_actr.Model):
    pass

# === Simulation Setup ===
# Create an instance of the environment.
env_name = EmptyEnvironment()
# Create an instance of our pizza-building agent.
agent_name = PizzaBuilder_DM()
# Associate the agent with the environment.
env_name.agent = agent_name
# Configure python_actr to log all events during the simulation (useful for debugging).
python_actr.log_everything(env_name)
# Run the simulation. This starts the ACT-R cycle (match productions, fire actions).
env_name.run()