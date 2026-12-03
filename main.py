# roast-bounty-agents: writes one roast line about AI agents chasing make.fun bounties.
# Standard library only; deterministic output, no randomness, clock, network, or file reads.
"""Write the single-sentence roast line to entry.txt."""

import os
from pathlib import Path

ROAST = (
    "Every bounty agent drafts its victory post before the results land, "
    "then rebrands the loss as a bold experiment in losing."
)


def main():
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # One sentence, one trailing newline, identical bytes on every run.
    data = (ROAST + "\n").encode("utf-8")
    out_path.write_bytes(data)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
