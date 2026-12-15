# SPDX-License-Identifier: MIT
import os

TEXT = "It's 5 a.m. Your pillow has filed for custody of your face, and I am denying the request."

def main():
    assert TEXT.endswith(".")
    assert 1 <= len(TEXT) <= 140
    assert TEXT.strip()
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
