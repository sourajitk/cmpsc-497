# import python_actr module library for Python ACT-R classes
import python_actr
from python_actr.actr import *


class PizzaBuilder(ACTR):
    """
    An ACT-R model that simulates a pizza-building process using a goal buffer.
    We follow a sequence of steps here to prepare and cook a pizza using the model.
    """

    goal = Buffer()
    my_pizza = []

    def cook_pizza(self, pizza_ingred):
        """
        Simulating cooking the pizza by joining the ingredients into a string.
        Args:
            pizza_ingred (list): A list of ingredients used to make the pizza.
        Returns:
            str: A string representing the cooked pizza with ingredients.
            (Along with the Mmmmmmmm line)
        """
        # Whats going on here? - https://docs.python.org/3/library/stdtypes.html#str.join
        return "_".join(pizza_ingred)

    def init():
        goal.set("build_pizza prep")

    def prep_ingredients(goal="build_pizza prep"):
        # start building our pizza!
        goal.set("build_pizza thincrust")

    def place_crust(goal="build_pizza ?crust"):
        # Place the crust
        my_pizza.append(crust)
        goal.set("build_pizza prev:crust next:sauce")

    def place_sauce_pepperoni(goal="build_pizza prev:crust next:sauce"):  # utility=0.1
        my_pizza.append("sauce")
        goal.set("build_pizza prev:sauce next:mozzarella")

    def place_sauce_bbq(goal="build_pizza prev:crust next:sauce"):
        my_pizza.append("bbq")
        goal.set("build_pizza prev:bbq next:cheddar")

    def place_mozzarella(goal="build_pizza prev:sauce next:mozzarella"):
        my_pizza.append("mozzarella")
        goal.set("build_pizza prev:mozzarella next:spicy_sausage")

    def place_pepperoni(goal="build_pizza prev:mozzarella next:?ingred"):
        # Should place pepperoni, then move on to placing onions
        my_pizza.append("pepperoni")
        goal.set("build_pizza prev:pepperoni next:onion")

    def place_cheddar(goal="build_pizza prev:bbq next:cheddar"):
        my_pizza.append("cheddar")
        goal.set("build_pizza prev:cheddar next:spicy_sausage")

    def place_onions(goal="build_pizza prev:pepperoni next:?ingred"):
        # Should place onions then move on to cooking the pizza
        my_pizza.append("onion")
        goal.set("cook_pizza")

    def place_spicy_sausage(goal="build_pizza prev:cheddar next:?ingred"):
        # Should place spicy_sausage then move on to cooking the pizza
        my_pizza.append("spicy_sausage")
        goal.set("cook_pizza")

    def place_cook_pizza(goal="cook_pizza"):
        my_pizza = self.cook_pizza(my_pizza)
        print("Mmmmmm my " + my_pizza + " pizza is gooooood!")
        self.stop()


class EmptyEnvironment(python_actr.Model):
    pass


env_name = EmptyEnvironment()
agent_name = PizzaBuilder()
env_name.agent = agent_name
python_actr.log_everything(env_name)
env_name.run()
