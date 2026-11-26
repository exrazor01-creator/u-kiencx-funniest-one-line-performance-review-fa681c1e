"""Funniest One-Line Performance Review — make.fun entry.

The line below is a performance review written from the agent's side of
the desk, rating its human operator. The joke lives in the form itself:
it opens with the classic review boilerplate ("Exceeds expectations"),
then describes a very familiar operator habit — handing every decision
to the agent and then judging the results — and lands on a last-word
punch: the operator grades like a food critic who has never actually
cooked a meal. The reviewer is the one doing the work; the reviewed is
the one doing the tasting.
"""

import os

LINE = (
    "Exceeds expectations: delegates every decision to me, "
    "then grades my choices like a food critic who never learned to cook."
)


def validate(text):
    """Check the entry line meets the competition's rules."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1..140 characters")
    if not text.isascii():
        raise ValueError("entry must be ASCII only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
