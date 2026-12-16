"""Lesson 03 example: linear regression with gradient descent, pure Python."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
import random

rng = random.Random(0)
TRUE_W, TRUE_B = 3.0, 2.0

# Generated data: y = 3x + 2 plus a little noise
xs = [i / 10 for i in range(20)]
ys = [TRUE_W * x + TRUE_B + rng.uniform(-0.2, 0.2) for x in xs]

print(f"1) عندنا {len(xs)} نقطة، صنعناها من الخط y = {TRUE_W}x + {TRUE_B} مع ضجيج بسيط")
print("   النموذج ما يعرف هذه القيم، لازم يكتشفها بنفسه\n")


def predict(x, w, b):
    return w * x + b


def mse(xs, ys, w, b):
    return sum((predict(x, w, b) - y) ** 2 for x, y in zip(xs, ys)) / len(xs)


w, b = 0.0, 0.0
lr = 0.1
print(f"2) نبدأ من w = {w}, b = {b} ومعدل التعلم lr = {lr}")
print(f"   الخطأ في البداية (MSE): {mse(xs, ys, w, b):.4f}\n")

print("3) التدريب: كل خطوة نحسب المشتقة ونتحرك عكسها")
n = len(xs)
for step in range(1, 1001):
    errors = [predict(x, w, b) - y for x, y in zip(xs, ys)]
    dw = (2 / n) * sum(e * x for e, x in zip(errors, xs))
    db = (2 / n) * sum(errors)
    w, b = w - lr * dw, b - lr * db      # update both together
    if step in (1, 10, 50, 100, 300, 1000):
        print(f"   خطوة {step:4d}: w = {w:.3f}, b = {b:.3f}, الخطأ = {mse(xs, ys, w, b):.4f}")

print(f"\n4) النموذج تعلّم: w ≈ {w:.2f} (الحقيقي {TRUE_W})، b ≈ {b:.2f} (الحقيقي {TRUE_B})")
print("   الفرق البسيط سببه الضجيج في البيانات، وهذا طبيعي")
print(f"\n5) نستخدمه للتوقع: لو x = 5، التوقع = {predict(5, w, b):.2f} (الحقيقي بدون ضجيج {TRUE_W * 5 + TRUE_B})")
