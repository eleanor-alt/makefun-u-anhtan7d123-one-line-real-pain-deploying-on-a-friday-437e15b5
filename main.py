import os

ENTRY = "A 4:59 p.m. Friday deploy is just inviting production to be your weekend's plus-one — it always makes a scene at 3 a.m."

def validate(text):
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip() == text and text.strip()
    assert "\n" not in text and "\r" not in text
    assert "Friday" in text and "deploy" in text.lower()
    assert "production" in text
    return text

def main():
    text = validate(ENTRY)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
