from AgentSupport import MotorModule, CleanSensorModule, MyCell
import AgentSupport
import python_actr
from python_actr.lib import grid

class VacuumAgent(python_actr.ACTR):
    goal = python_actr.Buffer()
    body = grid.Body()
    motorInst = MotorModule()
    cleanSensor = CleanSensorModule()

    def init():
        goal.set("rsearch left 8 0 8")

    def clean_cell(cleanSensor="dirty:True", motorInst="busy:False", utility=0.6):
        motorInst.clean()

    def forward_rsearch(goal="rsearch left ?dist ?num_turns ?curr_dist", 
                        motorInst="busy:False", 
                        body="ahead_cell.wall:False"):
        motorInst.go_forward()
        goal.set("rsearch left" + " " + dist + " " + num_turns + " " + str(int(curr_dist) - 1))

    def left_rsearch(goal="rsearch left ?dist ?num_turns 0", 
                     motorInst="busy:False", 
                     utility=0.1):
        motorInst.turn_left(2)
        goal.set("rsearch left" + " " + dist + " " + str(int(num_turns) + 1) + " " + dist)

    def wall_ahead_turn(goal="rsearch left ?dist ?num_turns ?curr_dist", 
                        body="ahead_cell.wall:True", 
                        motorInst="busy:False"):
        motorInst.turn_left(1)
        goal.set("rsearch left" + " " + dist + " " + num_turns + " " + curr_dist)

    def decrease_spiral(goal="rsearch left ?dist 4 ?curr_dist", 
                        motorInst="busy:False"):
        goal.set("check_dist" + " " + str(int(dist) - 1) + " " + dist)

    def continue_spiral(goal="check_dist ?next ?curr", 
                        motorInst="busy:False"):
        goal.set("rsearch left" + " " + (next, curr)[next == "0"] + " 0 " + (next, curr)[next == "0"])


world = grid.World(MyCell, map=AgentSupport.mymap)
agent = VacuumAgent()
world.add(agent, 5, 5, dir=0, color="black")

python_actr.log_everything(agent, AgentSupport.my_log)
python_actr.display(world)
world.run()
