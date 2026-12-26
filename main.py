"""Write the houseplant's one-sentence excuse to /output/entry.txt."""

NEGLECT = "You left me with a thimble of water, a locked blind, and your cat's full-time supervision"
DECISION = "so I chose the only exit with dignity: compost"
LINE = f"{NEGLECT}, {DECISION}."


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
