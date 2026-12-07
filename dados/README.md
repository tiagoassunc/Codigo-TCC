# Dados do TCC – registro de fontes

Data de acesso de todas as séries: **22 nov. 2026**. Os diretórios `*_bruto/` guardam os arquivos exatamente como baixados (não editar). Os CSVs limpos são gerados por `Codigo/scripts/00_preparar_dados.py`; os CSVs transcritos à mão estão indicados.

Países (ISO3): BRA, CHN, USA, IND, MEX, KOR, DEU, ZAF, RUS. Período solicitado: 2010–2025.

## 1. Banco Mundial – World Development Indicators (API v2)

- Bruto: `wb_bruto/<CÓDIGO>.json`; limpo: `wb_painel.csv` (formato longo: indicador, iso3, ano, valor; linhas com `value: null` descartadas, sem imputação); metadados: `wb_indicadores.csv`.
- URL-modelo: `https://api.worldbank.org/v2/country/BRA;CHN;USA;IND;MEX;KOR;DEU;ZAF;RUS/indicator/<CÓDIGO>?format=json&date=2010:2025&per_page=2000`
- Última atualização do WDI informada pela API: 2026-11-11.
- Referência: WORLD BANK. **World Development Indicators**. Washington, DC: World Bank, 2026. Base de dados (API v2). Disponível em: https://api.worldbank.org/v2/. Acesso em: 22 nov. 2026.

| Código | Indicador | Unidade | Cobertura (lacunas) | Uso |
|---|---|---|---|---|
| IT.NET.USER.ZS | Usuários de internet | % da população | 2010–2024 (CHN, IND até 2025) | H2, índice, projeção |
| IT.NET.BBND.P2 | Assinaturas de banda larga fixa | por 100 hab. | 2010–2024 | H2, índice, projeção |
| IT.CEL.SETS.P2 | Assinaturas de telefonia móvel | por 100 hab. | 2010–2024 | H2 (descritiva) |
| IT.NET.SECR.P6 | Servidores de internet seguros | por milhão de hab. | 2010–2024; quebra metodológica 2016–2017 | H2, índice (log10) |
| BM.GSR.CMCP.ZS | Comunicações, computação etc. | % das importações de serviços | 2010–2025 | H2 (descritiva) |
| BX.GSR.CCIS.ZS | Exportações de serviços TIC | % das exportações de serviços | 2010–2025 | H2, índice |
| TX.VAL.TECH.MF.ZS | Exportações de alta tecnologia | % das export. de manufaturados | 2010–2024 (RUS até 2021) | H1, H3, índice |
| TX.VAL.TECH.CD | Exportações de alta tecnologia | US$ correntes | 2010–2024 (RUS até 2021) | H1 (CAGR) |
| TX.VAL.ICTG.ZS.UN | Exportações de bens TIC | % das export. de bens | 2010–2024 (RUS até 2021) | H1, índice |
| TM.VAL.ICTG.ZS.UN | Importações de bens TIC | % das import. de bens | 2010–2024 (RUS até 2021) | H1, índice (invertido) |
| TX.VAL.MRCH.CD.WT | Exportações de mercadorias | US$ correntes | 2010–2025 | H1 (valor absoluto de bens TIC = % × total) |
| TM.VAL.MRCH.CD.WT | Importações de mercadorias | US$ correntes | 2010–2025 | H1 (idem) |
| GB.XPD.RSDV.GD.ZS | Gasto em P&D | % do PIB | 2010–2023 (IND até 2020; ZAF até 2022; MEX, RUS até 2024) | H3, índice, projeção |
| SP.POP.SCIE.RD.P6 | Pesquisadores em P&D | por milhão de hab. | **BRA só 2010–2014**; IND 4 anos | H3 (comparação em 2014), sensibilidade |
| IP.PAT.RESD | Pedidos de patente de residentes | número | 2010–2024 | H3, índice (por milhão, log10) |
| SP.POP.TOTL | População | pessoas | 2010–2025 | denominadores |
| NY.GDP.PCAP.PP.KD | PIB per capita PPC | US$ internacionais constantes de 2021 | 2010–2025 | controle (H2, H3) |

Transformações: valores absolutos de bens TIC = (% de bens TIC) × (exportações/importações de mercadorias) — aproximação, pois os percentuais (UNCTAD) e os totais (OMC) têm bases distintas; patentes por milhão = IP.PAT.RESD / SP.POP.TOTL × 10^6; log10 em servidores seguros, patentes e PIB per capita quando indicado.

## 2. USGS – Mineral Commodity Summaries (terras raras) – transcrito à mão

- Arquivo: `usgs_terras_raras.csv` (transcrição da tabela "World Mine Production and Reserves").
- MCS 2026, versão 1.3 (27 maio 2026), capítulo Rare Earths, **p. 153**: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rare-earths.pdf (cópia em `Codigo/brutos/mcs2026-re.pdf`). Produção 2024 e 2025 (estimada); reservas. Reservas do Brasil revisadas de 21.000.000 para 11.000.000 t (https://pubs.usgs.gov/periodicals/mcs2026/versionHist.txt).
- MCS 2025, capítulo Rare Earths, **p. 145**: https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-rare-earths.pdf (cópia em `Codigo/brutos/mcs2025-re.pdf`). Produção 2023 e 2024 (estimada); reservas.
- Unidade: toneladas métricas de óxidos de terras raras (REO). "NA" = vazio; travessão (zero) = 0. Reservas mundiais registradas como 75.000.000 (MCS 2026) e 90.000.000 (MCS 2025), que são limites inferiores (">").
- Uso no índice: México, Coreia do Sul e Alemanha não constam da tabela (considerados 0); Índia tem reservas "NA" no MCS 2026 e usa o valor do MCS 2025 (6.900.000 t).

## 3. IMD World Digital and AI Ranking 2026 – transcrito à mão

- Arquivo: `imd_2026.csv` (posição e pontuação; Rússia não incluída).
- Fonte: https://imd.widen.net/content/ruz8ngb9tl/pdf/WCC_WDAIR_Digital_Report_2026.pdf (cópia e texto em `Codigo/brutos/imd/`). Valores conferidos no texto extraído.

## 4. Network Readiness Index 2025 – páginas por país

- Bruto: `nri_bruto/<pais>.html`; limpo: `nri_2025.csv` (posição entre 127 e pontuação).
- URL-modelo: `https://networkreadinessindex.org/country/<slug>/` (slugs: brazil, china, united-states-of-america, india, mexico, republic-of-korea, germany, south-africa, russian-federation). Os valores do Brasil (51º; 53,64) coincidem com os verificados pelo pesquisador de fontes, o que confirma a edição 2025.

## 5. IBGE – Estimativas de população (SIDRA, tabela 6579, variável 9324)

- Bruto: `ibge_bruto/pop_6579.json`; limpo: `ibge_pop.csv` (2020, 2021, 2024, 2025).
- URL: `https://servicodados.ibge.gov.br/api/v3/agregados/6579/periodos/2020%7C2021%7C2024%7C2025/variaveis/9324?localidades=N1%5Ball%5D`
- Uso: conferência do número absoluto de usuários de internet no Brasil (população IBGE × % de usuários).

## Dados não obtidos

- Incidentes de segurança (CERT.br, https://stats.cert.br/incidentes/): bloqueado pelo proxy; não usado.
- Global Cybersecurity Index 2024 (UIT): itu.int indisponível; usado só qualitativamente (GCI 2020, via gov.br).
- Formados em TIC (INEP) e déficit de profissionais (Brasscom): não verificados.

## Referência de cálculo (PD-02, 07/12/2026)

- A partir de 07/12/2026, a referência do TCC (`TCC-update.odt`, seção 4.4) é a versão pandas: `Codigo/scripts_pandas/` → `Codigo/resultados_pandas/`, rodada com `Codigo/.venv/bin/python -I Codigo/scripts_pandas/run_all.py`.
- A versão só com biblioteca padrão (`Codigo/scripts/` → `Codigo/resultados/`) é mantida como verificação independente; `comparar_resultados.py` exige 26/26 iguais.
- O `00_preparar_dados.py` da versão stdlib regrava os CSVs derivados em `dados/` sem mudar o conteúdo.
