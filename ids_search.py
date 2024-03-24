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
            return actions,True
        if currentDeeps == MaxDeeps:
            return actions,False
        currentDeeps+=1
        FInd = None
        FInds = False
        Nextstate = problem.get_successors(state)
        for nextstate in Nextstate:
            if nextstate[0] not in Visited:
                NewVisited=Visited.copy()
                Newactions = actions.copy()
                NewVisited.append(nextstate[0])
                Newactions.append(nextstate[1])
                FIndss,Find = DFS(currentDeeps,MaxDeeps,NewVisited,nextstate[0],Newactions,problem)
                if Find:
                    FInds = True
                    FInd = FIndss
                if not FInds:
                    FInd = FIndss
        return FInd,FInds
    Actions = None
    while maxDeep<=problem.get_height()*problem.get_width():
        Actions,Find = DFS(0,maxDeep,[problem.get_initial_state()],problem.get_initial_state(),[],problem)
        if Find:
            break
        maxDeep+=1
    return Actions

    # Remove this line when you have implemented Iterative Deepening Depth First Search
    # *** YOUR CODE HERE ***
