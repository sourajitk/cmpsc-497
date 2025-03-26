##------
# Code last modified by Chris Dancy @ Penn State (2023-Sept)
#  from codebase written by Terry Stewart @ University of Waterloo
# Builds environment grid-like environment and creates a vacuum agent to clean up "mud"
##------


from AgentSupport import MotorModule, CleanSensorModule, MyCell
import AgentSupport
import python_actr
from python_actr.lib import grid
from python_actr.actr import *
from python_actr.actr.hdm import *
import random
import time


# Define the Vacuum Agent class, inheriting from the base ACTR class
class VacuumAgent(python_actr.ACTR):
    # ==== ACT-R Buffers ====
    # goal: Holds the agent's current objective (e.g., "find dirt", "clean", "move").
    goal = python_actr.Buffer()
    # retrieval: Holds chunks retrieved from declarative memory (DM).
    retrieval = Buffer()

    # ==== ACT-R Modules ====
    # body: Represents the agent's physical state in the grid world (location, orientation).
    # Provided by python_actr.lib.grid.
    body = grid.Body()
    # motorInst: Custom module controlling the agent's movement and cleaning actions.
    motorInst = MotorModule()
    # cleanSensor: Custom module detecting if the current cell is dirty.
    cleanSensor = CleanSensorModule()
    # DM_module: The Declarative Memory module. Stores and retrieves facts (chunks).
    # Here 'Memory' likely refers to the standard DM module.
    # The finst parameters (commented out) control how many recent items are kept active (finst_size)
    # and for how long (finst_time), affecting retrieval speed and interference.
    DM_module = Memory(retrieval)  # Using standard Declarative Memory (DM) linked to the retrieval buffer.
                                   #,finst_size=5,finst_time=10.0) # Original finst parameters commented out


    # ==== Agent Initialization ====
    # This special method runs once when the agent is created.
    def init():
        # Set the initial goal to start the process of recalling known dirty locations.
        goal.set("start_recall_dirt")
        # Initialize 'home' attribute (though it doesn't seem to be used later in the provided code).
        self.home = None

    # ----ROOMBA----#

    # If the agent is moving to a known dirty location and is at that location set goal to recall dirt.
    def dirt_location(
        goal="moving_to_dirty_location x:?x y:?y",
        body="x:?x y:?y",
        motorInst="busy:False",
    ):
        goal.set("start_recall_dirt")

    # Recalls a dirty location from declarative memory, requesting a *new* location.
    def recall_dirt(goal="start_recall_dirt", DM_module="busy:False error:False"):
        DM_module.request("square:dirty location_x:?x location_y:?y", require_new=True)
        goal.set("waiting_for_dirty_location")

    # Moves towards a newly retrieved dirty location.
    def new_dirt_spot_location(
        goal="waiting_for_dirty_location",
        retrieval="square:dirty location_x:?x location_y:?y",
        motorInst="busy:False",
    ):
        motorInst.go_towards(x, y)
        goal.set("moving_to_dirty_location x:?x y:?y")

    # Initiates spiral search if no dirty spots are found in memory.
    def no_more_dirty_spots_in_memory(
        goal="waiting_for_dirty_location",
        DM_module="error:True",
        motorInst="busy:False",
    ):
        goal.set("rsearch left 1 0 1")

    # Continues moving towards the target dirty location if not yet there.
    def move_to_next_dirty_location(
        goal="moving_to_dirty_location x:?x y:?y",
        body="x:?curr_x y:?curr_y",
        motorInst="busy:False",
    ):
        motorInst.go_towards(x, y)
        goal.set("moving_to_dirty_location x:?x y:?y")

    # ----ROOMBA CLEAN----#

    def clean_cell(cleanSensor="dirty:True", body="x:?x y:?y", utility=0.6):
        # We need to commit to DM before cleaning the cell. Once done, we can clean the cell.
        DM_module.add("square:dirty location_x:?x location_y:?y")
        motorInst.clean()

    # ----ROOMBA MOVEMENT----#

    # Approach has some simiarlties from vacuum roomba done in previous assignment.
    # Switch over to a spiral movement when two turns have already been taken.
    # We need to check if there is a wall before proceeding further
    def forward_rsearch(
        goal="rsearch left ?dist ?num_turns ?curr_dist",
        motorInst="busy:False",
        body="ahead_cell.wall:False",
    ):
        motorInst.go_forward()  # Start moving Roomba forward
        print(body.ahead_cell.wall)
        curr_dist = str(int(curr_dist) - 1)  # Subtract from the distance counter

        # Now, we have a new distance value. Save this for future.
        goal.set("rsearch left ?dist ?num_turns " + curr_dist)

        # We take only left turns for the swirl pattern

    # Production: Turns the agent left when it finishes a leg of the spiral search.
    # Condition 1: Goal is "rsearch left" and steps remaining on the current leg (?curr_dist) is 0.
    # Condition 2: Motor module is not busy.
    # utility=0.1: Lower utility, likely less preferred than moving forward if both are possible (though conditions usually prevent this).
    def left_rsearch(
        goal="rsearch left ?dist ?num_turns 0", motorInst="busy:False", utility=0.1
    ):
        motorInst.turn_left(2)  # Rotate Roomba by 90 degrees

        num_turns = str(int(num_turns) + 1)  # Add the turn counter
        goal.set(
            "rsearch left "
            + str(int(dist) + (int(num_turns) % 2 == 0))
            + " "
            + num_turns
            + " "
            + str(int(dist) + (int(num_turns) % 2 == 0))
        )

    # Production: Detects an obstacle (wall) while in a search pattern and initiates boundary following.
    # *Note:* This rule requires the goal to be "search_pattern...", but the spiral search productions
    # set the goal to "rsearch...". This rule might not fire as intended unless another production
    # sets the goal to "search_pattern" or if 'rsearch' is considered a type of 'search_pattern'
    # by the matching mechanism (which is unlikely with simple string matching).
    # Condition 1: Goal matches "search_pattern left..." (Potential mismatch with 'rsearch' state).
    # Condition 2: Motor module is not busy.
    # Condition 3: The cell directly ahead IS a wall.
    def detect_obstacle(
        goal="search_pattern left ?distance ?turns ?steps_remaining",
        motorInst="busy:False",
        body="ahead_cell.wall:True",
    ):
        motorInst.turn_left(2)  # Rotate 90 degrees left
        # Update goal state to start boundary navigation
        goal.set("follow_boundary ?distance ?turns")

        # Finally, moves along the boundary, so we can trace the wall

    def follow_boundary(
        goal="follow_boundary ?distance ?turns",
        motorInst="busy:False",
        body="ahead_cell.wall:False",
    ):
        motorInst.go_forward()  # Move along the boundary
        # Keep the agent in boundary-following mode
        goal.set("follow_boundary ?distance ?turns")


# ================================
# ==== SIMULATION SETUP & RUN ====
# ================================
rand_inst = random.Random()
rand_inst.seed(1)

world = grid.World(MyCell, map=AgentSupport.mymap)
agent = VacuumAgent()
agent.home = ()
world.add(agent, 5, 5, dir=0, color="black")

python_actr.log_everything(agent, AgentSupport.my_log)
window = python_actr.display(world)
world.run()
time.sleep(1)
world.reset_map(MyCell, map=AgentSupport.mymap)
world.add(agent, 5, 5, dir=0, color="black")
world.run()
