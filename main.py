"""Write the make.fun entry text to entry.txt in the output directory."""

import os

ENTRY = "Greek yogurt, a scoop of whey, frozen berries, granola, and a spoon of peanut butter: 40g protein, one bowl, zero cooking, five minutes flat."


def output_dir():
    # Prefer the mounted /output directory, fall back to a local folder.
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
