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


def t_cm():
    # Worked by hand: pairs (1,1) (0,1) (1,0) (1,1) (0,0) give tp=2, fp=1, fn=1, tn=1
    got = mod.confusion_matrix([1, 0, 1, 1, 0], [1, 1, 0, 1, 0])
    assert got == {"tp": 2, "fp": 1, "fn": 1, "tn": 1}, f"المتوقع tp=2 fp=1 fn=1 tn=1، وصلنا {got}"
    got = mod.confusion_matrix([0, 0, 0], [0, 0, 0])
    assert got == {"tp": 0, "fp": 0, "fn": 0, "tn": 3}, f"كل الحالات سالبة وصحيحة، وصلنا {got}"


def t_cm_length():
    try:
        mod.confusion_matrix([1, 0], [1])
    except ValueError:
        return
    raise AssertionError("أطوال مختلفة يجب أن ترفع ValueError")


def t_pr():
    p, r = mod.precision_recall({"tp": 2, "fp": 1, "fn": 1, "tn": 1})
    assert abs(p - 2 / 3) < 1e-9 and abs(r - 2 / 3) < 1e-9, f"المتوقع (0.667, 0.667) لكن وصلنا ({p}, {r})"
    p, r = mod.precision_recall({"tp": 4, "fp": 3, "fn": 1, "tn": 92})
    assert abs(p - 4 / 7) < 1e-9 and abs(r - 0.8) < 1e-9, f"المتوقع (0.571, 0.8) لكن وصلنا ({p}, {r})"


def t_pr_zero():
    p, r = mod.precision_recall({"tp": 0, "fp": 0, "fn": 5, "tn": 95})
    assert p == 0.0 and r == 0.0, f"عند القسمة على صفر أرجع 0.0، وصلنا ({p}, {r})"


check("confusion_matrix", t_cm)
check("confusion_matrix ترفض الأطوال المختلفة", t_cm_length)
check("precision_recall", t_pr)
check("precision_recall بدون قسمة على صفر", t_pr_zero)

ok = sum(results)
print(f"\nالنتيجة: {ok} من {len(results)} صحيحة")
if ok == len(results):
    print("ممتاز! حلّك صحيح 🎉")
    sys.exit(0)
print("كمّل المحاولة، أنت قريب.")
sys.exit(1)
