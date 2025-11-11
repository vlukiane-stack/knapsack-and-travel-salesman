Python 3.13.7 (v3.13.7:bcee1c32211, Aug 14 2025, 19:10:51) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
import random
import math

# problem data
Objects = {
    'A': (10, 2),
    'B': (6, 3),
    'C': (4, 8),
    'D': (8, 5),
    'E': (9, 5),
    'F': (7, 6)
}
C = 15  # capacity
Items = list(Objects.keys())
nObjects = len(Items)


def Value(state):
    """
    state: list of 0/1 of length nObjects
    returns total value if total weight <= C, else -1
    """
    total_w = 0
    total_v = 0
    for i, bit in enumerate(state):
        if bit == 1:
            w, v = Objects[Items[i]]
            total_w += w
            total_v += v
    if total_w > C:
        return -1
    return total_v


def get_neighbor(state):
    """
    flip exactly one random bit
    """
    new_state = state[:]  # copy
    idx = random.randrange(len(state))
    new_state[idx] = 1 - new_state[idx]
    return new_state


def simulated_annealing(start_state,
                        start_temp=100.0,
                        alpha=0.97,
                        steps=1000):
    """
    classic SA:
    - start at start_state
    - temperature decay
    - probabilistic acceptance
    """
    current = start_state[:]
    current_val = Value(current)
    best = current[:]
    best_val = current_val

    T = start_temp
    for _ in range(steps):
        if T <= 1e-6:
            break

        neighbor = get_neighbor(current)
        neighbor_val = Value(neighbor)

        # difference in "energy" (here we maximize, so reverse sign)
        delta = neighbor_val - current_val

        if delta > 0:
...             # better, always accept
...             current = neighbor
...             current_val = neighbor_val
...         else:
...             # maybe accept worse
...             prob = math.exp(delta / T) if neighbor_val != -1 else 0
...             if random.random() < prob:
...                 current = neighbor
...                 current_val = neighbor_val
... 
...         if current_val > best_val:
...             best = current[:]
...             best_val = current_val
... 
...         T = T * alpha  # cool down
... 
...     return best, best_val
... 
... 
... if __name__ == "__main__":
...     # multiple restarts like your template did (it looped ~40 times)
...     overall_best_val = -1
...     overall_best_state = None
... 
...     for _ in range(40):
...         # random 0/1 start
...         start = [random.randrange(2) for _ in range(nObjects)]
...         state, val = simulated_annealing(start,
...                                          start_temp=120.0,
...                                          alpha=0.97,
...                                          steps=1200)
...         if val > overall_best_val:
...             overall_best_val = val
...             overall_best_state = state
... 
...     print("best state found:", overall_best_state, overall_best_val)
...     # if you want to see which items:
...     chosen = [Items[i] for i, b in enumerate(overall_best_state) if b == 1]
...     print("items taken:", chosen)
