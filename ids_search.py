"""
    Enter your details below:

    Name:
    Student ID:
    Email:
"""

from typing import List
from frontiers import Stack
from game_engine.util import raise_not_defined
from search_problems import SearchProblem


def solve(problem: SearchProblem) -> List[str]:
    """See 2_implementation_notes.md for more details.

    Your search algorithms needs to return a list of actions that reaches the
    goal from the start state in the given problem. The elements of this list
    need to be one or more references to the attributes NORTH, SOUTH, EAST and
    WEST of the class Directions.
    """
    maxDeep = 1
    stackstate = Stack()
    stackstate.push(problem.get_initial_state())
    stackaction = Stack()
    recordstate = {}
    recordstate[problem.get_initial_state()] = 0
    while maxDeep < 101:
        i = 0
        while not stackstate.is_empty():
            nextState = problem.get_successors(stackstate.peek())
            findleaf = False
            if i < maxDeep:
                for states in nextState:
                    if findleaf:
                        break;
                    if states[0] not in recordstate or recordstate[states[0]] > (
                            problem.get_cost_of_actions(stackaction.contents) + 1):
                        findleaf = True
                        stackstate.push(states[0])
                        stackaction.push(states[1])
                        i += 1
                        recordstate[states[0]] = problem.get_cost_of_actions(stackaction.contents)
                        if problem.goal_test(states[0]):
                            return stackaction.contents
            if not findleaf:
                stackstate.pop()
                if not stackaction.is_empty():
                    stackaction.pop()
                i -= 1
        maxDeep += 1
        stackstate.push(problem.get_initial_state())
        recordstate = {}
        recordstate[problem.get_initial_state()] = 0


    # Remove this line when you have implemented Iterative Deepening Depth First Search
    # *** YOUR CODE HERE ***
