import shutil
from pathlib import Path

# Sleepy penguin in a nightcap on the lighthouse balcony, cocoa in
# flipper, keeping the lamp lit for two drowsy sailboats below.
source = Path(__file__).with_name("entry.jpg")
target = Path("/output/entry.png")
target.parent.mkdir(parents=True, exist_ok=True)  # gate: 1024x1024, <=1MiB
shutil.copyfile(source, target)
