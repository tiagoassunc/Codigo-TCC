"""Projeções até 2030 para o Brasil (versão pandas): tendência linear (MQO no tempo), Holt e, para séries em %,
tendência linear no logit (Holt com tendência aditiva), com intervalos de previsão de 95%. Validação: treino até 2020,
teste 2021–último ano; comparação por erro absoluto médio (MAE).
Indicadores em % são limitados a 100 (truncamento registrado; o logit respeita o limite)."""
import math
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estat_pd import fmt, gravar_csv, gravar_md, holt, ler_painel, mae, serie, tabela_md, tendencia_linear  # noqa: E402

W = ler_painel()
SERIES = [("IT.NET.USER.ZS", "Usuários de internet (% da população)", 100.0),
          ("IT.NET.BBND.P2", "Banda larga fixa (assinaturas por 100 hab.)", None),
          ("GB.XPD.RSDV.GD.ZS", "P&D (% do PIB)", None)]
FIM = 2030
md = ["# Projeções para o Brasil (tendência linear e Holt, IC 95%)\n"]
valid, proj = [], []


def cap(v, lim):
    return min(v, lim) if lim is not None else v


def logit_tend(anos, ys, prev, lim):
    """Tendência linear sobre logit(y/lim); IC 95% calculado na escala logit e reconvertido."""
    q = np.asarray(ys, dtype=float) / lim
    z = [math.log(v / (1 - v)) for v in q]
    out, m = tendencia_linear(anos, z, prev)
    inv = lambda v: lim / (1 + math.exp(-v))  # noqa: E731
    return [(a, inv(p), inv(lo), inv(hi)) for a, p, lo, hi in out], m


for cod, rot, lim in SERIES:
    s = serie(W, cod, "BRA").sort_index()
    s = s[(s.index >= 2010) & (s.index <= 2024)]
    anos = [int(a) for a in s.index]
    tr = [a for a in anos if a <= 2020]
    te = [a for a in anos if a > 2020]
    # ---- validação
    pl, ml = tendencia_linear(tr, s[tr].to_numpy(), te)
    ph, mh = holt(s[tr].to_numpy(), len(te))
    obs = s[te].to_numpy()
    mae_l = mae([cap(p[1], lim) for p in pl], obs)
    mae_h = mae([cap(p[1], lim) for p in ph], obs)
    cob_l = int(sum(p[2] <= o <= p[3] for p, o in zip(pl, obs)))
    cob_h = int(sum(p[2] <= o <= p[3] for p, o in zip(ph, obs)))
    maes = {"Linear": mae_l, "Holt": mae_h}
    mae_g, cob_g = None, None
    if lim is not None:
        pg, _ = logit_tend(tr, s[tr].to_numpy(), te, lim)
        mae_g = mae([p[1] for p in pg], obs)
        cob_g = int(sum(p[2] <= o <= p[3] for p, o in zip(pg, obs)))
        maes["Logit"] = mae_g
    melhor = min(maes, key=maes.get)
    valid.append([rot, f"{tr[0]}-{tr[-1]}", f"{te[0]}-{te[-1]}", mae_l, mae_h, mae_g, cob_l, cob_h, cob_g, len(te), melhor,
                  mh["alfa"], mh["beta"]])
    md.append(f"## {rot}\n")
    md.append(f"Validação (treino {tr[0]}–{tr[-1]}, teste {te[0]}–{te[-1]}): MAE linear = {fmt(mae_l, 3)}; "
              f"MAE Holt = {fmt(mae_h, 3)} (alfa = {mh['alfa']:.2f}, beta = {mh['beta']:.2f}); observações do teste "
              f"dentro do IC 95%: linear {cob_l}/{len(te)}, Holt {cob_h}/{len(te)}"
              + (f"; tendência logit: MAE = {fmt(mae_g, 3)}, cobertura {cob_g}/{len(te)}" if lim else "")
              + f". Melhor: {melhor}.\n")
    md.append(tabela_md(["Ano", "Observado", "Linear", "Holt"] + (["Logit"] if lim else []),
                        [[a, fmt(o, 2), fmt(cap(p1[1], lim), 2), fmt(cap(p2[1], lim), 2)]
                         + ([fmt(pg[i][1], 2)] if lim else [])
                         for i, (a, o, p1, p2) in enumerate(zip(te, obs, pl, ph))]))
    # ---- projeção com a série completa
    ys = s.to_numpy()
    hor = list(range(anos[-1] + 1, FIM + 1))
    plf, mlf = tendencia_linear(anos, ys, hor)
    phf, mhf = holt(ys, len(hor))
    md.append(f"\nAjuste completo {anos[0]}–{anos[-1]} (n = {len(anos)}): linear b = {fmt(mlf['coefs'][1]['b'], 3)} por ano "
              f"(EP {fmt(mlf['coefs'][1]['ep'], 3)}; R² = {fmt(mlf['r2'], 3)}; DW = {fmt(mlf['dw'], 2)}); "
              f"Holt alfa = {mhf['alfa']:.2f}, beta = {mhf['beta']:.2f}.\n")
    pgf = logit_tend(anos, ys, hor, lim)[0] if lim else [(a, None, None, None) for a in hor]
    linhas = []
    for a, p1, p2, p3 in zip(hor, plf, phf, pgf):
        trunc = lim is not None and (p1[3] > lim or p2[3] > lim or p1[1] > lim or p2[1] > lim)
        linhas.append([a, cap(p1[1], lim), cap(p1[2], lim), cap(p1[3], lim), cap(p2[1], lim), cap(p2[2], lim),
                       cap(p2[3], lim), "sim" if trunc else "não", p3[1], p3[2], p3[3]])
        proj.append([cod, rot, a] + linhas[-1][1:])
    md.append(tabela_md(["Ano", "Linear", "IC95% inf.", "IC95% sup.", "Holt", "IC95% inf.", "IC95% sup.", "Truncado em 100",
                         "Logit", "IC95% inf.", "IC95% sup."],
                        [[l[0]] + [fmt(v, 2) for v in l[1:7]] + [l[7]] + [fmt(v, 2) for v in l[8:11]] for l in linhas]))
    md.append("")
gravar_csv("projecoes_validacao.csv", ["indicador", "treino", "teste", "mae_linear", "mae_holt", "mae_logit", "cobertura_ic_linear",
                                       "cobertura_ic_holt", "cobertura_ic_logit", "n_teste", "melhor", "alfa_holt_treino", "beta_holt_treino"], valid)
gravar_csv("projecoes_2030.csv", ["codigo", "indicador", "ano", "linear", "linear_ic_inf", "linear_ic_sup", "holt",
                                  "holt_ic_inf", "holt_ic_sup", "truncado_100",
                                  "logit", "logit_ic_inf", "logit_ic_sup"], proj)
md.append("Pressuposto: continuidade da tendência observada; não capta rupturas (políticas, choques).")
gravar_md("projecoes_resultados.md", "\n".join(md))
print("Projeções ok")
