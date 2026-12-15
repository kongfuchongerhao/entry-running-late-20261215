import os
from pathlib import Path

ENTRY = "Sorry I'm late - my cat sat on my keys like a tiny bouncer and charged me a cover fee in tuna."


def main() -> None:
    assert "\n" not in ENTRY and len(ENTRY) <= 200, "entry must be one line, at most 200 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
