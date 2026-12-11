import os
ENTRY_TEXT = "Restart required: your 40 unsaved tabs will close now, your update will take 47 minutes, and your deadline was 10 minutes ago."
if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
