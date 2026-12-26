"""One-Line Recipe for the Perfect Bowl of Ramen.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
200 characters. The judge weighs, in order: a complete
one-line recipe naming broth, noodles, tare, toppings and
one memorable trick; cookable as written (how the broth is
built, how long the noodles cook, what seasons the bowl);
one specific, surprising trick; a single sentence with no
title, list or explanation; no vague slogans or padding.

How the line was built:
- The trick comes first because it is the bowl's identity:
  the tare is toasted in the serving bowl itself. Miso,
  sesame paste, chili oil and garlic bloomed in a warm bowl
  smell like the finished ramen before any broth lands, and
  the bowl stays hot, so the last sip is not lukewarm.
- The broth is named by its two builders and its clock:
  chicken and kombu, simmered 40 minutes. That is a light,
  clear stock a home cook can actually make tonight, and
  the kombu explains the depth the chicken alone lacks.
- The noodles carry their own instruction: alkaline, 90
  seconds. Alkaline is the word that separates ramen from
  noodles in soup, and 90 seconds is the difference between
  springy and swollen.
- Toppings are three, each doing a job: a jammy egg for
  richness, charred corn for sweetness against the chili,
  scallion for the fresh cut on top. Nothing decorative.
- Every clause is a step in the order a cook performs it:
  toast, pour, add, finish. One sentence, no title, and
  the seasoning is never left to guesswork.

The program writes the line deterministically; --selftest
audits the gate length and the beats the judge weighs.
"""

import os
import sys

TEXT = (
    "Toast miso, sesame paste, chili oil and garlic in a warm "
    "bowl, pour over chicken-kombu broth simmered 40 minutes, "
    "add alkaline noodles cooked 90 seconds, then a jammy egg, "
    "charred corn and scallion."
)

LIMIT = 200


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if "\n" in text or text != text.strip() or "  " in text:
        problems.append("must be one clean line")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("must be a single sentence")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be valid UTF-8")
    beats = {
        "the trick, tare toasted in the bowl": "in a warm bowl" in text,
        "the tare": "miso" in text and "sesame paste" in text,
        "the broth and its clock": "chicken-kombu broth simmered 40 minutes" in text,
        "the noodles and their clock": "alkaline noodles cooked 90 seconds" in text,
        "the toppings": all(
            item in text for item in ("jammy egg", "charred corn", "scallion")
        ),
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
