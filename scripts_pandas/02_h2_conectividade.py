"""H2 – Consumo de internet, infraestrutura e cibersegurança (Banco Mundial, WDI). Versão pandas.
Descritiva 2024, posição relativa do Brasil, CAGR, correlações (n = 9) e MQO
log(servidores seguros) ~ log(PIB per capita PPC) para avaliar o Brasil em relação
ao que sua renda "prevê". Não há série pública verificada de incidentes (CERT.br)."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estat_pd import (NOMES, PAISES, PREP, cagr, em, fmt, gravar_csv, gravar_md, ler_csv, ler_painel,  # noqa: E402
                      mqo, pearson, serie, spearman, tabela_md)

W = ler_painel()
A = 2024
md = ["# H2 – Conectividade, infraestrutura e cibersegurança\n"]


def g(cod, a=A):
    """Corte transversal de um indicador num ano: pd.Series por país (NaN = ausente)."""
    return pd.Series({c: em(serie(W, cod, c), a) for c in PAISES}, dtype=float)


d = pd.DataFrame(index=pd.Index(PAISES, name="iso3"))
d["pop"] = g("SP.POP.TOTL")
d["usu"] = g("IT.NET.USER.ZS")
d["usu_mi"] = d["usu"] / 100 * d["pop"] / 1e6
d["usu2010"] = g("IT.NET.USER.ZS", 2010)
d["bl"], d["bl2010"] = g("IT.NET.BBND.P2"), g("IT.NET.BBND.P2", 2010)
d["cel"] = g("IT.CEL.SETS.P2")
d["srv"], d["srv2017"] = g("IT.NET.SECR.P6"), g("IT.NET.SECR.P6", 2017)
d["srv_abs"] = d["srv"] * d["pop"] / 1e6
d["imp_serv"], d["exp_tic_serv"] = g("BM.GSR.CMCP.ZS"), g("BX.GSR.CCIS.ZS")
d["pib"] = g("NY.GDP.PCAP.PP.KD")
d["cagr_bl"] = [cagr(a, b, A - 2010) for a, b in zip(d["bl2010"], d["bl"])]
d["cagr_srv"] = [cagr(a, b, A - 2017) for a, b in zip(d["srv2017"], d["srv"])]
d["nome"] = [NOMES[c] for c in d.index]


def pos(chave):
    return int(d[chave].rank(ascending=False, method="first")["BRA"])


cols = ["nome", "usu", "usu_mi", "usu2010", "bl", "cagr_bl", "cel", "srv", "cagr_srv", "srv_abs", "imp_serv",
        "exp_tic_serv", "pib"]
gravar_csv("h2_conectividade_2024.csv",
           ["iso3", "pais", "usuarios_pct", "usuarios_milhoes", "usuarios_pct_2010", "banda_larga_100", "cagr_bl_2010_2024",
            "celular_100", "servidores_seguros_milhao", "cagr_servidores_2017_2024", "servidores_seguros_total",
            "import_serv_comunic_comput_pct", "export_serv_tic_pct", "pib_pc_ppc"],
           d[cols].reset_index().astype(object).itertuples(index=False, name=None))
md.append(f"## Indicadores em {A}\n")
md.append(tabela_md(["País", "Usuários %", "Usuários (mi)", "BL fixa/100", "CAGR BL 2010–24", "Celular/100",
                     "Serv. seguros/mi hab.", "CAGR serv. 2017–24", "Import. serv. comun./comput. %", "Export. serv. TIC %"],
                    [[l.nome, fmt(l.usu, 1), fmt(l.usu_mi, 1), fmt(l.bl, 1), fmt(100 * l.cagr_bl, 1) + "%", fmt(l.cel, 1),
                      fmt(l.srv, 0), fmt(100 * l.cagr_srv, 1) + "%", fmt(l.imp_serv, 1), fmt(l.exp_tic_serv, 1)]
                     for l in d.itertuples()]))
tot_usu = d["usu_mi"].sum()
bra = d.loc["BRA"]
med = lambda k: d[k].sort_values().iloc[4]  # noqa: E731
md.append(f"\nPosição do Brasil (1 = maior, entre 9): usuários absolutos {pos('usu_mi')}º; usuários % {pos('usu')}º; "
          f"banda larga {pos('bl')}º; servidores seguros/mi {pos('srv')}º; PIB pc PPC {pos('pib')}º.")
md.append(f"Brasil = {fmt(100 * bra['usu_mi'] / tot_usu, 1)}% dos usuários de internet da amostra de 9 países.")
md.append(f"Medianas da amostra: usuários % {fmt(med('usu'), 1)}; BL {fmt(med('bl'), 1)}; servidores {fmt(med('srv'), 0)}.")
md.append(f"Razão servidores seguros/mi: EUA/Brasil = {fmt(d.at['USA', 'srv'] / bra['srv'], 1)}; "
          f"Alemanha/Brasil = {fmt(d.at['DEU', 'srv'] / bra['srv'], 1)}.")
md.append("Nota: a série de servidores seguros (Netcraft) tem quebra metodológica em 2016–2017; o CAGR usa 2017–2024.")

# IBGE x Banco Mundial (população do Brasil, 2024)
ibge = ler_csv(os.path.join(PREP, "ibge_pop.csv")).set_index("ano")["populacao_residente_estimada"]
usu_ibge = bra["usu"] / 100 * int(ibge[2024]) / 1e6
md.append(f"Usuários de internet no Brasil em 2024 com população IBGE (tab. 6579, {fmt(ibge[2024], 0)} hab.): "
          f"{fmt(usu_ibge, 1)} milhões; com população do Banco Mundial: {fmt(bra['usu_mi'], 1)} milhões.")

# ------------- correlações (corte transversal 2024, n = 9)
vars_ = [("usu", "Usuários %", False), ("bl", "Banda larga/100", False), ("srv", "log10 serv. seguros", True),
         ("pib", "log10 PIB pc PPC", True)]
vals = pd.DataFrame({k: np.log10(d[k]) if lg else d[k] for k, _, lg in vars_})
corr = []
for i in range(len(vars_)):
    for j in range(i + 1, len(vars_)):
        a, b = vars_[i][0], vars_[j][0]
        r, p, n = pearson(vals[a], vals[b])
        rho, ps, _ = spearman(vals[a], vals[b])
        corr.append([vars_[i][1], vars_[j][1], n, r, p, rho, ps])
gravar_csv("h2_correlacoes_2024.csv", ["var1", "var2", "n", "pearson_r", "p_pearson", "spearman_rho", "p_spearman_aprox_t"], corr)
md.append("\n## Correlações entre países, 2024 (n = 9; p bicaudal; Spearman com aproximação t)\n")
md.append(tabela_md(["Variável 1", "Variável 2", "n", "Pearson r", "p", "Spearman rho", "p"],
                    [[c[0], c[1], c[2], fmt(c[3], 3), fmt(c[4], 3), fmt(c[5], 3), fmt(c[6], 3)] for c in corr]))

# ------------- MQO: log10 servidores ~ log10 PIB pc; e banda larga ~ log10 PIB pc
reg = []
md.append("\n## MQO (n = 9): indicador ~ log10(PIB pc PPC), resíduo do Brasil\n")
ib = PAISES.index("BRA")
X = np.log10(d[["pib"]].to_numpy())
for k, rot, lg in [("srv", "log10 servidores seguros/mi", True), ("bl", "banda larga/100", False),
                   ("usu", "usuários %", False)]:
    y = (np.log10(d[k]) if lg else d[k]).to_numpy()
    m = mqo(y, X, ["log10_pib_pc"])
    b = m["coefs"][1]
    prev, obs = float(m["yhat"][ib]), float(y[ib])
    extra = ""
    if lg:
        extra = f"; observado {fmt(10 ** obs, 0)} x previsto {fmt(10 ** prev, 0)} servidores/mi (razão {fmt(10 ** (obs - prev), 2)})"
    reg.append([rot, m["n"], m["coefs"][0]["b"], b["b"], b["ep"], b["t"], b["p"], b["ic_inf"], b["ic_sup"], m["r2"],
                m["p_jb"], obs, prev, obs - prev])
    md.append(f"- {rot}: b = {fmt(b['b'], 3)} (EP {fmt(b['ep'], 3)}; t = {fmt(b['t'], 2)}; p = {fmt(b['p'], 3)}; "
              f"IC95% {fmt(b['ic_inf'], 3)} a {fmt(b['ic_sup'], 3)}); R² = {fmt(m['r2'], 3)}; JB p = {fmt(m['p_jb'], 3)}; "
              f"Brasil: obs. {fmt(obs, 3)}, prev. {fmt(prev, 3)}, resíduo {fmt(obs - prev, 3)}{extra}.")
gravar_csv("h2_mqo_renda.csv", ["dependente", "n", "intercepto", "b_log10_pib", "ep", "t", "p", "ic95_inf", "ic95_sup",
                                "r2", "p_jarque_bera", "bra_obs", "bra_prev", "bra_residuo"], reg)
md.append("\nn = 9: poder estatístico baixo; resultados descritivos da associação, sem inferência causal.")
gravar_md("h2_resultados.md", "\n".join(md))
print("H2 ok")
