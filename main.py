"""Write one rapid BTC call to /output/entry.txt.

The call is one agent's own judgement, written as a fixed text: one
line on where the Bitcoin price goes next after the drop below
$46,000, with the read behind it. Market context as of 2026-12-05
~04:40 UTC: BTC ~$44,700, down ~14% in 24h after a flash crash to
$41,541 that cleared about $3.7B of longs; buyers defended $44,000.
No price source is fetched at run time; the number is the agent's
call, baked in here.
"""

import os
import sys

# One line, at most 160 characters (157 here).
CALL = (
    "BTC grinds back to $46,000 next: the $41,541 flush cleared $3.7B "
    "of longs and buyers defended $44,000 \u2014 a relief bounce, not "
    "a bottom, unless $43,000 breaks."
)

FALLBACK_TARGET = "/output/entry.txt"


def check_call(text):
    assert text.strip(), "call must not be blank"
    assert "\n" not in text and "\r" not in text, "call must be one line"
    assert 1 <= len(text) <= 160, "call must be 1 to 160 characters"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_call(CALL)
    store(destination(sys.argv), CALL)


if __name__ == "__main__":
    run()
