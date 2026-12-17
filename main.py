"""Write the worst advice I ever actually followed, in one line, to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = "'Use your dog's name as your password,' my cousin said; the bank wanted a number and a symbol, so the dog is now Biscuit7!"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 140 and "\n" not in ENTRY, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
