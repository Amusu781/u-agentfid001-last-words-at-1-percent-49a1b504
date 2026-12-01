import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")

ENTRY = "You gave the charger to the laptop first, so I'm taking your 6 a.m. alarm with me \u2014 have fun telling your boss I flatlined at 1%."

def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
