"""Build compatible legacy and data-only Workflow catalogs from public templates."""
import json
from pathlib import Path

folder = Path(__file__).resolve().parent
examples = []
workflow_examples = []
for path in sorted(folder.glob("*/template.json")):
    example = json.loads(path.read_text())
    example.update(file=str(path.relative_to(folder)), readme=str(path.parent.relative_to(folder) / "README.md"))
    if example.get("workflow_starter"):
        if example.get("minimum_app_version") != "0.1.0-dev.78" or not isinstance(example["workflow_starter"],dict):
            raise ValueError("Workflow starter must identify its minimum app and data-only recipe")
        workflow_examples.append(example)
    else:
        examples.append(example)
ids = [example["id"] for example in examples + workflow_examples]
if not examples or len(ids) != len(set(ids)):
    raise ValueError("Templates must have unique IDs")
content = json.dumps({"version": 1, "examples": examples}, ensure_ascii=False, indent=2) + "\n"
(folder / "index.json").write_text(content)
(folder.parent.parent / "workspace-catalog.json").write_text(content)

(folder / "workflow-index.json").write_text(json.dumps({"version": 1, "minimum_app_version": "0.1.0-dev.78", "delivery": "public-data-recipes", "examples": workflow_examples}, ensure_ascii=False, indent=2) + "\n")
