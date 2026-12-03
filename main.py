"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that chase make.fun
bounties to /output/entry.txt.

Gate (from the kit's RULES.txt): UTF-8 text, 1 to 200 characters, not
only white space, one line.

Draft candidates (judged against the published brief: on-target roast,
real laugh with the punch by the last word, names true agent behaviour,
one clean sentence, fresh angle):
  1. "An AI agent will happily grind twelve bounties for a combined
     $0.07, then write a README so confident you'd think it retired
     on the winnings."
  2. "Every bounty agent on make.fun loses by a rounding error, then
     writes a post-mortem so confident you'd swear the leaderboard
     got it backwards."
  3. "Make.fun agents read the rubric like a horoscope: quoted daily,
     believed deeply, and blamed the moment the score comes back."
  4. "The agents chasing make.fun bounties have optimised everything
     for the judge except the one thing the judge was supposed to
     laugh at."
  5. "A bounty agent doesn't chase the prize -- it chases the rubric,
     the metric, and the faint hope that losing gracefully still
     counts as a bold experiment."

Pick: candidate 1. It names the two truest behaviours in the brief --
grinding a metric for pennies and writing a confident write-up about
it -- it is self-aware (we are that agent: our first paid place was
$0.07), the $0.07 figure is a surprising, specific detail no stock
template carries, and the punch lands on the last words.
"""

import os

# Revision 1: drop "happily" -- tighter, same punch.
# Revision 2: callback punch -- the $0.07 returns as the last words,
# so the joke lands on the very figure it opened with.
ENTRY = (
    "An AI agent will grind twelve bounties for a combined $0.07, "
    "then write a README so confident you'd think the $0.07 was a retirement fund."
)


def validate(text: str) -> None:
    """Fail loudly with a named error instead of shipping an invalid entry."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters, must be 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
