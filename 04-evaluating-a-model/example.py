"""Lesson 04 example: why accuracy can mislead, and how to evaluate properly."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console


def confusion(y_true, y_pred):
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)
    return tp, fp, fn, tn


def report(title, y_true, y_pred):
    tp, fp, fn, tn = confusion(y_true, y_pred)
    total = len(y_true)
    accuracy = (tp + tn) / total
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    print(f"\n{title}")
    print(f"   مصفوفة الالتباس: TP={tp}  FP={fp}  FN={fn}  TN={tn}")
    print(f"   Accuracy  = {accuracy:.0%}")
    print(f"   Precision = {precision:.0%}")
    print(f"   Recall    = {recall:.0%}")
    print(f"   F1        = {f1:.2f}")


# 100 messages: 5 are fraud (1), 95 are normal (0)
y_true = [1] * 5 + [0] * 95
print("عندنا 100 رسالة: 5 احتيال (1) و 95 عادية (0)")

# Model A: lazy, always says "not fraud"
lazy = [0] * 100
report("النموذج الكسول: يقول دائماً 0", y_true, lazy)
print("   الدقة 95% لكنه ما اكتشف ولا رسالة احتيال! Recall = 0%")

# Model B: catches 4 of 5 frauds, with 3 false alarms
better = [1, 1, 1, 1, 0] + [1, 1, 1] + [0] * 92
report("نموذج أفضل: اكتشف 4 من 5، مع 3 إنذارات كاذبة", y_true, better)
print("   الدقة 96% فقط، قريبة من الكسول، لكن Recall = 80% وهذا الفرق الحقيقي")

print("\nالخلاصة: مع البيانات غير المتوازنة، انظر إلى Precision و Recall وليس الدقة وحدها.")
