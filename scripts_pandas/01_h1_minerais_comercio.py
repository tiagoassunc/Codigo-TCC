"""H1 – Minerais críticos e complexidade produtiva (versão pandas).
(a) Terras raras: reservas x produção (USGS MCS 2026 v1.3, p. 153; MCS 2025, p. 145).
(b) Exportações de alta tecnologia e comércio de bens TIC (Banco Mundial), Brasil x pares.
"""
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estat_pd import (DADOS, NOMES, PAISES, cagr, em, fmt, gravar_csv, gravar_md, ler_painel,  # noqa: E402
                      ler_texto, pearson, serie, spearman, tabela_md, ultimo)

md = ["# H1 – Minerais críticos e complexidade produtiva\n"]

# ------------------------------------------------ (a) terras raras
usgs = ler_texto(os.path.join(DADOS, "usgs_terras_raras.csv"))
ed26 = usgs[usgs["edicao"].str.startswith("MCS2026")]
mundo = ed26[ed26["iso3"] == "WLD"].iloc[0]
res_mundo, prod_mundo = float(mundo["reservas_t"]), float(mundo["producao_2_t"])
tr = ed26[~ed26["iso3"].isin(["WLD", "OTH"]) & (ed26["reservas_t"] != "")].copy()
tr["R"] = tr["reservas_t"].astype(float)
tr["P"] = tr["producao_2_t"].astype(float)
pares_rp = tr[["iso3", "R", "P"]].reset_index(drop=True)  # ordem original (para os testes)
tr["part_R"] = 100 * tr["R"] / res_mundo
tr["part_P"] = 100 * tr["P"] / prod_mundo
tr["P_R"] = 100 * tr["P"] / tr["R"]
tr["R_P"] = (tr["R"] / tr["P"]).where(tr["P"] > 0)
tr = tr.sort_values("R", ascending=False, kind="stable")
linhas = [[r.pais, r.iso3, r.R, r.part_R, r.P, r.part_P, r.P_R, None if pd.isna(r.R_P) else r.R_P]
          for r in tr.itertuples()]
gravar_csv("h1_terras_raras_2025.csv",
           ["pais", "iso3", "reservas_t", "part_reservas_mundo_pct_max", "producao_2025e_t",
            "part_producao_mundo_pct", "producao_sobre_reservas_pct", "anos_de_reserva_R_P"], linhas)
md.append("## Terras raras – USGS MCS 2026 v1.3, p. 153 (t de REO; produção 2025 estimada)\n")
md.append("Participação nas reservas calculada sobre 75.000.000 t; como o USGS informa '>75.000.000', "
          "é um limite superior.\n")
md.append(tabela_md(["País", "Reservas (t)", "% reservas (máx.)", "Produção 2025e (t)", "% produção",
                     "P/R (%)", "R/P (anos)"],
                    [[l[0], fmt(l[2], 0), fmt(l[3], 1), fmt(l[4], 0), fmt(l[5], 2), fmt(l[6], 3),
                      fmt(l[7], 0) if l[7] else "sem produção"] for l in linhas]))
rho, p, n = spearman(pares_rp["R"], pares_rp["P"])
r, pp, _ = pearson(pares_rp["R"], pares_rp["P"])
md.append(f"\nAssociação reservas x produção 2025e entre os {n} países com reservas numéricas: "
          f"Spearman rho = {fmt(rho, 3)} (p = {fmt(p, 3)}); Pearson r = {fmt(r, 3)} (p = {fmt(pp, 3)}).")
sem_chn = pares_rp[pares_rp["iso3"] != "CHN"]
rho2, p2, n2 = spearman(sem_chn["R"], sem_chn["P"])
md.append(f"Sem a China: Spearman rho = {fmt(rho2, 3)} (p = {fmt(p2, 3)}; n = {n2}).")
gravar_csv("h1_terras_raras_associacao.csv", ["amostra", "n", "spearman_rho", "p_spearman", "pearson_r", "p_pearson"],
           [["todos com reservas", n, rho, p, r, pp], ["sem China", n2, rho2, p2, "", ""]])

bra = usgs[usgs["iso3"] == "BRA"].set_index("edicao")
md.append("\nBrasil entre edições: MCS2025 reservas {} t, produção 2023 {} t e 2024e {} t; "
          "MCS2026 v1.3 reservas {} t, produção 2024 {} t e 2025e {} t.".format(
              bra.at["MCS2025", "reservas_t"], bra.at["MCS2025", "producao_1_t"], bra.at["MCS2025", "producao_2_t"],
              bra.at["MCS2026 v1.3", "reservas_t"], bra.at["MCS2026 v1.3", "producao_1_t"],
              bra.at["MCS2026 v1.3", "producao_2_t"]))

# ------------------------------------------------ (b) comércio de alta tecnologia e TIC
W = ler_painel()
lin = []
for c in PAISES:
    ht, htd = serie(W, "TX.VAL.TECH.MF.ZS", c), serie(W, "TX.VAL.TECH.CD", c)
    xi, mi = serie(W, "TX.VAL.ICTG.ZS.UN", c), serie(W, "TM.VAL.ICTG.ZS.UN", c)
    xm, mm = serie(W, "TX.VAL.MRCH.CD.WT", c), serie(W, "TM.VAL.MRCH.CD.WT", c)
    a1, ht1 = ultimo(ht)
    ad1, htd1 = ultimo(htd)
    ai, xi1 = ultimo(xi)
    _, mi1 = ultimo(mi)
    exp_tic = xi1 / 100 * xm[ai] if xi1 is not None else None
    imp_tic = mi1 / 100 * mm[ai] if mi1 is not None else None
    lin.append([c, NOMES[c], em(ht, 2010), ht1, a1, (ht1 - ht[2010]) if ht1 is not None else None,
                em(htd, 2010), htd1, cagr(em(htd, 2010), htd1, ad1 - 2010),
                xi1, mi1, ai, float(exp_tic / 1e9), float(imp_tic / 1e9), float(exp_tic / imp_tic),
                float((exp_tic - imp_tic) / 1e9)])
com = pd.DataFrame(lin, columns=["iso3", "pais", "alta_tec_pct_manuf_2010", "alta_tec_pct_manuf_ult", "ano_ult", "var_pp",
                                 "alta_tec_usd_2010", "alta_tec_usd_ult", "cagr_alta_tec_usd", "bens_tic_pct_export",
                                 "bens_tic_pct_import", "ano_tic", "export_bens_tic_usd_bi", "import_bens_tic_usd_bi",
                                 "cobertura_export_import", "saldo_bens_tic_usd_bi"], dtype=object)
gravar_csv("h1_comercio_tic.csv", list(com.columns), lin)
md.append("\n## Comércio de alta tecnologia e de bens TIC (Banco Mundial, WDI)\n")
md.append(tabela_md(["País", "Alta tec. % manuf. 2010", "Alta tec. % manuf. últ. (ano)", "Var. p.p.",
                     "CAGR alta tec. US$", "Bens TIC % export.", "Bens TIC % import.", "Export. TIC US$ bi",
                     "Import. TIC US$ bi", "Cobertura X/M", "Saldo TIC US$ bi"],
                    [[l[1], fmt(l[2]), f"{fmt(l[3])} ({l[4]})", fmt(l[5]), fmt(100 * l[8], 1) + "%" if l[8] else "n.d.",
                      fmt(l[9]), fmt(l[10]), fmt(l[12], 1), fmt(l[13], 1), fmt(l[14], 3), fmt(l[15], 1)] for l in lin]))
pos_ht = com["alta_tec_pct_manuf_ult"].astype(float).rank(ascending=False, method="first")
pos_cob = com["cobertura_export_import"].astype(float).rank(ascending=False, method="first")
ib = PAISES.index("BRA")
md.append(f"\nPosição do Brasil (1 = maior) em alta tecnologia % manuf. (último ano): "
          f"{int(pos_ht[ib])}º de 9; em cobertura X/M de bens TIC: {int(pos_cob[ib])}º de 9.")
md.append("Rússia: séries de comércio encerram em 2021 (último ano disponível usado).")

# série brasileira da cobertura TIC (vetorizada: alinhamento por ano e descarte de anos incompletos)
df = pd.DataFrame({k: serie(W, k, "BRA") for k in ["TX.VAL.ICTG.ZS.UN", "TX.VAL.MRCH.CD.WT",
                                                   "TM.VAL.ICTG.ZS.UN", "TM.VAL.MRCH.CD.WT"]})
df = df[(df.index >= 2010) & (df.index <= 2024)].dropna().sort_index()
x = df["TX.VAL.ICTG.ZS.UN"] / 100 * df["TX.VAL.MRCH.CD.WT"]
m = df["TM.VAL.ICTG.ZS.UN"] / 100 * df["TM.VAL.MRCH.CD.WT"]
ser = pd.DataFrame({"ano": df.index.astype(int), "export_usd_bi": x / 1e9, "import_usd_bi": m / 1e9,
                    "cobertura": x / m, "saldo_usd_bi": (x - m) / 1e9})
serie_l = [[int(r[0])] + [float(v) for v in r[1:]] for r in ser.itertuples(index=False, name=None)]
gravar_csv("h1_brasil_bens_tic_serie.csv", list(ser.columns), serie_l)
md.append("\n## Brasil – bens TIC, 2010–2024 (US$ bilhões correntes)\n")
md.append(tabela_md(["Ano", "Export.", "Import.", "Cobertura X/M", "Saldo"],
                    [[s[0], fmt(s[1], 2), fmt(s[2], 1), fmt(s[3], 3), fmt(s[4], 1)] for s in serie_l]))
md.append(f"\nSaldo acumulado 2010–2024: US$ {fmt(ser['saldo_usd_bi'].sum(), 1)} bilhões; cobertura média: "
          f"{fmt(ser['cobertura'].mean(), 3)}.")
gravar_md("h1_resultados.md", "\n".join(md))
print("H1 ok")
