Python 3.13.7 (v3.13.7:bcee1c32211, Aug 14 2025, 19:10:51) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
>>> import random
... 
... MAX_TRIALS = 100  # how long each hill climb runs before giving up
... 
... tsp = [
...     [0, 400, 500, 300],
...     [400, 0, 300, 500],
...     [500, 300, 0, 400],
...     [300, 500, 400, 0]
... ]
... cities = len(tsp)
... 
... 
... def Value(state):
...     """
...     total distance of the tour, INCLUDING return to start
...     state is a list of city indices, e.g. [0,2,1,3]
...     """
...     dist = 0
...     n = len(state)
...     for i in range(n):
...         a = state[i]
...         b = state[(i + 1) % n]  # wrap to start
...         dist += tsp[a][b]
...     return dist
... 
... 
... def get_neighbor(state):
...     """
...     swap two random positions
...     """
...     new_state = state[:]
...     i, j = random.sample(range(len(state)), 2)
...     new_state[i], new_state[j] = new_state[j], new_state[i]
...     return new_state
... 
... 
def hill_climbing(start_state):
    """
    simple steepest-like climb: try random neighbors,
    keep an improvement when found
    stop after MAX_TRIALS attempts with no improvement
    """
    current = start_state[:]
    current_val = Value(current)
    trials = 0

    while trials < MAX_TRIALS:
        neighbor = get_neighbor(current)
        neighbor_val = Value(neighbor)

        if neighbor_val < current_val:  # we minimize here
            current = neighbor
            current_val = neighbor_val
            trials = 0  # reset since we improved
        else:
            trials += 1

    return current


if __name__ == "__main__":
    best_state = None
    best_dist = float("inf")

    # random restarts (your template had ~20)
    for _ in range(20):
        state = list(range(cities))
        random.shuffle(state)
        state = hill_climbing(state)
        v = Value(state)
        if v < best_dist:
            best_dist = v
            best_state = state

    print(best_state, best_dist)
