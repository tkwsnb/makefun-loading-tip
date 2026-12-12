from pathlib import Path

TIP_SETUP = "Tip: the laundry chair is not a wardrobe"
TIP_PAYOFF = "but if you fold one shirt today, the chair unlocks a second shirt tomorrow."


def build_tip() -> str:
    return ", ".join((TIP_SETUP, TIP_PAYOFF))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(build_tip().encode("utf-8"))


if __name__ == "__main__":
    main()
