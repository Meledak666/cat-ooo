from pathlib import Path

REPLY = (
    "Thank you for emailing Sarah, who left for Bali on Tuesday and left me, "
    "Chairman Meow, in charge of 14 houseplants, one leaking tap, and your "
    "email — which I have sat on, so consider it handled."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REPLY + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
