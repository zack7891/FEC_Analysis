#!/usr/bin/env python3
"""Download the two public FEC files the notebook reads into data/."""
import csv, io, pathlib, sys, urllib.request

CSV = "https://www.fec.gov/files/bulk-downloads/2020/candidate_summary_2020.csv"
XLSX = "https://www.fec.gov/documents/4228/federalelections2020.xlsx"
OUT = pathlib.Path("data")
DROP = ("Cand_Street_1", "Cand_Street_2")  # home addresses are not needed here


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (FEC_Analysis notebook)"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


OUT.mkdir(exist_ok=True)
rows = list(csv.DictReader(io.StringIO(get(CSV).decode("utf-8-sig", "replace"))))
if len(rows) < 1000 or "Total_Contribution" not in rows[0]:
    sys.exit("candidate summary does not look right")
fields = [f for f in rows[0] if f and f not in DROP]
with open(OUT / "candidate_summary_2020.csv", "w", newline="") as handle:
    writer = csv.DictWriter(handle, fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)
book = get(XLSX)
if book[:2] != b"PK":
    sys.exit("election results are not an Excel file")
(OUT / "federalelections2020.xlsx").write_bytes(book)
print(len(rows), "candidates;", len(book), "byte workbook;", fields)
