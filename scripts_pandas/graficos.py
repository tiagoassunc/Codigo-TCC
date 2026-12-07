"""Gráficos do TCC e da apresentação (pandas + matplotlib).

Uso (a partir da raiz do workspace):
    Codigo/.venv/bin/python -I Codigo/scripts_pandas/graficos.py

Só lê os CSVs de resultados (prefere Codigo/resultados_pandas/; se não existir, usa
Codigo/resultados/) e Codigo/dados/wb_painel.csv. Não recalcula estatística alguma.
Grava SVG + PNG em:
    Imagens/apresentacao/  gráficos 16:9 com fonte grande, para os slides
    Imagens/tcc/           versões dos Gráficos 1 a 6 da seção 5 do TCC

Paleta (skill dataviz, validada): Brasil = azul #257de0 (série 1); segunda série =
laranja #f47230 (série 2, sempre com rótulo direto); demais países = cinza neutro.
"""
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker  # noqa: E402
import pandas as pd  # noqa: E402

BASE = Path(__file__).resolve().parents[1]           # Codigo/
RAIZ = BASE.parent
RES = BASE / "resultados_pandas"
if not (RES / "indice_composto_ranking.csv").exists():
    RES = BASE / "resultados"
DADOS = BASE / "dados"
OUT_AP = RAIZ / "Imagens" / "apresentacao"
OUT_TCC = RAIZ / "Imagens" / "tcc"

AZUL, LARANJA, CINZA = "#257de0", "#f47230", "#c4c4c4"
TXT, TXT2, GRADE = "#191919", "#666666", "#e6e6e6"
WB = "World Bank (2026)"

NOMES = {"China": "China", "Brazil": "Brasil", "Australia": "Austrália", "Russia": "Rússia",
         "Vietnam": "Vietnã", "United States": "Estados Unidos", "India": "Índia",
         "Greenland": "Groenlândia", "Tanzania": "Tanzânia", "South Africa": "África do Sul",
         "Canada": "Canadá", "Malaysia": "Malásia", "Thailand": "Tailândia", "Burma": "Mianmar",
         "Nigeria": "Nigéria", "Madagascar": "Madagascar"}


def estilo(escala):
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 11 * escala,
        "axes.edgecolor": GRADE, "axes.labelcolor": TXT2, "axes.titlecolor": TXT,
        "axes.titlesize": 12 * escala, "axes.titleweight": "bold", "axes.titlelocation": "left",
        "xtick.color": TXT2, "ytick.color": TXT, "axes.spines.top": False,
        "axes.spines.right": False, "axes.grid": True, "axes.grid.axis": "x",
        "grid.color": GRADE, "grid.linewidth": 0.8, "axes.axisbelow": True,
        "svg.fonttype": "none", "legend.frameon": False,
    })


def num(v, casas=1):
    return f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def salvar(fig, pasta, nome, fonte):
    pasta.mkdir(parents=True, exist_ok=True)
    fs = plt.rcParams["font.size"] * 0.72
    largura = int(fig.get_figwidth() * 72 / (fs * 0.55))  # caracteres que cabem na largura
    nota = textwrap.fill(f"Fonte: elaborado pelo autor (2026), com dados de {fonte}.", largura)
    fig.text(0.01, 0.01, nota, fontsize=fs, color=TXT2, ha="left", va="bottom")
    for ext in ("svg", "png"):
        fig.savefig(pasta / f"{nome}.{ext}", dpi=200, facecolor="white")
    plt.close(fig)


def barras(ax, rotulos, valores, destaque="Brasil", fmt=lambda v: num(v), titulo=None, cor=AZUL):
    """Barras horizontais ordenadas (maior em cima), destaque em azul, rótulo direto no fim."""
    df = pd.DataFrame({"r": rotulos, "v": valores}).dropna().sort_values("v")
    cores = [cor if r == destaque else CINZA for r in df["r"]]
    ax.barh(df["r"], df["v"], color=cores, height=0.68, edgecolor="white", linewidth=1)
    vmax = df["v"].max()
    for y, (r, v) in enumerate(zip(df["r"], df["v"])):
        ax.text(v + vmax * 0.015, y, fmt(v), va="center", fontsize=plt.rcParams["font.size"] * 0.85,
                color=TXT, fontweight="bold" if r == destaque else "normal")
    for lab in ax.get_yticklabels():
        if lab.get_text() == destaque:
            lab.set_fontweight("bold")
    ax.set_xlim(0, vmax * 1.18)
    ax.tick_params(axis="y", length=0)
    if titulo:
        ax.set_title(titulo)


# ---------------------------------------------------------------- dados
def terras_raras():
    df = pd.read_csv(RES / "h1_terras_raras_2025.csv")
    df["nome"] = df["pais"].map(NOMES).fillna(df["pais"])
    return df


def ranking():
    return pd.read_csv(RES / "indice_composto_ranking.csv")


def serie_bra(codigo):
    p = pd.read_csv(DADOS / "wb_painel.csv")
    s = p[(p.indicador == codigo) & (p.iso3 == "BRA")].dropna(subset=["valor"])
    return s.sort_values("ano")


def projecao(codigo, metodo):
    pr = pd.read_csv(RES / "projecoes_2030.csv")
    pr = pr[pr.codigo == codigo]
    return pr[["ano", metodo, f"{metodo}_ic_inf", f"{metodo}_ic_sup"]].rename(
        columns={metodo: "v", f"{metodo}_ic_inf": "lo", f"{metodo}_ic_sup": "hi"})


# ---------------------------------------------------------------- figuras
def fig_terras_raras(pasta, escala, tamanho, n=6):
    df = terras_raras().head(n).iloc[::-1]
    fig, ax = plt.subplots(figsize=tamanho)
    y = range(len(df))
    h = 0.38
    ax.barh([i + h / 2 for i in y], df["part_reservas_mundo_pct_max"], height=h, color=AZUL,
            edgecolor="white", linewidth=1, label="Reservas (% do mundo)")
    ax.barh([i - h / 2 for i in y], df["part_producao_mundo_pct"], height=h, color=LARANJA,
            edgecolor="white", linewidth=1, label="Produção de mina 2025e (% do mundo)")
    for i, (r, p) in enumerate(zip(df["part_reservas_mundo_pct_max"], df["part_producao_mundo_pct"])):
        ax.text(r + 1, i + h / 2, num(r) + "%", va="center", fontsize=plt.rcParams["font.size"] * 0.8, color=TXT)
        ax.text(p + 1, i - h / 2, num(p) + "%", va="center", fontsize=plt.rcParams["font.size"] * 0.8, color=TXT)
    ax.set_yticks(list(y), df["nome"])
    for lab in ax.get_yticklabels():
        if lab.get_text() == "Brasil":
            lab.set_fontweight("bold")
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0, 80)
    ax.set_xlabel("% do total mundial")
    ax.set_title("Terras raras: reservas × produção")
    ax.legend(loc="center right", fontsize=plt.rcParams["font.size"] * 0.8)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    salvar(fig, pasta, "terras_raras", "USGS (2026); produção de 2025 estimada")


def fig_indice(pasta, escala, tamanho):
    df = ranking()
    fig, ax = plt.subplots(figsize=tamanho)
    barras(ax, df["pais"], df["indice"], titulo="Índice composto (IISD), 0 a 100")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    salvar(fig, pasta, "indice_composto", f"{WB}, USGS (2025, 2026)")


def fig_dimensoes(pasta, escala, tamanho):
    df = ranking()
    dims = {"D1_materiais_complexidade": "Materiais e\ncomplexidade produtiva",
            "D2_conectividade_seguranca_servicos": "Conectividade, segurança\ne serviços digitais",
            "D3_capital_humano_inovacao": "Capital humano\ne inovação"}
    bra = df[df.iso3 == "BRA"].iloc[0]
    rows = [(rot, bra[c], df[c].median()) for c, rot in dims.items()][::-1]
    fig, ax = plt.subplots(figsize=tamanho)
    h = 0.38
    for i, (rot, b, m) in enumerate(rows):
        ax.barh(i + h / 2, b, height=h, color=AZUL, edgecolor="white", linewidth=1,
                label="Brasil" if i == 0 else None)
        ax.barh(i - h / 2, m, height=h, color=LARANJA, edgecolor="white", linewidth=1,
                label="Mediana dos 9 países" if i == 0 else None)
        ax.text(b + 1, i + h / 2, num(b), va="center", color=TXT, fontweight="bold",
                fontsize=plt.rcParams["font.size"] * 0.85)
        ax.text(m + 1, i - h / 2, num(m), va="center", color=TXT, fontsize=plt.rcParams["font.size"] * 0.85)
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0, 100)
    ax.set_title("Pontuação por dimensão (0 a 100)")
    ax.legend(loc="upper right", fontsize=plt.rcParams["font.size"] * 0.8)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    salvar(fig, pasta, "dimensoes_brasil", f"{WB}, USGS (2025, 2026)")


def painel_projecao(ax, codigo, metodo, titulo, unidade, teto=None, rotulo_abaixo=False):
    hist = serie_bra(codigo)
    pr = projecao(codigo, metodo)
    ult = hist.iloc[-1]
    ax.plot(hist["ano"], hist["valor"], color=AZUL, linewidth=2, label="Observado")
    xs = [ult["ano"]] + pr["ano"].tolist()
    ax.fill_between(xs, [ult["valor"]] + pr["lo"].tolist(), [ult["valor"]] + pr["hi"].tolist(),
                    color=AZUL, alpha=0.15, linewidth=0, label="Intervalo de 95%")
    ax.plot(xs, [ult["valor"]] + pr["v"].tolist(), color=AZUL, linewidth=2, linestyle=(0, (4, 3)),
            label="Projeção")
    fim = pr.iloc[-1]
    ax.plot([ult["ano"], fim["ano"]], [ult["valor"], fim["v"]], "o", color=AZUL, markersize=6,
            markeredgecolor="white", markeredgewidth=1.5)
    dy = -26 if rotulo_abaixo else 12
    ax.annotate(f"2030: {num(fim['v'])}", (fim["ano"], fim["v"]), xytext=(0, dy),
                textcoords="offset points", ha="right", color=TXT, fontweight="bold",
                fontsize=plt.rcParams["font.size"] * 0.85)
    ax.annotate(f"{int(ult['ano'])}: {num(ult['valor'])}", (ult["ano"], ult["valor"]), xytext=(8, -6),
                textcoords="offset points", ha="left", va="top", color=TXT2,
                fontsize=plt.rcParams["font.size"] * 0.8)
    ax.grid(axis="y")
    ax.grid(axis="x", visible=False)
    if teto:  # folga acima de 100% para o rótulo de 2030; marcas só até 100
        ax.set_ylim(top=teto)
        ax.set_yticks(range(0, 101, 20))
    ax.set_ylim(bottom=0)
    ax.set_title(titulo)
    ax.set_ylabel(unidade)
    ax.tick_params(axis="y", colors=TXT2)


def fig_projecoes(pasta, escala, tamanho, com_pd=False):
    paineis = [("IT.NET.USER.ZS", "logit", "Usuários de internet", "% da população", 108, False),
               ("IT.NET.BBND.P2", "holt", "Banda larga fixa", "assinaturas por 100 hab.", None, False)]
    if com_pd:
        paineis.append(("GB.XPD.RSDV.GD.ZS", "linear", "P&D", "% do PIB", None, False))
    fig, axs = plt.subplots(1, len(paineis), figsize=tamanho)
    for ax, args in zip(axs, paineis):
        painel_projecao(ax, *args)
    axs[0].legend(loc="lower right", fontsize=plt.rcParams["font.size"] * 0.72)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    nota = "; método de menor erro na validação" 
    salvar(fig, pasta, "projecoes_2030", WB + nota)


def fig_comercio(pasta, escala, tamanho):
    df = pd.read_csv(RES / "h1_comercio_tic.csv")
    fig, axs = plt.subplots(1, 2, figsize=tamanho)
    barras(axs[0], df["pais"], df["alta_tec_pct_manuf_ult"], fmt=lambda v: num(v) + "%",
           titulo="Exportações de alta tecnologia\n(% das manufaturas)")
    barras(axs[1], df["pais"], df["cobertura_export_import"] * 100, fmt=lambda v: num(v) + "%",
           titulo="Cobertura das importações de\nbens de TIC pelas exportações")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    salvar(fig, pasta, "grafico2_comercio_tic", WB + "; Rússia: último dado 2021")


def fig_conectividade(pasta, escala, tamanho):
    df = pd.read_csv(RES / "h2_conectividade_2024.csv")
    fig, axs = plt.subplots(1, 3, figsize=tamanho)
    barras(axs[0], df["pais"], df["usuarios_pct"], fmt=lambda v: num(v) + "%", titulo="Usuários de internet (%)")
    barras(axs[1], df["pais"], df["banda_larga_100"], titulo="Banda larga fixa\n(por 100 hab.)")
    barras(axs[2], df["pais"], df["servidores_seguros_milhao"] / 1000, fmt=lambda v: num(v),
           titulo="Servidores seguros\n(mil por milhão de hab.)")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    salvar(fig, pasta, "grafico3_conectividade", WB + ". Nota: quebra metodológica nos servidores em 2016–2017")


def fig_capital_humano(pasta, escala, tamanho):
    df = pd.read_csv(RES / "h3_indicadores.csv")
    fig, axs = plt.subplots(1, 3, figsize=tamanho)
    barras(axs[0], df["pais"], df["pd_pct_pib_ult"], fmt=lambda v: num(v, 2), titulo="P&D (% do PIB)")
    barras(axs[1], df["pais"], df["pesq_milhao_2014"], fmt=lambda v: num(v, 0),
           titulo="Pesquisadores por\nmilhão de hab. (2014)")
    barras(axs[2], df["pais"], df["patentes_milhao_2024"], fmt=lambda v: num(v, 1),
           titulo="Patentes de residentes\npor milhão de hab. (2024)")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    salvar(fig, pasta, "grafico4_capital_humano", WB + ". Índia sem dado de pesquisadores em 2014")


def fig_renda(pasta, escala, tamanho):
    """Brasil: observado × previsto pela renda (MQO com log10 do PIB per capita PPC, n = 9)."""
    df = pd.read_csv(RES / "h2_mqo_renda.csv").set_index("dependente")
    itens = [("usuários %", "Usuários de internet\n(% da população)", lambda v: v, lambda v: num(v)),
             ("banda larga/100", "Banda larga fixa\n(por 100 hab.)", lambda v: v, lambda v: num(v)),
             ("log10 servidores seguros/mi", "Servidores seguros\n(por milhão de hab.)", lambda v: 10 ** v,
              lambda v: num(v, 0))]
    fig, axs = plt.subplots(1, 3, figsize=tamanho)
    for ax, (chave, titulo, conv, fmt) in zip(axs, itens):
        obs, prev = conv(df.loc[chave, "bra_obs"]), conv(df.loc[chave, "bra_prev"])
        ax.bar([0, 1], [obs, prev], color=[AZUL, LARANJA], width=0.62, edgecolor="white", linewidth=1)
        for x, v in ((0, obs), (1, prev)):
            ax.text(x, v * 1.02, fmt(v), ha="center", va="bottom", color=TXT,
                    fontweight="bold" if x == 0 else "normal", fontsize=plt.rcParams["font.size"] * 0.85)
        ax.set_xticks([0, 1], ["Observado", "Previsto"])
        ax.tick_params(axis="x", length=0, colors=TXT, labelsize=plt.rcParams["font.size"] * 0.85)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.grid(False)
        ax.set_ylim(0, max(obs, prev) * 1.2)
        ax.set_title(titulo, loc="center", fontsize=plt.rcParams["font.size"] * 0.9)
    fig.suptitle("Brasil: observado × previsto pela renda (2024)", x=0.01, ha="left",
                 fontweight="bold", color=TXT, fontsize=plt.rcParams["axes.titlesize"])
    fig.tight_layout(rect=(0, 0.07, 1, 0.95))
    salvar(fig, pasta, "renda_conectividade", WB + "; MQO com log do PIB per capita, n = 9")


def fig_pd_serie(pasta, escala, tamanho):
    p = pd.read_csv(DADOS / "wb_painel.csv")
    s = p[p.indicador == "GB.XPD.RSDV.GD.ZS"].dropna(subset=["valor"])
    fig, ax = plt.subplots(figsize=tamanho)
    for iso, nome, cor in (("CHN", "China", LARANJA), ("BRA", "Brasil", AZUL)):
        d = s[s.iso3 == iso].sort_values("ano")
        d = d[d.ano.between(2010, 2023)]
        ax.plot(d["ano"], d["valor"], color=cor, linewidth=2.5)
        u = d.iloc[-1]
        ax.annotate(f"{nome}: {num(u['valor'], 2)}%", (u["ano"], u["valor"]), xytext=(-6, 10),
                    textcoords="offset points", ha="right", color=TXT,
                    fontweight="bold" if iso == "BRA" else "normal", fontsize=plt.rcParams["font.size"] * 0.85)
        p0 = d.iloc[0]
        ax.annotate(num(p0["valor"], 2), (p0["ano"], p0["valor"]), xytext=(0, 10), textcoords="offset points",
                    ha="left", color=TXT2, fontsize=plt.rcParams["font.size"] * 0.8)
    ax.grid(axis="y")
    ax.grid(axis="x", visible=False)
    ax.set_ylim(0, 3)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: num(v)))
    ax.set_ylabel("% do PIB")
    ax.tick_params(axis="y", colors=TXT2)
    ax.set_title("Gasto em P&D, 2010–2023")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    salvar(fig, pasta, "pd_brasil_china", WB)


def main():
    # apresentação: 16:9, fonte grande (aparece a ~14 cm de largura no slide)
    estilo(1.45)
    t = (8, 4.5)
    fig_terras_raras(OUT_AP, 1.45, t)
    fig_indice(OUT_AP, 1.45, t)
    fig_dimensoes(OUT_AP, 1.45, t)
    fig_projecoes(OUT_AP, 1.45, t)
    fig_renda(OUT_AP, 1.45, t)
    fig_pd_serie(OUT_AP, 1.45, t)
    # TCC: largura de página A4 (~16 cm)
    estilo(1.0)
    fig_terras_raras(OUT_TCC, 1.0, (8, 4.2), n=8)
    fig_comercio(OUT_TCC, 1.0, (10, 4.6))
    fig_conectividade(OUT_TCC, 1.0, (12, 4.6))
    fig_capital_humano(OUT_TCC, 1.0, (12, 4.6))
    fig_indice(OUT_TCC, 1.0, (8, 4.2))
    fig_projecoes(OUT_TCC, 1.0, (12, 4.2), com_pd=True)
    print(f"Lido de: {RES.relative_to(RAIZ)}")
    for p in (OUT_AP, OUT_TCC):
        print(p.relative_to(RAIZ), sorted(f.name for f in p.glob("*.svg")))


if __name__ == "__main__":
    main()
