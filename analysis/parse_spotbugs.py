#!/usr/bin/env python3
"""
parse_spotbugs.py
Lê os XMLs do SpotBugs e gera summary.csv correto
"""
import os, re
from pathlib import Path

SPOTBUGS_DIR = Path.home() / "guava-quality-study" / "analysis" / "spotbugs"
OUTPUT_CSV   = SPOTBUGS_DIR / "summary.csv"

RELEASES = [f"v{i}.0" for i in range(10, 30)]

rows = ["release,total_bugs,high,medium,low,security_bugs"]

for tag in RELEASES:
    xml_path = SPOTBUGS_DIR / f"{tag}_bugs.xml"
    if not xml_path.exists():
        print(f"  ⚠  {tag}: XML não encontrado")
        rows.append(f"{tag},N/A,0,0,0,0")
        continue

    content = xml_path.read_text(encoding="utf-8", errors="replace")

    # Conta todas as ocorrências de <BugInstance (XML pode estar em 1 linha)
    total  = len(re.findall(r'<BugInstance\b', content))
    high   = len(re.findall(r'<BugInstance\b[^>]*priority="1"', content))
    medium = len(re.findall(r'<BugInstance\b[^>]*priority="2"', content))
    low    = len(re.findall(r'<BugInstance\b[^>]*priority="3"', content))
    sec    = len(re.findall(r'<BugInstance\b[^>]*category="SECURITY"', content))

    print(f"  ✓ {tag}: {total} bugs  (high={high}, medium={medium}, low={low}, security={sec})")
    rows.append(f"{tag},{total},{high},{medium},{low},{sec}")

OUTPUT_CSV.write_text("\n".join(rows) + "\n", encoding="utf-8")
print(f"\nCSV salvo em: {OUTPUT_CSV}")
print("\n=== CONTEÚDO DO CSV ===")
print("\n".join(rows))
