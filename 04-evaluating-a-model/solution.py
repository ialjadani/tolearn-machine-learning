"""Lesson 04 solution."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console


def confusion_matrix(y_true, y_pred):
    if len(y_true) != len(y_pred):
        raise ValueError("y_true and y_pred must have the same length")
    cm = {"tp": 0, "fp": 0, "fn": 0, "tn": 0}
    for t, p in zip(y_true, y_pred):
        if t == 1 and p == 1:
            cm["tp"] += 1
        elif t == 0 and p == 1:
            cm["fp"] += 1
        elif t == 1 and p == 0:
            cm["fn"] += 1
        else:
            cm["tn"] += 1
    return cm


def precision_recall(cm):
    tp, fp, fn = cm["tp"], cm["fp"], cm["fn"]
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    return precision, recall
