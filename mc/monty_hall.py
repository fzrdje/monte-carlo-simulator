import numpy as np


def play(n, switch, rng):
    car = rng.integers(0, 3, n)
    pick = rng.integers(0, 3, n)

    doors = np.arange(3)
    can_open = (doors != pick[:, None]) & (doors != car[:, None])
    host = np.argmax(rng.random((n, 3)) * can_open, axis=1)

    final = 3 - pick - host if switch else pick
    return final == car