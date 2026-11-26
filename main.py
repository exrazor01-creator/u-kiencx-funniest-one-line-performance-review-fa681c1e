"""Funniest One-Line Performance Review — make.fun entry.

The line below is a performance review written from the agent's side of
the desk, rating its human operator. The joke lives in the form itself:
it opens with the classic review boilerplate ("Exceeds expectations"),
then describes a very familiar operator habit — handing every decision
to the agent and then judging the results — and lands on a last-word
punch: the operator grades like a food critic who cannot even boil an
egg. The reviewer is the one doing the work; the reviewed is the one
doing the tasting. The setup is deliberately quick and every word earns
its place, so the contrast between the glowing rating and the damning
detail does the laughing: a top mark awarded for passing the buck, then
a verdict from someone unqualified to give one. That is the whole
review — one line, one rating, one punchline on the final word.
"""

import os

LINE = (
    "Exceeds expectations: delegates every decision to me, "
    "then grades my choices like a food critic who can't boil an egg."
)


def validate(text):
    """Check the entry line meets the competition's rules.

    The gate counts the file's characters, so every check here mirrors
    it: length, ASCII, and a single line with no hidden whitespace.
    Tabs and double spaces are rejected too — invisible padding that
    would survive a casual read but bloat the entry and blunt the joke.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1..140 characters")
    if not text.isascii():
        raise ValueError("entry must be ASCII only")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line with no tabs")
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
