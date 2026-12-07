"""H3 – Capital humano, P&D e complexidade tecnológica (Banco Mundial, WDI). Versão pandas.
Descritiva/CAGR e MQO: (1) corte transversal n = 9; (2) painel empilhado 2010–2023;
(3) série do Brasil 2010–2023. Pesquisadores por milhão: Brasil só até 2014 (sem imputação)."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estat_pd import (NOMES, PAISES, cagr, em, fmt, gravar_csv, gravar_md, ler_painel, mqo, pearson,  # noqa: E402
                      serie, spearman, tabela_md, ultimo)

W = ler_painel()
md = ["# H3 – Capital humano, P&D e semicondutores\n"]
lin = []
for c in PAISES:
    rd, pq = serie(W, "GB.XPD.RSDV.GD.ZS", c), serie(W, "SP.POP.SCIE.RD.P6", c)
    pt, pop = serie(W, "IP.PAT.RESD", c), serie(W, "SP.POP.TOTL", c)
    ard, rd1 = ultimo(rd)
    apq, pq1 = ultimo(pq)
    pt_mi = (pt / pop * 1e6).dropna()  # alinhamento por ano
    lin.append({"iso3": c, "pais": NOMES[c], "rd2010": em(rd, 2010), "rd": rd1, "ard": ard,
                "cagr_rd": cagr(em(rd, 2010), rd1, ard - 2010), "pq2014": em(pq, 2014), "pq": pq1, "apq": apq,
                "pt2024": em(pt, 2024), "ptmi2010": em(pt_mi, 2010), "ptmi": em(pt_mi, 2024),
                "cagr_pt": cagr(em(pt, 2010), em(pt, 2024), 14), "ht": ultimo(serie(W, "TX.VAL.TECH.MF.ZS", c))[1]})
ind = pd.DataFrame(lin, dtype=object).set_index("iso3", drop=False)
gravar_csv("h3_indicadores.csv",
           ["iso3", "pais", "pd_pct_pib_2010", "pd_pct_pib_ult", "ano_pd", "cagr_pd", "pesq_milhao_2014",
            "pesq_milhao_ult", "ano_pesq", "patentes_resid_2024", "patentes_milhao_2010", "patentes_milhao_2024",
            "cagr_patentes_2010_2024", "alta_tec_pct_ult"], ind.itertuples(index=False, name=None))
md.append(tabela_md(["País", "P&D %PIB 2010", "P&D %PIB últ. (ano)", "CAGR P&D", "Pesq./mi 2014",
                     "Pesq./mi últ. (ano)", "Patentes resid./mi 2024", "CAGR patentes 2010–24"],
                    [[l["pais"], fmt(l["rd2010"]), f"{fmt(l['rd'])} ({l['ard']})", fmt(100 * l["cagr_rd"], 1) + "%",
                      fmt(l["pq2014"], 0), f"{fmt(l['pq'], 0)} ({l['apq']})", fmt(l["ptmi"], 1),
                      fmt(100 * l["cagr_pt"], 1) + "%"] for l in lin]))
for k, rot in [("rd", "P&D %PIB"), ("pq2014", "pesquisadores/mi 2014"), ("ptmi", "patentes/mi 2024")]:
    s = ind[k].astype(float).dropna()
    posicao = int(s.rank(ascending=False, method="first")["BRA"])
    md.append(f"\nPosição do Brasil em {rot}: {posicao}º de {len(s)}; mediana {fmt(s.median(), 2)}.")
md.append("\nPesquisadores/mi: último dado do Brasil é 2014; comparação feita em 2014 para todos. "
          "Índia sem dado em 2014 (n = 8).")


# ---------------- (1) corte transversal: médias 2015–2023
def media(cod, c, a0=2015, a1=2023):
    s = serie(W, cod, c)
    s = s[(s.index >= a0) & (s.index <= a1)]
    return float(s.mean()) if len(s) else None


corte = pd.DataFrame({"ys": [media("TX.VAL.TECH.MF.ZS", c) for c in PAISES],
                      "xs": [media("GB.XPD.RSDV.GD.ZS", c) for c in PAISES],
                      "pats": [np.log10(media("IP.PAT.RESD", c) / media("SP.POP.TOTL", c) * 1e6) for c in PAISES]},
                     index=PAISES)
ys, xs, pats = corte["ys"].to_numpy(), corte["xs"].to_numpy(), corte["pats"].to_numpy()
regs = []


def reg_txt(rot, m, extra=""):
    b = m["coefs"][1:]
    partes = "; ".join(f"{c['var']}: b = {fmt(c['b'], 3)} (EP {fmt(c['ep'], 3)}; t = {fmt(c['t'], 2)}; p = {fmt(c['p'], 3)}; "
                       f"IC95% {fmt(c['ic_inf'], 3)} a {fmt(c['ic_sup'], 3)})" for c in b)
    return (f"- {rot} (n = {m['n']}): {partes}; intercepto {fmt(m['coefs'][0]['b'], 3)}; R² = {fmt(m['r2'], 3)}; "
            f"R² aj. = {fmt(m['r2a'], 3)}; F p = {fmt(m['pF'], 3)}; Jarque-Bera p = {fmt(m['p_jb'], 3)}; "
            f"Durbin-Watson = {fmt(m['dw'], 2)}{extra}")


def guardar(rot, m):
    for c in m["coefs"]:
        regs.append([rot, m["n"], c["var"], c["b"], c["ep"], c["t"], c["p"], c["ic_inf"], c["ic_sup"], m["r2"], m["r2a"],
                     m["pF"], m["p_jb"], m["dw"]])


md.append("\n## Regressões MQO\n")
m1 = mqo(ys, xs.reshape(-1, 1), ["pd_pct_pib"])
ib = PAISES.index("BRA")
guardar("M1 corte 2015-2023: alta_tec% ~ P&D%", m1)
md.append(reg_txt("M1 corte transversal, médias 2015–2023: alta tecnologia % manuf. ~ P&D % PIB", m1,
                  f"; Brasil obs. {fmt(ys[ib])}, prev. {fmt(m1['yhat'][ib])}, resíduo {fmt(m1['res'][ib])}"))
r, p, n = pearson(xs, ys)
rho, ps, _ = spearman(xs, ys)
md.append(f"  Pearson r = {fmt(r, 3)} (p = {fmt(p, 3)}); Spearman rho = {fmt(rho, 3)} (p = {fmt(ps, 3)}).")
m2 = mqo(pats, xs.reshape(-1, 1), ["pd_pct_pib"])
guardar("M2 corte 2015-2023: log10 patentes/mi ~ P&D%", m2)
md.append(reg_txt("M2 corte transversal, médias 2015–2023: log10 patentes de residentes/mi ~ P&D % PIB", m2,
                  f"; Brasil obs. {fmt(10 ** pats[ib], 1)} /mi, prev. {fmt(10 ** m2['yhat'][ib], 1)} /mi"))

# ---------------- (2) painel empilhado 2010–2023 (junção interna país-ano dos três indicadores)
def longo(cod, nome):
    return pd.concat({c: serie(W, cod, c) for c in PAISES}, names=["iso3", "ano"]).rename(nome)


pn = pd.concat([longo("TX.VAL.TECH.MF.ZS", "y"), longo("GB.XPD.RSDV.GD.ZS", "pd"),
                longo("NY.GDP.PCAP.PP.KD", "pib")], axis=1, join="inner")
pn = pn[(pn.index.get_level_values("ano") >= 2010) & (pn.index.get_level_values("ano") <= 2023)]
pn = pn.reindex(sorted(pn.index, key=lambda t: (PAISES.index(t[0]), t[1])))  # ordem país (PAISES), ano
m3 = mqo(pn["y"].to_numpy(), np.column_stack([pn["pd"], np.log10(pn["pib"])]), ["pd_pct_pib", "log10_pib_pc"])
guardar("M3 painel empilhado 2010-2023: alta_tec% ~ P&D% + log10 PIBpc", m3)
md.append(reg_txt("M3 painel empilhado 2010–2023: alta tecnologia % ~ P&D % + log10 PIB pc PPC", m3,
                  ". Observações do mesmo país não são independentes: EP subestimados; ler como descritivo"))

# ---------------- (3) série do Brasil
sb = pd.concat([serie(W, "TX.VAL.TECH.MF.ZS", "BRA").rename("y"), serie(W, "GB.XPD.RSDV.GD.ZS", "BRA").rename("pd")],
               axis=1, join="inner").sort_index()
sb = sb[(sb.index >= 2010) & (sb.index <= 2023)]
m4 = mqo(sb["y"].to_numpy(), sb[["pd"]].to_numpy(), ["pd_pct_pib"])
guardar("M4 Brasil 2010-2023: alta_tec% ~ P&D%", m4)
md.append(reg_txt("M4 série do Brasil 2010–2023: alta tecnologia % ~ P&D % PIB", m4))
bd = serie(W, "GB.XPD.RSDV.GD.ZS", "BRA").sort_index()
md.append(f"\nP&D Brasil 2010–2023: média {fmt(bd.mean())}, DP {fmt(bd.std(ddof=1))}, mín. {fmt(bd.min())}, máx. {fmt(bd.max())}.")
gravar_csv("h3_regressoes.csv", ["modelo", "n", "variavel", "coef", "ep", "t", "p", "ic95_inf", "ic95_sup", "r2", "r2_aj",
                                 "p_F", "p_jarque_bera", "durbin_watson"], regs)
md.append("\nCom n = 9 (M1, M2) o poder é baixo; associação não implica causalidade.")
gravar_md("h3_resultados.md", "\n".join(md))
print("H3 ok")
