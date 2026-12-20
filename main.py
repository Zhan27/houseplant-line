"""One line from a houseplant that has given up: writes it to /output/entry.txt."""
from pathlib import Path

LINE = "I've stopped leaning toward the light; the watering schedule is just a rumor we both pretend to believe now."


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
