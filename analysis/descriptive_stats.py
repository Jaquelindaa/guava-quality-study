import pandas as pd
from scipy import stats
import os

ck = pd.read_csv(os.path.expanduser("~/guava-quality-study/results/ck/ck_summary.csv"))
bugs = pd.read_csv(os.path.expanduser("~/guava-quality-study/results/spotbugs/bugs_summary.csv"))
ref = pd.read_csv(os.path.expanduser("~/guava-quality-study/results/refactoring/refactoring_summary.csv"))

print("=" * 60)
print("ESTATÍSTICAS DESCRITIVAS — MÉTRICAS CK")
print("=" * 60)
mean_cols = [c for c in ck.columns if c.endswith("_mean")]
print(ck[mean_cols].describe().round(3).to_string())

print("\n" + "=" * 60)
print("CORRELAÇÃO ENTRE MÉTRICAS CK (médias)")
print("=" * 60)
print(ck[mean_cols].corr().round(3).to_string())

print("\n" + "=" * 60)
print("EVOLUÇÃO DE BUGS")
print("=" * 60)
print(bugs[["release", "total_bugs", "security_bugs", "other_bugs"]].to_string(index=False))
print("\nEstatísticas:")
print(bugs[["total_bugs", "security_bugs"]].describe().round(2).to_string())

print("\n" + "=" * 60)
print("TENDÊNCIA — Correlação de Spearman (release_num x métrica)")
print("=" * 60)
ck["release_num"] = ck["release"].str.extract(r"v(\d+)").astype(int)
for col in mean_cols:
    rho, pval = stats.spearmanr(ck["release_num"], ck[col].fillna(0))
    sig = "✓ significativo" if pval < 0.05 else "— não significativo"
    print(f"{col:<25} ρ={rho:+.3f}  p={pval:.4f}  {sig}")

print("\n" + "=" * 60)
print("REFATORAÇÕES — TOTAIS POR TRANSIÇÃO")
print("=" * 60)
print(ref[["from", "to", "total_refactorings"]].to_string(index=False))
print(f"\nTotal geral: {ref['total_refactorings'].sum()}")
print(f"Média por transição: {ref['total_refactorings'].mean():.1f}")

out = os.path.expanduser("~/guava-quality-study/results/statistics_summary.txt")
import sys
with open(out, "w") as f:
    sys.stdout = f
    # Rerun prints to file — ou simplificar exportando os DataFrames
sys.stdout = sys.__stdout__
print(f"\n✅ Análise concluída.")
