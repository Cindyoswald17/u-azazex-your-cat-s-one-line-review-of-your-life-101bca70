"""Cat's one-line review of its human's life choices.

Writes a single line (at most 199 characters) to /output/entry.txt.
"""
import os

LINE = "Two stars. He traded naps for a salary, his lap for a mortgage, and me for a woman who calls me 'the cat'."

def main():
    if len(LINE) > 199:
        raise ValueError("review line exceeds 199 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
