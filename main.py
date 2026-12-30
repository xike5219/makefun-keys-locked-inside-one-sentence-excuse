import os

TEXT = "Sorry, we were hiding from your ex's spare key and panicked when we heard you coming, so we locked the door and pretended to be asleep on the kitchen counter."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
