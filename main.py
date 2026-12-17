#!/usr/bin/env python3
"""Write the three-word production outage alert to /output/entry.txt."""

import os
import shutil

ALERT = "Database Ghosted Us (left us on read-replica)"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def clear_contents(path):
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def check_gate(text):
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only white space"
    head, sep, _ = text.partition("(")
    assert sep, "entry needs a parenthetical reason"
    assert len(head.split()) == 3, "exactly three words before the parenthesis"


def main():
    check_gate(ALERT)
    out = output_dir()
    clear_contents(out)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ALERT)
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == ALERT, "read-back mismatch"


if __name__ == "__main__":
    main()
