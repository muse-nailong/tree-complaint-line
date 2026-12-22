import os

ENTRY = "You decorated me, photographed me, then left me thirsty beside the heater."

def main() -> None:
    assert "\n" not in ENTRY and len(ENTRY.split()) == 12
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
