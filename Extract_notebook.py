
import json
from pathlib import Path

notebook = Path("MeltCoin-Android-Builder.ipynb")

with notebook.open("r", encoding="utf-8") as f:
    data = json.load(f)

code_cells = []

for cell in data.get("cells", []):
    if cell.get("cell_type") == "code":
        source = cell.get("source", [])
        code_cells.append("".join(source))

output = "\n\n".join(code_cells)

Path("main.py").write_text(output, encoding="utf-8")

print("Notebook extracted to main.py")

