import numpy as np


def throw_darts(n, rng):
    x, y = rng.uniform(-1, 1, size=(2, n))
    inside = x**2 + y**2 <= 1
    return x, y, inside