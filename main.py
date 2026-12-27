import shutil
from pathlib import Path

# Big sleepy penguin in a striped nightcap yawning over cocoa beside
# the tiny lighthouse; its lamp beams down to two drowsy sailboats.
source = Path(__file__).with_name("entry.jpg")
target = Path("/output/entry.png")
target.parent.mkdir(parents=True, exist_ok=True)  # gate: 1024x1024, <=1MiB
shutil.copyfile(source, target)
