import csv
import json
from pathlib import Path

# Projektverzeichnis bestimmen (eine Ebene über src/)
BASE_DIR = Path(__file__).resolve().parent.parent

# Pfade konfigurieren
INPUT_DIR = BASE_DIR / "data" / "llm-analysis"
OUTPUT_CSV = BASE_DIR / "data" / "results" / "raw_llm_analysis.csv"

# Spaltenüberschriften exakt wie gewünscht
HEADERS = [
    "Seite",
    "EintragNr",
    "DatumTrans",
    "Datum",
    "Braut",
    "BrautHerkunftTrans",
    "BrautHerkunft",
    "Bräutigam",
    "BräutigamHerkuntTrans",
    "BräutigamHerkunft",
    "Trauzeugen",
]


def format_witnesses(witnesses) -> str:
  """Verarbeitet das Array 'witnesses' zu einer lesbaren Liste."""
  if not isinstance(witnesses, list) or not witnesses:
    return ""

  result = []
  for w in witnesses:
    if not isinstance(w, dict):
      continue
    name = (w.get("name") or "").strip()
    orig_trans = (w.get("origin_transcribed") or "").strip()
    orig = (w.get("origin_translated") or "").strip()

    parts = [p for p in [orig_trans, orig] if p]
    if parts:
      result.append(f"{name} ({' | '.join(parts)})")
    elif name:
      result.append(name)

  return "; ".join(result)


def extract_entries(data) -> list[dict]:
  """Stellt sicher, dass sowohl JSON-Listen als auch verschachtelte Objekte verarbeitet werden."""
  if isinstance(data, list):
    return data
  if isinstance(data, dict):
    for key in ("entries", "records", "marriages", "data", "items"):
      if key in data and isinstance(data[key], list):
        return data[key]
    return [data]
  return []


def main():
  if not INPUT_DIR.exists():
    print(f"Fehler: Verzeichnis '{INPUT_DIR}' wurde nicht gefunden.")
    return

  json_files = sorted(INPUT_DIR.glob("*.json"))
  if not json_files:
    print(f"Keine JSON-Dateien in '{INPUT_DIR}' gefunden.")
    return

  rows = []

  for json_file in json_files:
    seite = json_file.stem

    with json_file.open("r", encoding="utf-8") as f:
      try:
        raw_data = json.load(f)
      except json.JSONDecodeError as e:
        print(f"Warnung: Fehler beim Lesen von {json_file.name}: {e}")
        continue

    entries = extract_entries(raw_data)

    for index, entry in enumerate(entries, start=1):
      if not isinstance(entry, dict):
        continue

      row = {
          "Seite": seite,
          "EintragNr": index,
          "DatumTrans": entry.get("date_transcribed", ""),
          "Datum": entry.get("date_translated", ""),
          "Braut": entry.get("bride_name", ""),
          "BrautHerkunftTrans": entry.get("bride_origin_transcribed", ""),
          "BrautHerkunft": entry.get("bride_origin_translated", ""),
          "Bräutigam": entry.get("groom_name", ""),
          "BräutigamHerkuntTrans": entry.get("groom_origin_transcribed", ""),
          "BräutigamHerkunft": entry.get("groom_origin_translated", ""),
          "Trauzeugen": format_witnesses(entry.get("witnesses", [])),
      }
      rows.append(row)

  OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)

  with OUTPUT_CSV.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=HEADERS, delimiter=";")
    writer.writeheader()
    writer.writerows(rows)

  print(
      f"Fertig! {len(rows)} Einträge aus {len(json_files)} Datei(en) nach"
      f" '{OUTPUT_CSV}' exportiert."
  )


if __name__ == "__main__":
  main()