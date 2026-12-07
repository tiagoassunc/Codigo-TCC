"""Índice composto de infraestrutura e soberania digital (OECD; JRC, 2008). Versão pandas.
Normalização min-max entre os países com dado; inversão de indicadores de dependência;
média aritmética com pesos iguais dentro de cada dimensão (H1, H2, H3) e entre dimensões.
Dados ausentes não são imputados: o indicador é omitido e a dimensão usa a média dos
indicadores disponíveis (análise de casos disponíveis; OECD; JRC, 2008). Países fora da
tabela de terras raras do USGS (MEX, KOR, DEU) têm reservas e produção AUSENTES (rev. pós-banca).
Exportações de serviços de TIC integram a dimensão D2 (conectividade, segurança e serviços
digitais), e não D3 (rev. pós-banca).
Valores: último ano disponível entre 2019 e 2024 por país (ano registrado).
Sensibilidade: exclusão de um indicador por vez, pesos iguais por indicador,
sem transformação log, inclusão de pesquisadores/mi, especificações anteriores (minerais
ausentes = 0; serviços TIC em D3). Contrafactual: P&D do Brasil = 2,0% do PIB. Validação: Spearman com IMD 2026 e NRI 2025.
Complemento: índice anual 2010–2020 sem os indicadores minerais (só existem para 2024–2025).

Diferença de organização em relação ao original: as chaves globais AUSENTE_ZERO e PD_BRA viraram
parâmetros de calcular(); a matriz indicador x país é normalizada por linha e agregada com groupby."""
import math
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estat_pd import (DADOS, NOMES, PAISES, PREP, em, fmt, gravar_csv, gravar_md, ler_painel, ler_texto,  # noqa: E402
                      minmax, serie, spearman, tabela_md, ultimo)

W = ler_painel()

# ---------------- minerais (USGS)
usgs = ler_texto(os.path.join(DADOS, "usgs_terras_raras.csv"))
u26 = usgs[usgs["edicao"].str.startswith("MCS2026")].set_index("iso3")
u25 = usgs[usgs["edicao"] == "MCS2025"].set_index("iso3")
RES_W, PROD_W = float(u26.at["WLD", "reservas_t"]), float(u26.at["WLD", "producao_2_t"])
obs_min = []


def reservas(c, ausente_zero=False):
    if c in u26.index and u26.at[c, "reservas_t"]:
        return 100 * float(u26.at[c, "reservas_t"]) / RES_W
    if c in u25.index and u25.at[c, "reservas_t"]:
        obs_min.append(f"{c}: reservas NA no MCS2026; usado MCS2025 ({u25.at[c, 'reservas_t']} t)")
        return 100 * float(u25.at[c, "reservas_t"]) / RES_W
    if ausente_zero:
        return 0.0
    obs_min.append(f"{c}: não listado pelo USGS (MCS 2026, p. 153); reservas e produção tratadas como ausentes")
    return None


def producao(c, ausente_zero=False):
    if c in u26.index:
        return 100 * float(u26.at[c, "producao_2_t"]) / PROD_W
    return 0.0 if ausente_zero else None


INDIC = [  # (código, rótulo, dimensão, inverter, log)
    ("RES", "Reservas de terras raras (% mundo)", "D1", False, False),
    ("PROD", "Produção de terras raras (% mundo)", "D1", False, False),
    ("TX.VAL.TECH.MF.ZS", "Exportações de alta tecnologia (% manuf.)", "D1", False, False),
    ("TX.VAL.ICTG.ZS.UN", "Bens TIC (% export. de bens)", "D1", False, False),
    ("TM.VAL.ICTG.ZS.UN", "Bens TIC (% import. de bens) – invertido", "D1", True, False),
    ("IT.NET.USER.ZS", "Usuários de internet (% pop.)", "D2", False, False),
    ("IT.NET.BBND.P2", "Banda larga fixa (por 100 hab.)", "D2", False, False),
    ("IT.NET.SECR.P6", "Servidores seguros (por mi hab., log10)", "D2", False, True),
    ("GB.XPD.RSDV.GD.ZS", "P&D (% PIB)", "D3", False, False),
    ("PAT_MI", "Patentes de residentes (por mi hab., log10)", "D3", False, True),
    ("BX.GSR.CCIS.ZS", "Serviços TIC (% export. de serviços)", "D2", False, False),
]
EXTRA_PESQ = ("SP.POP.SCIE.RD.P6", "Pesquisadores (por mi hab.)", "D3", False, False)


def valor(cod, c, ano=None, ausente_zero=False, pd_bra=None):
    if cod == "RES":
        return reservas(c, ausente_zero), "2025"
    if cod == "PROD":
        return producao(c, ausente_zero), "2025e"
    if cod == "PAT_MI":
        pt, pop = serie(W, "IP.PAT.RESD", c), serie(W, "SP.POP.TOTL", c)
        if ano is not None:
            return (pt[ano] / pop[ano] * 1e6 if ano in pt.index else None), ano
        a, v = ultimo(pt, desde=2019)
        return v / pop[a] * 1e6, a
    if cod == "GB.XPD.RSDV.GD.ZS" and c == "BRA" and pd_bra is not None and ano is None:
        return pd_bra, "contraf."
    s = serie(W, cod, c)
    if ano is not None:
        return em(s, ano), ano
    a, v = ultimo(s, desde=2019 if cod != "SP.POP.SCIE.RD.P6" else 2010)
    return v, a


def calcular(indic, usar_log=True, pesos_dim=True, ano=None, ausente_zero=False, pd_bra=None):
    """Devolve (score, brutos, norm): score = DataFrame por país com 'indice' e as dimensões (0-100)."""
    brutos, linhas_norm = {}, []
    for cod, rot, dim, inv, lg in indic:
        vals = {}
        for c in PAISES:
            v, a = valor(cod, c, ano, ausente_zero, pd_bra)
            brutos[(cod, c)] = (None if v is None else float(v), a)
            vals[c] = np.nan if v is None else (math.log10(v) if (lg and usar_log) else float(v))
        linhas_norm.append(minmax(pd.Series(vals)[PAISES], inv).rename(cod))
    norm = pd.DataFrame(linhas_norm)
    dims = pd.Series([x[2] for x in indic], index=norm.index)
    if pesos_dim:
        sub0 = norm.groupby(dims, sort=False).mean().T  # média dos indicadores disponíveis por dimensão
        indice = 100 * sub0.mean(axis=1)                # média das dimensões disponíveis
        sub = 100 * sub0
    else:
        sub = pd.DataFrame(index=PAISES)
        indice = 100 * norm.mean(axis=0)
    score = sub.copy()
    score.insert(0, "indice", indice)
    return score, brutos, norm


def ranking(score):
    return score["indice"].rank(ascending=False, method="first").astype(int)


base, brutos, norm = calcular(INDIC)
rk = ranking(base)
md = ["# Índice composto de infraestrutura e soberania digital (IISD)\n",
      "Min-max entre os 9 países; pesos iguais nos indicadores de cada dimensão e entre as 3 dimensões; escala 0–100.\n"]
md.append("## Indicadores e valores brutos (ano)\n")
md.append(tabela_md(["Indicador", "Dim."] + PAISES,
                    [[rot, dim] + [f"{fmt(brutos[(cod, c)][0], 2)} ({brutos[(cod, c)][1]})" for c in PAISES]
                     for cod, rot, dim, inv, lg in INDIC]))
md.append("\nObservações (minerais): " + "; ".join(sorted(set(obs_min))) + ".")
ordem = rk.sort_values(kind="stable").index
linhas = [[int(rk[c]), c, NOMES[c], base.at[c, "indice"], base.at[c, "D1"], base.at[c, "D2"], base.at[c, "D3"]]
          for c in ordem]
gravar_csv("indice_composto_ranking.csv", ["posicao", "iso3", "pais", "indice", "D1_materiais_complexidade",
                                           "D2_conectividade_seguranca_servicos", "D3_capital_humano_inovacao"], linhas)
gravar_csv("indice_composto_valores_brutos.csv", ["indicador", "dimensao", "invertido", "log10"] +
           [f"{c}_valor" for c in PAISES] + [f"{c}_ano" for c in PAISES],
           [[rot, dim, inv, lg] + [brutos[(cod, c)][0] for c in PAISES] + [brutos[(cod, c)][1] for c in PAISES]
            for cod, rot, dim, inv, lg in INDIC])
md.append("\n## Ranking (base)\n")
md.append(tabela_md(["Pos.", "País", "Índice", "D1 Materiais/complex.", "D2 Conect./seg./serv. digitais", "D3 Capital hum./inov."],
                    [[l[0], l[2], fmt(l[3], 1), fmt(l[4], 1), fmt(l[5], 1), fmt(l[6], 1)] for l in linhas]))

# ---------------- sensibilidade
IND_SERV_D3 = [(x[0], x[1], "D3", x[3], x[4]) if x[0] == "BX.GSR.CCIS.ZS" else x for x in INDIC]
variantes = [(f"sem: {rot}", calcular(INDIC[:i] + INDIC[i + 1:])[0]) for i, (cod, rot, *_r) in enumerate(INDIC)]
variantes += [
    ("pesos iguais por indicador (sem dimensões)", calcular(INDIC, pesos_dim=False)[0]),
    ("sem transformação log10", calcular(INDIC, usar_log=False)[0]),
    ("com pesquisadores/mi (BRA = 2014, IND = 2020)", calcular(INDIC + [EXTRA_PESQ])[0]),
    ("sem a dimensão D1 (só D2 e D3)", calcular([x for x in INDIC if x[2] != "D1"])[0]),
    ("anterior: ausentes do USGS = 0", calcular(INDIC, ausente_zero=True)[0]),
    ("anterior: serviços TIC em D3", calcular(IND_SERV_D3)[0]),
    ("especificação anterior completa (ausentes = 0 e serviços TIC em D3)", calcular(IND_SERV_D3, ausente_zero=True)[0]),
]
sens = []
for nome, sc in variantes:
    r = ranking(sc)
    rho = spearman(base["indice"][PAISES], sc["indice"][PAISES])[0]
    sens.append([nome, float(sc.at["BRA", "indice"]), int(r["BRA"]), rho] + [int(r[c]) for c in PAISES])
sens_df = pd.DataFrame(sens, columns=["variante", "indice_BRA", "posicao_BRA", "spearman_com_base"] +
                       [f"pos_{c}" for c in PAISES])
gravar_csv("indice_composto_sensibilidade.csv", list(sens_df.columns), sens)
md.append("\n## Sensibilidade\n")
md.append(tabela_md(["Variante", "Índice BRA", "Pos. BRA", "rho com base"] + PAISES,
                    [[s[0], fmt(s[1], 1), s[2], fmt(s[3], 3)] + s[4:] for s in sens]))
pos_bra = sens_df["posicao_BRA"]
pos_todas = pd.concat([rk.to_frame().T.rename(columns=lambda c: f"pos_{c}"), sens_df[[f"pos_{c}" for c in PAISES]]])
faixa = {c: (int(pos_todas[f"pos_{c}"].min()), int(pos_todas[f"pos_{c}"].max())) for c in PAISES}
moda = pos_bra.value_counts(sort=False).idxmax()  # primeira moda na ordem de aparição (= statistics.mode)
md.append(f"\nPosição do Brasil: base {rk['BRA']}º; nas {len(sens)} variantes entre {pos_bra.min()}º e {pos_bra.max()}º "
          f"(moda {moda}º). rho mínimo com a base: {fmt(sens_df['spearman_com_base'].min(), 3)}.")
md.append("Faixa de posições por país (base + variantes): " +
          "; ".join(f"{NOMES[c]} {faixa[c][0]}º–{faixa[c][1]}º" for c in ordem) + ".")

# ---------------- contrafactual: P&D do Brasil
contra = []
for pdv in [None, 1.5, 2.0, 2.5, 2.58, 3.0]:
    sc = calcular(INDIC, pd_bra=pdv)[0]
    r = ranking(sc)
    acima_c = sc.loc[r[r == r["BRA"] - 1].index, "indice"]
    contra.append(["observado (1,19; 2023)" if pdv is None else f"{pdv:.2f}", float(sc.at["BRA", "indice"]), int(r["BRA"]),
                   float(sc.at["BRA", "D1"]), float(sc.at["BRA", "D2"]), float(sc.at["BRA", "D3"]),
                   float(acima_c.min()) if r["BRA"] > 1 else None])
gravar_csv("indice_contrafactual_pd.csv", ["pd_pct_pib_BRA", "indice_BRA", "posicao_BRA", "D1_BRA", "D2_BRA", "D3_BRA",
                                           "indice_do_pais_imediatamente_acima"], contra)
md.append("\n## Contrafactual: P&D do Brasil alterado, demais indicadores e países constantes\n")
md.append(tabela_md(["P&D BRA (% PIB)", "Índice BRA", "Pos. BRA", "D1", "D2", "D3", "Índice do país acima"],
                    [[x[0], fmt(x[1], 1), x[2], fmt(x[3], 1), fmt(x[4], 1), fmt(x[5], 1), fmt(x[6], 1)] for x in contra]))
# limiar de P&D para ultrapassar o país imediatamente acima (índice linear no P&D do BRA, dentro da faixa observada)
s2 = calcular(INDIC, pd_bra=2.0)[0].at["BRA", "indice"]
pd_obs = valor("GB.XPD.RSDV.GD.ZS", "BRA")[0]
inclin = (s2 - base.at["BRA", "indice"]) / (2.0 - pd_obs)
acima = rk[rk == rk["BRA"] - 1].index[0]
limiar = pd_obs + (base.at[acima, "indice"] - base.at["BRA", "indice"]) / inclin
md.append(f"\nCada 1 p.p. de P&D acrescenta {fmt(inclin, 2)} pontos ao índice do Brasil; para superar {NOMES[acima]} "
          f"({fmt(base.at[acima, 'indice'], 1)}) seria necessário P&D acima de {fmt(limiar, 2)}% do PIB.")
md.append("\nNota: 2,0% do PIB está dentro da faixa observada (0,25–4,94), de modo que mín./máx. da normalização não mudam.")

# ---------------- validação externa
imd = ler_texto(os.path.join(DADOS, "imd_2026.csv")).set_index("iso3")
nri = ler_texto(os.path.join(PREP, "nri_2025.csv")).set_index("iso3")
sem_d1 = calcular([x for x in INDIC if x[2] != "D1"])[0]
val = []
for rot_idx, sc in [("IISD base", base), ("IISD sem D1", sem_d1)]:
    for nome, ref, col in [("IMD 2026", imd, "pontuacao_imd_2026"), ("NRI 2025", nri, "pontuacao_nri_2025")]:
        cs = [c for c in PAISES if c in ref.index and ref.at[c, col]]
        rho, p, n = spearman(sc.loc[cs, "indice"], ref.loc[cs, col].astype(float), exato=True)
        val.append([rot_idx, nome, n, rho, p, ",".join(cs)])
cs = [c for c in PAISES if imd.at[c, "pontuacao_imd_2026"]]
rho, p, n = spearman(imd.loc[cs, "pontuacao_imd_2026"].astype(float), nri.loc[cs, "pontuacao_nri_2025"].astype(float),
                     exato=True)
val.append(["IMD 2026", "NRI 2025", n, rho, p, "sem RUS"])
gravar_csv("indice_composto_validacao.csv", ["indice", "referencia", "n", "spearman_rho", "p_exato_permutacao", "paises"], val)
md.append("\n## Validação externa (Spearman sobre pontuações; p exato por permutação)\n")
md.append(tabela_md(["Índice", "Referência", "n", "rho", "p"], [[v[0], v[1], v[2], fmt(v[3], 3), fmt(v[4], 3)] for v in val]))
md.append("\nPosições de referência: " + "; ".join(
    f"{NOMES[c]} IMD {imd.at[c, 'posicao_imd_2026'] or 'n.i.'}/NRI {nri.at[c, 'posicao_nri_2025']}" for c in PAISES) + ".")

# ---------------- índice anual sem minerais 2010–2020
anual = []
IND_ANUAL = [x for x in INDIC if x[0] not in ("RES", "PROD")]
for a in range(2010, 2021):
    sc = calcular(IND_ANUAL, ano=a)[0]
    r = ranking(sc)
    anual.append([a, float(sc.at["BRA", "indice"]), int(r["BRA"]), float(sc.at["BRA", "D1"]), float(sc.at["BRA", "D2"]),
                  float(sc.at["BRA", "D3"])] + [round(float(sc.at[c, "indice"]), 2) for c in PAISES])
gravar_csv("indice_anual_sem_minerais_2010_2020.csv", ["ano", "indice_BRA", "posicao_BRA", "D1_BRA", "D2_BRA", "D3_BRA"] +
           [f"indice_{c}" for c in PAISES], anual)
md.append("\n## Índice anual sem indicadores minerais, 2010–2020 (todos os países com dados)\n")
md.append(tabela_md(["Ano", "Índice BRA", "Pos. BRA", "D1", "D2", "D3"],
                    [[x[0], fmt(x[1], 1), x[2], fmt(x[3], 1), fmt(x[4], 1), fmt(x[5], 1)] for x in anual]))
gravar_md("indice_resultados.md", "\n".join(md))
print("Índice ok")
