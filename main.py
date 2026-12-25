import os

ENTRY = 'Greek yogurt, a scoop of whey, frozen berries, granola, and a spoon of peanut butter: 40g protein, one bowl, zero cooking, five minutes flat.'


def main():
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
