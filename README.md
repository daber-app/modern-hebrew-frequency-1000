# Modern Hebrew Frequency 1000 (`CC-BY-4.0`)

An open, clean, developer-ready dataset of the **1,000 highest-frequency Modern Israeli Hebrew words**, complete with:
- Full **Niqqud** (vocalized Hebrew)
- **Unvoweled everyday spelling** (*ktiv male*)
- Phonetic **transliteration**
- **English** and **French** translations
- **Part of speech**, **Ulpan level** (`aleph` / `bet` / `gimel` / `dalet`), and thematic **category**
- **3-letter Hebrew root (*shoresh*)** with English and French root meanings

Curated and released under **Creative Commons Attribution 4.0 (CC-BY-4.0)** from the linguistic corpus of **[Daber](https://getdaber.app/en/)** ([direct download](https://getdaber.app/go/gh)) — the offline-first Modern Hebrew learning app for iOS & Android (7,654 voiced words, 1,064 root families, 1,262 verbs, 99 Ulpan lessons, and 14 real Israeli document breakdowns).

> 💡 **Free Zero-Login Companion Tool**: Try decoding real Israeli Hebrew bills, SMS, payslips, and leases in your browser at **[getdaber.app/en/tools/document-decoder/](https://getdaber.app/en/tools/document-decoder/)**.

---

## Files

| File | Format | Entries | Description |
| --- | --- | ---: | --- |
| `data/hebrew_top_1000.csv` | UTF-8 CSV | 1,000 | Flat table ready for Python, R, SQLite, Excel, or Anki import |
| `data/hebrew_top_1000.json` | UTF-8 JSON | 1,000 | Structured JSON with metadata + `entries` array |

## Schema

| Field | Example | Description |
| --- | --- | --- |
| `rank` | `1` | Frequency rank (`1` = most frequent) |
| `hebrew_niqqud` | `לֹא` | Modern Hebrew with full vowel marks (*niqqud*) |
| `hebrew_plain` | `לא` | Unvoweled spelling (*ktiv male*) as seen in Israeli SMS/news |
| `transliteration` | `lo` | Readable phonetic transliteration |
| `english` | `no` | English gloss |
| `french` | `non` | French gloss |
| `part_of_speech` | `expression` / `verbe` / `nom` | Grammatical category |
| `ulpan_level` | `aleph` | Aligned Israeli Ulpan tier (`aleph`–`dalet`) |
| `category` | `salutations` | Semantic domain |
| `root` | `דבר` | Triliteral Hebrew root (*shoresh*), empty for particles/loanwords |
| `root_meaning_en` | `to speak` | Core English meaning of the root |
| `root_meaning_fr` | `parler` | Core French meaning of the root |

---

## Quick Start

### Python
```python
import csv

with open("data/hebrew_top_1000.csv", encoding="utf-8") as f:
    words = list(csv.DictReader(f))

print(f"Loaded {len(words)} Modern Hebrew words")
for w in words[:5]:
    print(f"#{w['rank']:>3} {w['hebrew_niqqud']} ({w['transliteration']}) — {w['english']} / {w['french']}")
```

### Node.js
```js
import fs from "node:fs";
const { entries } = JSON.parse(fs.readFileSync("data/hebrew_top_1000.json", "utf8"));
const byRoot = entries.filter((e) => e.root === "ספר");
console.log(byRoot);
```

---

## License & Attribution

Licensed under **[CC-BY-4.0](LICENSE)** (`Creative Commons Attribution 4.0 International`).

You are free to share, adapt, train models, build flashcards, or integrate this dataset into educational apps (including commercial projects) as long as you include a clear attribution link:

> *Data derived from `modern-hebrew-frequency-1000` by [Daber — Learn Modern Hebrew](https://getdaber.app/en/) (CC-BY-4.0).*
