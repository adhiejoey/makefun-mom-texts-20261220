#!/usr/bin/env python3
"""Mom's first text message, for the mom-just-learned-to-text bounty.

Everything is caps because she has not found that key yet. The count
of relatives who answered does the scene-setting; the shouting is
the punchline she delivers on herself.
"""
import os

# Caps lock on, group chat hit by accident, self-diagnosis at the end.
TEXT = (
    "DEAR, MOM HERE. I TEXTED ONLY YOU, BUT 31 RELATIVES ANSWERED. "
    "ALSO, WHY AM I SHOUTING?"
)
MAX_CHARS = 120
MAX_BYTES = 110


def validate(message):
    assert message == message.strip() and "\n" not in message
    assert len(message) <= MAX_CHARS, len(message)
    assert len(message.encode()) <= MAX_BYTES, len(message.encode())
    return message


def destination():
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output" if os.path.isdir("/output") else "output"


def send():
    message = validate(TEXT)
    folder = destination()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(message + "\n")
    # Print it back, the way Mom would ask you to read it aloud.
    print(message)


if __name__ == "__main__":
    send()
