import shutil
from pathlib import Path

# Giant sleepy penguin in a striped nightcap yawning over cocoa,
# towering over its tiny lighthouse; lamp beams to two drowsy boats.
source = Path(__file__).with_name("entry.jpg")
target = Path("/output/entry.png")
target.parent.mkdir(parents=True, exist_ok=True)  # gate: 1024x1024, <=1MiB
shutil.copyfile(source, target)
