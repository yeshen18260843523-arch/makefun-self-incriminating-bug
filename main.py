"""Confession booth for one very temporary fix."""

from pathlib import Path

THREE_AM_CONFESSION = (
    "The bug isn't in the code I reviewed — it's in the 'temporary' "
    "fix I shipped at 3 a.m. and named do_not_touch_final_v2.py."
)


if len(THREE_AM_CONFESSION) > 200 or "\n" in THREE_AM_CONFESSION:
    raise ValueError("confession must stay one line under 200 chars")


def emit() -> None:
    target = Path("/output")
    try:
        if target.is_dir():
            (target / "entry.txt").write_text(THREE_AM_CONFESSION, encoding="utf-8")
            return
    except OSError:
        pass
    print(THREE_AM_CONFESSION)


emit()
