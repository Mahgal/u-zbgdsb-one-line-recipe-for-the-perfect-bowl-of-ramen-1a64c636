"""One-Line Recipe for the Perfect Bowl of Ramen.

The entry is one sentence that a home cook could follow
tonight, written to the output file with no title and no
explanation around it.

How the sentence is assembled, in cooking order:

* Trick first. The seasoning paste -- miso, sesame,
  chilli oil, garlic -- is toasted in the warm serving
  bowl itself, so the bowl smells like finished ramen
  before any broth arrives and stays hot to the end.
  Blooming aromatics in the bowl is the memorable move;
  everything else supports it.
* Broth second, named by its builders and its clock.
  Chicken gives body, kombu gives the quiet depth that
  chicken alone lacks, and forty minutes is a simmer a
  weeknight actually allows. A twelve-hour tonkotsu
  would be a different, less cookable promise.
* Noodles third, with their own instruction attached.
  Alkaline is what makes them ramen rather than noodles
  in soup, and ninety seconds keeps them springy instead
  of swollen, because they keep cooking in the bowl.
* Toppings last, three of them, each earning its place:
  a jammy egg for richness, charred corn for sweetness
  against the chilli, scallion for the fresh cut on top.
  Nothing is decorative and nothing is missing.
* The verbs follow the cook's hands -- toast, pour, add,
  finish -- so the grammar itself is the method.

The program is deterministic. Running it writes the one
sentence; running it with --selftest audits the gate
(one clean sentence, 1 to 200 characters, UTF-8) and
checks that every component above is named.
"""

import os
import sys

# The recipe, split across source lines only for
# readability; the joined value is a single sentence.
TEXT = (
    "Toast miso, sesame paste, chili oil and garlic in a warm "
    "bowl, pour over chicken-kombu broth simmered 40 minutes, "
    "add alkaline noodles cooked 90 seconds, then a jammy egg, "
    "charred corn and scallion."
)

# Hard gate from the brief.
LIMIT = 200


def output_path():
    """Where the entry file belongs.

    The harness may point MAKEFUN_OUTPUT_DIR at a scratch
    directory; otherwise the conventional /output is used.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    """Return a list of problems with the candidate line.

    An empty list means the sentence passes both the
    formal gate and the completeness checks: broth,
    noodles, tare, toppings and the trick all named.
    """
    problems = []

    if not 1 <= len(text) <= LIMIT:
        problems.append(
            "length %d outside 1..%d" % (len(text), LIMIT)
        )

    if "\n" in text:
        problems.append("must be one line, found a newline")

    if text != text.strip():
        problems.append("must not start or end with space")

    if "  " in text:
        problems.append("must not contain double spaces")

    if text.count(".") != 1 or not text.endswith("."):
        problems.append("must be a single sentence")

    verbs = ("Toast", "pour over", "add", "then")
    positions = [text.find(verb) for verb in verbs]
    if positions != sorted(positions) or -1 in positions:
        problems.append("verbs must follow cooking order")

    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be valid UTF-8")

    required = [
        ("the trick, tare toasted in the bowl",
         "in a warm bowl" in text),
        ("the tare", "miso" in text and "sesame paste" in text),
        ("the heat and the garlic",
         "chili oil" in text and "garlic" in text),
        ("the broth and its clock",
         "chicken-kombu broth simmered 40 minutes" in text),
        ("the noodles and their clock",
         "alkaline noodles cooked 90 seconds" in text),
        ("the rich topping", "jammy egg" in text),
        ("the sweet topping", "charred corn" in text),
        ("the fresh topping", "scallion" in text),
    ]
    for name, present in required:
        if not present:
            problems.append("missing component: " + name)

    return problems


def write_entry():
    """Write the sentence, with nothing around it."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


def selftest():
    """Audit the sentence and report its size."""
    problems = audit(TEXT)
    assert not problems, problems
    print("selftest ok (%d/%d chars)" % (len(TEXT), LIMIT))
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    return write_entry()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
