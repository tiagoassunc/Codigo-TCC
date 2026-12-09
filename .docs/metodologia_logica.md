# Linha lógica das escolhas metodológicas

Este documento explica **por que** cada método estatístico do repositório foi escolhido e quais alternativas foram descartadas. O "o quê" e o "como rodar" estão no [`README.md`](../README.md). Todos os números citados vêm de `resultados_pandas/` e trazem o arquivo de origem entre parênteses.

As citações seguem o formato autor-data da ABNT, e as obras estão nas referências do TCC.

---

## 1. Ponto de partida: a pergunta define o desenho

A pergunta norteadora tem quatro partes, e cada uma exige um tipo de resultado:

| Parte da pergunta | O que exige | Resposta metodológica |
|---|---|---|
| Como **mensurar** a infraestrutura digital nacional? | uma medida comparável entre países | indicadores públicos, mais um índice composto (IISD) |
| Qual a sua **projeção** futura? | extrapolar tendências com incerteza declarada | séries temporais com intervalos de previsão de 95% |
| Quais as suas **consequências**? | ler a posição relativa do Brasil | comparação com a mediana de países pares e regressões contra a renda |
| Como **alterar o curso**? | simular mudanças | cenário contrafactual no índice |

Cada uma das três hipóteses afirma algo sobre a **posição** do Brasil:
- **Hipótese 1:** "possui materiais essenciais";
- **Hipótese 2:** "está vulnerável";
- **Hipótese 3:** "possui mão de obra qualificada".

Afirmar uma posição só faz sentido em comparação com outros países. Por isso o desenho é **quantitativo, descritivo e comparativo** (GIL, 2022), e cada hipótese virou uma dimensão do índice e um conjunto de indicadores na regra de decisão.

## 2. Restrições que moldaram todas as escolhas

1. **Amostra pequena e intencional, com n = 9.** São o Brasil e oito países:
   - as duas potências que disputam a liderança tecnológica e as cadeias de terras raras e semicondutores (Estados Unidos e China);
   - os demais BRICS (Rússia, Índia e África do Sul);
   - o México, como referência latino-americana;
   - duas referências de industrialização digital fora do eixo sino-americano (Coreia do Sul e Alemanha).

   Com n = 9, todo teste tem **pouco poder estatístico** e qualquer país extremo pesa muito. Esse é o fator que mais explica as escolhas abaixo.
2. **Só dados públicos, secundários e rastreáveis:** Banco Mundial (WDI), USGS, IMD, NRI e IBGE. Cada série tem URL e data de acesso em `dados/README.md`. Um indicador sem série pública comparável para os nove países fica fora da análise ou é declarado "não testado", nunca estimado.
3. **Lacunas conhecidas:**
   - pesquisadores no Brasil só até 2014;
   - comércio da Rússia só até 2021;
   - terras raras ausentes para México, Coreia do Sul e Alemanha na tabela do USGS;
   - nenhuma série pública verificável de incidentes cibernéticos.
4. **Somente estatística clássica, sem aprendizado de máquina.** Foi uma decisão de desenho, não só de preferência:
   - com 9 países e séries de cerca de 15 anos, não há observações suficientes para treinar e validar modelos flexíveis sem sobreajuste;
   - o objetivo é **descrever, comparar e explicar** em linguagem acessível, e não prever casos novos. Para isso, coeficientes, medianas e índices com pesos explícitos são interpretáveis, e um modelo opaco não seria.

## 3. Etapa por etapa: método escolhido e motivo

### 00 — Preparação dos dados (`00_preparar_dados.py`)
- **Sem imputação.** Linhas com `value: null` são descartadas. Com n = 9, cada valor imputado seria uma fração relevante da amostra e criaria informação que a fonte não publicou.
- **Último ano disponível em janela fixa.** No índice, usa-se o último valor entre 2019 e 2024, e o ano usado fica registrado. Um ano único para todos eliminaria países inteiros, como a Rússia no comércio, que só vai até 2021. A janela limita a defasagem a cinco anos e deixa a diferença visível nas tabelas.
- **Conferência entre fontes:** os usuários de internet do Brasil em 2024 dão 179,1 milhões com a população do Banco Mundial e 179,6 milhões com a população do IBGE (`h2_resultados.md`).

### 01 — Hipótese 1: materiais e complexidade produtiva (`01_h1_minerais_comercio.py`)
- **Participação nas reservas e na produção mundiais de terras raras.** A participação percentual (USGS, 2026) torna o Brasil comparável com países de tamanhos muito diferentes. As razões produção/reservas (P/R) e reservas/produção (R/P) mostram se a reserva está sendo usada.
  - O Brasil tem 14,7% das reservas e 0,51% da produção, com R/P de 5.500 anos (`h1_resultados.md`).
- **Por que medir também comércio de alta tecnologia e de bens de TIC:**
  - a hipótese não afirma só a **posse** do minério, e sim que ela aproximaria o país da **soberania digital**;
  - essa aproximação depende de **converter** o recurso em capacidade produtiva;
  - por isso entram as exportações de alta tecnologia (% dos manufaturados) e a cobertura das importações de bens de TIC pelas exportações (X/M), com o saldo acumulado: US$ −244,8 bilhões de 2010 a 2024 (`h1_resultados.md`).
- **Spearman entre reservas e produção, nos 11 países com reservas numéricas.** O teste verifica se, em geral, quem tem reserva produz:
  - ρ = 0,763 (p = 0,006), e ρ = 0,682 (p = 0,030) sem a China;
  - o Brasil é o caso que **destoa** desse padrão.
  - Spearman, e não só Pearson, porque a distribuição é dominada pela China. O r = 0,953 de Pearson é fortemente influenciado por ela.

### 02 — Hipótese 2: conectividade, segurança e serviços digitais (`02_h2_conectividade.py`)
- **Descritiva de 2024 e CAGR.** A taxa de crescimento anual composta, CAGR = (V_final/V_inicial)^(1/n) − 1, compara ritmos de crescimento em períodos de tamanhos diferentes.
  - Nos servidores seguros, a CAGR usa 2017–2024 porque a série tem quebra metodológica em 2016–2017 (`h2_resultados.md`).
- **Pearson e Spearman, com teste a 5% (GUJARATI; PORTER, 2011).** Pearson mede relação linear. Spearman usa só a ordem dos valores, então não exige normalidade e resiste melhor a extremos, como os 196.616 servidores seguros por milhão de habitantes dos EUA.
- **MQO de cada indicador contra o log10 do PIB per capita PPC.** É o passo central da Hipótese 2. A pergunta não é "o Brasil tem pouca infraestrutura?", e sim "o Brasil tem **menos do que a sua renda prevê**?".
  - A regressão estima o nível esperado para cada renda, e o resíduo do Brasil responde à pergunta.
  - O Brasil fica **acima** do previsto nos três indicadores:
    - servidores seguros: 6.941 observados contra 4.414 previstos;
    - banda larga: 24,1 contra 21,4;
    - usuários: 84,5% contra 82,0% (`h2_resultados.md`).
  - Por isso o teste **contraria** a leitura de infraestrutura anormalmente frágil, e a Hipótese 2 fica só parcialmente confirmada.
- **Por que log10:**
  - servidores seguros e PIB per capita variam em ordens de grandeza (de 532 a 196.616 servidores por milhão);
  - o log reduz a assimetria e a influência dos extremos;
  - no modelo log–log, o coeficiente de servidores seguros pode ser lido como elasticidade.
- **Componente "ataques" não testado.** Não há série pública verificável de incidentes, então esse componente é **declarado não testado** e nunca é estimado por aproximação.

### 03 — Hipótese 3: capital humano e inovação (`03_h3_capital_humano.py`)
- **Três recortes de MQO, porque nenhum é suficiente sozinho:**
  - **Corte transversal entre os 9 países, com médias de 2015–2023:**
    - alta tecnologia contra P&D: b = 4,630, p = 0,031;
    - log10 de patentes por milhão contra P&D: b = 0,643, p < 0,001, R² = 0,862.
    - Responde se, **entre países**, mais P&D acompanha mais inovação.
  - **Painel empilhado 2010–2023, n = 120:** aproveita mais observações. Como o mesmo país aparece várias vezes, os erros não são independentes (Durbin-Watson = 0,17) e os erros-padrão ficam subestimados. É lido só como **descritivo**, e isso está escrito no resultado.
  - **Série do Brasil 2010–2023:**
    - p = 0,714 e R² = 0,012;
    - o P&D brasileiro quase não varia (média de 1,18% do PIB, DP de 0,05), então falta variação para estimar qualquer efeito (`h3_resultados.md`).
  - Quando os recortes concordam no sentido, a conclusão é mais confiável do que qualquer um deles isolado.
- **Pesquisadores sem imputação.** O último dado do Brasil é de 2014, por isso a comparação é feita em 2014 para todos os países (n = 8, porque a Índia não tem dado nesse ano) e não com o "último ano" de cada um.
- **Diagnóstico dos resíduos (GUJARATI; PORTER, 2011):** Jarque-Bera para normalidade e Durbin-Watson para autocorrelação. Servem para saber quanto se pode confiar nos erros-padrão.
- **Componente "projeto de microcontroladores e processadores" não testado.** Não há série pública de projetistas nem de design houses.

### 04 — Índice composto IISD (`04_indice_composto.py`)

O índice segue o manual de índices compostos da OCDE e do JRC (OECD; JRC, 2008). Ele existe porque a primeira parte da pergunta pede **uma medida** e porque nenhum indicador isolado mede infraestrutura digital. Já existem índices de soberania digital que incluem o Brasil (RODRIGUEZ PITA; PÉREZ MARTÍNEZ; URUEÑA LÓPEZ, 2026; SILVEIRA; XIONG, 2025), mas nenhum deles incorpora a base mineral nem traz projeções para o país. Por isso foi construído um índice próprio.

| Decisão | Escolha | Por quê | Alternativa descartada |
|---|---|---|---|
| Estrutura | 3 dimensões, uma por hipótese, com 11 indicadores | o índice responde às mesmas perguntas das hipóteses; cada dimensão tem leitura própria | lista única de indicadores, sem dimensões (testada na sensibilidade) |
| Assimetria | log10 em servidores seguros e patentes por milhão | sem o log, EUA e Coreia achatariam os demais países perto de zero | sem log (testada na sensibilidade) |
| Normalização | mínimo-máximo: x' = (x − mín)/(máx − mín), escala 0–100 | lê-se direto ("0 = pior da amostra, 100 = melhor") e é uma das opções padrão do manual | z-score: sem limite e sem leitura intuitiva para o público leigo, que é o objetivo do TCC |
| Sentido | só a importação de bens de TIC é invertida: (máx − x)/(máx − mín) | mais importação indica mais dependência | — |
| Pesos | iguais nos indicadores de cada dimensão e entre as dimensões | não há base teórica ou empírica para pesos diferentes, e pesos iguais são os mais transparentes | PCA ou análise fatorial: com 9 países e 11 indicadores, as cargas seriam instáveis e mudariam com um país a mais ou a menos |
| Agregação | média aritmética | simples e interpretável | média geométrica, que reduz a compensação entre indicadores (não testada; ver §5) |
| Dado ausente | indicador omitido para o país; a dimensão usa os disponíveis (análise de casos disponíveis) | o país estar ausente da tabela do USGS **não** significa reserva zero (México, Coreia, Alemanha) | ausente = 0, que foi a especificação inicial e está mantida como variante |
| Localização dos serviços de TIC | dimensão de conectividade, segurança e serviços digitais | medem a capacidade de prestar serviços digitais ao exterior | capital humano e inovação, que foi a especificação inicial e está mantida como variante |

**Robustez: sensibilidade com 18 variantes** (`indice_resultados.md`):
- **Variantes:** tirar cada indicador (11), pesos iguais por indicador, sem log, com pesquisadores, sem a dimensão de materiais e as especificações anteriores.
- **Resultado:** o Brasil fica entre o 5º e o 7º lugar, com moda no 6º.
- **Concordância:** o ρ de Spearman mínimo entre o ranking de uma variante e o da base é 0,917.
- **Indicador que mais pesa:** retirar a importação de bens de TIC leva o Brasil de 31,2 para 25,2 pontos, sem mudar a posição.

**Validação externa** (`indice_resultados.md`):
- **Teste:** Spearman entre as pontuações do IISD e as do IMD 2026 (IMD, 2026) e do NRI 2025 (ESCALONA REYNOSO; LANVIN, 2025).
- **p-valor exato:** com n ≤ 9, a aproximação pela distribuição t é ruim. Calculam-se todas as n! ordenações possíveis (8! = 40.320 com o IMD; 9! = 362.880 com o NRI) e conta-se a proporção que dá |ρ| tão alto quanto o observado.
- **Resultados:** ρ = 0,786 (p = 0,028; n = 8, porque a Rússia não está no IMD) e ρ = 0,783 (p = 0,017; n = 9).
- **Sem a dimensão de materiais**, a correlação sobe para 0,857 e 0,867. É o esperado, porque esses rankings não medem terras raras.

**Contrafactual** (`indice_resultados.md`):
- **Cenário:** só o P&D do Brasil muda e todo o resto fica constante.
- **Resultado:** com 2,0% do PIB, o IISD do Brasil passa de 31,2 para 34,0 (ainda 6º). Cada ponto percentual de P&D vale 3,55 pontos de índice, e o país passaria a Rússia acima de 2,43% do PIB.
- **Por que 2,0%:** está dentro da faixa observada (0,25 a 4,94), então o mínimo e o máximo da normalização não mudam e a simulação é aritmeticamente limpa.

**Índice anual 2010–2020 sem os minerais:**
- **Por que sem os minerais:** os dados de terras raras só existem para 2024–2025.
- **Para que serve:** mostra a trajetória. O Brasil ficou em 6º em todos os anos, de 27,9 para 32,1 pontos.

### 05 — Projeções até 2030 (`05_projecoes.py`)
- **Métodos simples, comparados fora da amostra.** As séries do Brasil têm de 14 a 15 pontos anuais. Com isso, comparam-se três métodos parcimoniosos:
  - **tendência linear:** MQO contra o tempo;
  - **suavização exponencial de Holt** (HOLT, 2004): atualiza nível e tendência dando mais peso aos anos recentes;
  - **tendência linear no logit, ln[p/(1 − p)]:** só nas séries em %, porque **não deixa a projeção passar de 100%**.
- **Validação fora da amostra (HYNDMAN; ATHANASOPOULOS, 2021):**
  - os modelos são ajustados com 2010–2020 e testados em 2021–2024 (2021–2023 no P&D);
  - vence o de menor erro absoluto médio (EAM/MAE). Errar 2 pontos para cima ou para baixo pesa igual, e o resultado fica na unidade do indicador.

| Série | Vencedor | EAM do vencedor | EAM dos demais | Projeção para 2030 (IC 95%) |
|---|---|---|---|---|
| Usuários de internet (% pop.) | logit | 1,651 | linear 5,608; Holt 10,772 | 94,1% (92,3 a 95,5) |
| Banda larga fixa (por 100 hab.) | Holt | 1,378 | linear 2,395 | 33,5 (24,9 a 42,0) |
| P&D (% do PIB) | linear | 0,022 | Holt 0,030 | 1,18% (1,03 a 1,34) |

(`projecoes_resultados.md`, `projecoes_2030.csv`)

- **Holt sem otimizador numérico.** Os parâmetros α e β são escolhidos por busca em grade de 0,01 a 0,99, minimizando o erro quadrático um passo à frente. Assim o resultado é determinístico e não depende de ponto de partida. O intervalo de 95% usa a variância do modelo ETS(A,A,N), que cresce com o horizonte.
- **Por que não ARIMA:**
  - com 11 pontos de treino, identificar ordens (p, d, q) é pouco confiável;
  - Holt já equivale a um modelo de espaço de estados simples;
  - a comparação fora da amostra entre métodos simples é a prática recomendada para séries curtas (HYNDMAN; ATHANASOPOULOS, 2021).
- **Pressuposto declarado:** as projeções supõem a **continuidade da tendência** e não captam rupturas como novas políticas ou choques.

### 06 — Regra de decisão das hipóteses (`06_regra_decisao.py`)
- **Por que uma regra explícita:** sem ela, "confirmada" seria uma opinião. A regra torna o veredito **reprodutível**: outra pessoa, com os mesmos dados, chega ao mesmo resultado.
- **Mediana e não média.** Com n = 9 e extremos, como os servidores seguros dos EUA e da Alemanha, a média seria puxada por um país só, e a mediana não.
- **Desigualdade estrita.** Com n ímpar, empatar com a mediana significa que o Brasil **é** o país do meio, o que não é evidência de estar acima nem abaixo. O ônus da prova fica com a hipótese.
- **Limiares de ⅔ e ⅓:**
  - confirmada com ao menos ⅔ dos indicadores no sentido previsto;
  - parcialmente confirmada entre ⅓ e ⅔;
  - não confirmada abaixo de ⅓.
  - Os terços dividem a escala de forma simétrica e exigem maioria qualificada para confirmar.
- **Travas adicionais:**
  - componente sem indicador é "não testado" e fica fora da contagem;
  - hipótese com componente não testado, ou contrariada por um teste aplicável a 5%, **não** pode ser integralmente confirmada.
- **Sem dupla contagem.** A cobertura de bens de TIC conta só na Hipótese 1. Na Hipótese 2, o consumo é medido pelo número **absoluto** de usuários, porque a hipótese fala em "um dos maiores consumidores", e a proporção da população conectada fica como contexto.
- **Transparência:** a regra foi **formalizada depois da análise exploratória**, o que está nas limitações do TCC (seção 4.5). Para reduzir o risco de ajustá-la ao resultado, ela vem com sensibilidade:
  - com o empate contado como atendido, só a Hipótese 3 muda, de "não confirmada" para "parcialmente confirmada";
  - com a proporção de usuários contada, a Hipótese 2 fica em 4/6 e o veredito não muda (`hipoteses_regra_decisao.md`).

**Vereditos** (`hipoteses_vereditos.csv`):

| Hipótese | Indicadores atendidos | Veredito | Observação |
|---|---|---|---|
| 1 | 1/4 (25%) | não confirmada | só as reservas atendem |
| 2 | 4/5 (80%) | parcialmente confirmada | "ataques" não testado; o teste de renda contraria a fragilidade da infraestrutura |
| 3 | 0/3 (0%) | não confirmada | P&D empata com a mediana; projeto de chips não testado |

## 4. Verificação e reprodutibilidade
- **Implementação independente:** uma segunda versão, só com a biblioteca padrão do Python e não publicada, reproduz as 26 tabelas com diferença relativa máxima de 1,12 × 10⁻¹³.
- **Resultados determinísticos:** `run_all.py` recria `resultados_pandas/` igual ao versionado, porque não há sorteio nem otimizador com ponto inicial aleatório.
- **Precisão numérica:** na tendência linear, o regressor é o ano calendário (2010, 2011…), e a matriz X'X fica mal condicionada (número de condição de cerca de 9 × 10¹¹). A inversão usa Gauss-Jordan com pivoteamento parcial (`estat_pd.py`) para que as duas implementações coincidam na 13ª casa.

## 5. O que os métodos não permitem afirmar
- **Causalidade.** Correlações e MQO observacional mostram associação. Que o P&D "cause" patentes é uma leitura teórica, não um resultado do teste.
- **Generalização além dos 9 países.** A amostra é intencional, não aleatória.
- **Muito poder estatístico.** Com n = 9, um efeito real moderado pode não dar p < 0,05. Por isso a regra de decisão usa posição relativa (mediana) e trata os testes como **trava**, não como critério principal.
- **Pontuação absoluta.** O IISD é **relativo à amostra**: 31,2 é a média das posições normalizadas do Brasil (0 = pior e 100 = melhor dos 9 países em cada indicador), e não uma nota universal. Incluir ou retirar um país muda a escala.
- **Não testado:** compensação entre indicadores (média geométrica) e normalização por z-score.
- **Leitura ambígua:** a importação de bens de TIC pode indicar dependência, mas também integração a cadeias de montagem, como no México e na China. O TCC registra isso como trabalho futuro (seção 6.3).

## 6. Quadro-resumo

| Etapa | Pergunta | Método | Alternativa descartada | Motivo | Resultado |
|---|---|---|---|---|---|
| 00 | Os dados são comparáveis? | último ano em 2019–2024, sem imputação | imputar lacunas | n = 9 não comporta dado inventado | `dados_preparados/` |
| 01 | O Brasil tem o minério e o converte? | participação mundial, P/R, cobertura X/M, Spearman | só reservas | a hipótese depende da conversão | `h1_*.csv`, `h1_resultados.md` |
| 02 | A infraestrutura é frágil para a renda? | descritiva, CAGR, Pearson/Spearman, MQO log–log | comparação bruta de níveis | separar o efeito da renda | `h2_*.csv`, `h2_resultados.md` |
| 03 | P&D se converte em inovação? | MQO em 3 recortes, JB, DW | um único modelo | nenhum recorte basta com n pequeno | `h3_*.csv`, `h3_resultados.md` |
| 04 | Onde o Brasil está, no conjunto? | IISD (OECD; JRC, 2008): log10, min–max, pesos iguais, casos disponíveis | PCA, z-score, ausente = 0 | transparência e estabilidade com n = 9 | `indice_*.csv`, `indice_resultados.md` |
| 04 | O índice é robusto e mede algo real? | 18 variantes; Spearman com p exato contra IMD/NRI | aproximação t | n ≤ 9 | `indice_composto_sensibilidade.csv`, `indice_composto_validacao.csv` |
| 04 | Como alterar o curso? | contrafactual de P&D | — | efeito isolado e aritmeticamente limpo | `indice_contrafactual_pd.csv` |
| 05 | Para onde vai a tendência? | linear, Holt, logit; validação por EAM | ARIMA, redes neurais | séries curtas; parcimônia | `projecoes_*.csv`, `projecoes_resultados.md` |
| 06 | As hipóteses se confirmam? | posição em relação à mediana, limiares de ⅓ e ⅔, travas, sensibilidade | média; julgamento caso a caso | robustez e reprodutibilidade | `hipoteses_*.csv`, `hipoteses_regra_decisao.md` |

## Referências citadas
As referências completas estão no TCC. Aqui aparecem: ESCALONA REYNOSO; LANVIN (2025); GIL (2022); GUJARATI; PORTER (2011); HOLT (2004); HYNDMAN; ATHANASOPOULOS (2021); IMD (2026); OECD; JRC (2008); RODRIGUEZ PITA; PÉREZ MARTÍNEZ; URUEÑA LÓPEZ (2026); SILVEIRA; XIONG (2025); USGS (2026).
