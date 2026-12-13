import os

LINE = (
    "Bitcoin will trade at $49,250 on Friday, Dec 18, because spot ETF "
    "buyers have returned after six weeks of outflows, giving the "
    "market a steady weekday bid."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
