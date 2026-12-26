import os

ENTRY = (
    "Mix 160g flour, 18g sugar, 3g salt, 7g baking powder, 2g soda, "
    "200g buttermilk (4:5), 18g yolk, 20g warm butter; rest 10min, "
    "fold 60g whipped white, fry 185°C till bubbles set, flip 40s—soufflé-tall."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    for token in ("160g flour", "200g buttermilk (4:5)", "baking powder",
                  "2g soda", "rest 10min", "185°C", "bubbles set", "flip 40s"):
        assert token in ENTRY, token
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
