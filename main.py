"""Write the router's one-line confession to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I die at 11:58, just before your movie ends, to cool the vent "
    "where the gecko behind me laid her eggs — she pays rent in mosquitoes."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
