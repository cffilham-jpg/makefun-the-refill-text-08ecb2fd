import os
from pathlib import Path

ENTRY = "3pm refill, please—the pens are circling."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
