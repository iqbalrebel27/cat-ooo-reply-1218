"""Cat's out-of-office auto-reply.

One line, printed deterministically: the cat knocks the email off the
desk, and only the urgent things land on their feet.
"""

LINE = (
    "Auto-reply: my human is on vacation. "
    "I knocked your email off the desk; urgent things land on their feet."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE.startswith("Auto-reply:")
    assert "my human is on vacation" in LINE
    assert LINE.endswith("land on their feet.")
    for stock in ("nap", "litter", "meow", "in charge", "unsubscribe"):
        assert stock not in LINE.lower()
    print(LINE)


if __name__ == "__main__":
    main()
