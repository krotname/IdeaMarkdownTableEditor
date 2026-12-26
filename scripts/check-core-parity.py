"""Compare the shared contract in three local checkouts; never rewrite a port."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("npp", type=Path, help="Notepad++ checkout")
    parser.add_argument("vscode", type=Path, help="VS Code checkout")
    args = parser.parse_args()
    name = "markdown-table-core-golden.json"
    core = Path(__file__).resolve().parents[1] / "core/src/test/resources" / name
    expected = json.loads(core.read_text(encoding="utf-8"))
    for repo in (args.npp, args.vscode):
        path = repo / "test-fixtures" / name
        actual = json.loads(path.read_text(encoding="utf-8"))
        if actual != expected:
            sections = sorted(key for key in expected.keys() | actual.keys()
                              if key not in actual or key not in expected or actual[key] != expected[key])
            raise SystemExit(f"{path} differs from {core}: {sections}")
    print("All three Markdown table contracts match.")


if __name__ == "__main__":
    main()
