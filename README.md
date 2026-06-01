# Análise de Qualidade — Google Guava (v10.0 a v29.0)

Estudo empírico da evolução de qualidade de software do projeto [Google Guava](https://github.com/google/guava) ao longo de 20 releases, utilizando métricas CK, análise estática de bugs e detecção de refatorações.

## Estrutura do Projeto
guava-quality-study/ <br>
├── analysis/        # Scripts de coleta e análise <br>
├── results/         # Dados consolidados (CSVs) <br>
├── charts/          # Gráficos gerados <br>
└── article/         # Artigo científico <br>

## Ferramentas Utilizadas

| Ferramenta | Versão | Finalidade |
|---|---|---|
| [CK](https://github.com/mauricioaniche/ck) | 0.7.1 | Métricas CK |
| [SpotBugs](https://spotbugs.github.io) | 4.8.3 | Análise estática de bugs |
| [FindSecBugs](https://find-sec-bugs.github.io) | 1.12.0 | Bugs de segurança |
| [RefactoringMiner](https://github.com/tsantalis/RefactoringMiner) | 3.0.4 | Detecção de refatorações |

## Como Reproduzir

### Pré-requisitos
- Java 17
- Maven 3.x
- Python 3.x com: `pandas matplotlib seaborn scipy`

### Passos
1. Clonar o Guava e fazer checkout das 20 releases (v10.0 a v29.0)
2. Baixar as ferramentas e colocar em `tools/`
3. Executar os scripts em `analysis/` na ordem:
   - `run_ck.sh` → métricas CK
   - `compile_releases.sh` + `run_spotbugs.sh` → bugs
   - `run_refminer.sh` → refatorações
4. Processar resultados: `consolidate_ck.py`, `parse_spotbugs.py`, `parse_refactoring.py`
5. Gerar gráficos: `generate_charts.py`
6. Estatísticas: `descriptive_stats.py`

## Observações
- Vai dar problema e conflito na versão do Java, sendo necessária alternar entre a 17 e outra versão (Ex.: v.8)

## Artigo

O artigo completo está em: [definir caminho - pastao PDF quando tiver pronto + apresentação]
