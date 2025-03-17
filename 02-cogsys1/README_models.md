# README_models.md

## Overview

This repository contains two distinct models implemented using the `python_actr` library, which is a Python implementation of the ACT-R cognitive architecture. The first model, `PizzaBuilder`, simulates the process of building and cooking a pizza with various ingredients. The second model, `VacuumAgent`, simulates a vacuum cleaning agent that navigates a grid-based environment to clean dirty cells.

## Models

### 1. PizzaBuilder Model

#### Description
The `PizzaBuilder` model simulates the process of building and cooking a pizza. The agent follows a series of steps to add ingredients to the pizza, such as crust, sauce, cheese, and toppings, and finally cooks the pizza.

#### How to Use
1. **Import the necessary libraries**:
   ```python
   import python_actr
   from python_actr.actr import *
   ```

2. **Define the `PizzaBuilder` class**:
   - The class contains methods for each step of the pizza-building process.
   - The `cook_pizza` method takes a list of ingredients and returns a string representing the cooked pizza.

3. **Initialize and run the model**:
   ```python
   env_name = EmptyEnvironment()
   agent_name = PizzaBuilder()
   env_name.agent = agent_name
   python_actr.log_everything(env_name)
   env_name.run()
   ```

#### Issues
- The model currently assumes a fixed sequence of ingredients. Adding flexibility to choose different ingredients dynamically could improve the model.
- The `my_pizza` list is not properly managed within the class, which could lead to unexpected behavior.

### 2. VacuumAgent Model

#### Description
The `VacuumAgent` model simulates a vacuum cleaning agent that navigates a grid-based environment. The agent's goal is to clean dirty cells while avoiding walls and following a spiral search pattern.

#### How to Use
1. **Import the necessary libraries and modules**:
   ```python
   from AgentSupport import MotorModule, CleanSensorModule, MyCell
   import AgentSupport
   import python_actr
   from python_actr.lib import grid
   ```

2. **Define the `VacuumAgent` class**:
   - The class contains methods for moving forward, turning, and cleaning cells.
   - The agent follows a spiral search pattern to cover the grid.

3. **Initialize and run the model**:
   ```python
   world = grid.World(MyCell, map=AgentSupport.mymap)
   agent = VacuumAgent()
   world.add(agent, 5, 5, dir=0, color="black")
   python_actr.log_everything(agent, AgentSupport.my_log)
   python_actr.display(world)
   world.run()
   ```

#### Issues
- The spiral search pattern may not cover the entire grid efficiently, especially in larger or more complex environments.
- The agent does not have a mechanism to remember which cells it has already cleaned, which could lead to redundant cleaning.

## Dependencies

- `python_actr`: A Python implementation of the ACT-R cognitive architecture.
- `AgentSupport`: Custom modules for motor control and sensor input.

