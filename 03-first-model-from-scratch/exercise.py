"""Lesson 03 exercise: prediction and one gradient descent step."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console


def predict(x, w, b):
    """Return the model's prediction for one number x: w * x + b."""
    # TODO
    raise NotImplementedError


def gradient_step(xs, ys, w, b, lr):
    """Do ONE gradient descent step for mean squared error and return (new_w, new_b).
    For every point: e = predict(x, w, b) - y
    dw = (2 / n) * sum(e * x)
    db = (2 / n) * sum(e)
    new_w = w - lr * dw
    new_b = b - lr * db
    Compute both gradients with the OLD w and b before updating.
    Example: gradient_step([1, 2], [2, 4], 0, 0, 0.1) returns (1.0, 0.6)."""
    # TODO
    raise NotImplementedError
