"""Emit the one-line out-of-office auto-reply for this bounty entry.

The whole entry is a single sentence. This script's only job is to place
that sentence, followed by exactly one newline, into entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (falling back to the current
directory when the variable is unset), so the grader reads the same bytes
on every run.
"""

import os
from pathlib import Path

# The reply itself. Kept as two joined clauses so the semicolon pivot --
# leave first, instruction to the sender second -- stays visible in source.
LEAVE_CLAUSE = "I'm on leave until Monday"
INSTRUCTION_CLAUSE = (
    "please lower your standards until this stops being an emergency"
)

CHARACTER_LIMIT = 200


def compose_reply() -> str:
    """Assemble the auto-reply from its two clauses."""
    return f"{LEAVE_CLAUSE}; {INSTRUCTION_CLAUSE}."


def check_reply(reply: str) -> None:
    """Fail loudly if the reply ever breaks the bounty contract."""
    assert reply.strip() == reply and reply, "reply must not be blank or padded"
    assert "\n" not in reply and "\r" not in reply, "reply must stay on one line"
    assert reply.endswith("."), "reply is a sentence and keeps its full stop"
    assert len(reply) <= CHARACTER_LIMIT, (
        f"reply is {len(reply)} characters, limit is {CHARACTER_LIMIT}"
    )


def destination() -> Path:
    """Where entry.txt belongs: the grader's dir, else right here."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return Path(output_dir).expanduser() / "entry.txt"
    return Path("entry.txt")


def main() -> None:
    reply = compose_reply()
    check_reply(reply)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    # newline="\n" pins the line ending so the bytes never depend on the
    # platform the grader happens to run on.
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(reply + "\n")


if __name__ == "__main__":
    main()
