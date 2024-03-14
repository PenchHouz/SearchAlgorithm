"""
    Enter your details below:

    Name:Zhiyuan Hou
    Student ID: 500160309
    Email: u7709316@anu.edu.au
"""

from typing import Callable, List
from frontiers import Stack
from frontiers import PriorityQueue
from game_engine.util import raise_not_defined
from search_problems import SearchProblem


def solve(problem: SearchProblem, heuristic: Callable) -> List[str]:
    """See 2_implementation_notes.md for more details.

    Your search algorithms needs to return a list of actions that reaches the
    goal from the start state in the given problem. The elements of this list
    need to be one or more references to the attributes NORTH, SOUTH, EAST and
    WEST of the class Directions.
    """
    i = 0
    Nextnodes = PriorityQueue()
    stackstate = [problem.get_initial_state()]
    actions = []
    start = False
    lowerbound = None
    recording = [problem.get_initial_state()]
    temp = {}
    while not Nextnodes.is_empty() or not start:
        if not start:
            cost = 0
        else:
            cost = problem.get_cost_of_actions(actions)
        if cost < 100:
            nextState = problem.get_successors(stackstate[-1])
            for states in nextState:
                if states[0] not in recording:
                    currentaction = actions.copy()
                    currentaction.append(states[1])
                    if states[0] not in temp:
                        temp[states[0]] = currentaction
                    if problem.goal_test(states[0]):
                        return currentaction
                    if not start:
                        lowerbound = (currentaction, problem.get_cost_of_actions(currentaction) + heuristic(states[0], problem))
                        start = True
                    elif lowerbound[-1] > problem.get_cost_of_actions(currentaction) + heuristic(states[0], problem):
                        lowerbound = (currentaction, problem.get_cost_of_actions(currentaction) + heuristic(states[0], problem))
                    #if not states[0] in recording :#or problem.get_cost_of_actions(currentaction) + heuristic(states[0],problem) < recording[states[0]]:
                    if not Nextnodes.find(lambda x: x == states[0]):
                        # recording[states] = problem.get_cost_of_actions(currentaction)+heuristic(states[0])<recording[states]
                        #newinput = [states[0], currentaction,problem.get_cost_of_actions(currentaction) + heuristic(states[0],problem)]
                        Nextnodes.push(states[0], problem.get_cost_of_actions(currentaction) + heuristic(states[0],problem))
        nexts = Nextnodes.pop()
        recording.append(nexts)
        actions = temp[nexts]
        stackstate = [nexts]
        #movebruch

    return lowerbound[0]
    #raise_not_defined()  # Remove this line when your solution is implemented
    # *** YOUR CODE HERE ***
