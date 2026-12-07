"""Funções estatísticas clássicas (versão pandas/numpy/scipy do estat.py, item PD-01).

Sem aprendizado de máquina: descritiva, CAGR, Pearson/Spearman com testes (aproximação t
ou permutação exata), MQO (simples e múltipla) com diagnóstico, tendência linear e Holt
com intervalos de previsão de 95%, normalização min-max.

Equivalência com Codigo/scripts/estat.py (stdlib):
- distribuições t e F: scipy.stats (no lugar da beta incompleta por fração contínua);
- quantil t: scipy.stats.t.ppf (no lugar da bissecção);
- MQO: mesma álgebra (beta = (X'X)^-1 X'y) com numpy; a inversão segue a eliminação de
  Gauss-Jordan com pivoteamento parcial do original, e as somas de X'X são sequenciais. Motivo:
  na tendência linear o regressor é o ano calendário e X'X tem número de condição ~9e11; com
  np.linalg.inv os coeficientes mudam ~3e-11 (relativo), dentro da tolerância de 1e-9, mas a
  reprodução do algoritmo original reduz a diferença ao nível de 1e-13;
- Holt: a mesma grade 0,01-0,99 para alfa e beta, avaliada de forma vetorizada (numpy).
Os resultados vão para Codigo/resultados_pandas/; Codigo/resultados/ não é tocado.
"""
import math
import os
from itertools import permutations

import numpy as np
import pandas as pd
from scipy import stats

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)
DADOS = os.path.join(BASE, "dados")          # insumos (somente leitura)
RES = os.path.join(BASE, "resultados_pandas")  # saídas desta versão
PREP = os.path.join(RES, "dados_preparados")   # CSVs limpos gerados pelo 00 (equivalem a Codigo/dados/*.csv)

PAISES = ["BRA", "CHN", "USA", "IND", "MEX", "KOR", "DEU", "ZAF", "RUS"]
NOMES = {"BRA": "Brasil", "CHN": "China", "USA": "Estados Unidos", "IND": "Índia",
         "MEX": "México", "KOR": "Coreia do Sul", "DEU": "Alemanha",
         "ZAF": "África do Sul", "RUS": "Rússia"}


# ---------------------------------------------------------------- E/S
def ler_csv(caminho, **kw):
    """read_csv com conversão de decimais idêntica ao float() do Python."""
    kw.setdefault("float_precision", "round_trip")
    return pd.read_csv(caminho, encoding="utf-8", **kw)


def ler_texto(caminho):
    """CSV lido como texto (equivale ao csv.DictReader): vazio = ''."""
    return pd.read_csv(caminho, encoding="utf-8", dtype=str, keep_default_na=False)


def ler_painel():
    """Painel do Banco Mundial: dict[(indicador, iso3)] -> pd.Series (índice = ano, int)."""
    df = ler_csv(os.path.join(PREP, "wb_painel.csv"), dtype={"indicador": str, "iso3": str, "ano": int})
    df["valor"] = df["valor"].astype(float)
    return {k: g.set_index("ano")["valor"].sort_index() for k, g in df.groupby(["indicador", "iso3"], sort=False)}


def serie(W, cod, c):
    return W.get((cod, c), pd.Series(dtype=float))


def em(s, ano):
    """Valor do ano ou None (equivale a dict.get)."""
    v = s.get(ano)
    return None if v is None or pd.isna(v) else float(v)


def ultimo(s, ate=2024, desde=2010):
    s = s[(s.index >= desde) & (s.index <= ate)]
    if s.empty:
        return None, None
    a = int(s.index.max())
    return a, float(s.loc[a])


def gravar_csv(nome, cabecalho, linhas, pasta=None):
    """Mesma formatação do csv.writer: dtype object (str() de cada célula), None = vazio, CRLF."""
    pasta = pasta or RES
    os.makedirs(pasta, exist_ok=True)
    df = pd.DataFrame(list(linhas), columns=cabecalho, dtype=object)
    df.to_csv(os.path.join(pasta, nome), index=False, encoding="utf-8", lineterminator="\r\n")


def fmt(x, nd=2):
    if x is None:
        return "n.d."
    if isinstance(x, str):
        return x
    return f"{float(x):,.{nd}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def tabela_md(cabecalho, linhas):
    out = ["| " + " | ".join(cabecalho) + " |", "|" + "---|" * len(cabecalho)]
    for l in linhas:
        out.append("| " + " | ".join(str(c) for c in l) + " |")
    return "\n".join(out)


def gravar_md(nome, texto):
    os.makedirs(RES, exist_ok=True)
    with open(os.path.join(RES, nome), "w", encoding="utf-8") as f:
        f.write(texto.rstrip() + "\n")


# ---------------------------------------------------------------- descritiva
def descritiva(xs):
    s = pd.Series(xs, dtype=float).dropna()
    return {"n": int(s.size), "media": s.mean(), "mediana": s.median(),
            "dp": s.std(ddof=1) if s.size > 1 else float("nan"), "min": s.min(), "max": s.max()}


def cagr(v0, v1, anos):
    if v0 is None or v1 is None or v0 <= 0 or v1 <= 0 or anos <= 0:
        return None
    return (v1 / v0) ** (1.0 / anos) - 1.0


# ---------------------------------------------------------------- distribuições
def p_t_bicaudal(t, gl):
    """p-valor bicaudal da distribuição t de Student."""
    if gl <= 0 or t != t:
        return float("nan")
    return float(2.0 * stats.t.sf(abs(t), gl))


def t_critico(gl, alfa=0.05):
    return float(stats.t.ppf(1 - alfa / 2, gl))


def p_f(F, gl1, gl2):
    if F <= 0:
        return 1.0
    return float(stats.f.sf(F, gl1, gl2))


# ---------------------------------------------------------------- correlação
def pearson(x, y):
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    n = x.size
    dx, dy = x - x.mean(), y - y.mean()
    r = float((dx * dy).sum() / math.sqrt((dx * dx).sum() * (dy * dy).sum()))
    r = max(min(r, 1.0), -1.0)
    if abs(r) >= 1:
        p = 0.0
    else:
        p = p_t_bicaudal(r * math.sqrt((n - 2) / (1 - r * r)), n - 2)
    return r, p, n


def postos(x):
    """Postos médios em caso de empate (igual a scipy.stats.rankdata, método 'average')."""
    return stats.rankdata(np.asarray(x, dtype=float), method="average")


def spearman(x, y, exato=False):
    """rho de Spearman; p por aproximação t ou, se exato e n<=9, por permutação completa (vetorizada)."""
    rx, ry = postos(x), postos(y)
    rho, p, n = pearson(rx, ry)
    if exato and n <= 9:
        dx = rx - rx.mean()
        P = np.array(list(permutations(ry)), dtype=float)
        dP = P - P.mean(axis=1, keepdims=True)
        r = (dP @ dx) / np.sqrt((dx * dx).sum() * (dP * dP).sum(axis=1))
        p = float(np.mean(np.abs(r) >= abs(rho) - 1e-12))
    return rho, p, n


# ---------------------------------------------------------------- MQO
def _inv_gauss_jordan(M):
    """Inversa por Gauss-Jordan com pivoteamento parcial (mesmo algoritmo do estat.py),
    operando por linhas com numpy."""
    M = np.asarray(M, dtype=float)
    n = M.shape[0]
    A = np.hstack([M, np.eye(n)])
    for c in range(n):
        piv = c + int(np.argmax(np.abs(A[c:, c])))
        A[[c, piv]] = A[[piv, c]]
        pv = A[c, c]
        if abs(pv) < 1e-14:
            raise ValueError("matriz singular")
        A[c] = A[c] / pv
        for r in range(n):
            if r != c and A[r, c] != 0:
                A[r] = A[r] - A[r, c] * A[c]
    return A[:, n:]


def _soma(v):
    """Soma sequencial (mesma ordem de acumulação do sum() do Python)."""
    v = np.asarray(v, dtype=float)
    return float(np.cumsum(v)[-1]) if v.size else 0.0


def mqo(y, X, nomes):
    """MQO com intercepto. y: vetor; X: matriz n x (k-1) sem a coluna de 1."""
    y = np.asarray(y, dtype=float)
    Xc = np.column_stack([np.ones(len(y)), np.asarray(X, dtype=float).reshape(len(y), -1)])
    n, k = Xc.shape
    XtX = np.array([[_soma(Xc[:, a] * Xc[:, b]) for b in range(k)] for a in range(k)])
    Xty = np.array([_soma(Xc[:, a] * y) for a in range(k)])
    inv = _inv_gauss_jordan(XtX)
    beta = np.array([_soma(inv[a] * Xty) for a in range(k)])
    yhat = np.array([_soma(beta * Xc[i]) for i in range(n)])
    res = y - yhat
    sse = _soma(res * res)
    sst = float(((y - y.mean()) ** 2).sum())
    gl = n - k
    s2 = sse / gl
    ep = np.sqrt(s2 * np.diag(inv))
    tc = t_critico(gl)
    tt = beta / ep
    coefs = pd.DataFrame({"var": ["intercepto"] + list(nomes), "b": beta, "ep": ep, "t": tt,
                          "p": [p_t_bicaudal(float(v), gl) for v in tt],
                          "ic_inf": beta - tc * ep, "ic_sup": beta + tc * ep})
    r2 = 1 - sse / sst
    r2a = 1 - (1 - r2) * (n - 1) / gl
    F = ((sst - sse) / (k - 1)) / s2 if k > 1 else float("nan")
    # diagnóstico de resíduos: Jarque-Bera (qui-quadrado com 2 gl) e Durbin-Watson
    m2, m3, m4 = (np.mean(res ** j) for j in (2, 3, 4))
    S, K = m3 / m2 ** 1.5, m4 / m2 ** 2
    jb = float(n / 6.0 * (S * S + (K - 3) ** 2 / 4.0))
    dw = float(np.sum(np.diff(res) ** 2) / sse)
    return {"n": n, "k": k, "gl": gl, "coefs": [{kk: (float(v) if kk != "var" else v) for kk, v in r.items()}
                                                for r in coefs.to_dict("records")],
            "r2": r2, "r2a": r2a, "F": F, "pF": p_f(F, k - 1, gl) if k > 1 else float("nan"),
            "s": math.sqrt(s2), "jb": jb, "p_jb": float(stats.chi2.sf(jb, 2)), "dw": dw,
            "res": res, "yhat": yhat}


# ---------------------------------------------------------------- séries temporais
def tendencia_linear(anos, ys, anos_prev):
    anos = np.asarray(anos, dtype=float)
    n = len(ys)
    tb = anos.mean()
    sxx = float(((anos - tb) ** 2).sum())
    m = mqo(ys, anos.reshape(-1, 1), ["ano"])
    b0, b1 = m["coefs"][0]["b"], m["coefs"][1]["b"]
    tc = t_critico(n - 2)
    a = np.asarray(anos_prev, dtype=float)
    yh = b0 + b1 * a
    se = m["s"] * np.sqrt(1 + 1.0 / n + (a - tb) ** 2 / sxx)
    out = [(int(ai), float(p), float(p - tc * e), float(p + tc * e)) for ai, p, e in zip(anos_prev, yh, se)]
    return out, m


def _holt_grade(ys, A, B):
    """Holt aditivo avaliado simultaneamente em toda a grade (A, B são matrizes de parâmetros)."""
    ys = np.asarray(ys, dtype=float)
    l = np.full(A.shape, ys[0])
    tr = np.full(A.shape, ys[1] - ys[0])
    sse = np.zeros(A.shape)
    for t in range(1, len(ys)):
        e = ys[t] - (l + tr)
        if t >= 2:
            sse = sse + e * e
        ln = A * ys[t] + (1 - A) * (l + tr)
        tr = B * (ln - l) + (1 - B) * tr
        l = ln
    return sse, l, tr


def holt(ys, h):
    """Holt (tendência aditiva). alfa, beta em grade 0,01-0,99 minimizando o EQ um passo à
    frente (primeiro mínimo na ordem alfa, beta). IC 95% pela variância do ETS(A,A,N):
    var_h = s2 * [1 + sum_{j=1}^{h-1} (alfa*(1+beta*j))^2]."""
    g = np.arange(1, 100) / 100
    A, B = np.meshgrid(g, g, indexing="ij")
    sse_g, l_g, tr_g = _holt_grade(ys, A, B)
    i, j = np.unravel_index(int(np.argmin(sse_g)), sse_g.shape)
    a, b = float(g[i]), float(g[j])
    sse, l, tr = float(sse_g[i, j]), float(l_g[i, j]), float(tr_g[i, j])
    m = len(ys) - 2
    gl = max(m - 2, 1)
    s2 = sse / gl
    tc = t_critico(gl)
    out = []
    for k in range(1, h + 1):
        yh = l + k * tr
        var = s2 * (1 + _soma((a * (1 + b * np.arange(1, k))) ** 2))
        se = math.sqrt(var)
        out.append((k, yh, yh - tc * se, yh + tc * se))
    return out, {"alfa": a, "beta": b, "sse": sse, "s": math.sqrt(s2), "gl": gl}


def mae(prev, obs):
    return float(np.mean(np.abs(np.asarray(prev, dtype=float) - np.asarray(obs, dtype=float))))


# ---------------------------------------------------------------- índice
def minmax(valores, inverter=False):
    """valores: pd.Series (índice = país; NaN = ausente). Devolve pd.Series normalizada 0-1."""
    s = pd.Series(valores, dtype=float)
    lo, hi = s.min(), s.max()
    z = (s - lo) / (hi - lo) if hi > lo else s * 0 + 0.5
    return 1 - z if inverter else z
