# One resigned houseplant line, written to entry.txt for the judge.
# The joke: watered only when guests visit, so it looks loved;
# the rest of the month it is decor keeping up appearances with
# excellent posture. One line, under the 160-char gate.
import os

LINE = (
    "You water me when guests come so I look loved; the rest of "
    "the month I'm decor with a death wish and excellent posture."
)


def write_entry():
    # MAKEFUN_OUTPUT_DIR is where the grader collects entry.txt.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The gate caps the line at 160 characters; this one is 119.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_entry()
