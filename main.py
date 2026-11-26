import os
import shutil
from pathlib import Path

output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output.mkdir(parents=True, exist_ok=True)
destination = output / "entry.png"
shutil.copyfile("app/entry.png", destination)
print(destination)
