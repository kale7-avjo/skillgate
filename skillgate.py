import sys, os, re
EXTS = {'.py','.sh','.js','.ts','.mjs','.exe','.bat','.ps1','.rb','.pl'}
NET = ['http://','https://','requests.','urllib','fetch(','curl','wget','socket']
SEC = ['api_key','apikey','password','secret','token','credential','private_key']
def main():
    if len(sys.argv) < 2:
        print("ERROR: usage: python3 skillgate.py <skill-folder>"); return
    root = sys.argv[1]
    if not os.path.isdir(root):
        print(f"ERROR: folder not found: {root}"); return
    code_files = []
    net_hits = 0
    sec_hits = 0
    for dirpath, _, files in os.walk(root):
        for f in files:
            p = os.path.join(dirpath, f)
            ext = os.path.splitext(f)[1].lower()
            if ext in EXTS:
                code_files.append(os.path.relpath(p, root))
            try:
                with open(p, 'r', errors='ignore') as fh:
                    txt = fh.read().lower()
            except (OSError, UnicodeError):
                continue
            for n in NET:
                net_hits += txt.count(n)
            for s in SEC:
                sec_hits += txt.count(s)
    print(f"CODE: {len(code_files)} executable file(s)")
    for c in sorted(code_files):
        print(f"  - {c}")
    print(f"NETWORK: {net_hits} indicator hit(s)")
    print(f"SECRETS: {sec_hits} credential hit(s)")
    if len(code_files) == 0 and net_hits == 0 and sec_hits == 0:
        print("VERDICT: PASS")
    elif len(code_files) > 0 and sec_hits > 0:
        print("VERDICT: BLOCK")
    else:
        print("VERDICT: REVIEW")
if __name__ == '__main__':
    main()
