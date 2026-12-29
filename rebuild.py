"""Rebuild from the publisher PDF using Poppler pdftotext."""
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import sys

URL = "https://www.dhsprogram.com/pubs/pdf/FR380/FR380.pdf"
DIGEST = "202dd70451a0bd1d782ddcd104201770e7b17cd25de2719b2191035d2e770111"
FIELDS = ["county","water_basic","water_limited","water_unimproved","surface",
          "sufficient","sanitation_basic","sanitation_limited","sanitation_unimproved","open_defecation","persons"]
NAMES = {"Nairobi City":"Nairobi","Total":"Kenya","Murang’a":"Murang'a"}

def table(page, size):
    records = {}
    for line in page.splitlines():
        if not re.search(r"\d+\.\d\s", line):
            continue
        name, numbers = re.split(r"\s{2,}", line.strip(), maxsplit=1)
        name = NAMES.get(name, name.replace("/", " ").replace("-", " "))
        *values, persons = numbers.replace(",","").split()
        if len(values) != size or name in records:
            raise ValueError(line)
        if size == 5 and (values.pop() != '100.0' or abs(sum(map(float,values))-100) > .21):
            raise ValueError(line)
        records[name] = (values, int(persons))
    if len(records) != 48:
        raise ValueError("Incomplete table")
    return records

def rebuild(pdf):
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Unexpected PDF version. Verify the edition before rebuilding.")
    pages = subprocess.check_output(["pdftotext","-layout","-enc","UTF-8",str(pdf),"-"]).decode().split("\f")
    tables = [table(pages[i-1],n) for i,n in [(607,5),(611,1),(615,5)]]
    rows = []
    for county in sorted(tables[0]):
        if len({t[county][1] for t in tables}) != 1:
            raise ValueError(county)
        rows.append([county]+[v for t in tables for v in t[county][0]]+[tables[0][county][1]])
    with Path(__file__).with_name("kdhs.csv").open("w",newline="",encoding="utf8") as f:
        writer = csv.writer(f,lineterminator="\n")
        writer.writerows([FIELDS]+rows)

if __name__ == "__main__":
    rebuild(Path(sys.argv[1]))
