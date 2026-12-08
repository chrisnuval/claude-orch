"""One real end-to-end run on a throwaway repo, to prove the install works. Costs a fraction of a cent at most.

    python smoke_test.py [--tier free|cheap]
"""
import argparse
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tier", default="cheap")
    tier = ap.parse_args().tier
    repo = tempfile.mkdtemp(prefix="orch-smoke-")
    with open(os.path.join(repo, "calc.py"), "w", encoding="utf-8") as f:
        f.write("def add(a, b):\n    return a + b\n")
    with open(os.path.join(repo, "test_calc.py"), "w", encoding="utf-8") as f:
        f.write("from calc import add\n\n\ndef test_add():\n    assert add(2, 3) == 5\n")
    git = ["git", "-C", repo, "-c", "user.name=smoke", "-c", "user.email=smoke@example.invalid"]
    for args in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "start"]):
        subprocess.run(git + args, check=True)
    print(f"throwaway repo: {repo}", flush=True)
    sys.exit(subprocess.call([sys.executable, os.path.join(HERE, "run_worker.py"), "--worktree", repo,
                              "--task", os.path.join(HERE, "tasks", "_smoke", "smoke.md"), "--tier", tier]))


if __name__ == "__main__":
    main()
