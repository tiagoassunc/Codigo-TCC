# Código do TCC: Mapeamento de infraestrutura digital brasileira

Este repositório tem o código, os dados e os resultados das análises estatísticas do trabalho de conclusão de curso **"Mapeamento de infraestrutura digital brasileira, projeções e propostas de desenvolvimento"**.

- **Autor:** Tiago Assunção Bruno de Souza
- **Orientador:** Prof. Dr. Thiago Pereira
- **Curso:** Bacharelado em Sistemas de Informação, Universidade FUMEC, 2026

Endereço: <https://github.com/tiagoassunc/Codigo-TCC>

## O que o código faz

O trabalho compara a infraestrutura digital do Brasil com a de oito países: China, Estados Unidos, Índia, México, Coreia do Sul, Alemanha, África do Sul e Rússia. Os dados são todos públicos.

O código usa **somente métodos estatísticos clássicos**: estatística descritiva, correlação, regressão linear (MQO), séries temporais e índice composto. Não há aprendizado de máquina.

| Etapa | Script | O que produz |
|---|---|---|
| 00 | `00_preparar_dados.py` | CSVs limpos a partir dos dados brutos (Banco Mundial, NRI, IBGE) |
| 01 | `01_h1_minerais_comercio.py` | **Hipótese 1** (terras raras e complexidade produtiva): reservas e produção de terras raras, exportações de alta tecnologia, comércio de bens de TIC |
| 02 | `02_h2_conectividade.py` | **Hipótese 2** (conectividade e cibersegurança): descritiva de 2024, correlações e MQO de servidores seguros contra a renda per capita |
| 03 | `03_h3_capital_humano.py` | **Hipótese 3** (capital humano e inovação): P&D, pesquisadores e patentes, com MQO em corte transversal, painel e série do Brasil |
| 04 | `04_indice_composto.py` | Índice composto (IISD), com três dimensões, ranking, sensibilidade e validação contra IMD e NRI |
| 05 | `05_projecoes.py` | Projeções do Brasil até 2030 (tendência linear, Holt, logit), com intervalos de 95% e validação fora da amostra |
| 06 | `06_regra_decisao.py` | Regra de decisão das hipóteses: posição do Brasil em relação à mediana da amostra e veredito |
| — | `graficos.py` | Gráficos do trabalho e da apresentação |
| — | `comparar_resultados.py` | Conferência contra a implementação de verificação (ver abaixo) |

`estat_pd.py` reúne as funções comuns: leitura dos dados, MQO, CAGR e gravação dos resultados.

## Estrutura

```
dados/              insumos (somente leitura); a origem de cada série está em dados/README.md
  wb_bruto/         JSON da API do Banco Mundial (WDI)
  nri_bruto/        páginas do Network Readiness Index 2025
  ibge_bruto/       JSON do IBGE/SIDRA (tabela 6579)
  *.csv             dados limpos e tabelas transcritas (USGS, IMD)
scripts_pandas/     código das análises
resultados_pandas/  tabelas (CSV) e relatórios (Markdown) gerados pelos scripts
requirements.txt    versões de pandas, NumPy, SciPy e Matplotlib
```

## Como rodar

Requer Python 3.11 ou mais recente.

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -I scripts_pandas/run_all.py
```

No Windows, use `.venv\Scripts\python` no lugar de `.venv/bin/python`.

- O `run_all.py` apaga e recria `resultados_pandas/`. Rodar de novo deve gerar exatamente os arquivos que estão versionados.
- O `graficos.py` é opcional e grava em `../Imagens/`, fora deste repositório:
  ```
  .venv/bin/python -I scripts_pandas/graficos.py
  ```
- Nos comentários dos scripts, `Codigo/` quer dizer a raiz deste repositório.

## Fontes de dados

- **World Bank, World Development Indicators:** 17 indicadores, de 2010 a 2025.
- **USGS, Mineral Commodity Summaries 2025 e 2026:** terras raras (produção e reservas), transcritas à mão.
- **IMD World Digital and AI Ranking 2026.**
- **Portulans Institute, Network Readiness Index 2025.**
- **IBGE, estimativas de população** (SIDRA, tabela 6579).

URLs, datas de acesso, unidades e transformações de cada série estão em [`dados/README.md`](dados/README.md).

## Verificação independente

Uma segunda implementação, feita só com a biblioteca padrão do Python, reproduz todos os resultados. As 26 tabelas saem iguais, com diferença relativa máxima de 1,12 × 10⁻¹³. Essa versão não está publicada aqui. Sem ela, o `run_all.py` pula a etapa de comparação.
