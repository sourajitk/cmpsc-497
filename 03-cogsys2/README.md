# ACT-R Agent Simulations: Pizza Builder and Vacuum Cleaner

This repository contains two Python ACT-R simulations: a pizza-building agent (`pizza_dm.py`) and a vacuum-cleaning agent (`vacuumAgent.py`). Both gave me some experience using and understaing declarative memory programs using the ACTR library. I use declarative memory to store and retrieve sequential information.  The `prev` and `next` slots are used for representing the order of ingredients.

## PizzaBuilder Agent 

This program simulates a simple pizza-building agent using the ACT-R cognitive architecture.  The agent uses declarative memory to store the steps for making different kinds of pizzas and then executes those steps.

### How it Works 

The `PizzaBuilder_DM` agent uses a combination of a goal buffer, a retrieval buffer, and a declarative memory module (HDM - Hardcoded Declarative Memory in this case) to construct a pizza.  The agent retrieves ingredients sequentially from memory and adds them to a list (`my_pizza`).  Finally, it "cooks" the pizza by joining the ingredients into a single string.

### Step-by-Step Process 

1.  **Initialization (`init`)**:
    *   Chunks representing the sequence of ingredients for two pizza types (marinara-based and BBQ-based) are added to the declarative memory module (`DM_module`).  Each chunk links a "previous" ingredient to a "next" ingredient.  For example: `"prev:crust next:marinara"`.
    *   The goal buffer is initialized to `"build_pizza"`.

2.  **Step Crust (`step_crust`)**:
    *    Adds crust to `my_pizza` list
    *   The goal is set to `"query prev:crust"`.

3.  **Next Ingredient (`next_ingred`)**:
    *   The agent requests the next ingredient from DM: `"prev:?last next:?next"`.  The `?next` is a variable that will be filled with the retrieved value.
 *   The goal is set to `"retrieve prev:?last"`.

4.  **Add More Ingredients (`add_more_ingred`)**:
    *   When a chunk is retrieved (e.g., `"prev:crust next:marinara"`), the value of `next` (e.g., "marinara") is appended to the `my_pizza` list.
    *   The goal is set to `"check_for_done"`.

5. **Check for Completion (`check_completion`)**:
        * If the retrieved `next` ingredient is *not* "done", set goal to query for what comes after `?next`.

6.  **Check Completion then Cook (`check_completion_then_cook`)**:
    *   If "done" is retrieved, it's removed, and the goal changes to "cook_pizza".

7. **Add more ingredients failed(`add_more_ingred_failed`)**:
    * If retrieval fails, it is assumed no more ingredients are needed
    *  remove "done" from list and set goal to cook pizza

8.  **Cook Pizza (`cook_pizza_step`)**:
    *   The goal is set to `"cook_pizza"`.
    *   The `cook_pizza` method is called, which joins the ingredients in the `my_pizza` list with underscores (e.g., `["crust", "marinara", "mozzarella"]` becomes `"crust_marinara_mozzarella"`).
    *   The resulting pizza string is printed.
    *   The agent stops.

### Output 

The output is a printed message to the console, indicating the pizza that was made.  
For example:</br>
```Mmmmmm my crust_marinara_mozzarella_pepperoni_onion pizza is gooooood!```

## VacuumCleaning Agent 

This program simulates a vacuum cleaning agent (like a Roomba) in a grid-based environment.  The agent uses ACT-R to remember dirty locations, navigate, and clean.

### How it Works 

The `VacuumAgent` uses a combination of ACT-R's declarative memory, a goal buffer, a motor module, and a clean sensor module to navigate a grid world and clean dirty cells. It can either recall known dirty locations from memory or, if memory is empty, perform a spiral search pattern.

### Step-by-Step Process 

1.  **Initialization (`init`)**:
    *   The goal buffer is set to `"start_recall_dirt"`.

2.  **Recall Dirt (`recall_dirt`)**:
    *   The agent requests a chunk from declarative memory (`DM_module`) representing a dirty location: `"square:dirty location_x:?x location_y:?y"`.  The `require_new=True` parameter ensures that the agent doesn't retrieve the same location repeatedly.
    *   The goal is set to `"waiting_for_dirty_location"`.

3.  **New Dirt Spot Location (`new_dirt_spot_location`)**:
    *   If a dirty location is retrieved, the agent uses the `motorInst.go_towards(x, y)` method to move toward the retrieved coordinates (x, y).
    *   The goal is set to `"moving_to_dirty_location x:?x y:?y"`.

4.  **No More Dirty Spots (`no_more_dirty_spots_in_memory`)**:
    *   If the retrieval from DM fails (because there are no more *new* dirty locations), the `DM_module="error:True"` condition is met.
    *   The goal is set to `"rsearch left 1 0 1"`, initiating a spiral search.

5.  **Move to Next Dirty Location (`move_to_next_dirty_location`)**:
    *   If current coordinates do not equal dirty spot location and the agent's goal is set to move, continue moving

6.  **Dirt Location (`dirt_location`)**:
    *   Once agent is at location set goal to `start_recall_dirt`

7.  **Clean Cell (`clean_cell`)**:
    *   If the `cleanSensor` detects that the current cell is dirty (`cleanSensor="dirty:True"`), the agent adds the current location to memory, and then cleans.
    *   The `motorInst.clean()` method simulates the cleaning action.

8.  **Spiral Search (`forward_rsearch`, `left_rsearch`, `transition_to_spiral_movement`, `detect_obstacle`)**:
    *   **`forward_rsearch`**:  Moves the agent forward if there's no wall ahead. Decrements a counter (`curr_dist`) representing the remaining distance to move in the current direction.
    *   **`left_rsearch`**:  Turns the agent left when it has moved the specified distance (`curr_dist` reaches 0).  Increments a turn counter (`num_turns`).
    *   **`transition_to_spiral_movement`**: After two left turns, increases the distance to move forward and resets the turn counter, creating an outward spiral.
    *   **`detect_obstacle`**:  If the agent encounters a wall (`body="ahead_cell.wall:True"`), it turns left and resets the distance counter, effectively following the wall.

9.  **Repeat**: The agent continues to cycle through these steps, recalling dirty locations, cleaning, and performing spiral searches until the simulation is stopped.

