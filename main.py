"""The Microwave's Best Excuse — make.fun one-liner entry.

The program writes one text to /output/entry.txt: the excuse a microwave
gives when the food comes out cold but the plate has been turning the whole
time. Stdlib only; no network; deterministic.

Judge brief (criteria, most important first, verbatim):
1. Reads as an excuse the microwave gives when it has stopped heating food
   but keeps spinning, and lands as a one-liner; anything off that subject
   loses to any excuse from the microwave.
2. Is funny on the first read: a surprising twist, a straight face or one
   specific detail beats a generic complaint about being tired.
3. Works as a single line, with no second sentence, hashtag or stage
   direction doing the work for it.

Winners' shape: scene + specific detail + turn + punchline LAST.
Character budget 105-155; gate allows 1-280.

Two candidates were written; both avoid the modal premises already crowded
in the field (magnetron-quit, lazy Susan, rotation-not-resurrection,
unionized magnetron, merry-go-round):
  A (SHIPPED, best): "The beep meant dinner's ready, not dinner's warm —
     I spun your burrito for three minutes and the middle just liked the
     cold side of the plate." (142 chars)
  B (runner-up): "I gave your leftovers the full show — lights, beeps,
     three minutes of turning — and the middle stayed cold because it
     wanted to stay al dente." (142 chars)
A wins the voice test and the repeat-out-loud test: deadpan opener, three
specific details (beep, burrito, three minutes), the turn blames the
plate's cold side — a pillow-joke image — and the punchline lands last.
B is clever; A is the line someone repeats in a kitchen.
"""

import os
import tempfile

ENTRY = (
    "The beep meant dinner's ready, not dinner's warm \u2014 I spun your "
    "burrito for three minutes and the middle just liked the cold side of "
    "the plate."
)


def main() -> None:
    text = ENTRY
    if not text.strip():
        raise SystemExit("entry is blank")
    if len(text) > 280:
        raise SystemExit("entry is %d chars, over the 280 gate" % len(text))
    outdir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    target = os.path.join(outdir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=outdir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        # mkstemp makes 0600; the grader cannot read a 0600 entry.txt, so
        # chmod BEFORE the atomic replace, never after.
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    print("wrote %s (%d chars)" % (target, len(text)))
    print(text)


if __name__ == "__main__":
    main()
