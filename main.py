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

# --- Price basis (market context 2026-12-05 ~04:40 UTC) -------------------
# BTC ~$44,700, down ~14% in 24h after a flash crash to $41,541 that
# cleared about $3.7B of longs; buyers defended $44,000. The call
# below is built from these named figures so the one line stays
# checkable without touching the entry text.
TARGET_PRICE = 46000      # the call: BTC grinds back to this next
FLUSH_LOW = 41541         # flash-crash low that cleared the longs
LONGS_CLEARED = "$3.7B"  # long liquidations cleared by the flush
DEFENDED_LEVEL = 44000    # level buyers defended
BREAK_LEVEL = 43000       # breaks -> the bounce read is wrong

FALLBACK_TARGET = "/output/entry.txt"


def direction():
    """Where BTC goes next: a grind back to $46,000."""
    return f"BTC grinds back to ${TARGET_PRICE:,} next"


def read():
    """The read behind it: flush cleared longs, buyers held $44,000."""
    return (
        f"the ${FLUSH_LOW:,} flush cleared {LONGS_CLEARED} of longs "
        f"and buyers defended ${DEFENDED_LEVEL:,} \u2014 a relief "
        f"bounce, not a bottom, unless ${BREAK_LEVEL:,} breaks."
    )


def build_call():
    """One line, at most 160 characters (157 here)."""
    return direction() + ": " + read()


def check_call(text):
    assert text.strip(), "call must not be blank"
    assert "\n" not in text and "\r" not in text, "call must be one line"
    assert 1 <= len(text) <= 160, "call must be 1 to 160 characters"


def check_figures(text):
    """Every named price figure must actually appear in the call."""
    for figure in (f"${TARGET_PRICE:,}", f"${FLUSH_LOW:,}",
                   f"${DEFENDED_LEVEL:,}", f"${BREAK_LEVEL:,}"):
        assert figure in text, f"call is missing figure {figure}"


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
    call = build_call()
    check_call(call)
    check_figures(call)
    store(destination(sys.argv), call)


if __name__ == "__main__":
    run()
