# Código do TCC: Mapeamento de infraestrutura digital brasileira

Este repositório tem o código, os dados e os resultados das análises estatísticas do trabalho de conclusão de curso **"Mapeamento de infraestrutura digital brasileira, projeções e propostas de desenvolvimento"**. O trabalho mede a infraestrutura digital do Brasil, compara-a com a de oito países e projeta-a até 2030, em linguagem acessível ao público geral.

- **Autor:** Tiago Assunção Bruno de Souza
- **Orientador:** Prof. Dr. Thiago Pereira
- **Curso:** Bacharelado em Sistemas de Informação, Universidade FUMEC, 2026

Endereço: <https://github.com/tiagoassunc/Codigo-TCC>

## O trabalho

**Tema.** O tema é a infraestrutura digital e de TI do Brasil vista como questão de Estado. Isso envolve:
- soberania digital;
- segurança nacional;
- capacidade de gestão estatal;
- posição macroeconômica do país.

Essa infraestrutura é entendida em sentido amplo. Vai dos insumos minerais (terras raras) e da capacidade produtiva de hardware às redes de conectividade, à cibersegurança, ao capital humano e à posição no comércio internacional de bens e serviços de TIC.

**Pergunta norteadora.**
> Como mensurar a corrente infraestrutura digital nacional, qual a sua projeção futura, quais as suas consequências e como é possível alterar o curso dessa projeção?

**Objetivo geral:** mensurar a infraestrutura digital brasileira, compará-la à de oito países e projetá-la até 2030. A ideia é reunir em linguagem acessível informações hoje dispersas e técnicas e oferecer ao público geral uma macrovisão do tema.

**Objetivo secundário:** formular propostas de desenvolvimento que permitam ao leitor formar parecer próprio sobre o impacto e a urgência do tema.

**Objetivos específicos:**
- a) levantar e sistematizar indicadores públicos de minerais críticos, comércio de bens e serviços de TIC, conectividade, cibersegurança e capital humano do Brasil e de oito países de comparação, de 2010 a 2024;
- b) medir a posição brasileira em relação à mediana da amostra nos indicadores de cada hipótese;
- c) construir um índice composto de infraestrutura e soberania digital (IISD) e validá-lo pela correlação com o IMD World Digital and AI Ranking e o Network Readiness Index (NRI);
- d) projetar até 2030 os principais indicadores brasileiros, com intervalos de previsão;
- e) formular propostas de desenvolvimento, cada uma vinculada a um indicador de acompanhamento.

**Amostra:** a comparação inclui o Brasil e oito países, de 2010 a 2024:
- as duas potências que disputam a liderança tecnológica e as cadeias de terras raras e semicondutores: Estados Unidos e China;
- os demais BRICS: Rússia, Índia e África do Sul;
- o México, como referência latino-americana;
- Coreia do Sul e Alemanha, como referências de industrialização digital fora do eixo sino-americano.

## Hipóteses

1. **Hipótese 1:** o Brasil possui materiais essenciais, como as terras raras, que lhe permitiriam aproximar-se de uma soberania digital.
2. **Hipótese 2:** por ser um dos maiores consumidores de internet do mundo, com a infraestrutura e a cibersegurança atuais, o Brasil está vulnerável a ataques e intervenções externas.
3. **Hipótese 3:** o Brasil possui mão de obra qualificada para projetar microcontroladores e processadores próprios.

Cada hipótese corresponde a uma dimensão do índice composto e a um conjunto de indicadores na regra de decisão.

## Como o código responde ao trabalho

| Pergunta ou hipótese | Dimensão do IISD | Indicadores principais | Método | Script | Resultado |
|---|---|---|---|---|---|
| Hipótese 1 | materiais e complexidade produtiva | reservas e produção de terras raras (% mundial), exportações de alta tecnologia, comércio de bens de TIC | participação mundial, razão produção/reservas, cobertura export./import., correlação de Spearman | `01_h1_minerais_comercio.py` | `h1_resultados.md` |
| Hipótese 2 | conectividade, segurança e serviços digitais | usuários de internet, banda larga fixa, servidores seguros, comércio de serviços de TIC | descritiva, CAGR, correlação, MQO contra o PIB per capita (o Brasil em relação ao previsto para a sua renda) | `02_h2_conectividade.py` | `h2_resultados.md` |
| Hipótese 3 | capital humano e inovação | P&D (% do PIB), pesquisadores e patentes por milhão de habitantes | MQO em corte transversal, painel e série do Brasil | `03_h3_capital_humano.py` | `h3_resultados.md` |
| "Como mensurar" | as três | 11 indicadores | índice composto (OECD; JRC, 2008): normalização mínimo-máximo, pesos iguais, sensibilidade e validação contra IMD e NRI | `04_indice_composto.py` | `indice_resultados.md` |
| "Qual a projeção futura" | — | usuários de internet, banda larga fixa, P&D | tendência linear, Holt e logit, escolhidos pelo menor erro fora da amostra | `05_projecoes.py` | `projecoes_resultados.md` |
| "Quais as consequências" e vereditos | — | indicadores das três hipóteses | posição do Brasil em relação à mediana da amostra, com análise de sensibilidade | `06_regra_decisao.py` | `hipoteses_regra_decisao.md` |
| "Como alterar o curso" | capital humano e inovação | P&D do Brasil | cenário contrafactual no índice | `04_indice_composto.py` | `indice_contrafactual_pd.csv` |

Os scripts estão em `scripts_pandas/` e os resultados em `resultados_pandas/`. Os resultados alimentam diretamente o texto do TCC e a apresentação:

```
dados/ (brutos e transcritos)
   └─ 00_preparar_dados.py ─► dados limpos
        ├─ 01, 02, 03  hipóteses ───────┐
        ├─ 04          índice composto ─┼─► 06 regra de decisão ─► vereditos
        └─ 05          projeções        │
                                        ▼
                  resultados_pandas/ (tabelas e relatórios)
                                        ▼
       TCC: seção 5 (resultados), seção 6 (considerações e propostas),
       gráficos e slides da defesa
```

A lógica de cada escolha metodológica está em [`.docs/metodologia_logica.md`](.docs/metodologia_logica.md).

## Principais resultados

| Hipótese | Indicadores no sentido previsto | Veredito | Observação |
|---|---|---|---|
| 1 | 1 de 4 | não confirmada | o Brasil tem a 2ª maior reserva de terras raras (14,7%), mas só 0,51% da produção, e a menor cobertura do comércio de bens de TIC da amostra |
| 2 | 4 de 5 | parcialmente confirmada | consumo alto e dependência de serviços importados; o componente "ataques" não foi testado por falta de dados, e a infraestrutura está acima do previsto para a renda do país |
| 3 | 0 de 3 | não confirmada | P&D igual à mediana, poucos pesquisadores e patentes abaixo do esperado; o componente "projeto de chips" não foi testado por falta de dados |

- **Mensuração:** no IISD, o Brasil fica em 6º de 9 países, com 31,2 pontos. Nas 18 variantes da análise de sensibilidade, fica entre o 5º e o 7º lugar. O ranking é coerente com o IMD 2026 (ρ = 0,79) e com o NRI 2025 (ρ = 0,78). A dimensão mais fraca é capital humano e inovação, com 22,3 pontos.
- **Projeção para 2030:** cerca de 94% da população conectada; banda larga fixa em torno de 33,5 assinaturas por 100 habitantes, ainda abaixo do nível que Coreia do Sul e China já tinham em 2024; P&D estagnado em cerca de 1,2% do PIB.
- **Consequência:** o consumo de tecnologia cresce, mas o país não muda de posição em produção e inovação.
- **Alterar o curso:** com P&D a 2% do PIB e todo o resto constante, o IISD do Brasil subiria a 34,0 pontos, ainda em 6º. Uma única alavanca não basta, e as propostas do TCC (seção 6.2) pedem ação simultânea:
  - a) agregar valor às terras raras no país (refino e ímãs permanentes);
  - b) manter a política de semicondutores, com foco no projeto de chips;
  - c) elevar o gasto em P&D de forma plurianual e previsível;
  - d) passar do acesso à qualidade da conexão (banda larga fixa e hospedagem segura);
  - e) diversificar as rotas de cabos submarinos e publicar séries de incidentes de segurança.

## O que o código faz

O código usa **somente métodos estatísticos clássicos**: estatística descritiva, correlação, regressão linear (MQO), séries temporais e índice composto. Não há aprendizado de máquina. Os dados são todos públicos.

| Etapa | Script | O que produz |
|---|---|---|
| 00 | `00_preparar_dados.py` | CSVs limpos a partir dos dados brutos (Banco Mundial, NRI, IBGE) |
| 01 | `01_h1_minerais_comercio.py` | **Hipótese 1** (materiais e complexidade produtiva): reservas e produção de terras raras, exportações de alta tecnologia, comércio de bens de TIC |
| 02 | `02_h2_conectividade.py` | **Hipótese 2** (conectividade, segurança e serviços digitais): descritiva de 2024, correlações e MQO de servidores seguros contra a renda per capita |
| 03 | `03_h3_capital_humano.py` | **Hipótese 3** (capital humano e inovação): P&D, pesquisadores e patentes, com MQO em corte transversal, painel e série do Brasil |
| 04 | `04_indice_composto.py` | Índice composto (IISD), com três dimensões, ranking, sensibilidade, validação contra IMD e NRI e contrafactual de P&D |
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
.docs/              lógica das escolhas metodológicas e perguntas da banca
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

## Documentação

- [`.docs/metodologia_logica.md`](.docs/metodologia_logica.md): por que cada método estatístico foi escolhido (índice composto, regressões, projeções e regra de decisão) e quais alternativas foram descartadas.
- [`.docs/perguntas_banca.md`](.docs/perguntas_banca.md): perguntas prováveis sobre a lógica do projeto, com respostas fundamentadas nos resultados.

## Fontes de dados

- **World Bank, World Development Indicators:** 17 indicadores, de 2010 a 2025.
- **USGS, Mineral Commodity Summaries 2025 e 2026:** terras raras (produção e reservas), transcritas à mão.
- **IMD World Digital and AI Ranking 2026.**
- **Portulans Institute, Network Readiness Index 2025.**
- **IBGE, estimativas de população** (SIDRA, tabela 6579).

URLs, datas de acesso, unidades e transformações de cada série estão em [`dados/README.md`](dados/README.md).

## Verificação independente

Uma segunda implementação, feita só com a biblioteca padrão do Python, reproduz todos os resultados. As 26 tabelas saem iguais, com diferença relativa máxima de 1,12 × 10⁻¹³. Essa versão não está publicada aqui. Sem ela, o `run_all.py` pula a etapa de comparação.

## Limitações

- **Amostra:** são 9 países escolhidos intencionalmente. Isso limita a generalização e o poder dos testes estatísticos.
- **Causalidade:** correlações e regressões mostram associação, não causa.
- **Lacunas de dados:** não há séries públicas de incidentes cibernéticos nem de projetistas de chips, e os dados de pesquisadores do Brasil param em 2014. Por isso alguns componentes das hipóteses ficam "não testados".
- **Regra de decisão:** foi formalizada depois da análise exploratória. Por isso vem acompanhada de análise de sensibilidade.

Mais detalhes em [`.docs/metodologia_logica.md`](.docs/metodologia_logica.md), seção 5.
