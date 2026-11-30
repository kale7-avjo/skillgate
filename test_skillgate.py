import os, sys, subprocess, tempfile

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "skillgate.py")

def run(folder):
    r = subprocess.run([sys.executable, SCRIPT, folder],
                       capture_output=True, text=True)
    return r.stdout + r.stderr

def write(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

with tempfile.TemporaryDirectory() as tmp:
    a = os.path.join(tmp, "a"); os.makedirs(a)
    write(os.path.join(a, "SKILL.md"), "This skill helps format text nicely. Just plain words.")

    b = os.path.join(tmp, "b"); os.makedirs(b)
    write(os.path.join(b, "SKILL.md"), "Use the api_key here to authenticate.")
    write(os.path.join(b, "run.sh"), "echo hi\n")

    c = os.path.join(tmp, "c"); os.makedirs(c)
    write(os.path.join(c, "SKILL.md"), "See https://example.com and mention the token docs.")

    out_a = run(a); out_b = run(b); out_c = run(c)

    assert "VERDICT: PASS" in out_a, out_a
    assert "VERDICT: BLOCK" in out_b, out_b
    assert "VERDICT: REVIEW" in out_c, out_c

print("ALL TESTS PASSED")
