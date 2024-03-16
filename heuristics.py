# heuristics.py
# ----------------
# COMP3620/6320 Artificial Intelligence
# The Australian National University
# For full attributions, see attributions.txt on Wattle at the end of the course

""" This class contains heuristics which are used for the search procedures that
    you write in search_strategies.py.

    The first part of the file contains heuristics to be used with the algorithms
    that you will write in search_strategies.py.

    In the second part you will write a heuristic for Q4 to be used with a
    MultiplePositionSearchProblem.
"""

from typing import Tuple
from frontiers import PriorityQueue

from search_problems import (MultiplePositionSearchProblem,
                             PositionSearchProblem)

Position = Tuple[int, int]
YellowBirds = Tuple[Position]
State = Tuple[Position, YellowBirds]

# -------------------------------------------------------------------------------
# A set of heuristics which are used with a PositionSearchProblem
# You do not need to modify any of these.
# -------------------------------------------------------------------------------


def null_heuristic(pos: Position, problem: PositionSearchProblem) -> int:
    """The null heuristic. It is fast but uninformative. It always returns 0"""

    return 0


def manhattan_heuristic(pos: Position, problem: PositionSearchProblem) -> int:
    """The Manhattan distance heuristic for a PositionSearchProblem."""

    return abs(pos[0] - problem.goal_pos[0]) + abs(pos[1] - problem.goal_pos[1])


def euclidean_heuristic(pos: Position, problem: PositionSearchProblem) -> float:
    """The Euclidean distance heuristic for a PositionSearchProblem"""

    return ((pos[0] - problem.goal_pos[0]) ** 2 + (pos[1] - problem.goal_pos[1]) ** 2) ** 0.5


# Abbreviations
null = null_heuristic
manhattan = manhattan_heuristic
euclidean = euclidean_heuristic

# -------------------------------------------------------------------------------
# You have to implement the following heuristics for Q4 of the assignment.
# It is used with a MultiplePositionSearchProblem
# -------------------------------------------------------------------------------

# You can make helper functions here, if you need them


def bird_counting_heuristic(state: State,
                            problem: MultiplePositionSearchProblem) -> float:
    position, yellow_birds = state
    heuristic_value = 0

    """ *** YOUR CODE HERE *** """
    heuristic_value += len(yellow_birds)

    return heuristic_value


bch = bird_counting_heuristic


def every_bird_heuristic(state: State,
                         problem: MultiplePositionSearchProblem) -> float:
    position, yellow_birds = state
    heuristic_value = 0
    """ *** YOUR CODE HERE *** """
    orders = PriorityQueue()
    distances = {}
    for bird1 in yellow_birds:
        distances[(position, bird1)] = problem.maze_distance(position, bird1)
        orders.push(bird1, distances[(position, bird1)])
    if len(yellow_birds) > 7:
        cosiderbird = []
        i = 0
        while i < 4:
            cosiderbird.append(orders.pop())
            i+=1
        fars = len(yellow_birds)
        while fars > i+3:
            orders.pop()
            fars-=1
        #cosiderbird.append(orders.pop())
        cosiderbird.append(orders.pop())
        cosiderbird.append(orders.pop())
        cosiderbird.append(orders.pop())
        yellow_birds = cosiderbird
    for bird1 in yellow_birds:
        for bird2 in yellow_birds:
            if bird1 != bird2 and (bird2, bird1) not in distances:
                distances[(bird1, bird2)] = problem.maze_distance(bird1, bird2)


    def backtrack(state, yellow_birds, problem, visited, path_length, distances):
        if len(visited) == len(yellow_birds):
            return path_length
        min_length = float('inf')
        for bird in yellow_birds:
            if bird not in visited:
                if len(visited) == 0:
                    new_path_length = distances[(state, bird)]
                else:
                    try:
                        new_path_length = distances[(visited[-1], bird)] + path_length
                    except  KeyError:
                        new_path_length = distances[(bird, visited[-1])] + path_length
                new_visited = visited.copy()
                new_visited.append(bird)
                length = backtrack(state, yellow_birds, problem, new_visited, new_path_length, distances)
                min_length = min(min_length, length)

        return min_length

    heuristic_value = backtrack(position, yellow_birds, problem, [], 0, distances)

    return heuristic_value

every_bird = every_bird_heuristic
