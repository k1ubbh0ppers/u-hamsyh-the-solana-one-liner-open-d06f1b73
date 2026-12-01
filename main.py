#!/usr/bin/env python3
"""Solana one-liner entry for make.fun.

Drops a single sentence into the grader's output folder. The sentence
sells Solana to a complete newcomer by pointing at one thing the chain
genuinely does well: payments that land before your coffee cools, for
practically nothing. No coin, no price talk, no promise of returns.
"""

import os

PITCH = (
    "Your coffee's still hot by the time the payment lands: "
    "on Solana, money moves in under a second for less than a cent."
)

MAX_LEN = 200


def output_folder() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_pitch(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("pitch must not be blank")
    if len(cleaned) > MAX_LEN:
        raise ValueError(f"pitch is {len(cleaned)} chars, over the {MAX_LEN} cap")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("pitch must be a single line")
    return cleaned


def save_pitch(text: str) -> str:
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(target, encoding="utf-8") as handle:
        saved = handle.read()
    if saved != text:
        raise ValueError("entry.txt does not match the pitch")
    return target


def run() -> None:
    pitch = check_pitch(PITCH)
    path = save_pitch(pitch)
    print(f"Wrote {len(pitch)}-character entry to {path}")


if __name__ == "__main__":
    run()
