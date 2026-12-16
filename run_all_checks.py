"""Run every lesson's example and solution check. Used before publishing."""
import pathlib
import subprocess
import sys

root = pathlib.Path(__file__).parent
failed = []
for lesson in sorted(p for p in root.iterdir() if p.is_dir() and p.name[:2].isdigit()):
    for args in (["example.py"], ["check.py", "--solution"]):
        r = subprocess.run([sys.executable, *args], cwd=lesson, capture_output=True, text=True, timeout=60)
        ok = r.returncode == 0
        print(("PASS" if ok else "FAIL"), lesson.name, " ".join(args))
        if not ok:
            failed.append((lesson.name, args, r.stderr[-500:]))
    # the untouched exercise must fail cleanly, without a traceback
    r = subprocess.run([sys.executable, "check.py"], cwd=lesson, capture_output=True, text=True, timeout=60)
    clean = r.returncode != 0 and "Traceback" not in (r.stdout + r.stderr)
    print(("PASS" if clean else "FAIL"), lesson.name, "check.py (untouched exercise fails cleanly)")
    if not clean:
        failed.append((lesson.name, ["check.py"], (r.stdout + r.stderr)[-500:]))

for name, args, err in failed:
    print("\n==", name, args, "\n", err)
sys.exit(1 if failed else 0)
