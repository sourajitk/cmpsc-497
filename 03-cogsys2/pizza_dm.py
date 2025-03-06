import python_actr
from python_actr.actr import *
from python_actr.actr.hdm import *

class PizzaBuilder_DM(ACTR):
    goal = Buffer()
    retrieval = Buffer()
    DM_module = HDM(retrieval, finst_size=22, finst_time=100.0)
    my_pizza = []

    def cook_pizza(self, pizza_ingred):
        return ("_".join(pizza_ingred))

    # Initializes the declarative memory with pizza ingredient sequences.
    def init():
        # Marinara pizza path
        DM_module.add("prev:crust next:marinara")
        DM_module.add("prev:marinara next:mozzarella")
        DM_module.add("prev:mozzarella next:pepperoni")
        DM_module.add("prev:pepperoni next:onion")
        DM_module.add("prev:onion next:done")
        
        # BBQ pizza path
        DM_module.add("prev:crust next:bbq")
        DM_module.add("prev:bbq next:cheddar")
        DM_module.add("prev:cheddar next:bacon")
        DM_module.add("prev:bacon next:onion")
        DM_module.add("prev:onion next:done")
        
        # Set initial goal
        goal.set("build_pizza")

    # Starts the pizza building process by adding the crust and setting the goal to query for the next ingredient.
    def start_building(goal="build_pizza"):
        my_pizza.append("crust")
        goal.set("query prev:crust")

    # Requests the next ingredient from declarative memory based on the previous ingredient.
    def request_next_ingredient(goal="query prev:?last"):
        DM_module.request("prev:?last next:?next")
        goal.set("retrieve prev:?last")

    # Adds the retrieved ingredient to the pizza and sets the goal to query for the next ingredient,
    # but only if the retrieved ingredient is not 'done'.
    def add_ingredient(goal="retrieve prev:?last", retrieval="prev:?last next:?next"):
        #We rely on the retrieval buffer.
        if next != 'done':
            my_pizza.append(next)
            goal.set("query prev:?next")

    # Sets the goal to cook the pizza when the retrieved ingredient is 'done'.
    def finish_adding(goal="retrieve prev:?last", retrieval="prev:?last next:done"):
         goal.set("cook_pizza")

    # Handles retrieval failures by setting the goal to cook the pizza (as a fallback).
    def retrieval_failed(goal="retrieve prev:?last", DM_module="error:True"): # Keep this
        goal.set("cook_pizza")
            
    # Cooks the pizza and prints the result, then stops the ACT-R model.
    def cook_pizza_step(goal="cook_pizza"):
        my_pizza = self.cook_pizza(my_pizza)
        print("Mmmmmm my " + my_pizza + " pizza is gooooood!")
        self.stop()


class EmptyEnvironment(python_actr.Model):
    pass


env_name = EmptyEnvironment()
agent_name = PizzaBuilder_DM()
env_name.agent = agent_name
python_actr.log_everything(env_name)
env_name.run()