"""Validate CSV files and export approved material only. Python 3.9+."""
import csv
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def rows(filename, required):
    with (ROOT / filename).open(encoding="utf-8-sig", newline="") as f:
        table = csv.DictReader(f, strict=True)
        missing = set(required.split()) - set(table.fieldnames or [])
        if missing:
            raise ValueError(f"{filename} missing columns {sorted(missing)}")
        for row in table:
            if None in row or None in row.values():
                raise ValueError(f"{filename} line {table.line_num} has the wrong number of fields")
            row = {k: v.strip() for k, v in row.items()}
            for k in required.split():
                if not row[k]:
                    raise ValueError(f"{filename} line {table.line_num} needs {k}")
            yield row

def normalize(text):
    return re.sub(r'[\W_]+', '', unicodedata.normalize('NFC', text).casefold())

def main():
    sources = {}
    for s in rows("sources.csv", "source_id source_url_or_record permitted_uses status"):
        key = s["source_id"]
        if key in sources:
            raise ValueError(f"Duplicate source {key}")
        sources[key] = s
    ids, groups, prompts = set(), {}, {}
    exports = {"train": [], "dev": [], "test": []}
    common = "id group prompt origin source rights review"
    for filename, fields in [("conversations.csv", "split topic reply"), ("test.csv", "scoring_notes")]:
        for r in rows(filename, common + " " + fields):
            uid = r["id"]
            split = "test" if filename == "test.csv" else r["split"]
            def check(condition, message):
                if not condition:
                    raise ValueError(f"{uid} - {message}")
            check(uid not in ids, "duplicate ID")
            ids.add(uid)
            if filename == "conversations.csv":
                check(split in ("train","dev"), "use train or dev")
                check("followup" in r and "reply2" in r and bool(r["followup"]) == bool(r["reply2"]), "keep followup and reply2 together")
            group = normalize(r["group"])
            check(group and groups.setdefault(group, split) == split, "group spans splits or is empty")
            p = normalize(r["prompt"])
            check(p and p not in prompts, f"empty first prompt or duplicate of {prompts.get(p)}")
            prompts[p] = uid
            check(r["source"] in sources, "unknown source")
            check(r["rights"] in ("pending", "cleared", "blocked"), "invalid rights")
            check(r["review"] in ("draft", "approved", "rejected"), "invalid review")
            if r["review"] != "approved":
                continue
            s = sources[r["source"]]
            use = "training" if split == "train" else "evaluation"
            check(r.get("reviewer"), "missing reviewer code")
            check(r["rights"] == "cleared" and s["status"] == "cleared" and s.get("license_or_permission"), "document permission in both files")
            check(use in s["permitted_uses"].split(), f"source must permit {use}")
            if split == "test":
                exports[split].append({k:r.get(k,"") for k in ("id","prompt","scoring_notes","evidence")})
            else:
                messages = [{"role":role, "content":r[k]} for role,k in
                            [("user","prompt"), ("assistant","reply"), ("user","followup"), ("assistant","reply2")] if r[k]]
                exports[split].append({"messages":messages})
    out = ROOT / "export"
    out.mkdir(exist_ok=True)
    print(f"Checked {len(ids)} rows. Skipped {len(ids)-sum(map(len,exports.values()))} unapproved rows.")
    for split, records in exports.items():
        path = out / (split + ".jsonl")
        path.write_text("".join(json.dumps(x, ensure_ascii=False)+"\n" for x in records), encoding="utf-8")
        print(f"{path.name} exported {len(records)}")
if __name__ == "__main__":
    main()
