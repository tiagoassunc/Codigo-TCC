"""Regra de decisão das hipóteses (rev. pós-banca), aplicada aos resultados das etapas 01–04. Versão pandas:
lê os CSVs de Codigo/resultados_pandas/.

Para cada indicador operacional, a condição prevista pela hipótese é a posição do Brasil
em relação à mediana dos países da amostra com dado:
  H1 e H3 (afirmam capacidade): Brasil ACIMA da mediana (estritamente);
  H2 (afirma exposição de um grande consumidor): Brasil ACIMA da mediana no contingente absoluto de
  usuários (consumo) e na importação de serviços de comunicação/computação (dependência), e ABAIXO
  em banda larga fixa e servidores seguros (infraestrutura) e na exportação de serviços TIC (dependência).
  Rodada 3: a cobertura export./import. de bens TIC conta só em H1 (sem dupla contagem); a proporção de
  usuários (% pop.) passa ao componente consumo como indicador de contexto, fora da contagem, porque H2
  afirma magnitude absoluta de consumo, não penetração (variante que a conta é relatada na sensibilidade).
A mediana é estrita (empate = não atendido): com n ímpar, empate significa que o Brasil É o país
mediano, sem evidência de posição no sentido previsto; o ônus da prova fica com a hipótese.
Sensibilidade: regra fraca (>= / <= mediana, empate = atendido).
Classificação: p = indicadores atendidos / indicadores operacionais.
  confirmada se p >= 2/3 e os testes aplicáveis (5%) não contrariam a condição;
  parcialmente confirmada se 1/3 <= p < 2/3, ou p >= 2/3 com teste aplicável contrário;
  não confirmada se p < 1/3.
Componentes sem indicador disponível: "não testado" (fora da contagem); a hipótese com componente
não testado não pode ser classificada como integralmente confirmada.
Somente estatística descritiva (mediana) e os testes já calculados nas etapas anteriores."""
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estat_pd import PAISES, RES, fmt, gravar_csv, gravar_md, ler_csv, tabela_md  # noqa: E402


def ler(nome):
    return ler_csv(os.path.join(RES, nome))


def por_pais(df, col):
    """pd.Series país -> valor, só países da amostra com dado (ordem do arquivo)."""
    s = df.set_index("iso3")[col]
    return s[s.index.isin(PAISES)].dropna().astype(float)


com = ler("h1_comercio_tic.csv")
h2 = ler("h2_conectividade_2024.csv")
h3 = ler("h3_indicadores.csv")
brutos = ler("indice_composto_valores_brutos.csv").set_index("indicador")


def de_brutos(rotulo):
    s = brutos.loc[rotulo, [f"{c}_valor" for c in PAISES]]
    s.index = PAISES
    return s.dropna().astype(float)


assoc = ler("h1_terras_raras_associacao.csv").iloc[0]
mqo = ler("h2_mqo_renda.csv")
reg3 = ler("h3_regressoes.csv")
m2 = reg3[reg3["modelo"].str.startswith("M2") & (reg3["variavel"] == "pd_pct_pib")].iloc[0]

# (hipótese, componente, indicador, valores, sentido da condição: "acima" | "abaixo", contado na regra?)
IND = [
    ("H1", "posse de materiais", "Reservas de terras raras (% mundo)", de_brutos("Reservas de terras raras (% mundo)"), "acima", True),
    ("H1", "posse de materiais", "Produção de terras raras (% mundo, 2025e)", de_brutos("Produção de terras raras (% mundo)"), "acima", True),
    ("H1", "conversão em capacidade produtiva", "Exportações de alta tecnologia (% manuf.)", por_pais(com, "alta_tec_pct_manuf_ult"), "acima", True),
    ("H1", "conversão em capacidade produtiva", "Cobertura export./import. de bens TIC", por_pais(com, "cobertura_export_import"), "acima", True),
    ("H2", "consumo", "Usuários de internet (milhões)", por_pais(h2, "usuarios_milhoes"), "acima", True),
    ("H2", "consumo", "Usuários de internet (% pop.) [contexto]", por_pais(h2, "usuarios_pct"), "acima", False),
    ("H2", "infraestrutura", "Banda larga fixa (por 100 hab.)", por_pais(h2, "banda_larga_100"), "abaixo", True),
    ("H2", "infraestrutura", "Servidores seguros (por mi hab.)", por_pais(h2, "servidores_seguros_milhao"), "abaixo", True),
    ("H2", "dependência", "Import. de serv. de comunicação/computação (% import. serv.)", por_pais(h2, "import_serv_comunic_comput_pct"), "acima", True),
    ("H2", "dependência", "Serviços TIC (% export. de serviços)", por_pais(h2, "export_serv_tic_pct"), "abaixo", True),
    ("H3", "capital humano e P&D", "P&D (% PIB, último ano)", por_pais(h3, "pd_pct_pib_ult"), "acima", True),
    ("H3", "capital humano e P&D", "Pesquisadores por mi hab. (2014)", por_pais(h3, "pesq_milhao_2014"), "acima", True),
    ("H3", "capital humano e P&D", "Patentes de residentes por mi hab. (2024)", por_pais(h3, "patentes_milhao_2024"), "acima", True),
]

TESTES = {
    "H1": (f"Spearman reservas x produção (11 países com reservas): rho = {fmt(assoc['spearman_rho'], 3)}, "
           f"p = {fmt(assoc['p_spearman'], 3)}; significativo, e o Brasil destoa (reservas altas, produção residual): "
           "não contraria a condição negativa dos indicadores de produção.", False),
    "H2": ("MQO indicador ~ log10 PIB pc (n = 9): " + "; ".join(
        f"{r.dependente}: p = {fmt(r.p, 3)}, resíduo do Brasil {fmt(r.bra_residuo, 3)}" for r in mqo.itertuples()) +
        ". Associações significativas, mas o Brasil fica ACIMA do previsto para sua renda nos três (inclusive nos dois "
        "indicadores contados em infraestrutura, banda larga e servidores seguros): o teste contraria a leitura de "
        "infraestrutura anormalmente frágil.", True),
    "H3": (f"MQO log10 patentes/mi ~ P&D (n = 9): b = {fmt(m2['coef'], 3)}, p = {fmt(m2['p'], 3)}; "
           "o Brasil fica abaixo do previsto (24,2 contra 47,9 patentes/mi): não contraria a condição negativa.", False),
}
NAO_TESTADOS = {
    "H1": [],
    "H2": ["vulnerabilidade a ataques (sem série verificável de incidentes; CERT.br inacessível na coleta)"],
    "H3": ["capacidade de projeto de microcontroladores e processadores (sem série de projetistas/design houses)"],
}


def atende(b, med, sentido, fraca=False):
    if fraca:
        return b >= med if sentido == "acima" else b <= med
    return b > med if sentido == "acima" else b < med


def classificar(h, ls):
    """ls: DataFrame dos indicadores contados da hipótese, com a coluna booleana 'ok'."""
    k, n = int(ls["ok"].sum()), len(ls)
    p = k / n
    contraria = TESTES[h][1]
    if p >= 2 / 3 and not contraria:
        v = "confirmada"
    elif p >= 1 / 3:
        v = "parcialmente confirmada"
    else:
        v = "não confirmada"
    if NAO_TESTADOS[h] and v == "confirmada":
        v = "parcialmente confirmada"
    return k, n, p, v


reg = []
for h, comp, rot, vals, sentido, contado in IND:
    med = float(vals.median())
    b = float(vals["BRA"])
    pos = int(vals.rank(ascending=False, method="first")["BRA"])
    reg.append(dict(h=h, comp=comp, rot=rot, sentido=sentido, n=len(vals), b=b, med=med, pos=f"{pos}/{len(vals)}",
                    contado=contado, empate=(b == med), ok=atende(b, med, sentido),
                    ok_fraca=atende(b, med, sentido, True)))
base = pd.DataFrame(reg)

tab = pd.DataFrame({
    "hipotese": base["h"], "componente": base["comp"], "indicador": base["rot"], "condicao_brasil_vs_mediana": base["sentido"],
    "n_paises": base["n"], "valor_BRA": base["b"], "mediana": base["med"], "posicao_BRA_1_maior": base["pos"],
    "condicao_atendida": base["ok"].map({True: "sim", False: "não"}).where(base["contado"], "contexto (não contado)"),
    "atendida_regra_fraca": base["ok_fraca"].map({True: "sim", False: "não"}),
    "empate_com_mediana": base["empate"].map({True: "sim", False: "não"})})
linhas = [list(r) for r in tab.astype(object).itertuples(index=False, name=None)]
gravar_csv("hipoteses_regra_decisao_indicadores.csv", list(tab.columns), linhas)
md = ["# Regra de decisão das hipóteses (aplicação; rodada 3)\n",
      "Condição atendida = Brasil estritamente acima (ou abaixo, conforme o sentido) da mediana dos países com dado. "
      "Cobertura de bens TIC conta só em H1; usuários (% pop.) é contexto do componente consumo de H2 (não contado).\n",
      tabela_md(["Hip.", "Componente", "Indicador", "Condição", "n", "Brasil", "Mediana", "Pos. BRA", "Atende", "Atende (>=)"],
                [[l[0], l[1], l[2], l[3], l[4], fmt(l[5], 2), fmt(l[6], 2), l[7], l[8], l[9]] for l in linhas])]

ver = []
for h in ("H1", "H2", "H3"):
    ls = base[(base["h"] == h) & base["contado"]]
    k, n, p, v = classificar(h, ls)
    comp = ls.groupby("comp", sort=False)["ok"].agg(["sum", "count"])
    ver.append([h, k, n, round(100 * p, 1), v, "; ".join(f"{c}: {int(a)}/{int(t)}" for c, (a, t) in comp.iterrows()),
                "; ".join(NAO_TESTADOS[h]) or "—", TESTES[h][0]])
gravar_csv("hipoteses_vereditos.csv", ["hipotese", "atendidos", "indicadores", "proporcao_pct", "veredito",
                                       "por_componente", "componentes_nao_testados", "testes"], ver)
md.append("\n## Vereditos\n")
md.append(tabela_md(["Hip.", "Atendidos", "Proporção", "Veredito", "Por componente", "Não testado"],
                    [[v[0], f"{v[1]}/{v[2]}", f"{fmt(v[3], 1)}%", v[4], v[5], v[6]] for v in ver]))

# ---- sensibilidade da regra
VARIANTES = [
    ("base (mediana estrita; H2 sem dupla contagem)", lambda d: d["contado"], "ok"),
    ("regra fraca (>= / <= mediana; empate atendido)", lambda d: d["contado"], "ok_fraca"),
    ("H2 contando usuários (% pop.) em consumo, acima da mediana", lambda d: d["contado"] | (d["h"] == "H2"), "ok"),
    ("regra fraca + usuários (% pop.) contado", lambda d: d["contado"] | (d["h"] == "H2"), "ok_fraca"),
]
sens = []
for nome, filtro, chave in VARIANTES:
    for h in ("H1", "H2", "H3"):
        ls = base[(base["h"] == h) & filtro(base)].assign(ok=lambda d: d[chave])
        k, n, p, v = classificar(h, ls)
        sens.append([nome, h, k, n, round(100 * p, 1), v, "sim" if v != ver[int(h[1]) - 1][4] else "não"])
gravar_csv("hipoteses_sensibilidade_regra.csv",
           ["variante", "hipotese", "atendidos", "indicadores", "proporcao_pct", "veredito", "muda_vs_base"], sens)
md.append("\n## Sensibilidade da regra\n")
md.append(tabela_md(["Variante", "Hip.", "Atendidos", "Proporção", "Veredito", "Muda?"],
                    [[s_[0], s_[1], f"{s_[2]}/{s_[3]}", f"{fmt(s_[4], 1)}%", s_[5], s_[6]] for s_ in sens]))
emp = base[base["empate"]]
md.append("\nEmpates com a mediana: " + ("; ".join(f"{d.h} — {d.rot} (Brasil = {fmt(d.b, 4)})" for d in emp.itertuples())
                                         or "nenhum") + ".")
md.append("\n## Testes aplicáveis\n")
md.extend(f"- {v[0]}: {v[7]}" for v in ver)
gravar_md("hipoteses_regra_decisao.md", "\n".join(md))
print("Regra de decisão ok")
