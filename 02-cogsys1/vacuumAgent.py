##------
# Code last modified by Chris Dancy @ Penn State (2023-Feb)
#  from codebase written by Terry Stewart @ University of Waterloo
# Builds environment grid-like environment and creates a vacuum agent to clean up "mud"
##------


from AgentSupport import MotorModule, CleanSensorModule, MyCell
import AgentSupport
import python_actr
from python_actr.lib import grid
import random


class VacuumAgent(python_actr.ACTR):
    """
    For this one, we are using an ACT-R model for a vacuum agent that
    autonomously cleans a grid-based environment. The agent moves in a
    swirl pattern and switches to wall-following when encountering obstacles.

    Once the obstacles are cleared (sucked in), the program terminates.
    """

    goal = python_actr.Buffer()
    body = grid.Body()
    motorInst = MotorModule()
    cleanSensor = CleanSensorModule()

    def init():
        """
        Initializes the agent's movement pattern.
        The agent begins searching the area in a swirl pattern.
        """
        # From the given code, this is where we start off
        goal.set("rsearch left 1 0 1")
        self.home = None

    # ----ROOMBA----#

    # This function aims to clear up the obstacles (dirt)
    def clean_cell(cleanSensor="dirty:True", utility=0.6):
        motorInst.clean()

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

    # When the agent encounters a wall while searching, it turns and starts boundary following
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


# Setup the env
world = grid.World(MyCell, map=AgentSupport.mymap)
agent = VacuumAgent()
agent.home = ()
world.add(agent, 5, 5, dir=0, color="black")

# Use the logger lib for console output and to run the program
# python_actr.log_everything(agent, AgentSupport.my_log)
python_actr.display(world)
world.run()
