# gps-oneline-v2: one-line entry for "The GPS Has No Idea Where You Are".
# Writes the line to /output/entry.txt (and prints it).
# Gate: entry.txt must be UTF-8 text of 1 to 200 characters, a single line.
# The line is a classic GPS arrival announcement that undercuts itself:
# the device declares success, then admits it is as lost as the driver.
import os

LINE = "You have arrived at your destination. I have no idea where this is either."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
