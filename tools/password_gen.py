#!/usr/bin/env python3
"""Password generator — done the safe way.

Generates strong random passwords using Python's `secrets` module
(made for security-sensitive randomness — never use `random` for
passwords). Every password is guaranteed to contain at least one
lowercase letter, one uppercase letter, one digit, and (unless
--no-symbols) one symbol.

Examples
--------
    python3 password_gen.py                 # one 16-char password
    python3 password_gen.py --length 20 --count 5
    python3 password_gen.py --no-symbols

教學重點 (what this teaches)
----------------------------
* secrets vs random：保安用途一定要用 secrets
* 點樣保證密碼包含每類字元（生成後檢查，唔合格就重試）
* argparse 嘅旗標 (flag) 同數字參數點樣寫

Part of Python Beginner Toolkit by TheSeedWorks. MIT License.
"""

from __future__ import annotations

import argparse
import secrets
import string

SYMBOLS = "!@#$%^&*()-_=+[]{}<>?"


def generate(length: int = 16, symbols: bool = True) -> str:
    """Generate one password containing every required character class."""
    if length < 4:
        raise ValueError("length must be at least 4")
    alphabet = string.ascii_letters + string.digits + (SYMBOLS if symbols else "")
    for _ in range(200):
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        if (any(c in string.ascii_lowercase for c in password)
                and any(c in string.ascii_uppercase for c in password)
                and any(c in string.digits for c in password)
                and (not symbols or any(c in SYMBOLS for c in password))):
            return password
    raise RuntimeError("could not generate a compliant password — try a longer length")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate strong random passwords (uses `secrets`).")
    parser.add_argument("--length", type=int, default=16, help="password length (default: 16)")
    parser.add_argument("--count", type=int, default=1, help="how many passwords to print (default: 1)")
    parser.add_argument("--no-symbols", action="store_true", help="letters and digits only")
    args = parser.parse_args(argv)

    for _ in range(args.count):
        print(generate(length=args.length, symbols=not args.no_symbols))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
