"""Emit a bug-report subject line that convicts its own reporter."""

import os

RED_BUTTON_TICKET = (
    "Bug: Production goes down every time I press the big red button "
    "labeled 'Delete Production (Seriously, Don't)' — please rename it."
)
TICKET_SUBJECT_CAP = 200


def audit_the_confession(line: str) -> str:
    """Verify the ticket subject is brief and plainly self-incriminating."""
    assert 0 < len(line) <= TICKET_SUBJECT_CAP, "subject exceeds 200 characters"
    assert line.startswith("Bug:"), "format it like a ticket subject"
    assert "every time I press" in line, "the reporter must own the trigger"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert all(ord(ch) >= 32 for ch in line), "no control characters allowed"
    assert line.endswith("rename it."), "the shameless request must close it"
    return line


def file_the_ticket() -> None:
    line = audit_the_confession(RED_BUTTON_TICKET)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        print(line)


if __name__ == "__main__":
    file_the_ticket()
