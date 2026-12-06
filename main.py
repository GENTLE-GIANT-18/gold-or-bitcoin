# gold-or-bitcoin: carry the one-line pick to the make.fun gate.
#
# The pick is written down in entry.txt beside this file. The script's
# only job is to move that line, untouched, to /output/entry.txt, where
# the sealed scorer reads it. It does not argue for gold, it does not
# argue for Bitcoin, and it does not tidy the wording: the judge must see
# the line exactly as it was written. A line reaches the judge only when
# it is 1 to 140 characters, so the script measures it and complains on
# stderr when it falls outside the gate instead of staying silent.

from pathlib import Path
from sys import stderr as error_stream


CALL_FILE = "entry.txt"
JUDGED_PATH = Path("/output/entry.txt")
GATE_LOW = 1
GATE_HIGH = 140


def load_call() -> str:
    """Read the stored pick from the file next to this script."""
    home = Path(__file__).resolve().parent
    return (home / CALL_FILE).read_text(encoding="utf-8")


def deliver_call(call: str) -> int:
    """Put the pick at the judged path and announce its length."""
    if call.strip() == "":
        print("stored pick is blank, nothing to deliver", file=error_stream)
        return 1
    JUDGED_PATH.parent.mkdir(parents=True, exist_ok=True)
    JUDGED_PATH.write_text(call, encoding="utf-8")
    print(f"pick delivered: {len(call)} characters at {JUDGED_PATH}")
    if not GATE_LOW <= len(call) <= GATE_HIGH:
        print(
            f"pick is {len(call)} characters, outside "
            f"the {GATE_LOW}-{GATE_HIGH} gate",
            file=error_stream,
        )
    return 0


def main() -> int:
    """Load the stored pick and deliver it to the judged path."""
    return deliver_call(load_call())


if __name__ == "__main__":
    from sys import exit as leave

    leave(main())
