import os

ENTRY_TEXT = ("I wrote a five-paragraph reply — longer than yours — so good it would've made you cry, then my phone died at 1% mid-send and k was the only word that crawled out of the wreckage.")

def verify(text):
    """Self-check gate: entry must be non-empty and fit the 280-char / 280-byte limit."""
    assert isinstance(text, str), "entry must be a string"
    assert text.strip(), "entry must not be empty"
    assert len(text) <= 280, f"entry too long: {len(text)} chars (max 280)"
    encoded = text.encode("utf-8")
    assert len(encoded) <= 280, f"entry too long: {len(encoded)} bytes (max 280)"
    assert "k" in text, "entry must contain the reply 'k'"
    return True

def verify_written(path, expected):
    """Read back a written entry file and assert it is byte-identical to ENTRY_TEXT."""
    with open(path, "r", encoding="utf-8") as f:
        actual = f.read()
    assert actual == expected, f"written entry mismatch in {path}"
    assert len(actual.encode("utf-8")) <= 280, "written entry exceeds 280 bytes"
    return True

def main():
    verify(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    verify_written(os.path.join(out_dir, "entry.txt"), ENTRY_TEXT)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass

if __name__ == "__main__":
    main()
