"""Executa todas as análises (versão pandas, item PD-01) em ordem.
Uso: Codigo/.venv/bin/python -I Codigo/scripts_pandas/run_all.py
Apaga e recria Codigo/resultados_pandas/ para provar a reprodutibilidade (Codigo/resultados/,
gerado pela versão stdlib em Codigo/scripts/, não é tocado). Ao final, roda a comparação
célula a célula com Codigo/resultados/ (comparar_resultados.py); sai com código 1 se houver divergência.
Se Codigo/resultados/ não existir (caso do repositório público), a comparação é pulada."""
import os
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(os.path.dirname(AQUI), "resultados_pandas")
ETAPAS = ["00_preparar_dados.py", "01_h1_minerais_comercio.py", "02_h2_conectividade.py",
          "03_h3_capital_humano.py", "04_indice_composto.py", "05_projecoes.py", "06_regra_decisao.py"]

if os.path.isdir(RES):
    shutil.rmtree(RES)
os.makedirs(RES)
for e in ETAPAS:
    print(f"== {e}", flush=True)
    r = subprocess.run([sys.executable, "-I", os.path.join(AQUI, e)])
    if r.returncode != 0:
        sys.exit(f"falha em {e}")
print("Arquivos gerados:", ", ".join(sorted(f for f in os.listdir(RES) if os.path.isfile(os.path.join(RES, f)))))
if "--sem-comparar" in sys.argv:
    pass
elif not os.path.isdir(os.path.join(os.path.dirname(AQUI), "resultados")):
    print("resultados/ (versão stdlib) ausente: comparação pulada")
else:
    print("== comparar_resultados.py", flush=True)
    r = subprocess.run([sys.executable, "-I", os.path.join(AQUI, "comparar_resultados.py")])
    if r.returncode != 0:
        sys.exit("comparação com Codigo/resultados/ encontrou divergências (ver Codigo/rodada_pd01_comparacao.md)")
