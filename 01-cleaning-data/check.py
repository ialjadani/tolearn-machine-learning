"""Check your exercise: python check.py   (or: python check.py --solution)"""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
import copy
import sys

if "--solution" in sys.argv:
    import solution as mod
else:
    import exercise as mod

results = []


def check(name, fn):
    try:
        fn()
        print(f"✅ {name}")
        results.append(True)
    except NotImplementedError:
        print(f"⏳ {name}: لم تكتب الحل بعد")
        results.append(False)
    except AssertionError as e:
        print(f"❌ {name}: {e}")
        results.append(False)
    except Exception as e:
        print(f"❌ {name}: خطأ غير متوقع ({type(e).__name__}: {e})")
        results.append(False)


def t_clean():
    row = {"name": "  Sara ", "age": " ٢٥ ", "city": " Riyadh"}
    original = copy.deepcopy(row)
    got = mod.clean_row(row)
    assert got == {"name": "Sara", "age": 25, "city": "Riyadh"}, f"وصلنا {got}"
    assert row == original, "لا تعدّل الصف الأصلي، أرجع صفاً جديداً"
    got = mod.clean_row({"name": "Adam", "age": "abc", "city": "  "})
    assert got == {"name": "Adam", "age": None, "city": None}, f"القيم الغلط والفارغة يجب أن تصير None، وصلنا {got}"
    got = mod.clean_row({"name": "Lina", "age": "", "city": "Dammam"})
    assert got["age"] is None, "العمر الفارغ يجب أن يصير None وليس 0"
    assert isinstance(mod.clean_row({"name": "x", "age": "7", "city": "y"})["age"], int), "العمر يجب أن يكون int"


def t_dups():
    rows = [
        {"name": "Sara", "age": 21, "city": "Riyadh"},
        {"name": "Omar", "age": 19, "city": "Jeddah"},
        {"name": "Sara", "age": 21, "city": "Riyadh"},
        {"name": "Sara", "age": 22, "city": "Riyadh"},
        {"name": "Omar", "age": 19, "city": "Jeddah"},
    ]
    got = mod.remove_duplicates(rows)
    expected = [rows[0], rows[1], rows[3]]
    assert got == expected, f"المتوقع 3 صفوف بنفس الترتيب، وصلنا {got}"
    assert len(rows) == 5, "لا تعدّل القائمة الأصلية"
    assert mod.remove_duplicates([]) == [], "قائمة فارغة ترجع قائمة فارغة"


check("clean_row", t_clean)
check("remove_duplicates", t_dups)

ok = sum(results)
print(f"\nالنتيجة: {ok} من {len(results)} صحيحة")
if ok == len(results):
    print("ممتاز! حلّك صحيح 🎉")
    sys.exit(0)
print("كمّل المحاولة، أنت قريب.")
sys.exit(1)
