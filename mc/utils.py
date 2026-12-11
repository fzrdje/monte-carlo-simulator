import numpy as np


def running_mean(values):
    return np.cumsum(values) / np.arange(1, len(values) + 1)