from pathlib import Path
import csv

def load_attendance(path):
    """Muat data presensi dari CSV ke list of dict."""
    p = Path(path)
    with p.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))
    
def compute_attendance_rate(row):
    """Hitung persentase hadir berdasarkan kolom week* (0..100)."""
    weeks = [k for k in row.keys() if k.startswith("week")]
    if not weeks:
        return 0.0
    total = len(weeks)
    hadir = 0
    for w in weeks:
        val = row[w].strip()
        if val != "":
            hadir += int(val)
    return round(hadir / total * 100.0, 2)