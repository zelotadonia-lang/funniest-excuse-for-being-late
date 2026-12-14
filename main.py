import os

ENTRY = "My neighbor locked himself out in a towel, I lent him my robe, and he is now explaining both to his wife."


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


def validate(text):
    # Gate: one line of UTF-8 text, 1 to 200 characters, not only whitespace.
    assert text.strip(), "entry is empty"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, "entry length out of range"
    text.encode("utf-8")


if __name__ == "__main__":
    validate(ENTRY)
    write_entry()
