import os

# Chili-crisp basted egg over garlicky yogurt
LINE = "One egg, basted in chili-crisp oil until the edges turn lacy and crisp, over garlicky yogurt—breakfast just filed for a promotion."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()
