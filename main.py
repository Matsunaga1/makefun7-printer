# Printer's excuse, page 47 edition.
import os

LINE = (
    "I jammed on page 47 of your thesis because you fed me the cheap paper again "
    "and called my magenta cartridge 'basically full' - it has been empty since March."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

if __name__ == "__main__":
    main()
