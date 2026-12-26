import os
from pathlib import Path


def main():
    entry_path = Path(__file__).with_name("entry.txt")
    entry = entry_path.read_text(encoding="utf-8")
    assert entry.strip()
    assert len(entry) <= 1000

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(len(entry))


if __name__ == "__main__":
    main()
