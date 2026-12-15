"""Local prospect triage tool for the SALES agent."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEMO = [
    ("P01", "ya", "sebut_harga", "ya"),
    ("P02", "ya", "maklumat", "tidak"),
    ("P03", "tidak", "demo", "ya"),
]
FIELDS = ["id", "izin", "minat", "segera"]


def assess(row):
    ref, consent, intent, urgent = row
    if not ref.isascii() or not ref.isalnum() or len(ref) > 20:
        raise ValueError("Gunakan ID samaran alfanumerik sehingga 20 aksara")
    if consent != "ya":
        return 3, ref, "Jangan hubungi", ""
    if urgent not in ("ya", "tidak"):
        raise ValueError("segera mesti ya atau tidak")
    prompts = {
        "sebut_harga": "Boleh kongsikan kuantiti dan spesifikasi untuk sebut harga?",
        "demo": "Bila waktu yang sesuai untuk sesi demo?",
        "maklumat": "Maklumat produk apa yang paling membantu anda?",
    }
    if intent not in prompts:
        return 2, ref, "Semak minat", ""
    high = urgent == "ya" or intent == "sebut_harga"
    return (0 if high else 1), ref, ("Tinggi" if high else "Biasa"), prompts[intent]


def plan(rows):
    items = [assess(row) for row in rows]
    if len({item[1].lower() for item in items}) != len(items):
        raise ValueError("ID berulang. Semak izin sebelum meneruskan.")
    return sorted(items)


def load():
    with (ROOT / "data" / "prospek.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f)
        if next(rows, None) != FIELDS:
            raise ValueError("Tajuk CSV mesti " + ",".join(FIELDS))
        return list(rows)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--data"]):
        sys.exit("Guna sales.py atau sales.py --data")
    try:
        result = plan(load() if sys.argv[1:] else DEMO)
    except (ValueError, OSError, csv.Error) as error:
        sys.exit(f"Semak fail prospek: {error}")
    print("DRAF UNTUK SEMAKAN | Tiada mesej dihantar")
    for _, ref, priority, draft in result:
        print(f"{ref} | {priority} | {draft}")
