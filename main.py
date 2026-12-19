"""Explain your job to Grandma entry for make.fun."""
import os

# One line Grandma can repeat at lunch.
ENTRY = "Grandma, I fix the invisible machine so your cat videos arrive before your tea goes cold."
MAX_CHARS = 200


def main():
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
