"""Looks at your project before you hand it in. Run it in a cell of a notebook in the same folder: !python check_handin.py
It needs nothing but Python. The site checks more than this, but these are the faults that happen most often."""

import json
from pathlib import Path

FILES = ["analysis.ipynb", "questions.md", "report.md", "mess.csv", "cleaning_record.csv", "results.json"]
notes = []

for name in FILES:
    if not Path(name).is_file():
        notes.append(f"{name} is missing in this folder")

path = Path("analysis.ipynb")
if path.is_file():
    size = path.stat().st_size
    print(f"analysis.ipynb has {size:,} bytes. The limit is 200,000.")
    if size > 200_000:
        notes.append("the notebook is too large: set a smaller figure.dpi in the first cell, or use fewer points, and run it again")
    code = [cell for cell in json.loads(path.read_text(encoding="utf-8"))["cells"] if cell["cell_type"] == "code" and "".join(cell["source"]).strip()]
    outputs = [output for cell in code for output in cell["outputs"]]
    charts = sum("image/png" in output.get("data", {}) for output in outputs)
    print(f"{len(code)} cells with code, {charts} charts")
    if [cell["execution_count"] for cell in code] != list(range(1, len(code) + 1)):
        notes.append("the cells were not run from top to bottom: choose Restart Kernel and Run All Cells, wait, and save")
    if any(output["output_type"] == "error" for output in outputs):
        notes.append("a cell shows an error")
    if charts < 4:
        notes.append("there are fewer than 4 charts")

if Path("report.md").is_file():
    lines = Path("report.md").read_text(encoding="utf-8").splitlines()
    count = len(" ".join(line for line in lines if not line.startswith("|")).split())
    print(f"report.md has about {count} words. It should have 600 to 900.")
    if not 600 <= count <= 900:
        notes.append("the length of the report")

print("\n".join("- " + note for note in notes) if notes else "Nothing found. Now read your report once more, aloud.")
