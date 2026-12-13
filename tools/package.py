"""Build or check the Claude upload package using only the Python standard library."""

import argparse
import csv
from datetime import datetime, timedelta
from decimal import Decimal
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "audit-assistant"
SKILL = ROOT / "skills" / NAME
OUTPUT = ROOT / "dist" / (NAME + ".zip")
FILES = [
    "SKILL.md", "SOURCES.md", "assets/workpaper.md",
    "assets/demo-bank.csv", "assets/demo-ledger.csv",
    "references/audit-support.md", "references/sox-testing.md",
    "references/reconciliation.md", "references/variance-analysis.md",
]


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def inputs():
    paths = {name: SKILL / name for name in FILES}
    paths["LICENSE"] = ROOT / "LICENSE"
    for path in paths.values():
        require(path.is_file() and path.resolve() == path, f"Missing or linked file: {path}")
    data = {k: p.read_bytes() for k, p in paths.items()}
    text = data["SKILL.md"].decode("utf-8")
    header = re.match(r"^---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n", text)
    require(header and header[1] == NAME and len(header[2]) <= 200, "Invalid skill metadata")
    require(": " not in header[2] and " #" not in header[2], "Check YAML plain scalar")
    for file in FILES[2:]:
        require(f"]({file})" in text, f"Unreferenced file: {file}")
    for path in list(paths.values()) + [ROOT / "README.md", ROOT / "README.en.md"]:
        if path.suffix != ".md":
            continue
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if link.startswith(("https://", "#")):
                continue
            target = (path.parent / link).resolve()
            require(target.is_file() and ROOT in target.parents, f"Broken link: {link}")
            if SKILL in path.parents:
                require(target in paths.values(), f"Link outside package: {link}")
    return {f"{NAME}/{name}": data[name] for name in sorted(data)}


def read_rows(source):
    with (SKILL / "assets" / source).open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    by_id = {r["payment_id"]: r for r in rows}
    require(len(by_id) == len(rows) == 6 and "" not in by_id, "Unexpected demo IDs")
    require(all(row["currency"] == "TRY" for row in rows), "Unexpected currency")
    return by_id


def check_demo():
    ledger, bank = read_rows("demo-ledger.csv"), read_rows("demo-bank.csv")
    amounts = {k: Decimal(r["amount"]) for k, r in ledger.items()}
    debits = {k: Decimal(r["amount"]) for k, r in bank.items()}
    matched = {k for k in amounts.keys() & debits.keys() if amounts[k] == debits[k]}
    require(len(matched) == 5 and sum(amounts[k] for k in matched) == 6150, "Matches")
    require(amounts.keys() - matched == {"P-04"} and debits.keys() - matched == {"P-07"}, "Open IDs")
    require(sum(amounts.values()) == sum(debits.values()) == 6500, "Source totals")
    require(amounts["P-04"] + debits["P-07"] == 700, "Gross open amount")
    chosen = {k for k, v in amounts.items() if v >= 1000}
    require(chosen == {"P-01", "P-02", "P-05"} and sum(amounts[k] for k in chosen) == 5050, "Sample")
    dt = datetime.fromisoformat
    delays = {}
    for k in chosen:
        t = ledger[k]["approved_at"]
        delays[k] = dt(t) - dt(ledger[k]["paid_at"]) if t else None
    require(delays == {"P-01": timedelta(minutes=-90), "P-02": timedelta(minutes=45),
                       "P-05": None}, "Approval times")
    variance = sum(amounts.values()) - 6000
    require(variance == 500 and round(variance * 100 / 6000, 2) == Decimal("8.33"), "Variance")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare existing archive with source")
    args = parser.parse_args()
    data = inputs()
    check_demo()
    if args.check:
        raw = OUTPUT.read_bytes()
    else:
        buffer = BytesIO()
        with ZipFile(buffer, "w") as archive:
            for path, payload in data.items():
                info = ZipInfo(path, (2026, 12, 13, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, payload, compress_type=ZIP_DEFLATED, compresslevel=9)
        raw = buffer.getvalue()
    with ZipFile(BytesIO(raw)) as archive:
        require(archive.testzip() is None and archive.namelist() == list(data), "Archive layout")
        for name, content in data.items():
            require(archive.read(name) == content, f"Stale package file: {name}")
    if not args.check:
        OUTPUT.parent.mkdir(exist_ok=True)
        OUTPUT.write_bytes(raw)
    print(f"OK: demo, links and {len(data)} archive files. SHA-256 {sha256(raw).hexdigest()}")


if __name__ == "__main__":
    main()
