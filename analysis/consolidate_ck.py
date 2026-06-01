import os
import pandas as pd

releases = [f"v{i}.0" for i in range(10, 30)]
results_dir = os.path.expanduser("~/guava-quality-study/results/ck")
rows = []

for tag in releases:
    csv_path = os.path.join(results_dir, tag, "class.csv")
    
    # Verifica se o arquivo existe
    if not os.path.exists(csv_path):
        print(f"✘ Não encontrado: {csv_path}")
        continue
    
    # Verifica se o arquivo está vazio (tamanho 0)
    if os.path.getsize(csv_path) == 0:
        print(f"⚠ Pulando {tag}: Arquivo CSV está vazio")
        continue

    try:
        df = pd.read_csv(csv_path)

        # Normalizar nomes de colunas para minúsculas
        df.columns = df.columns.str.lower()

        # Colunas de interesse
        metrics = ["wmc", "dit", "noc", "cbo", "lcom*", "rfc", "loc"]
        available = [m for m in metrics if m in df.columns]

        row = {"release": tag, "num_classes": len(df)}
        for m in available:
            row[f"{m}_mean"] = df[m].mean()
            row[f"{m}_median"] = df[m].median()
            row[f"{m}_std"] = df[m].std()
            row[f"{m}_max"] = df[m].max()
            row[f"{m}_sum"] = df[m].sum()

        rows.append(row)
        print(f"✓ {tag}: {len(df)} classes processadas")
    except Exception as e:
        print(f"✘ Erro ao processar {tag}: {e}")

if rows:
    df_summary = pd.DataFrame(rows)
    out = os.path.expanduser("~/guava-quality-study/results/ck/ck_summary.csv")
    df_summary.to_csv(out, index=False)
    print(f"\nSumarizado em: {out}")
    print(df_summary.head())
else:
    print("\nNenhum dado válido foi encontrado para consolidar.")
