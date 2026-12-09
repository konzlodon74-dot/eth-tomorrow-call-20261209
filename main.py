import os

CALL = (
    "ETH, at $1,430, falls toward $1,380 tomorrow as continued ETF "
    "outflows meet a hawkish FOMC decision; invalidation is a close above $1,467."
)


def main():
    assert len(CALL) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
