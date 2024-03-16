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
    stackstate = problem.get_initial_state()
    start = False
    lowerbound = None
    temp = {}
    temp[problem.get_initial_state()] = ([],0)
    while not Nextnodes.is_empty() or not start:
        nextState = problem.get_successors(stackstate)
        gs = temp[stackstate][1] + 1
        for states in nextState:
            if problem.goal_test(states[0]):
                temp[stackstate][0].append(states[1])
                return temp[stackstate][0]
            if states[0] not in temp:
                hs = gs + heuristic(states[0], problem)
                currentaction = temp[stackstate][0].copy()
                currentaction.append(states[1])
                temp[states[0]] = (currentaction,gs)
                if not start:
                    lowerbound = (currentaction, hs)
                    start = True
                elif lowerbound[-1] > hs:
                    lowerbound = (currentaction, hs)
                Nextnodes.push(states[0], hs)
        nexts = Nextnodes.pop()
        stackstate = nexts
    return lowerbound[0]
    #raise_not_defined()  # Remove this line when your solution is implemented
    # *** YOUR CODE HERE ***
