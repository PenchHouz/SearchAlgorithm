"""
    Enter your details below:

    Name:Zhiyuan Hou
    Student ID:U7709316
    Email:u7709316@anu.edu.au
"""

from typing import List
from frontiers import Stack
from game_engine import state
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
    def DFS(currentDeeps,MaxDeeps,Visited,state,actions,problem):
        if problem.goal_test(state):
            return actions
        if currentDeeps == MaxDeeps:
            return None
        currentDeeps+=1
        FInd = []
        Nextstate = problem.get_successors(state)
        for nextstate in Nextstate:
            if nextstate[0] not in Visited:
                NewVisited=Visited.copy()
                Newactions = actions.copy()
                NewVisited.append(nextstate[0])
                Newactions.append(nextstate[1])
                Finds = DFS(currentDeeps,MaxDeeps,NewVisited,nextstate[0],Newactions,problem)
                if Finds is not None:
                    FInd.append(Finds)
        if len(FInd) != 0:
            return FInd[0]
        else:
            return None
    while True:
        i = 0
        Actions = DFS(i,maxDeep,[problem.get_initial_state()],problem.get_initial_state(),[],problem)
        if Actions is not None:
            return Actions
        maxDeep+=1

    # Remove this line when you have implemented Iterative Deepening Depth First Search
    # *** YOUR CODE HERE ***
