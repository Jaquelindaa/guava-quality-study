import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import seaborn as sns
import os

charts_dir = os.path.expanduser("~/guava-quality-study/charts")
os.makedirs(charts_dir, exist_ok=True)

sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams["figure.dpi"] = 150

# ─── 1. Métricas CK ───────────────────────────────────────────────────────────
ck = pd.read_csv(os.path.expanduser("~/guava-quality-study/results/ck/ck_summary.csv"))
ck["release_num"] = ck["release"].str.extract(r"v(\d+)").astype(int)
ck = ck.sort_values("release_num")

metrics_plot = {
    "wmc": "WMC (média)",
    "dit": "DIT (média)",
    "noc": "NOC (média)",
    "cbo": "CBO (média)",
    "lcom*": "LCOM1 (média)",
    "rfc": "RFC (média)",
    "loc": "LOC (soma total)"
}

# Gráfico individual por métrica
for col_prefix, label in metrics_plot.items():
    col = f"{col_prefix}_mean" if col_prefix != "loc" else "loc_sum"
    if col not in ck.columns:
        col = f"{col_prefix}_mean"
    if col not in ck.columns:
        print(f"Coluna {col} não encontrada, pulando.")
        continue

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(ck["release"], ck[col], marker="o", linewidth=2, color="steelblue")
    ax.fill_between(ck["release"], ck[col], alpha=0.15, color="steelblue")
    ax.set_title(f"Evolução de {label} — Google Guava", fontsize=14, fontweight="bold")
    ax.set_xlabel("Release")
    ax.set_ylabel(label)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{charts_dir}/ck_{col_prefix.replace('*','1')}.png")
    plt.close()
    print(f"✓ Gráfico salvo: ck_{col_prefix}.png")

# Painel com todas as métricas CK juntas
fig, axes = plt.subplots(3, 3, figsize=(18, 12))
axes = axes.flatten()
for idx, (col_prefix, label) in enumerate(metrics_plot.items()):
    col = f"{col_prefix}_mean"
    if col not in ck.columns:
        continue
    ax = axes[idx]
    ax.plot(ck["release"], ck[col], marker="o", color="steelblue", linewidth=1.5)
    ax.set_title(label, fontsize=10)
    ax.tick_params(axis="x", rotation=45, labelsize=7)

# Esconder subplots extras
for j in range(len(metrics_plot), len(axes)):
    axes[j].set_visible(False)

plt.suptitle("Evolução das Métricas CK — Google Guava v10–v29", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig(f"{charts_dir}/ck_painel_completo.png")
plt.close()
print("✓ Painel CK completo salvo.")

# ─── 2. Bugs SpotBugs ─────────────────────────────────────────────────────────
bugs = pd.read_csv(os.path.expanduser("~/guava-quality-study/results/spotbugs/bugs_summary.csv"))
bugs["release_num"] = bugs["release"].str.extract(r"v(\d+)").astype(int)
bugs = bugs.sort_values("release_num")

fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(bugs["release"], bugs["other_bugs"], label="Bugs Gerais", color="steelblue")
ax.bar(bugs["release"], bugs["security_bugs"], bottom=bugs["other_bugs"],
       label="Bugs de Segurança", color="tomato")
ax.set_title("Evolução de Bugs — Google Guava (SpotBugs + FindSecBugs)", fontsize=13, fontweight="bold")
ax.set_xlabel("Release")
ax.set_ylabel("Número de Bugs")
ax.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{charts_dir}/bugs_evolucao.png")
plt.close()
print("✓ Gráfico de bugs salvo.")

# Linha do percentual de bugs de segurança
bugs["pct_security"] = (bugs["security_bugs"] / bugs["total_bugs"].replace(0, 1)) * 100
fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(bugs["release"], bugs["pct_security"], marker="s", color="tomato", linewidth=2)
ax.set_title("Percentual de Bugs de Segurança — Google Guava", fontsize=13, fontweight="bold")
ax.set_xlabel("Release")
ax.set_ylabel("% Bugs de Segurança")
ax.yaxis.set_major_formatter(ticker.PercentFormatter())
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{charts_dir}/bugs_seguranca_pct.png")
plt.close()
print("✓ Gráfico de % segurança salvo.")

# ─── 3. Refatorações ──────────────────────────────────────────────────────────
ref = pd.read_csv(os.path.expanduser("~/guava-quality-study/results/refactoring/refactoring_summary.csv"))

fig, ax = plt.subplots(figsize=(12, 5))
labels = [f"{r['from']}→{r['to']}" for _, r in ref.iterrows()]
ax.bar(labels, ref["total_refactorings"], color="mediumseagreen")
ax.set_title("Refatorações por Transição de Release — Google Guava", fontsize=13, fontweight="bold")
ax.set_xlabel("Transição de Release")
ax.set_ylabel("Número de Refatorações")
plt.xticks(rotation=60, ha="right", fontsize=7)
plt.tight_layout()
plt.savefig(f"{charts_dir}/refactoring_total.png")
plt.close()
print("✓ Gráfico de refatorações salvo.")

# Top 10 tipos de refatoração acumulados
type_cols = [c for c in ref.columns if c not in ["from", "to", "total_refactorings"]]
type_totals = ref[type_cols].sum().sort_values(ascending=False).head(10)
fig, ax = plt.subplots(figsize=(10, 6))
type_totals.plot(kind="barh", ax=ax, color="mediumseagreen")
ax.set_title("Top 10 Tipos de Refatoração — Google Guava v10–v29", fontsize=13, fontweight="bold")
ax.set_xlabel("Total de Ocorrências")
plt.tight_layout()
plt.savefig(f"{charts_dir}/refactoring_top10_tipos.png")
plt.close()
print("✓ Gráfico top 10 tipos salvo.")

print(f"\n✅ Todos os gráficos salvos em: {charts_dir}")
