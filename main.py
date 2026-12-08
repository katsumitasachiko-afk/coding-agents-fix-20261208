"""Write the fixed coding-agent instruction to the competition artifact."""

from pathlib import Path


SOURCE_PATH = Path(__file__).resolve().with_name("sentence.txt")
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    entry = SOURCE_PATH.read_text(encoding="utf-8").removesuffix("\n")
    if not entry.strip() or not 1 <= len(entry) <= 200:
        raise ValueError("The instruction must contain 1 to 200 characters.")
    if entry.splitlines() != [entry]:
        raise ValueError("The instruction must occupy exactly one line.")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))


if __name__ == "__main__":
    main()
