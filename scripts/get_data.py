#!/usr/bin/env python3
"""Download the three public FEC files the notebook reads into data/."""
import csv, io, pathlib, sys, urllib.request, zipfile

CSV = "https://www.fec.gov/files/bulk-downloads/2020/candidate_summary_2020.csv"
ALL = "https://www.fec.gov/files/bulk-downloads/2020/weball20.zip"  # second finance file, used to fill gaps
ALL_FIELDS = """CAND_ID CAND_NAME CAND_ICI PTY_CD CAND_PTY_AFFILIATION TTL_RECEIPTS TRANS_FROM_AUTH TTL_DISB TRANS_TO_AUTH
COH_BOP COH_COP CAND_CONTRIB CAND_LOANS OTHER_LOANS CAND_LOAN_REPAY OTHER_LOAN_REPAY DEBTS_OWED_BY TTL_INDIV_CONTRIB
CAND_OFFICE_ST CAND_OFFICE_DISTRICT SPEC_ELECTION PRIM_ELECTION RUN_ELECTION GEN_ELECTION GEN_ELECTION_PRECENT
OTHER_POL_CMTE_CONTRIB POL_PTY_CONTRIB CVG_END_DT INDIV_REFUNDS CMTE_REFUNDS""".split()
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
with zipfile.ZipFile(io.BytesIO(get(ALL))) as archive:
    lines = archive.read(archive.namelist()[0]).decode("utf-8", "replace").splitlines()
more = [line.split("|") for line in lines if line]
if len(more) < 1000 or any(len(row) != len(ALL_FIELDS) for row in more):
    sys.exit("all candidates file does not look right")
with open(OUT / "all_candidates_2020.csv", "w", newline="") as handle:
    writer = csv.writer(handle)
    writer.writerow(ALL_FIELDS)
    writer.writerows(more)
book = get(XLSX)
if book[:2] != b"PK":
    sys.exit("election results are not an Excel file")
(OUT / "federalelections2020.xlsx").write_bytes(book)
print(len(rows), "candidates;", len(book), "byte workbook;", fields)
