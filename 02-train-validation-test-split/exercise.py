"""Lesson 02 exercise: write a train / validation / test split."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
import random  # noqa: F401  (you will need it)


def split(data, ratios=(0.70, 0.15, 0.15), seed=42):
    """Return a tuple (train, validation, test) of three NEW lists.
    Steps:
    1. Copy `data` (do not change the original list).
    2. Shuffle the copy with random.Random(seed).shuffle(...).
    3. n_train = int(n * ratios[0]), n_val = int(n * ratios[1]).
    4. train = first n_train items, validation = next n_val items,
       test = everything that is left.
    The same seed must always give the same result.
    If the ratios do not add up to 1 (within 0.001), raise ValueError."""
    # TODO
    raise NotImplementedError
