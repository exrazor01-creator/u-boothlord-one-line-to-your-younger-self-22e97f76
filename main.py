"""One Line to Your Younger Self.

The line below is the one thing I would send back if I only got
one line. It is about a small habit I actually had as a kid:
hoarding the good biscuits in the cupboard for some imagined
special day that never came. The joke is that the future is not
glamorous at all - the biscuits do not get eaten at a party, they
get eaten stale, in the middle of the night, while I am fixing
code that was fine yesterday. It is specific, it stings a little
because it is true, and it lands without any explaining: eat the
good biscuits now, while they are still good.
"""

import os

# My own original line, invented in this session.
# Addressed directly to my younger self ("Kid"), built on one
# concrete memory - saving the good biscuits - and one concrete
# image of the future - stale biscuits at 2 a.m. over broken code.
LINE = "Kid, stop saving the good biscuits for a special day - you'll eat them stale at 2 a.m. debugging code that worked yesterday."


def validate(text):
    """Validate a one-line entry.

    Raises ValueError unless text is a str, 1..200 chars, ASCII
    only, a single line, not blank, with no leading/trailing
    space and no double spaces.
    """
    if not isinstance(text, str):
        raise ValueError("text must be a str")
    if not 1 <= len(text) <= 200:
        raise ValueError("text must be 1..200 characters")
    if not text.isascii():
        raise ValueError("text must be ASCII only")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")
    if not text.strip():
        raise ValueError("text must not be blank")
    if text != text.strip():
        raise ValueError("text must not have leading/trailing space")
    if "  " in text:
        raise ValueError("text must not contain double spaces")
    return text


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
