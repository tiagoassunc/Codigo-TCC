# Regra de decisão das hipóteses (aplicação; rodada 3)

Condição atendida = Brasil estritamente acima (ou abaixo, conforme o sentido) da mediana dos países com dado. Cobertura de bens TIC conta só em H1; usuários (% pop.) é contexto do componente consumo de H2 (não contado).

| Hip. | Componente | Indicador | Condição | n | Brasil | Mediana | Pos. BRA | Atende | Atende (>=) |
|---|---|---|---|---|---|---|---|---|---|
| H1 | posse de materiais | Reservas de terras raras (% mundo) | acima | 6 | 14,67 | 7,13 | 2/6 | sim | sim |
| H1 | posse de materiais | Produção de terras raras (% mundo, 2025e) | acima | 6 | 0,51 | 0,71 | 5/6 | não | não |
| H1 | conversão em capacidade produtiva | Exportações de alta tecnologia (% manuf.) | acima | 9 | 11,11 | 18,57 | 7/9 | não | não |
| H1 | conversão em capacidade produtiva | Cobertura export./import. de bens TIC | acima | 9 | 0,04 | 0,41 | 9/9 | não | não |
| H2 | consumo | Usuários de internet (milhões) | acima | 9 | 179,06 | 135,57 | 4/9 | sim | sim |
| H2 | consumo | Usuários de internet (% pop.) [contexto] | acima | 9 | 84,46 | 92,00 | 6/9 | contexto (não contado) | não |
| H2 | infraestrutura | Banda larga fixa (por 100 hab.) | abaixo | 9 | 24,08 | 27,13 | 6/9 | sim | sim |
| H2 | infraestrutura | Servidores seguros (por mi hab.) | abaixo | 9 | 6.941,17 | 11.902,38 | 6/9 | sim | sim |
| H2 | dependência | Import. de serv. de comunicação/computação (% import. serv.) | acima | 9 | 54,42 | 43,99 | 3/9 | sim | sim |
| H2 | dependência | Serviços TIC (% export. de serviços) | abaixo | 9 | 12,57 | 11,36 | 3/9 | não | não |
| H3 | capital humano e P&D | P&D (% PIB, último ano) | acima | 9 | 1,19 | 1,19 | 5/9 | não | sim |
| H3 | capital humano e P&D | Pesquisadores por mi hab. (2014) | acima | 8 | 903,20 | 2.087,37 | 6/8 | não | não |
| H3 | capital humano e P&D | Patentes de residentes por mi hab. (2024) | acima | 9 | 27,13 | 149,66 | 7/9 | não | não |

## Vereditos

| Hip. | Atendidos | Proporção | Veredito | Por componente | Não testado |
|---|---|---|---|---|---|
| H1 | 1/4 | 25,0% | não confirmada | posse de materiais: 1/2; conversão em capacidade produtiva: 0/2 | — |
| H2 | 4/5 | 80,0% | parcialmente confirmada | consumo: 1/1; infraestrutura: 2/2; dependência: 1/2 | vulnerabilidade a ataques (sem série verificável de incidentes; CERT.br inacessível na coleta) |
| H3 | 0/3 | 0,0% | não confirmada | capital humano e P&D: 0/3 | capacidade de projeto de microcontroladores e processadores (sem série de projetistas/design houses) |

## Sensibilidade da regra

| Variante | Hip. | Atendidos | Proporção | Veredito | Muda? |
|---|---|---|---|---|---|
| base (mediana estrita; H2 sem dupla contagem) | H1 | 1/4 | 25,0% | não confirmada | não |
| base (mediana estrita; H2 sem dupla contagem) | H2 | 4/5 | 80,0% | parcialmente confirmada | não |
| base (mediana estrita; H2 sem dupla contagem) | H3 | 0/3 | 0,0% | não confirmada | não |
| regra fraca (>= / <= mediana; empate atendido) | H1 | 1/4 | 25,0% | não confirmada | não |
| regra fraca (>= / <= mediana; empate atendido) | H2 | 4/5 | 80,0% | parcialmente confirmada | não |
| regra fraca (>= / <= mediana; empate atendido) | H3 | 1/3 | 33,3% | parcialmente confirmada | sim |
| H2 contando usuários (% pop.) em consumo, acima da mediana | H1 | 1/4 | 25,0% | não confirmada | não |
| H2 contando usuários (% pop.) em consumo, acima da mediana | H2 | 4/6 | 66,7% | parcialmente confirmada | não |
| H2 contando usuários (% pop.) em consumo, acima da mediana | H3 | 0/3 | 0,0% | não confirmada | não |
| regra fraca + usuários (% pop.) contado | H1 | 1/4 | 25,0% | não confirmada | não |
| regra fraca + usuários (% pop.) contado | H2 | 4/6 | 66,7% | parcialmente confirmada | não |
| regra fraca + usuários (% pop.) contado | H3 | 1/3 | 33,3% | parcialmente confirmada | sim |

Empates com a mediana: H3 — P&D (% PIB, último ano) (Brasil = 1,1938).

## Testes aplicáveis

- H1: Spearman reservas x produção (11 países com reservas): rho = 0,763, p = 0,006; significativo, e o Brasil destoa (reservas altas, produção residual): não contraria a condição negativa dos indicadores de produção.
- H2: MQO indicador ~ log10 PIB pc (n = 9): log10 servidores seguros/mi: p = 0,026, resíduo do Brasil 0,197; banda larga/100: p = 0,007, resíduo do Brasil 2,640; usuários %: p = 0,001, resíduo do Brasil 2,509. Associações significativas, mas o Brasil fica ACIMA do previsto para sua renda nos três (inclusive nos dois indicadores contados em infraestrutura, banda larga e servidores seguros): o teste contraria a leitura de infraestrutura anormalmente frágil.
- H3: MQO log10 patentes/mi ~ P&D (n = 9): b = 0,643, p = 0,000; o Brasil fica abaixo do previsto (24,2 contra 47,9 patentes/mi): não contraria a condição negativa.
