import os

TEXT = (
    "HI HONEY, MOM CAN TEXT NOW. I TOLD SIRI DAD'S HAIRPIECE LOOKS "
    "LIKE A SLEEPING RACCOON AND THE FAMILY GROUP AGREES??"
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
