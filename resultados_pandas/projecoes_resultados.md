# Projeções para o Brasil (tendência linear e Holt, IC 95%)

## Usuários de internet (% da população)

Validação (treino 2010–2020, teste 2021–2024): MAE linear = 5,608; MAE Holt = 10,772 (alfa = 0.60, beta = 0.82); observações do teste dentro do IC 95%: linear 1/4, Holt 1/4; tendência logit: MAE = 1,651, cobertura 4/4. Melhor: Logit.

| Ano | Observado | Linear | Holt | Logit |
|---|---|---|---|---|
| 2021 | 80,69 | 82,32 | 85,56 | 80,53 |
| 2022 | 80,53 | 86,15 | 90,97 | 83,04 |
| 2023 | 84,15 | 89,98 | 96,39 | 85,28 |
| 2024 | 84,46 | 93,81 | 100,00 | 87,27 |

Ajuste completo 2010–2024 (n = 15): linear b = 3,346 por ano (EP 0,146; R² = 0,976; DW = 0,90); Holt alfa = 0.83, beta = 0.32.

| Ano | Linear | IC95% inf. | IC95% sup. | Holt | IC95% inf. | IC95% sup. | Truncado em 100 | Logit | IC95% inf. | IC95% sup. |
|---|---|---|---|---|---|---|---|---|---|---|
| 2025 | 92,28 | 86,29 | 98,27 | 86,71 | 80,71 | 92,72 | não | 87,84 | 84,87 | 90,29 |
| 2026 | 95,63 | 89,50 | 100,00 | 88,62 | 79,71 | 97,52 | sim | 89,43 | 86,72 | 91,64 |
| 2027 | 98,98 | 92,70 | 100,00 | 90,52 | 78,43 | 100,00 | sim | 90,83 | 88,37 | 92,81 |
| 2028 | 100,00 | 95,88 | 100,00 | 92,42 | 76,88 | 100,00 | sim | 92,06 | 89,83 | 93,84 |
| 2029 | 100,00 | 99,05 | 100,00 | 94,33 | 75,07 | 100,00 | sim | 93,14 | 91,13 | 94,73 |
| 2030 | 100,00 | 100,00 | 100,00 | 96,23 | 73,02 | 100,00 | sim | 94,08 | 92,27 | 95,50 |

## Banda larga fixa (assinaturas por 100 hab.)

Validação (treino 2010–2020, teste 2021–2024): MAE linear = 2,395; MAE Holt = 1,378 (alfa = 0.67, beta = 0.99); observações do teste dentro do IC 95%: linear 0/4, Holt 4/4. Melhor: Holt.

| Ano | Observado | Linear | Holt |
|---|---|---|---|
| 2021 | 19,84 | 18,04 | 18,50 |
| 2022 | 20,95 | 18,96 | 19,80 |
| 2023 | 22,42 | 19,89 | 21,09 |
| 2024 | 24,08 | 20,82 | 22,39 |

Ajuste completo 2010–2024 (n = 15): linear b = 1,123 por ano (EP 0,048; R² = 0,977; DW = 0,47); Holt alfa = 0.99, beta = 0.51.

| Ano | Linear | IC95% inf. | IC95% sup. | Holt | IC95% inf. | IC95% sup. | Truncado em 100 | Logit | IC95% inf. | IC95% sup. |
|---|---|---|---|---|---|---|---|---|---|---|
| 2025 | 23,96 | 22,00 | 25,91 | 25,64 | 24,20 | 27,08 | não | n.d. | n.d. | n.d. |
| 2026 | 25,08 | 23,08 | 27,08 | 27,20 | 24,61 | 29,80 | não | n.d. | n.d. | n.d. |
| 2027 | 26,20 | 24,15 | 28,25 | 28,77 | 24,89 | 32,64 | não | n.d. | n.d. | n.d. |
| 2028 | 27,33 | 25,22 | 29,43 | 30,33 | 25,03 | 35,63 | não | n.d. | n.d. | n.d. |
| 2029 | 28,45 | 26,29 | 30,61 | 31,89 | 25,04 | 38,74 | não | n.d. | n.d. | n.d. |
| 2030 | 29,57 | 27,35 | 31,79 | 33,45 | 24,93 | 41,98 | não | n.d. | n.d. | n.d. |

## P&D (% do PIB)

Validação (treino 2010–2020, teste 2021–2023): MAE linear = 0,022; MAE Holt = 0,030 (alfa = 0.99, beta = 0.06); observações do teste dentro do IC 95%: linear 3/3, Holt 3/3. Melhor: Linear.

| Ano | Observado | Linear | Holt |
|---|---|---|---|
| 2021 | 1,13 | 1,19 | 1,21 |
| 2022 | 1,19 | 1,19 | 1,20 |
| 2023 | 1,19 | 1,20 | 1,19 |

Ajuste completo 2010–2023 (n = 14): linear b = 0,000 por ano (EP 0,004; R² = 0,001; DW = 1,21); Holt alfa = 0.99, beta = 0.04.

| Ano | Linear | IC95% inf. | IC95% sup. | Holt | IC95% inf. | IC95% sup. | Truncado em 100 | Logit | IC95% inf. | IC95% sup. |
|---|---|---|---|---|---|---|---|---|---|---|
| 2024 | 1,18 | 1,05 | 1,32 | 1,18 | 1,03 | 1,34 | não | n.d. | n.d. | n.d. |
| 2025 | 1,18 | 1,05 | 1,32 | 1,17 | 0,95 | 1,39 | não | n.d. | n.d. | n.d. |
| 2026 | 1,18 | 1,04 | 1,32 | 1,16 | 0,89 | 1,43 | não | n.d. | n.d. | n.d. |
| 2027 | 1,18 | 1,04 | 1,33 | 1,15 | 0,83 | 1,47 | não | n.d. | n.d. | n.d. |
| 2028 | 1,18 | 1,03 | 1,33 | 1,14 | 0,77 | 1,51 | não | n.d. | n.d. | n.d. |
| 2029 | 1,18 | 1,03 | 1,34 | 1,13 | 0,72 | 1,54 | não | n.d. | n.d. | n.d. |
| 2030 | 1,18 | 1,03 | 1,34 | 1,12 | 0,67 | 1,57 | não | n.d. | n.d. | n.d. |

Pressuposto: continuidade da tendência observada; não capta rupturas (políticas, choques).
