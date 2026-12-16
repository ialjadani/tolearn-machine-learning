"""Check your exercise: python check.py   (or: python check.py --solution)"""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # Arabic and emoji on any console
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


DATA = list(range(100))


def t_sizes():
    train, val, test = mod.split(DATA)
    assert (len(train), len(val), len(test)) == (70, 15, 15), \
        f"المتوقع 70/15/15 لكن وصلنا {len(train)}/{len(val)}/{len(test)}"


def t_no_overlap():
    train, val, test = mod.split(DATA)
    a, b, c = set(train), set(val), set(test)
    assert not (a & b or a & c or b & c), "فيه عنصر موجود في أكثر من جزء (تسرّب بيانات)"
    assert a | b | c == set(DATA), "بعض العناصر ضاعت أثناء التقسيم"


def t_shuffled_and_repeatable():
    first = mod.split(DATA, seed=7)
    second = mod.split(DATA, seed=7)
    assert first == second, "نفس البذرة يجب أن تعطي نفس التقسيم"
    assert first[0] != DATA[:70], "يبدو أنك لم تخلط البيانات قبل التقسيم"
    assert mod.split(DATA, seed=1) != first, "بذرة مختلفة يجب أن تعطي خلطاً مختلفاً"


def t_original_untouched():
    data = list(range(10))
    mod.split(data)
    assert data == list(range(10)), "لا تخلط القائمة الأصلية، اخلط نسخة منها"


def t_bad_ratios():
    try:
        mod.split(DATA, ratios=(0.8, 0.3, 0.1))
    except ValueError:
        return
    raise AssertionError("نسب مجموعها لا يساوي 1 يجب أن ترفع ValueError")


check("أحجام الأجزاء", t_sizes)
check("لا يوجد تداخل بين الأجزاء", t_no_overlap)
check("خلط قابل للتكرار", t_shuffled_and_repeatable)
check("البيانات الأصلية لم تتغير", t_original_untouched)
check("رفض النسب الخاطئة", t_bad_ratios)

ok = sum(results)
print(f"\nالنتيجة: {ok} من {len(results)} صحيحة")
if ok == len(results):
    print("ممتاز! حلّك صحيح 🎉")
    sys.exit(0)
print("كمّل المحاولة، أنت قريب.")
sys.exit(1)
