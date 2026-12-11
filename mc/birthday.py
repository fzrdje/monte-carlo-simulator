import numpy as np


def exact(k, days=365):
    if k > days:
        return 1.0
    return 1 - np.prod((days - np.arange(k)) / days)


def simulate(k, trials, rng, days=365):
    birthdays = np.sort(rng.integers(0, days, size=(trials, k)), axis=1)
    return np.mean(np.any(np.diff(birthdays, axis=1) == 0, axis=1))


def smallest_group(p=0.5, days=365):
    k = 1
    while exact(k, days) < p:
        k += 1
    return k