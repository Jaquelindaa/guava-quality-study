import os
import json
import pandas as pd
from collections import Counter

results_dir = os.path.expanduser("~/guava-quality-study/results/refactoring")
rows = []

files = sorted([f for f in os.listdir(results_dir) if f.endswith(".json")])

for fname in files:
    path = os.path.join(results_dir, fname)
    pair = fname.replace(".json", "")
    from_rel, to_rel = pair.split("_to_")

    with open(path) as f:
        data = json.load(f)

    type_counter = Counter()
    total = 0

    for commit in data.get("commits", []):
        for ref in commit.get("refactorings", []):
            rtype = ref.get("type", "Unknown")
            type_counter[rtype] += 1
            total += 1

    row = {"from": from_rel, "to": to_rel, "total_refactorings": total}
    row.update(type_counter)
    rows.append(row)

    print(f"{from_rel} → {to_rel}: {total} refatorações")
    for rtype, count in type_counter.most_common(5):
        print(f"  {rtype}: {count}")

df = pd.DataFrame(rows).fillna(0)
out = os.path.expanduser("~/guava-quality-study/results/refactoring/refactoring_summary.csv")
df.to_csv(out, index=False)
print(f"\nResumo salvo em: {out}")
