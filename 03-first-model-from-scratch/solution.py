"""Lesson 03 solution."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console


def predict(x, w, b):
    return w * x + b


def gradient_step(xs, ys, w, b, lr):
    n = len(xs)
    errors = [predict(x, w, b) - y for x, y in zip(xs, ys)]
    dw = (2 / n) * sum(e * x for e, x in zip(errors, xs))
    db = (2 / n) * sum(errors)
    return w - lr * dw, b - lr * db
