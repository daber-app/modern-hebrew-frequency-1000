#!/usr/bin/env python3
"""
Generate the open-source CC-BY-4.0 `modern-hebrew-frequency-1000` dataset
(CSV + JSON) cleanly derived from Daber's top 1,000 highest-frequency words.
"""

import csv
import json
import pathlib

DATA_DIR = pathlib.Path("/Users/samuel/Documents/APPS/Milim/Daber/Shared/Data")
OUT_DIR = pathlib.Path(__file__).resolve().parent / "data"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def strip_niqqud(s: str) -> str:
    return "".join(c for c in (s or "") if not (0x0591 <= ord(c) <= 0x05C7))


def main():
    words = json.loads((DATA_DIR / "words.json").read_text(encoding="utf-8"))
    en_w = json.loads((DATA_DIR / "i18n/en/words.json").read_text(encoding="utf-8"))
    roots_fr = {r["root"]: r["meaning"] for r in json.loads((DATA_DIR / "roots.json").read_text(encoding="utf-8"))}
    roots_en = json.loads((DATA_DIR / "i18n/en/roots.json").read_text(encoding="utf-8"))

    ranked = [w for w in words if w.get("frequency") is not None and en_w.get(f"{w['id']}|french")]
    ranked.sort(key=lambda w: w["frequency"])

    rows = []
    seen = set()
    for w in ranked:
        he_niq = w["hebrew"].strip()
        fr = w["french"].strip()
        key = (he_niq, fr)
        if key in seen:
            continue
        seen.add(key)
        root = (w.get("root") or "").strip()
        rows.append({
            "rank": len(rows) + 1,
            "hebrew_niqqud": he_niq,
            "hebrew_plain": strip_niqqud(he_niq),
            "transliteration": (w.get("transliteration") or "").strip(),
            "english": en_w.get(f"{w['id']}|french", "").strip(),
            "french": fr,
            "part_of_speech": (w.get("partOfSpeech") or "").strip(),
            "ulpan_level": (w.get("level") or "").strip(),
            "category": (w.get("category") or "").strip(),
            "root": root,
            "root_meaning_en": roots_en.get(f"{root}|meaning", "").strip() if root else "",
            "root_meaning_fr": roots_fr.get(root, "").strip() if root else "",
        })
        if len(rows) >= 1000:
            break

    assert len(rows) == 1000, f"Expected 1000 rows, got {len(rows)}"

    csv_path = OUT_DIR / "hebrew_top_1000.csv"
    fieldnames = list(rows[0].keys())
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    json_path = OUT_DIR / "hebrew_top_1000.json"
    payload = {
        "name": "modern-hebrew-frequency-1000",
        "version": "1.0.0",
        "license": "CC-BY-4.0",
        "attribution": "Curated from Daber (https://getdaber.app/go/gh)",
        "count": len(rows),
        "entries": rows,
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"BUILT {csv_path.name} ({csv_path.stat().st_size:,} bytes) & {json_path.name} ({json_path.stat().st_size:,} bytes) — {len(rows)} entries")


if __name__ == "__main__":
    main()
