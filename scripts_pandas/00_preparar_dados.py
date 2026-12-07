"""Converte os dados brutos (JSON do Banco Mundial, páginas do NRI, JSON do IBGE) em CSVs limpos
(versão pandas). Lê Codigo/dados/{wb_bruto,nri_bruto,ibge_bruto}/ sem alterá-los e grava em
Codigo/resultados_pandas/dados_preparados/, para não sobrescrever Codigo/dados/ (os CSVs gerados
devem ser idênticos aos de Codigo/dados/; o comparar_resultados.py confere)."""
import glob
import html
import json
import os
import re
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estat_pd import DADOS, PAISES, PREP, gravar_csv  # noqa: E402

# ---------------- Banco Mundial (WDI)
partes, meta = [], []
for arq in sorted(glob.glob(os.path.join(DADOS, "wb_bruto", "*.json"))):
    with open(arq, encoding="utf-8") as f:
        cab, regs = json.load(f)
    cod = os.path.basename(arq)[:-5]
    df = pd.json_normalize(regs)
    # valor como objeto: preserva int x float do JSON (mesma grafia do csv.writer)
    df["value"] = pd.Series([r["value"] for r in regs], dtype=object)
    df = df[df["value"].notna() & df["countryiso3code"].isin(PAISES)]
    df = pd.DataFrame({"indicador": cod, "iso3": df["countryiso3code"], "ano": df["date"].astype(int),
                       "valor": df["value"]})
    partes.append(df)
    meta.append([cod, regs[0]["indicator"]["value"], cab.get("lastupdated"), int(df["ano"].min()),
                 int(df["ano"].max()), len(df)])
painel = pd.concat(partes, ignore_index=True)
# mesma ordenação de list.sort() sobre [indicador, iso3, ano, valor]
painel["_v"] = painel["valor"].astype(float)
painel = painel.sort_values(["indicador", "iso3", "ano", "_v"], kind="stable").drop(columns="_v")
gravar_csv("wb_painel.csv", list(painel.columns), painel.itertuples(index=False, name=None), PREP)
gravar_csv("wb_indicadores.csv", ["codigo", "nome", "ultima_atualizacao_wdi", "ano_min", "ano_max", "n_obs"], meta, PREP)

# ---------------- Network Readiness Index 2025 (páginas por país)
nri = []
for arq in sorted(glob.glob(os.path.join(DADOS, "nri_bruto", "*.html"))):
    t = open(arq, encoding="utf-8", errors="replace").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    s = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))
    m = re.search(r"ISO3 (\w+) Country (.*?) Score ([\d.]+) Rank (\d+)", s)
    if m:
        nri.append([m.group(1), m.group(2), int(m.group(4)), float(m.group(3)), os.path.basename(arq)])
nri = pd.DataFrame(nri, columns=["iso3", "pais", "posicao_nri_2025", "pontuacao_nri_2025", "arquivo_bruto"], dtype=object)
nri = nri.sort_values("posicao_nri_2025", kind="stable")
gravar_csv("nri_2025.csv", list(nri.columns), nri.itertuples(index=False, name=None), PREP)

# ---------------- IBGE, tabela 6579 (população residente estimada)
with open(os.path.join(DADOS, "ibge_bruto", "pop_6579.json"), encoding="utf-8") as f:
    j = json.load(f)
serie = pd.Series(j[0]["resultados"][0]["series"][0]["serie"]).sort_index()
gravar_csv("ibge_pop.csv", ["ano", "populacao_residente_estimada"], serie.items(), PREP)

print(f"wb_painel.csv: {len(painel)} obs; nri_2025.csv: {len(nri)} países; ibge_pop.csv: {len(serie)} anos")
