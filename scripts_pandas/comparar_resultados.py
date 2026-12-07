"""Compara Codigo/resultados/ (versão stdlib, referência citada no TCC) com Codigo/resultados_pandas/
(versão pandas, item PD-01), arquivo a arquivo e célula a célula.

- CSV: mesmas colunas e linhas; células numéricas iguais com tolerância relativa 1e-9 e absoluta 1e-12
  (math.isclose); células de texto por igualdade exata.
- MD: igualdade de linhas (diff unificado em caso de divergência).
- Extra: CSVs preparados pelo 00 (resultados_pandas/dados_preparados/) contra Codigo/dados/.
Imprime o resumo (N/26 iguais) e grava Codigo/rodada_pd01_comparacao.md. Sai com código 1 se houver divergência.
Uso: Codigo/.venv/bin/python -I Codigo/scripts_pandas/comparar_resultados.py"""
import datetime as dt
import difflib
import hashlib
import math
import os
import platform
import sys

import numpy as np
import pandas as pd
import scipy

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)
REF = os.path.join(BASE, "resultados")
NOVO = os.path.join(BASE, "resultados_pandas")
DADOS = os.path.join(BASE, "dados")
PREP = os.path.join(NOVO, "dados_preparados")
SAIDA = os.path.join(BASE, "rodada_pd01_comparacao.md")
RTOL, ATOL = 1e-9, 1e-12


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def num(s):
    try:
        v = float(s)
    except ValueError:
        return None
    return v if math.isfinite(v) else None


def comparar_csv(a, b):
    A = pd.read_csv(a, dtype=str, keep_default_na=False, encoding="utf-8")
    B = pd.read_csv(b, dtype=str, keep_default_na=False, encoding="utf-8")
    info = {"forma": f"{A.shape[0]}x{A.shape[1]}", "celulas": A.size, "exatas": 0, "tolerancia": 0, "difs": [],
            "max_rel": 0.0, "numericas": 0}
    if list(A.columns) != list(B.columns) or A.shape != B.shape:
        info["difs"].append(f"estrutura diferente: colunas/forma {list(A.columns)} {A.shape} x {list(B.columns)} {B.shape}")
        return info
    for i in range(A.shape[0]):
        for j, col in enumerate(A.columns):
            x, y = A.iat[i, j], B.iat[i, j]
            if x == y:
                info["exatas"] += 1
                info["numericas"] += num(x) is not None
                continue
            vx, vy = num(x), num(y)
            if vx is not None and vy is not None:
                info["numericas"] += 1
                rel = abs(vx - vy) / max(abs(vx), abs(vy))
                info["max_rel"] = max(info["max_rel"], rel)
                if math.isclose(vx, vy, rel_tol=RTOL, abs_tol=ATOL):
                    info["tolerancia"] += 1
                    continue
            info["difs"].append(f"linha {i + 2}, coluna `{col}`: `{x}` x `{y}`")
    return info


def comparar_md(a, b):
    la = open(a, encoding="utf-8").read().splitlines()
    lb = open(b, encoding="utf-8").read().splitlines()
    info = {"forma": f"{len(la)} linhas", "celulas": len(la), "exatas": sum(x == y for x, y in zip(la, lb)),
            "tolerancia": 0, "difs": [], "max_rel": 0.0, "numericas": 0}
    if la != lb:
        info["difs"] = list(difflib.unified_diff(la, lb, "resultados/" + os.path.basename(a),
                                                 "resultados_pandas/" + os.path.basename(b), lineterm="", n=0))
    return info


def comparar_pasta(ref, novo, nomes):
    out = []
    for nome in nomes:
        a, b = os.path.join(ref, nome), os.path.join(novo, nome)
        if not os.path.exists(b):
            out.append((nome, {"forma": "-", "celulas": 0, "exatas": 0, "tolerancia": 0, "max_rel": 0.0, "numericas": 0,
                               "difs": ["arquivo ausente em resultados_pandas"]}, False, sha(a), "-"))
            continue
        info = comparar_csv(a, b) if nome.endswith(".csv") else comparar_md(a, b)
        out.append((nome, info, sha(a) == sha(b), sha(a), sha(b)))
    return out


def status(info, byte_igual):
    if info["difs"]:
        return "DIFERENTE"
    if byte_igual:
        return "idêntico (bytes)"
    return "igual (tolerância)" if info["tolerancia"] else "igual (células; bytes diferem)"


nomes = sorted(os.listdir(REF))
res = comparar_pasta(REF, NOVO, nomes)
extras = sorted(f for f in os.listdir(NOVO) if os.path.isfile(os.path.join(NOVO, f)) and f not in nomes)
prep_nomes = ["ibge_pop.csv", "nri_2025.csv", "wb_indicadores.csv", "wb_painel.csv"]
res_prep = comparar_pasta(DADOS, PREP, prep_nomes) if os.path.isdir(PREP) else []

iguais = sum(1 for _, info, _, _, _ in res if not info["difs"])
ident = sum(1 for _, info, bi, _, _ in res if bi)
iguais_prep = sum(1 for _, info, _, _, _ in res_prep if not info["difs"])
max_rel = max([info["max_rel"] for _, info, _, _, _ in res] + [0.0])

md = ["# Rodada PD-01 – comparação stdlib x pandas\n",
      f"Gerado por `Codigo/scripts_pandas/comparar_resultados.py` em {dt.datetime.now():%d/%m/%Y %H:%M}. "
      f"Python {platform.python_version()}, pandas {pd.__version__}, numpy {np.__version__}, scipy {scipy.__version__}.\n",
      "Referência: `Codigo/resultados/` (scripts stdlib em `Codigo/scripts/`, citados no TCC). "
      "Nova versão: `Codigo/resultados_pandas/` (scripts em `Codigo/scripts_pandas/`).",
      f"Critério: CSV célula a célula; números com tolerância relativa {RTOL:g} e absoluta {ATOL:g} (`math.isclose`); "
      "textos e `.md` por igualdade exata (diff de linhas).\n",
      "## Resumo\n",
      f"- **{iguais}/{len(res)} arquivos iguais** ({ident} idênticos byte a byte; {iguais - ident} iguais dentro da tolerância).",
      f"- Maior diferença relativa entre células numéricas: {max_rel:.3g}.",
      f"- Dados preparados pelo 00 (`resultados_pandas/dados_preparados/` x `Codigo/dados/`): {iguais_prep}/{len(res_prep)} iguais.",
      f"- Arquivos extras em `resultados_pandas/` (sem par na referência): {', '.join(extras) or 'nenhum'}.\n",
      "## Por arquivo\n",
      "| Arquivo | Forma | Células/linhas | Exatas | Na tolerância | Maior dif. rel. | Status |",
      "|---|---|---|---|---|---|---|"]
for nome, info, bi, _, _ in res + [("dados_preparados/" + n, i, b_, x, y) for n, i, b_, x, y in res_prep]:
    md.append(f"| {nome} | {info['forma']} | {info['celulas']} | {info['exatas']} | {info['tolerancia']} | "
              f"{info['max_rel']:.3g} | {status(info, bi)} |")
difs = [(n, i) for n, i, _, _, _ in res + res_prep if i["difs"]]
md.append("\n## Divergências\n")
if not difs:
    md.append("Nenhuma divergência acima da tolerância.")
for n, i in difs:
    md.append(f"### {n}\n")
    md.append("```")
    md.extend(i["difs"][:60])
    if len(i["difs"]) > 60:
        md.append(f"... (+{len(i['difs']) - 60} linhas)")
    md.append("```")
md.append("\n## SHA-256\n")
md.append("| Arquivo | resultados/ | resultados_pandas/ |")
md.append("|---|---|---|")
for nome, _, _, ha, hb in res:
    md.append(f"| {nome} | `{ha[:16]}` | `{hb[:16]}` |")
with open(SAIDA, "w", encoding="utf-8") as f:
    f.write("\n".join(md) + "\n")

print(f"{iguais}/{len(res)} iguais ({ident} idênticos byte a byte); maior diferença relativa {max_rel:.3g}; "
      f"dados preparados {iguais_prep}/{len(res_prep)} iguais. Relatório: {SAIDA}")
for n, i in difs:
    print(f"  DIFERENTE: {n} ({len(i['difs'])} itens)")
sys.exit(1 if difs else 0)
