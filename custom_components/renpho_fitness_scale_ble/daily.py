"""Daily CSV snapshot of retained profile history."""
import csv
import os
from tempfile import NamedTemporaryFile
from pathlib import Path


def export_daily(filename, history):
    latest = {}
    for user, when, kg, fat in history:
        key = (when.date(), user)
        if key not in latest or when.timestamp() >= latest[key][0].timestamp():
            latest[key] = (when, kg, fat)
    path = Path(filename)
    tmp = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8-sig", newline="",
                                dir=path.parent, delete=False) as handle:
            tmp = Path(handle.name)
            writer = csv.writer(handle, delimiter=";")
            writer.writerow(["Datum", "Profil", "Zeitpunkt", "Gewicht (kg)", "Körperfett (%)"])
            for (day, user), (when, kg, fat) in sorted(latest.items()):
                writer.writerow([day, "Profil_" + user, when.isoformat(),
                                 str(kg).replace(".", ","),
                                 "" if fat is None else str(fat).replace(".", ",")])
        os.replace(tmp, path)
    finally:
        if tmp:
            tmp.unlink(missing_ok=True)
