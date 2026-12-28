"""Cross-check the recorded outputs of three Lean runs without invoking Lean."""
import json
from pathlib import Path
import re
import zipfile

root = Path(__file__).resolve().parents[1]
audit = root / "02_validation"
ledger = root / "06_proof_ledger"
allowed = {"propext", "Classical.choice", "Quot.sound"}

def queries(src):
    return re.findall(r"^#print axioms (\S+)", src, re.M)

def verify(log, expected):
    content = (audit / log).read_text(encoding="utf8")
    if re.search("sorryAx|error:|failed to", content):
        raise ValueError(log)
    hits = re.findall(r"'([^'\n]+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)", content)
    if sorted(n for n, _ in hits) != sorted(expected):
        raise ValueError(f"Query inventory mismatch in {log}")
    table = {n: [a.strip() for a in axioms.split(",") if a] for n, axioms in hits}
    if any(not set(row) <= allowed for row in table.values()):
        raise ValueError(f"Unexpected axiom in {log}")
    return table

with zipfile.ZipFile(next((root / "05_formalization").glob("*.zip"))) as archive:
    base = queries(archive.read("s66-lean/Audit.lean").decode("utf-8-sig"))
    final = json.loads(archive.read("s66-lean/AllN/checked.json"))["axioms"]
extra = queries((ledger / "Structure.lean").read_text(encoding="utf8"))
reports = {"base": verify("base.log", base), "final": verify("fresh.log", final),
           "structure": verify("structure.log", extra)}
if reports["final"] != final or reports != json.loads((ledger / "axioms.json").read_text(encoding="utf8")):
    raise ValueError("Axiom report mismatch")
print("PASS", {section: len(rows) for section, rows in reports.items()})
