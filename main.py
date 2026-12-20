import os

ENTRY_TEXT = (
    "HI HONEY, MOM CAN TEXT NOW. I TOLD SIRI DAD'S HAIRPIECE LOOKS "
    "LIKE A SLEEPING RACCOON AND THE FAMILY GROUP AGREES??"
)


def write_entry(text, out_dir=None):
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    write_entry(ENTRY_TEXT)
