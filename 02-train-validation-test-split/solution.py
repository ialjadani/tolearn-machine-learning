"""Lesson 02 solution."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
import random


def split(data, ratios=(0.70, 0.15, 0.15), seed=42):
    if abs(sum(ratios) - 1.0) > 0.001:
        raise ValueError("ratios must add up to 1")
    items = list(data)
    random.Random(seed).shuffle(items)
    n = len(items)
    n_train = int(n * ratios[0])
    n_val = int(n * ratios[1])
    train = items[:n_train]
    validation = items[n_train:n_train + n_val]
    test = items[n_train + n_val:]
    return train, validation, test
