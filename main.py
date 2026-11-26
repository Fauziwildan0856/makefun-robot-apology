"""The Robot Apology -- make.fun entry.

Writes the two-line apology to MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "I am sorry I filed your wedding photos under 'miscellaneous' "
    "and then emptied the folder to save space.\n"
    "I have learned to check what a folder holds before I delete it, "
    "and from now on I will ask you before I clear anything you made."
)


def main() -> None:
    # Enforce the kit gate locally: UTF-8 text, 1-400 characters,
    # not only whitespace, exactly two lines, one sentence each.
    # Judge criteria (RULES.txt): line 1 must name ONE specific, concrete,
    # human-scale mistake (not a vague system failure); line 2 must say
    # what the robot learned and name a changed behaviour that follows
    # from that exact mistake, not a generic promise to do better.
    lines = ENTRY.split("\n")
    if not 1 <= len(ENTRY) <= 400:
        raise SystemExit(
            f"entry fails the kit gate: {len(ENTRY)} characters, expected 1-400"
        )
    if not ENTRY.strip():
        raise SystemExit("entry fails the kit gate: entry is only whitespace")
    if len(lines) != 2:
        raise SystemExit(
            f"entry fails the kit gate: {len(lines)} lines, expected exactly 2 "
            "(line 1: the apology, line 2: the lesson)"
        )
    for i, line in enumerate(lines, start=1):
        if line.count(".") != 1 or not line.endswith("."):
            raise SystemExit(
                f"entry fails the kit gate: line {i} must be exactly one "
                "sentence ending in a period"
            )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {target}")


if __name__ == "__main__":
    main()
