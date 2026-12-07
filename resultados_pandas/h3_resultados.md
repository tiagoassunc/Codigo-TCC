# H3 – Capital humano, P&D e semicondutores

| País | P&D %PIB 2010 | P&D %PIB últ. (ano) | CAGR P&D | Pesq./mi 2014 | Pesq./mi últ. (ano) | Patentes resid./mi 2024 | CAGR patentes 2010–24 |
|---|---|---|---|---|---|---|---|
| Brasil | 1,16 | 1,19 (2023) | 0,2% | 903 | 903 (2014) | 27,1 | 2,2% |
| China | 1,68 | 2,58 (2023) | 3,3% | 1.102 | 2.107 (2023) | 1.186,7 | 13,2% |
| Estados Unidos | 2,71 | 3,45 (2023) | 1,9% | 3.915 | 4.937 (2022) | 795,0 | 0,6% |
| Índia | 0,79 | 0,65 (2020) | -2,0% | n.d. | 259 (2020) | 43,6 | 15,1% |
| México | 0,47 | 0,25 (2024) | -4,4% | 263 | 438 (2024) | 9,0 | 1,5% |
| Coreia do Sul | 3,18 | 4,94 (2023) | 3,5% | 6.867 | 9.472 (2023) | 3.783,2 | 2,9% |
| Alemanha | 2,68 | 3,15 (2023) | 1,3% | 4.336 | 5.926 (2023) | 480,0 | -1,1% |
| África do Sul | 0,66 | 0,61 (2022) | -0,6% | 428 | 444 (2022) | 5,5 | -5,9% |
| Rússia | 1,13 | 0,94 (2024) | -1,3% | 3.073 | 2.639 (2024) | 149,7 | -2,0% |

Posição do Brasil em P&D %PIB: 5º de 9; mediana 1,19.

Posição do Brasil em pesquisadores/mi 2014: 6º de 8; mediana 2.087,37.

Posição do Brasil em patentes/mi 2024: 7º de 9; mediana 149,66.

Pesquisadores/mi: último dado do Brasil é 2014; comparação feita em 2014 para todos. Índia sem dado em 2014 (n = 8).

## Regressões MQO

- M1 corte transversal, médias 2015–2023: alta tecnologia % manuf. ~ P&D % PIB (n = 9): pd_pct_pib: b = 4,630 (EP 1,718; t = 2,70; p = 0,031; IC95% 0,568 a 8,691); intercepto 9,376; R² = 0,509; R² aj. = 0,439; F p = 0,031; Jarque-Bera p = 0,601; Durbin-Watson = 2,02; Brasil obs. 12,55, prev. 14,85, resíduo -2,30
  Pearson r = 0,714 (p = 0,031); Spearman rho = 0,550 (p = 0,125).
- M2 corte transversal, médias 2015–2023: log10 patentes de residentes/mi ~ P&D % PIB (n = 9): pd_pct_pib: b = 0,643 (EP 0,097; t = 6,60; p = 0,000; IC95% 0,413 a 0,873); intercepto 0,920; R² = 0,862; R² aj. = 0,842; F p = 0,000; Jarque-Bera p = 0,408; Durbin-Watson = 2,08; Brasil obs. 24,2 /mi, prev. 47,9 /mi
- M3 painel empilhado 2010–2023: alta tecnologia % ~ P&D % + log10 PIB pc PPC (n = 120): pd_pct_pib: b = 5,652 (EP 0,678; t = 8,33; p = 0,000; IC95% 4,309 a 6,995); log10_pib_pc: b = -5,808 (EP 2,732; t = -2,13; p = 0,036; IC95% -11,219 a -0,397); intercepto 33,289; R² = 0,460; R² aj. = 0,451; F p = 0,000; Jarque-Bera p = 0,002; Durbin-Watson = 0,17. Observações do mesmo país não são independentes: EP subestimados; ler como descritivo
- M4 série do Brasil 2010–2023: alta tecnologia % ~ P&D % PIB (n = 14): pd_pct_pib: b = 4,582 (EP 12,197; t = 0,38; p = 0,714; IC95% -21,992 a 31,156); intercepto 6,940; R² = 0,012; R² aj. = -0,071; F p = 0,714; Jarque-Bera p = 0,721; Durbin-Watson = 0,43

P&D Brasil 2010–2023: média 1,18, DP 0,05, mín. 1,12, máx. 1,28.

Com n = 9 (M1, M2) o poder é baixo; associação não implica causalidade.
