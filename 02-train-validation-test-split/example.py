"""Lesson 02 example: splitting data into train, validation and test sets."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
import random

# 20 labelled examples, deliberately SORTED by label (a common real-life situation)
data = [(i, "cat") for i in range(10)] + [(i, "dog") for i in range(10, 20)]

print("1) البيانات مرتبة: أول 10 قطط ثم 10 كلاب")
print("  ", [label for _, label in data])

print("\n2) خطأ شائع: نقسم بدون خلط")
cut = int(len(data) * 0.7)
bad_train, bad_test = data[:cut], data[cut:]
print("   تدريب:", sorted({label for _, label in bad_train}), " اختبار:", sorted({label for _, label in bad_test}))
print("   الاختبار فيه كلاب فقط، والنموذج ما يمثّل الواقع")

print("\n3) الصح: نخلط ببذرة ثابتة (seed=42) حتى نعيد نفس النتيجة كل مرة")
shuffled = data[:]                  # copy, keep the original intact
random.Random(42).shuffle(shuffled)
print("  ", [label for _, label in shuffled])

n = len(shuffled)
n_train = int(n * 0.70)
n_val = int(n * 0.15)
train = shuffled[:n_train]
val = shuffled[n_train:n_train + n_val]
test = shuffled[n_train + n_val:]   # the rest goes to test

print(f"\n4) التقسيم 70/15/15 من {n} عنصر:")
print(f"   Train: {len(train)}  Validation: {len(val)}  Test: {len(test)}")

ids = [set(x for x, _ in part) for part in (train, val, test)]
overlap = (ids[0] & ids[1]) | (ids[0] & ids[2]) | (ids[1] & ids[2])
print("\n5) فحص التسرّب: هل فيه عنصر مكرر بين الأجزاء؟", "لا ✅" if not overlap else f"نعم ❌ {overlap}")
print("   المجموع يساوي الكل؟", "نعم ✅" if len(train) + len(val) + len(test) == n else "لا ❌")

print("\n6) نفس البذرة = نفس الخلط:")
again = data[:]
random.Random(42).shuffle(again)
print("  ", "متطابق ✅" if again == shuffled else "مختلف ❌")
print("\nالقاعدة: ندرّب على Train، نختار الإعدادات على Validation، ونختبر مرة واحدة على Test.")
