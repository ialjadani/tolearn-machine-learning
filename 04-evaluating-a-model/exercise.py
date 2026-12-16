"""Lesson 04 exercise: confusion matrix, precision and recall from scratch."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console


def confusion_matrix(y_true, y_pred):
    """y_true and y_pred are lists of 0 and 1 of the same length (1 = positive).
    Return a dict {"tp": ..., "fp": ..., "fn": ..., "tn": ...} with counts:
    tp: true 1, predicted 1    fp: true 0, predicted 1
    fn: true 1, predicted 0    tn: true 0, predicted 0
    If the lists have different lengths, raise ValueError."""
    # TODO
    raise NotImplementedError


def precision_recall(cm):
    """Take the dict from confusion_matrix and return (precision, recall) as floats:
    precision = tp / (tp + fp), recall = tp / (tp + fn).
    When a denominator is 0, return 0.0 for that value (no crash)."""
    # TODO
    raise NotImplementedError
