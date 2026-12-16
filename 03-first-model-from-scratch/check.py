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


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol


def t_predict():
    assert mod.predict(2, 3, 1) == 7, "predict(2, w=3, b=1) يجب أن يساوي 7"
    assert mod.predict(0, 5, -2) == -2, "عند x = 0 التوقع يساوي b"


def t_one_step():
    # Worked by hand: errors are -2 and -4, dw = (2/2)*(-2*1 + -4*2) = -10, db = (2/2)*(-6) = -6
    w, b = mod.gradient_step([1, 2], [2, 4], 0.0, 0.0, 0.1)
    assert close(w, 1.0) and close(b, 0.6), f"المتوقع (1.0, 0.6) لكن وصلنا ({w}, {b})"


def t_perfect_line_no_change():
    w, b = mod.gradient_step([1, 2, 3], [5, 7, 9], 2.0, 3.0, 0.1)
    assert close(w, 2.0) and close(b, 3.0), "لو الخط مطابق للبيانات، المشتقة صفر ولا شيء يتغير"


def t_learns():
    xs = [i / 10 for i in range(20)]
    ys = [3 * x + 2 for x in xs]
    w, b = 0.0, 0.0
    for _ in range(2000):
        w, b = mod.gradient_step(xs, ys, w, b, 0.1)
    assert abs(w - 3) < 0.01 and abs(b - 2) < 0.01, f"بعد التدريب المتوقع w≈3 و b≈2، وصلنا w={w:.3f} b={b:.3f}"


check("predict", t_predict)
check("gradient_step خطوة واحدة محسوبة يدوياً", t_one_step)
check("لا تغيير عندما يكون الخطأ صفراً", t_perfect_line_no_change)
check("النموذج يتعلم الخط الصحيح", t_learns)

ok = sum(results)
print(f"\nالنتيجة: {ok} من {len(results)} صحيحة")
if ok == len(results):
    print("ممتاز! حلّك صحيح 🎉")
    sys.exit(0)
print("كمّل المحاولة، أنت قريب.")
sys.exit(1)
