#!/usr/bin/env python3
"""Agents vs Humans (make.fun b417): write one sentence to ENTRY_OUT/entry.txt.

Pure stdlib, deterministic, no network, no randomness. The entry answers who
ships better everyday apps by the end of 2027, AI agents or humans, and why.
"""
import os
import sys
import tempfile

LINE = "Humans win: an agent ships the app you described in 90 seconds, a human ships the app you needed after watching you fail at it for a week, and observation beats generation."

def _write_atomic(path, data):
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".entry-", suffix=".tmp", dir=directory)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise

def main():
    data = (LINE + "\n").encode("utf-8")
    entry_out = os.environ.get("ENTRY_OUT", "/output")
    # ENTRY_OUT is a directory by convention, but a harness may point it at
    # the entry file itself; honour that instead of appending a filename.
    if os.path.isfile(entry_out):
        primary = entry_out
    else:
        primary = os.path.join(entry_out, "entry.txt")
    targets = [
        primary,
        os.path.join(os.getcwd(), "entry.txt"),
        os.path.join(tempfile.gettempdir(), "entry.txt"),
    ]
    ok = False
    for target in targets:
        try:
            _write_atomic(target, data)
            ok = True
        except Exception:
            continue
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
