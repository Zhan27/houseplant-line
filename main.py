"""Writes one line to /output/entry.txt."""
from pathlib import Path

LINE = 'I have stopped leaning toward the light; the watering schedule is a rumor now.'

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
