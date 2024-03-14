"""
    Enter your details below:

    Name: Zhiyuan Hou
    Student ID: u77093160
    Email: u7709316@anu.edu.au
"""

from typing import List

from game_engine.util import raise_not_defined
from search_problems import SearchProblem


def solve(problem: SearchProblem) -> List[str]:
    """See 2_implementation_notes.md for more details.

    Your search algorithms needs to return a list of actions that reaches the
    goal from the start state in the given problem. The elements of this list
    need to be one or more references to the attributes NORTH, SOUTH, EAST and
    WEST of the class Directions.
    """
    CurrentsearchHigh = [[problem.get_initial_state()]]
    recorddirec = [[]]
    recordstate = [problem.get_initial_state()]
    deep = 0
    while True:
        i = 0
        newCurrentstate = []
        newCurrentdirec = []
        while i < len(CurrentsearchHigh):
            states = CurrentsearchHigh[i]
        ##for states in CurrentsearchHigh : #[node]
            nextstep = problem.get_successors(states[-1]) #[all next leaf]
            for next in nextstep: #[each leaf]
                if next[0] not in recordstate: #[each not backs leaf]
                    newstates= states.copy() # copy a list of states
                    newstates.append(next[0]) # go next level(leaf)
                    newCurrentstate.append(newstates) # add to new currentsearchHigh
                    recordstate.append(next[0])

                    #newCurrentdirecs = [] #build new brachs action
                    #if len(recorddirec) != 0:
                    newCurrentdirecs = recorddirec[i].copy() #if deep not 0, we copy this states actions
                    newCurrentdirecs.append(next[1]) #add new actions to new state

                    #If find goal position, we will return this actions
                    if problem.goal_test(next[0]):
                        return newCurrentdirecs

                    newCurrentdirec.append(newCurrentdirecs)  # add this new brachs
            i+=1
        deep+=1
        if deep==100:
            return None
        CurrentsearchHigh = newCurrentstate
        recorddirec = newCurrentdirec







    #raise_not_defined()  # Remove this line when you have implemented BrFS
    # *** YOUR CODE HERE ***
