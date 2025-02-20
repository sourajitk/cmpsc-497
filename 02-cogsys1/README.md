# ACT-R Simulations: Pizza Builder & Vacuum Agent
This project README is supposed to contain some simple infomration regarding the usage and logic of the two Python programs utilizing ACT-R (Adaptive Control of Thought-Rational), a cognitive architecture for simulating human-like decision-making. 

The first program simulates a pizza-making process, while the second models a vacuum agent that autonomously cleans a grid-based environment.

## 1. Pizza Builder (pizza.py)  
### So how does it work?
The Pizza Builder program uses ACT-R to simulate the step-by-step process of making a pizza. It follows a structured sequence:
1. Preparing the ingredients
2. Placing the crust
3. Adding sauce and toppings
4. Cooking the pizza
5. Announcing completion with a print statement

There are two types of statements that will get printed out in this case:

- `Mmmmmm my thincrust_bbq_cheddar_spicy_sausage pizza is gooooood!`
- `Mmmmmm my thincrust_sauce_mozzarella_pepperoni_onion pizza is gooooood`

### The Logic
- The `goal` buffer stores the current step in the pizza-building process.
- A sequence of production rules (functions) modifies the goal buffer to transition between steps.
- The pizza ingredients are stored in a list called `my_pizza`.
- Once all ingredients are placed, the pizza is "cooked" and outputted.

### Flowchart
| <img src="https://raw.githubusercontent.com/Dancy-PSU-Courses/cmpsc497--sourajitk/refs/heads/main/02-cogsys1/imgs/Flowchart.jpg?token=GHSAT0AAAAAAC5X4RQADFMMH7V6DFNYZ5WQZ5WZN7Q" width="1250"/> |
|:------------------------------------------------------------------:|
| *Figure 1: Paravision’s ranking of facial recognition accuracy.*    |

# Vacuum Agent (Roomba Simulation)
## Overview
The Vacuum Agent is an ACT-R model that simulates an autonomous Roomba-like vacuum cleaner. It navigates a grid-based environment, follows a swirl search pattern, and switches to wall-following when encountering obstacles. 

The program terminates once all obstacles (dirt) is cleaned from the environment.

### How It Works
The agent starts with a goal of searching in a spiral pattern. Movement and cleaning actions are controlled through ACT-R production rules.

### The Cleaning Logic
   1. The vacuum checks for dirt before moving.
   2. If dirt is detected, it cleans the cell.
   3. The agent moves forward until it detects a wall.
   4. Upon encountering a wall, it turns left and follows the boundary.
   5. The agent moves in a growing outward spiral.
   6. Distance increases every two turns to maintain a balanced search pattern.

