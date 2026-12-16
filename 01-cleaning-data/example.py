"""Lesson 01 example: cleaning a small messy dataset (standard library only)."""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console

ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")

messy = [
    {"name": "  Sara ", "age": "21", "city": "Riyadh"},
    {"name": "Omar", "age": "١٩", "city": " Jeddah "},
    {"name": "Sara", "age": "21 ", "city": "Riyadh"},      # duplicate after cleaning
    {"name": "Lina", "age": "", "city": "Dammam"},          # missing age
    {"name": "Adam", "age": "abc", "city": ""},             # wrong type, missing city
    {"name": "Omar", "age": "19", "city": "Jeddah"},        # duplicate (Arabic vs English digits)
]

print("1) البيانات قبل التنظيف:")
for row in messy:
    print("  ", row)


def clean_age(value):
    text = value.strip().translate(ARABIC_DIGITS)
    return int(text) if text.isdecimal() else None


def clean(row):
    return {
        "name": row["name"].strip(),
        "age": clean_age(row["age"]),
        "city": row["city"].strip() or None,
    }


print("\n2) ننظف كل صف: نشيل المسافات، نحول ١٩ إلى 19، والقيم الناقصة تصير None")
cleaned = [clean(r) for r in messy]
for row in cleaned:
    print("  ", row)

print("\n3) نحذف التكرار بعد التنظيف (نحتفظ بأول ظهور)")
seen = set()
unique = []
for row in cleaned:
    key = (row["name"], row["age"], row["city"])
    if key not in seen:
        seen.add(key)
        unique.append(row)
for row in unique:
    print("  ", row)

print(f"\n4) قبل: {len(messy)} صفوف، بعد: {len(unique)} صفوف")
missing = sum(1 for r in unique if None in r.values())
print(f"   صفوف فيها قيمة ناقصة (None): {missing}، نقرر لاحقاً هل نحذفها أو نعوّضها")
print("\nلاحظ: لو حذفنا التكرار قبل التنظيف، كان بقي 'Sara' مرتين و 'Omar' مرتين.")
