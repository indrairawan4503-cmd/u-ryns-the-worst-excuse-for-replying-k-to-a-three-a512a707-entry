import os

ENTRY_TEXT = ("I wrote a five-paragraph reply — longer than yours — so good it would've made you cry, then my phone died at 1% mid-send and k was the only word that crawled out of the wreckage.")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass

if __name__ == "__main__":
    main()
