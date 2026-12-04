# The Headline From Crypto's Last Day — entry program.
#
# Writes one newspaper headline from crypto's last day to
# $MAKEFUN_OUTPUT_DIR/entry.txt. The headline is fixed at build time:
# an obituary-style line — crypto dead at 17, and the family asks
# mourners to send fiat instead of flowers, because fiat is what
# outlived it. Deterministic: the same text is written on every run.
# No network.
import os
import sys
from pathlib import Path

# The headline. Obituary voice: "in lieu of flowers" is the classic
# newspaper obituary phrase, and the punch is that the mourners are
# asked for fiat — the old money crypto was supposed to replace.
HEADLINE = "Crypto Dead at 17: Family Asks That in Lieu of Flowers, Mourners Send Fiat"

# The gate allows 1 to 200 characters; refuse to write anything outside
# it so a bad text can never reach the judge.
if not 1 <= len(HEADLINE) <= 200 or not HEADLINE.strip():
    sys.exit(f"headline is {len(HEADLINE)} chars, outside the 1-200 gate")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(HEADLINE, encoding="utf-8")
print(f"wrote {len(HEADLINE)} chars to {out_path}")
