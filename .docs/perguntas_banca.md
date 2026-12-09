# Perguntas prováveis da banca sobre a lógica do projeto, com respostas

Este é um material de preparação para a defesa. Cada pergunta tem:
- uma **resposta curta**, para dizer em voz alta em 20 a 40 segundos;
- os **detalhes**, se a banca pedir, com o arquivo de origem;
- quando houver, um **ponto fraco**, para reconhecer sem contradizer o trabalho.

A justificativa completa de cada método está em [`metodologia_logica.md`](metodologia_logica.md). Os números vêm de `resultados_pandas/`.

---

## A. Desenho da pesquisa e amostra

### 1. Por que esses oito países de comparação?
**Resposta curta:** A amostra é intencional e segue três critérios:
- as duas potências que disputam tecnologia e terras raras: Estados Unidos e China;
- emergentes de grande porte, que são os outros BRICS mais o México, como referência latino-americana;
- duas referências de industrialização digital fora do eixo sino-americano: Coreia do Sul e Alemanha.

Assim o Brasil é comparado tanto com quem lidera quanto com quem está em situação parecida.

**Detalhes:** os critérios estão na seção 4.2 do TCC. O universo é o dos países com dados no WDI do Banco Mundial.

**Ponto fraco:** outra seleção poderia mudar as medianas. A ampliação da amostra está entre os trabalhos futuros (seção 6.3).

### 2. Nove países não é uma amostra pequena demais para estatística?
**Resposta curta:** É pequena, e isso foi considerado em cada escolha:
- uso a mediana, e não a média;
- uso Spearman, que é robusto a extremos;
- nas validações, calculo o p-valor exato por permutação, e não a aproximação;
- uso pesos iguais, e não PCA;
- a regra de decisão se baseia na posição relativa, e não apenas em significância.

O objetivo é descrever e comparar esses nove países, não generalizar para o mundo.

**Detalhes:** com n = 9, um teste a 5% só detecta correlações fortes. Mesmo assim, as associações principais foram significativas, por exemplo:
- servidores seguros contra a renda: p = 0,026 (`h2_resultados.md`);
- patentes contra P&D: p < 0,001 (`h3_resultados.md`);
- IISD contra NRI: p = 0,017 (`indice_resultados.md`).

**Ponto fraco:** o poder dos testes é baixo, e um efeito moderado real pode não aparecer. Isso está na seção 4.5.

### 3. Por que comparar o Brasil com os Estados Unidos e a China, que estão em outro patamar?
**Resposta curta:** Porque a pergunta é sobre **soberania**, que é relativa: depender de alguém significa depender, na prática, dessas duas potências. Sem elas, não seria possível medir a distância do Brasil para a fronteira. E como a regra usa a mediana, os dois extremos não distorcem a comparação.

---

## B. Dados

### 4. Por que usar o "último ano disponível" de cada país, e não o mesmo ano para todos?
**Resposta curta:** Com um ano fixo, eu perderia países inteiros em alguns indicadores. O comércio da Rússia, por exemplo, termina em 2021. Por isso uso o último valor dentro de uma janela fixa, de 2019 a 2024, e registro o ano em todas as tabelas.

**Detalhes:** `indice_resultados.md` mostra o ano de cada valor, como em "9,73 (2021)" para a Rússia.

**Ponto fraco:** valores de anos diferentes não são perfeitamente simultâneos. A janela limita a diferença a cinco anos.

### 5. Por que não imputar os pesquisadores do Brasil depois de 2014?
**Resposta curta:** Num conjunto de nove países, um valor inventado pesa muito. Preferi comparar todos os países no mesmo ano (2014) e deixar a lacuna explícita. A falta de série atualizada é, ela própria, um achado: está na proposta c), "série brasileira precisa ser atualizada".

**Detalhes:** o Brasil tinha 903 pesquisadores por milhão em 2014, contra uma mediana de 2.087; ficou em 6º de 8 (`h3_resultados.md`). No índice, os pesquisadores entram só como variante de sensibilidade, e o Brasil continua em 6º.

### 6. O dado de terras raras é confiável? A reserva brasileira não foi revisada?
**Resposta curta:** É a fonte de referência mundial, o USGS. A revisão de 21 para 11 milhões de toneladas está registrada no trabalho. Mesmo com 11 milhões, o Brasil tem a segunda maior reserva (14,7% do total), e o veredito da Hipótese 1 não depende desse número. O que reprova a hipótese é a **conversão**, ou seja, a produção e a indústria, e não a reserva.

**Detalhes:** `h1_resultados.md` traz as duas edições (MCS 2025 e 2026). O total mundial ">75 milhões de t" é um limite, então 14,7% é a participação máxima.

### 7. Por que não há dados de ataques cibernéticos, se a Hipótese 2 fala em vulnerabilidade?
**Resposta curta:** Não existe série pública, verificável e comparável de incidentes para os nove países. Em vez de improvisar uma medida, declarei esse componente **"não testado"**. Por isso a Hipótese 2 não pode ser integralmente confirmada. A proposta e) pede justamente a publicação dessas séries.

---

## C. Índice composto (IISD)

### 8. Por que construir um índice próprio, se já existem o IMD e o NRI?
**Resposta curta:** Os índices existentes não incluem a base mineral nem trazem projeções para o Brasil, e a primeira hipótese é exatamente sobre terras raras. O IISD acrescenta a dimensão de materiais e complexidade produtiva e liga cada dimensão a uma hipótese. Os índices externos serviram para **validar** o IISD.

### 9. Como saber que o IISD mede algo real?
**Resposta curta:** Pela validação externa. O ranking do IISD tem correlação de Spearman de 0,79 com o IMD 2026 e de 0,78 com o NRI 2025, ambas significativas. Ele concorda com os índices consagrados sem ser uma cópia deles.

**Detalhes:**
- IMD: ρ = 0,786, p = 0,028, n = 8, porque a Rússia não está no IMD;
- NRI: ρ = 0,783, p = 0,017, n = 9;
- o p-valor é exato, por permutação de todas as ordenações (`indice_composto_validacao.csv`).

### 10. Sem a dimensão de materiais, a correlação com o IMD e o NRI sobe. Então por que manter essa dimensão?
**Resposta curta:** Porque é ela que traz a informação nova. Se o IISD fosse idêntico ao IMD, não haveria motivo para construí-lo. A correlação sobe sem os materiais justamente porque o IMD e o NRI não medem terras raras. Ainda assim, com essa dimensão, a correlação continua alta (0,79), o que mostra coerência e informação adicional.

**Detalhes:** sem os materiais, ρ = 0,857 com o IMD e 0,867 com o NRI, e o Brasil continua em 6º (`indice_resultados.md`).

### 11. Por que normalização mínimo-máximo, e não z-score?
**Resposta curta:** O mínimo-máximo dá uma escala de 0 a 100 de leitura imediata, em que 0 é o pior e 100 o melhor da amostra, e isso atende ao objetivo de linguagem acessível. É uma das opções padrão do manual da OCDE e do JRC (OECD; JRC, 2008). O ponto fraco dele é a sensibilidade a extremos, e por isso apliquei log10 aos indicadores muito assimétricos.

**Ponto fraco:** o z-score não foi testado na sensibilidade, e é uma extensão possível.

### 12. Por que pesos iguais? Por que não usar PCA ou análise fatorial?
**Resposta curta:** Não há base teórica para dar mais peso a uma dimensão do que a outra, e pesos iguais são a opção mais transparente. Com 9 países e 11 indicadores, uma PCA teria cargas instáveis, que mudariam com um país a mais ou a menos. E a sensibilidade mostra que pesar por indicador, em vez de por dimensão, não muda a posição do Brasil.

**Detalhes:** a variante "pesos iguais por indicador" mantém o Brasil em 6º, com 32,5 pontos e ρ = 1,000 com a base (`indice_composto_sensibilidade.csv`).

### 13. Se eu tirar um indicador, o ranking muda?
**Resposta curta:** Muito pouco. Nas 18 variantes, o Brasil ficou entre o 5º e o 7º lugar, na maioria das vezes em 6º. A correlação mínima entre o ranking de uma variante e o da base foi 0,917.

**Detalhes:** a retirada que mais pesa é a da importação de bens de TIC, que leva o Brasil de 31,2 para 25,2 pontos, ainda em 6º. Sem o log10, ele sobe para 5º (`indice_resultados.md`).

### 14. Por que um país ausente da tabela do USGS não recebe zero?
**Resposta curta:** Porque estar ausente não é o mesmo que ter zero. México, Coreia do Sul e Alemanha simplesmente não estão listados. Dar zero a eles seria afirmar algo que a fonte não diz. Segui a "análise de casos disponíveis" do manual: o indicador é omitido para esses países e a dimensão usa os demais. A especificação com zero está mantida como variante, e o Brasil continua em 6º, com 31,3 pontos.

### 15. Por que a importação de bens de TIC é invertida? Importar não pode ser sinal de integração produtiva?
**Resposta curta:** Inverti porque, na leitura de soberania, mais importação significa mais dependência. Reconheço que a leitura é ambígua: México e China importam muito porque montam e reexportam. Registrei isso como limitação e trabalho futuro, e a sensibilidade sem esse indicador mantém o Brasil em 6º.

---

## D. Correlação e regressão

### 16. Por que MQO?
**Resposta curta:** As perguntas são do tipo "quanto Y acompanha X", por exemplo quanto as patentes acompanham o P&D. O MQO responde isso com coeficientes interpretáveis, erro-padrão e intervalo de confiança. Também verifiquei os pressupostos: Jarque-Bera para a normalidade dos resíduos e Durbin-Watson para a autocorrelação (GUJARATI; PORTER, 2011).

### 17. Por que regredir a infraestrutura contra o PIB per capita?
**Resposta curta:** Para separar o efeito da renda. Países ricos têm mais infraestrutura, e isso não diz nada de específico sobre o Brasil. A pergunta certa é se o Brasil tem **menos do que a sua renda prevê**. O resíduo da regressão responde, e mostrou o Brasil **acima** do previsto nos três indicadores.

**Detalhes:**
- servidores seguros: 6.941 observados contra 4.414 previstos;
- banda larga fixa: 24,1 contra 21,4;
- usuários: 84,5% contra 82,0% (`h2_resultados.md`).

É por isso que a Hipótese 2 é "parcialmente", e não "integralmente", confirmada.

### 18. Por que usar logaritmo?
**Resposta curta:** Servidores seguros, patentes e PIB variam em ordens de grandeza: os servidores vão de 532 a 196.616 por milhão de habitantes. O log reduz a assimetria, aproxima a relação de uma reta e impede que um país extremo domine o ajuste. No modelo log–log, o coeficiente vira uma elasticidade.

### 19. Com n = 9, o p-valor tem sentido?
**Resposta curta:** Tem, mas com cautela. O p-valor continua válido como medida de quanto o resultado seria improvável sem relação nenhuma. O problema do n pequeno é deixar de detectar efeitos, não inventá-los. Por isso a regra de decisão usa a posição em relação à mediana como critério principal, e os testes servem de **trava**.

### 20. Correlação não implica causalidade. Como vocês afirmam que o P&D gera inovação?
**Resposta curta:** Não afirmo causalidade. Os resultados mostram **associação**: entre os países, mais P&D acompanha mais patentes (R² = 0,86). A leitura causal vem da literatura, e o trabalho apresenta isso como limitação. O próprio contrafactual é uma conta aritmética no índice, não uma previsão causal.

### 21. Por que a regressão na série brasileira não deu resultado?
**Resposta curta:** Porque o P&D brasileiro praticamente não variou entre 2010 e 2023: média de 1,18% do PIB, com desvio-padrão de 0,05. Sem variação em X, não há como estimar o efeito sobre Y. Esse resultado nulo é coerente com a estagnação que o trabalho aponta (p = 0,714, R² = 0,012; `h3_resultados.md`).

### 22. O painel de 120 observações não tem problema de dependência?
**Resposta curta:** Tem, e isso está declarado. O mesmo país aparece em vários anos, e o Durbin-Watson de 0,17 indica erros correlacionados. Por isso os erros-padrão ficam subestimados e o painel é lido só como descritivo. A conclusão se apoia no corte transversal, e o painel apenas confirma o sentido da relação.

---

## E. Projeções

### 23. Por que tendência linear e Holt, e não ARIMA ou redes neurais?
**Resposta curta:** As séries têm de 14 a 15 pontos anuais, e o treino usa só 11. Com isso:
- o ARIMA não tem dados suficientes para identificar o modelo com segurança;
- uma rede neural sobreajustaria.

A boa prática para séries curtas é comparar métodos simples fora da amostra e ficar com o que erra menos (HYNDMAN; ATHANASOPOULOS, 2021). Foi o que fiz: o método foi escolhido pelo erro, não por preferência.

### 24. Como saber se a projeção é boa?
**Resposta curta:** Ajustei os modelos com 2010–2020, projetei 2021–2024 e comparei com o que de fato aconteceu, pelo erro absoluto médio. Em cada série, ficou o método que errou menos:
- usuários de internet: logit, com erro de 1,65 ponto contra 5,61 da linear e 10,77 do Holt;
- banda larga: Holt;
- P&D: tendência linear.

Todas as projeções vêm com intervalo de 95%.

**Ponto fraco:** as projeções supõem a continuidade da tendência e não captam rupturas, como novas políticas ou choques.

### 25. Por que a transformação logit nos usuários de internet?
**Resposta curta:** Porque a proporção de usuários tem teto de 100%, e uma reta ultrapassaria esse limite: a projeção linear chega a 100% já em 2028. O logit faz a curva desacelerar ao se aproximar do teto, que é o comportamento real de adoção. Por isso foi também o método mais preciso: 94,1% em 2030, com intervalo de 92,3% a 95,5%.

---

## F. Regra de decisão das hipóteses

### 26. Por que a mediana, e não a média?
**Resposta curta:** Porque, com nove países e valores extremos, a média seria puxada por um só país. Os servidores seguros dos Estados Unidos, por exemplo, são 28 vezes os do Brasil. A mediana responde à pergunta "o Brasil está na metade de cima ou de baixo?" sem essa distorção.

### 27. Por que o limiar de dois terços para confirmar?
**Resposta curta:** Exige maioria qualificada para confirmar e divide a escala em três faixas iguais:
- não confirmada, abaixo de ⅓;
- parcialmente confirmada, entre ⅓ e ⅔;
- confirmada, a partir de ⅔.

É uma convenção declarada, e por isso a regra vem com análise de sensibilidade.

### 28. A regra não foi feita sob medida para o resultado?
**Resposta curta:** Ela foi formalizada depois da análise exploratória, e isso está escrito com transparência nas limitações (seção 4.5). Para reduzir esse risco:
- a regra é simples e foi aplicada igualmente às três hipóteses;
- vem com análise de sensibilidade, em que só a Hipótese 3 muda, e só se o empate com a mediana contar como atendido;
- está no código (`06_regra_decisao.py`), então qualquer pessoa pode alterá-la e ver o efeito.

### 29. Por que a Hipótese 2 é só "parcialmente confirmada", se 80% dos indicadores atenderam?
**Resposta curta:** Pela contagem, seria confirmada (4 de 5), mas duas travas impedem a confirmação integral:
- o componente "ataques" não foi testado, por falta de dados;
- a regressão contra a renda contraria a ideia de infraestrutura anormalmente frágil, porque o Brasil está acima do previsto.

O país é exposto pelo volume de consumo, pela dependência de serviços importados e pela concentração dos cabos em Fortaleza, mas não por ter infraestrutura abaixo do esperado.

### 30. Por que o empate do P&D com a mediana não conta a favor da Hipótese 3?
**Resposta curta:** Com nove países, empatar com a mediana significa que o Brasil **é** o país do meio, o que não é evidência de estar acima. A hipótese afirma capacidade, então o ônus da prova fica com ela. Registro também a sensibilidade: com o empate contado, a Hipótese 3 seria parcialmente confirmada (1 de 3).

---

## G. Escopo, reprodutibilidade e propostas

### 31. Num curso de Sistemas de Informação, por que não usar aprendizado de máquina?
**Resposta curta:** Porque o problema não pede isso. O objetivo é descrever, comparar e explicar a posição de nove países com cerca de 15 anos de dados, e não prever casos novos a partir de muitos exemplos. Com tão poucas observações, um modelo de aprendizado de máquina sobreajustaria e perderia a interpretabilidade, que é essencial num trabalho voltado a políticas públicas e a um público leigo. A contribuição de Sistemas de Informação está em outro lugar: num pipeline de dados reprodutível, com coleta por API, tratamento, verificação independente e publicação do código.

### 32. Os resultados são reprodutíveis?
**Resposta curta:** Sim:
- o código e os dados estão públicos no GitHub;
- um comando (`run_all.py`) recria todas as tabelas;
- uma segunda implementação, independente e escrita só com a biblioteca padrão do Python, reproduziu as 26 tabelas com diferença máxima da ordem de 10⁻¹³.

### 33. Como o contrafactual de P&D sustenta as propostas?
**Resposta curta:** Ele quantifica o efeito de uma única alavanca. Com P&D a 2% do PIB e todo o resto constante, o IISD do Brasil sobe de 31,2 para 34,0, mas o país continua em 6º. Para passar a Rússia, seria preciso mais de 2,43% do PIB. A mensagem é que uma única política não muda a posição, e por isso as propostas pedem ação simultânea em várias dimensões.

**Detalhes:** cada ponto percentual de P&D vale 3,55 pontos de índice. O valor de 2,0% está dentro da faixa observada, então a normalização não muda (`indice_contrafactual_pd.csv`).

### 34. O que fariam com mais tempo ou mais dados?
**Resposta curta:**
- incluir séries de incidentes cibernéticos, de formação em TIC e de projetistas de chips, para testar os componentes hoje não testados;
- ampliar a amostra de países, o que daria testes mais fortes;
- testar outras normalizações e agregações, como z-score e média geométrica;
- reestimar as projeções quando os efeitos da política de minerais críticos e do Brasil Semicon aparecerem nas séries.

---

## Dicas para a defesa
- **Comece pela resposta curta e pare.** Se a banca quiser detalhe, ela pergunta.
- **Para o "ponto fraco", use a fórmula:** "reconheço, está nas limitações, e para mitigar eu fiz X". Nunca negue uma limitação declarada no próprio texto.
- **Números que vale ter de cabeça:**
  - IISD de 31,2, 6º de 9, faixa de 5º a 7º;
  - validação: ρ de 0,79 com o IMD e de 0,78 com o NRI;
  - vereditos: 1/4, 4/5 (parcial) e 0/3;
  - 2030: cerca de 94% conectados, P&D em torno de 1,2%;
  - contrafactual: 34,0.
