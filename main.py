"""Print one reply designed to end a heated group-chat argument."""

import os

RULING = "Official ruling: both sides win, nobody replies for 10 minutes"
PENALTY = "whoever types next brings snacks and apologizes to the chat."
MAX_WORDS = 25
MAX_CHARS = 280


def build_reply():
    return f"{RULING}, and {PENALTY}"


def validate(reply):
    if "\n" in reply or "\r" in reply:
        raise ValueError("reply must be one line")
    if len(reply.split()) > MAX_WORDS:
        raise ValueError("reply is over the word limit")
    if len(reply) > MAX_CHARS:
        raise ValueError("reply is over the character limit")
    return reply


def main():
    reply = validate(build_reply())
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(reply)
    except OSError:
        pass
    print(reply)


if __name__ == "__main__":
    main()
