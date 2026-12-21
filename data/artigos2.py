# Lote 2 de artigos: resumos de matéria (cauda longa), cada um ligado a uma apostila.
ARTIGOS2 = [
dict(slug="anterioridade-tributaria-excecoes-tabela", titulo="Anterioridade tributária: a tabela das exceções que mais cai em concurso",
desc="Anterioridade anual e nonagesimal no art. 150 da CF: quais tributos fogem de cada uma (IR, IPI, II, IE, IOF, contribuições) em uma tabela para revisar rápido.",
data="2026-12-20", produto="receita-federal", tag="Direito Tributário", corpo="""
A Constituição protege o contribuinte de ser surpreendido por aumento de tributo com **duas** regras de espera (art. 150, III, *b* e *c*):

- **Anterioridade anual (do exercício):** o tributo criado ou aumentado não pode ser cobrado no **mesmo ano** da publicação da lei.
- **Anterioridade nonagesimal (noventena):** é preciso esperar **90 dias** da publicação.

As duas valem ao mesmo tempo: conta-se o que terminar **por último**. Uma lei publicada em 30 de dezembro que aumenta um tributo comum só vale a partir do fim de março.

## As exceções

| Tributo | Anual | Noventena |
|---|---|---|
| **Imposto de Importação (II)** | Não se aplica | Não se aplica |
| **Imposto de Exportação (IE)** | Não se aplica | Não se aplica |
| **IOF** | Não se aplica | Não se aplica |
| **Imposto extraordinário de guerra** | Não se aplica | Não se aplica |
| **Empréstimo compulsório de guerra ou calamidade** | Não se aplica | Não se aplica |
| **Imposto de Renda (IR)** | **Aplica-se** | Não se aplica |
| **Base de cálculo do IPVA e do IPTU** | **Aplica-se** | Não se aplica |
| **IPI** | Não se aplica | **Aplica-se** |
| **Contribuições para a seguridade social** | Não se aplica | **Aplica-se** (art. 195, § 6º) |
| **Cide e ICMS sobre combustíveis (restabelecimento)** | Não se aplica | **Aplica-se** |

## Macete

- **IR:** só **anual** (sai da noventena). Por isso o aumento do IR publicado em 31 de dezembro já vale em 1º de janeiro.
- **IPI:** só **noventena** (sai da anual).
- **II, IE e IOF:** nenhuma das duas, porque são impostos **extrafiscais** que o governo usa para regular a economia.

## Pegadinhas

- **Atualização monetária** da base de cálculo não é aumento de tributo e não precisa respeitar a anterioridade.
- A **redução** ou a extinção de tributo pode valer imediatamente: a anterioridade protege contra aumento, e não contra redução.
- **Medida provisória** que institui ou majora imposto só produz efeitos no exercício seguinte se for convertida em lei até o último dia do ano em que foi editada (com exceção dos impostos extrafiscais).
"""),
dict(slug="decadencia-e-prescricao-tributaria-diferenca", titulo="Decadência e prescrição tributária: a diferença explicada com exemplos",
desc="Decadência (prazo para lançar) e prescrição (prazo para cobrar) no CTN: contagem dos 5 anos, art. 150 § 4º, art. 173, interrupção da prescrição e Súmula Vinculante 8.",
data="2026-12-20", produto="receita-federal", tag="Direito Tributário", corpo="""
No Direito Tributário, o Fisco tem **dois prazos de 5 anos**, um depois do outro:

1. **Decadência:** prazo para **constituir** o crédito, ou seja, para **lançar** o tributo.
2. **Prescrição:** prazo para **cobrar judicialmente** o crédito já constituído (execução fiscal).

## Decadência (arts. 150, § 4º, e 173 do CTN)

| Situação | Início da contagem |
|---|---|
| **Regra geral** (art. 173, I) | **1º dia do exercício seguinte** àquele em que o lançamento poderia ter sido efetuado |
| **Lançamento por homologação com pagamento** antecipado, sem dolo, fraude ou simulação (art. 150, § 4º) | **Data do fato gerador** |
| **Anulação do lançamento por vício formal** (art. 173, II) | Data em que se tornar definitiva a decisão que anulou o lançamento |

**Exemplo:** fato gerador em maio de 2021, tributo lançado de ofício (IPTU, por exemplo). O lançamento poderia ser feito em 2021, então o prazo começa em 1º/01/2022 e termina em 31/12/2026.

A decadência, em regra, **não se interrompe nem se suspende**.

## Prescrição (art. 174 do CTN)

- Conta **5 anos** da **constituição definitiva** do crédito.
- **Interrompe-se** (volta a contar do zero) pelo **despacho do juiz que ordenar a citação** em execução fiscal, pelo **protesto** judicial ou extrajudicial, por **ato judicial que constitua o devedor em mora** e por **ato inequívoco de reconhecimento do débito** pelo devedor (como o pedido de parcelamento).

## Duas súmulas que caem sempre

- **Súmula 436 do STJ:** a entrega de **declaração** pelo contribuinte reconhecendo o débito **constitui o crédito**. Se ele declarou e não pagou, não há mais decadência: corre a prescrição.
- **Súmula Vinculante 8:** são inconstitucionais os prazos de **10 anos** da Lei 8.212/1991 para as contribuições previdenciárias. Valem os **5 anos** do CTN, porque prescrição e decadência são matéria de **lei complementar**.

## Resumo para a prova

**Decadência = prazo para lançar. Prescrição = prazo para cobrar.** Ambas extinguem o crédito tributário (art. 156, V).
"""),
dict(slug="responsabilidade-tributaria-ctn-resumo", titulo="Responsabilidade tributária no CTN: sucessores, terceiros e sócios (resumo)",
desc="Resumo da responsabilidade tributária no CTN: arts. 128 a 138, sucessão de imóveis e empresas, art. 133, art. 135, Súmulas 430 e 435 do STJ e denúncia espontânea.",
data="2026-12-20", produto="receita-federal", tag="Direito Tributário", corpo="""
O **contribuinte** tem relação pessoal e direta com o fato gerador. O **responsável** é alguém que, sem ser contribuinte, a **lei** obriga a pagar (art. 121 do CTN). Veja os casos que mais caem.

## Sucessores

| Situação | Quem responde |
|---|---|
| **Compra de imóvel** (art. 130) | O **adquirente**, pelos impostos, taxas e contribuições de melhoria do imóvel, salvo se a escritura tiver **prova de quitação**. Na **arrematação em leilão judicial**, o débito fica no **preço**, e o arrematante recebe o imóvel livre |
| **Herança** (art. 131) | O **espólio** (até a partilha) e os **herdeiros e o meeiro**, até o limite do quinhão ou da meação |
| **Fusão, incorporação, transformação** (art. 132) | A **empresa resultante** |
| **Compra de estabelecimento** (art. 133) | Se o vendedor **para** de atuar: responsabilidade **integral** do comprador. Se o vendedor **continua** ou recomeça em até **6 meses**: responsabilidade **subsidiária** do comprador |

## Terceiros

- **Art. 134:** pais, tutores, curadores, inventariante, tabeliães e sócios em liquidação de sociedade de pessoas respondem quando não for possível cobrar do contribuinte, **apenas com multas moratórias**.
- **Art. 135:** **diretores, gerentes e representantes** respondem **pessoalmente** pelos débitos de atos praticados com **excesso de poderes ou infração de lei, contrato social ou estatuto**.

## As súmulas do STJ

- **Súmula 430:** o **simples inadimplemento** não gera a responsabilidade do sócio-gerente.
- **Súmula 435:** presume-se **dissolvida irregularmente** a empresa que deixa de funcionar no endereço fiscal sem avisar os órgãos, o que permite **redirecionar** a execução ao sócio-gerente.
- **Súmula 554:** na sucessão empresarial, o sucessor responde também pelas **multas**.

## Denúncia espontânea (art. 138)

Se o contribuinte **confessa e paga** o tributo com juros **antes** de qualquer fiscalização, fica livre da **multa**. Mas a **Súmula 360 do STJ** lembra: **não vale** para tributo **declarado e pago com atraso**.
"""),
dict(slug="imunidades-tributarias-resumo-concursos", titulo="Imunidades tributárias: resumo do art. 150, VI, da Constituição",
desc="Imunidade recíproca, templos, partidos, sindicatos, entidades sem fins lucrativos, livros (inclusive e-books) e fonogramas: o que cai nas provas, em resumo.",
data="2026-12-20", produto="receita-federal", tag="Direito Tributário", corpo="""
**Imunidade** é uma regra da **Constituição** que impede o ente de tributar. **Isenção** é uma dispensa dada por **lei**: o tributo existe, mas a lei libera o pagamento. Essa diferença cai muito.

## As imunidades do art. 150, VI

| Imunidade | Alcance |
|---|---|
| **Recíproca** | União, Estados, DF e Municípios não cobram **impostos** uns dos outros. Vale para **autarquias e fundações** públicas e, segundo o STF, para **estatais que prestam serviço público** sem concorrência (como os Correios) |
| **Templos de qualquer culto** | Patrimônio, renda e serviços ligados às finalidades essenciais. Desde a EC 132/2023, inclui as **organizações assistenciais e beneficentes** das entidades religiosas |
| **Partidos políticos e suas fundações, sindicatos de trabalhadores, instituições de educação e de assistência social sem fins lucrativos** | Desde que cumpram os requisitos do art. 14 do CTN: não distribuir lucros, aplicar os recursos no país e manter a escrituração |
| **Livros, jornais, periódicos e o papel para impressão** | Imunidade **objetiva** (ligada ao bem). O STF estendeu aos **livros eletrônicos** e aos aparelhos usados só para lê-los |
| **Fonogramas e videofonogramas musicais** produzidos no Brasil | Com obras de autores brasileiros, exceto a etapa de replicação industrial |

## Pegadinhas que a banca adora

- As imunidades do art. 150, VI, alcançam **só impostos**: **não** alcançam taxas nem contribuições.
- Não dispensam as **obrigações acessórias** (emitir nota, entregar declaração).
- **Sindicato patronal** (de empregadores) **não** tem a imunidade; só o de **trabalhadores**.
- A imunidade das **entidades beneficentes** em relação às **contribuições** de seguridade está em outro artigo (art. 195, § 7º), regulamentado pela **LC 187/2021**.
"""),
dict(slug="lucro-real-presumido-arbitrado-diferencas", titulo="Lucro real, presumido e arbitrado: as diferenças em uma tabela",
desc="Quem é obrigado ao lucro real, percentuais de presunção (8%, 32%), adicional de 10% do IRPJ, trava de 30% dos prejuízos e CSLL: resumo para concursos fiscais.",
data="2026-12-20", produto="receita-federal", tag="Legislação Tributária", corpo="""
O Imposto de Renda da Pessoa Jurídica (IRPJ) e a CSLL podem ser apurados de três formas.

| | **Lucro real** | **Lucro presumido** | **Lucro arbitrado** |
|---|---|---|---|
| **Base** | Lucro contábil **ajustado** por adições, exclusões e compensações | **Percentual da receita bruta**, mais outras receitas | Percentual da receita **acrescido de 20%**, ou outros critérios |
| **Quem usa** | **Obrigatório** para receita acima de **R$ 78 milhões**, bancos e seguradoras, quem tem **lucros do exterior**, quem usa certos **benefícios fiscais**, *factoring* | **Opcional** para quem não é obrigado ao real | Quando a escrituração é imprestável ou não existe |
| **Prejuízo** | Compensável, limitado a **30%** do lucro de cada período | Não há | Não há |

## Alíquotas

- **IRPJ:** **15%** + **adicional de 10%** sobre o que passar de **R$ 20 mil por mês** (R$ 240 mil no ano).
- **CSLL:** **9%** em geral; **15%** para seguradoras e outras financeiras; **20%** para **bancos**.

## Percentuais de presunção do IRPJ (regra geral)

| Atividade | % da receita |
|---|---|
| Revenda de combustíveis | 1,6% |
| Comércio e indústria | 8% |
| Transporte de passageiros | 16% |
| Serviços em geral | 32% |

Na **CSLL**, a presunção é de **12%** para comércio e indústria e **32%** para serviços.

**Exemplo:** comércio com receita de R$ 1 milhão no trimestre → base do IRPJ = 8% = **R$ 80 mil**.

## Outros pontos

- A opção pelo **presumido** é feita com o **pagamento da primeira quota** do ano e vale para o ano todo.
- No lucro real, o resultado de **equivalência patrimonial** não entra: o positivo é **excluído** e o negativo é **adicionado**.
- **Multas punitivas** são **indedutíveis**; os **juros sobre capital próprio** são dedutíveis dentro dos limites.
"""),
dict(slug="simples-nacional-resumo-concursos", titulo="Simples Nacional para concursos: limites, tributos do DAS e fator R",
desc="Resumo da LC 123/2006: MEI, ME e EPP, sublimite de R$ 3,6 milhões, tributos incluídos e excluídos do DAS, fator R, vedações e exclusão do Simples Nacional.",
data="2026-12-20", produto="receita-federal", tag="Legislação Tributária", corpo="""
O **Simples Nacional** (LC 123/2006) é o regime simplificado de tributação para pequenas empresas, com **recolhimento em guia única** (o **DAS**).

## Limites de receita bruta anual

| Porte | Receita |
|---|---|
| **MEI** | até R$ 81 mil |
| **Microempresa (ME)** | até R$ 360 mil |
| **Empresa de pequeno porte (EPP)** | de R$ 360 mil até R$ 4,8 milhões |

Acima de **R$ 3,6 milhões** (sublimite), a empresa paga **ICMS e ISS por fora**, mas continua no Simples para os tributos federais.

## O que está no DAS

**IRPJ, CSLL, PIS, Cofins, IPI, CPP** (contribuição patronal previdenciária, salvo no Anexo IV), **ICMS** e **ISS**.

**Não estão** no DAS: **IOF**, **Imposto de Importação e de Exportação**, **ITR**, IR sobre aplicações financeiras e ganhos de capital, **FGTS** e a contribuição previdenciária do **empregado**, entre outros.

## Alíquota efetiva e fator R

- As alíquotas sobem por **faixa de receita dos últimos 12 meses**, nos **Anexos I a V**. A alíquota efetiva é: **(receita de 12 meses × alíquota nominal − parcela a deduzir) ÷ receita de 12 meses**.
- **Fator R:** em certos serviços, se a **folha de salários** for pelo menos **28%** da receita, a empresa vai para o **Anexo III** (mais barato); se for menor, para o **Anexo V**.

## Opção e exclusão

- A opção é feita **até o último dia útil de janeiro** e vale para o ano inteiro.
- Se a receita passar o limite em **até 20%**, a exclusão vale a partir do ano seguinte; acima disso, é **retroativa**.
- Na exclusão de ofício por **fraude**, a empresa fica fora por **10 anos**; em outras infrações graves, por **3 anos**.
"""),
dict(slug="regimes-aduaneiros-especiais-resumo", titulo="Regimes aduaneiros especiais: resumo de drawback, admissão temporária, Recof e outros",
desc="Trânsito aduaneiro, admissão e exportação temporária, entreposto, drawback, Recof, Repetro, loja franca e ZFM: resumo de Legislação Aduaneira para a Receita Federal.",
data="2026-12-20", produto="receita-federal", tag="Legislação Aduaneira", corpo="""
Os **regimes aduaneiros especiais** permitem que a mercadoria fique sob controle aduaneiro com os tributos **suspensos** (ou isentos), em troca de compromissos do beneficiário, normalmente com **termo de responsabilidade** e **garantia**.

| Regime | Para que serve |
|---|---|
| **Trânsito aduaneiro** | Levar a mercadoria, sob controle, de um ponto a outro do país (do porto a um porto seco, por exemplo) |
| **Admissão temporária** | Bens que entram por prazo certo e voltam ao exterior (feiras, eventos). Se forem usados na **produção ou em serviços**, paga-se **proporcionalmente** ao tempo de permanência |
| **Exportação temporária** | Bens que saem e voltam (conserto, feiras) |
| **Entreposto aduaneiro** | Armazenar mercadoria com suspensão |
| **Drawback** | Incentivo à **exportação**: insumos importados ou comprados no país para produtos **exportados**. Modalidades **suspensão**, **isenção** e **restituição** |
| **Recof** | Entreposto industrial com **controle informatizado**, para industrializar com suspensão |
| **Repetro** | Setor de **petróleo e gás** |
| **Depósito afiançado** | Materiais de **companhias de transporte internacional** |
| **Depósito especial** | **Peças de reposição** de máquinas e veículos estrangeiros |
| **Loja franca** (*duty free*) | Venda a **passageiros em viagem internacional** |
| **Aperfeiçoamento passivo** | Exportar para conserto e voltar pagando só o **valor agregado** |

## Áreas especiais

- **Zona Franca de Manaus:** incentivos garantidos até **2073**; a venda de produtos nacionais para a ZFM equivale a **exportação**.
- **Áreas de Livre Comércio:** cidades de fronteira da Região Norte.
- **Zonas de Processamento de Exportação (ZPE):** distritos industriais com suspensão de tributos.

## Dica

A banca costuma trocar a **finalidade** de um regime pela de outro. Decore a coluna "para que serve" e você acerta a maioria.
"""),
dict(slug="crase-regras-e-pegadinhas-concursos", titulo="Crase em concursos: regras e pegadinhas que mais derrubam candidatos",
desc="Quando usar crase: preposição a + artigo a. Casos proibidos (verbo, masculino, pronomes de tratamento, a pé), facultativos e a regra das horas, com exemplos.",
data="2026-12-20", produto="portugues", tag="Português", corpo="""
A **crase** é a junção da **preposição "a"** com o **artigo feminino "a"** (ou com o "a" inicial de *aquele, aquela, aquilo*). Só há crase quando **as duas coisas** existem ao mesmo tempo.

## O teste rápido

Troque a palavra feminina por uma **masculina**. Se aparecer **"ao"**, há crase.

- Fui **à** escola → Fui **ao** colégio. ✔
- Conheço **a** escola → Conheço **o** colégio. (sem crase)

## Quando NUNCA há crase

- Antes de **verbo**: começou **a** estudar.
- Antes de palavra **masculina**: andar **a** cavalo.
- Antes de **pronomes de tratamento** e da maioria dos pronomes: entreguei **a** você, **a** Vossa Senhoria.
- Em expressões com **palavras repetidas**: cara **a** cara, gota **a** gota.
- Com **"a" no singular antes de palavra no plural**: refiro-me **a** pessoas.
- Antes de **numeral sem artigo**: fica **a** duas quadras.
- Em **"a pé"**, **"a partir de"**, **"a distância"** (quando a distância não é determinada).

## Quando SEMPRE há crase

- **Horas determinadas:** às 14h, à meia-noite.
- **Locuções femininas:** às vezes, à noite, à medida que, à custa de.
- Expressão **"à moda de"**, mesmo subentendida: bife **à** (moda) milanesa.

## Quando é facultativa

- Antes de **nome próprio feminino**: entreguei **a (à)** Maria.
- Antes de **pronome possessivo feminino**: refiro-me **a (à)** sua proposta.
- Depois de **"até"**: fui até **a (à)** praia.

## A pegadinha mais comum

"A reunião foi marcada **para as** 14h" está **certo** (preposição *para* + artigo *as*). "Para **às** 14h" está **errado**, porque já existe uma preposição antes.
"""),
dict(slug="concordancia-verbal-haver-fazer-existir", titulo="Concordância verbal: haver, fazer e existir sem erro",
desc="Haver no sentido de existir é impessoal, fazer indicando tempo também, existir concorda com o sujeito. Veja regras, voz passiva sintética e exemplos de prova.",
data="2026-12-20", produto="portugues", tag="Português", corpo="""
Três verbos aparecem em quase toda prova de Português: **haver**, **fazer** e **existir**.

## Haver (no sentido de existir ou acontecer)

É **impessoal**: fica **sempre no singular**.

- **Havia** muitos candidatos. (e não "haviam")
- **Houve** problemas no sistema.
- **Deve haver** soluções. A impessoalidade passa para o verbo auxiliar: **"devem haver"** está errado.

## Fazer (indicando tempo ou clima)

Também é **impessoal**:

- **Faz** dois anos que estudo. (e não "fazem")
- **Fazia** dias muito quentes.

## Existir

**Não** é impessoal: concorda com o **sujeito**.

- **Existem** várias opções.
- **Existe**, no edital, uma exceção.

**Truque:** troque "haver" por "existir" para descobrir o sujeito, mas lembre-se de que só o "existir" vai para o plural.

## Voz passiva sintética (verbo + se)

O verbo concorda com o sujeito paciente:

- **Vendem-se** casas. (casas são vendidas)
- **Fazem-se** necessárias novas regras.

Mas com **verbo que pede preposição**, o "se" é índice de indeterminação, e o verbo fica no **singular**:

- **Precisa-se** de funcionários.
- **Trata-se** de questões complexas.

## Resumo para a prova

| Verbo | Regra |
|---|---|
| Haver (existir) | Singular sempre |
| Fazer (tempo) | Singular sempre |
| Existir | Concorda com o sujeito |
| Verbo transitivo direto + se | Concorda com o sujeito paciente |
| Verbo com preposição + se | Singular |
"""),
dict(slug="caracteristicas-dos-servicos-servqual-vendas-bb", titulo="Vendas e Negociação no BB: características dos serviços e SERVQUAL",
desc="Intangibilidade, inseparabilidade, variabilidade e perecibilidade, as cinco dimensões da qualidade (SERVQUAL) e a etapa de vendas que mais cai no Banco do Brasil.",
data="2026-12-20", produto="bb", tag="Banco do Brasil", corpo="""
**Vendas e Negociação** vale 15 das 70 questões do concurso de Escriturário do Banco do Brasil. Dois assuntos aparecem quase sempre.

## As quatro características dos serviços

| Característica | Significado | Como a empresa lida |
|---|---|---|
| **Intangibilidade** | Não dá para ver, tocar ou provar antes de comprar | Mostrar **evidências físicas**: ambiente, materiais, marca forte, depoimentos |
| **Inseparabilidade** | É produzido e consumido **ao mesmo tempo**, com quem presta | **Treinar** quem atende |
| **Variabilidade** | A qualidade **muda** conforme quem presta, quando e onde | **Padronizar** processos e medir a satisfação |
| **Perecibilidade** | **Não pode ser estocado** | Gerenciar **demanda e capacidade**: agendamento, canais digitais |

## As cinco dimensões da qualidade (SERVQUAL)

1. **Confiabilidade:** cumprir o que prometeu, certo da primeira vez (a mais importante).
2. **Responsividade:** disposição e **rapidez** para ajudar.
3. **Segurança:** conhecimento e cortesia que transmitem **confiança**.
4. **Empatia:** **atenção individualizada**.
5. **Tangíveis:** aparência de instalações, equipamentos e pessoas.

## As etapas da venda

**Prospecção → pré-abordagem (planejar o contato) → abordagem → sondagem (perguntar e ouvir) → apresentação (ligar características a benefícios) → tratamento de objeções → fechamento → pós-venda.**

- **Cross-selling:** oferecer produto **complementar** (conta + seguro).
- **Up-selling:** oferecer versão **superior** do mesmo produto.
- **Venda casada** (condicionar um produto à compra de outro) é **prática abusiva** pelo Código de Defesa do Consumidor.
"""),
dict(slug="periodo-de-graca-inss-tabela", titulo="Período de graça no INSS: a tabela para não errar na prova",
desc="Por quanto tempo o segurado mantém a qualidade de segurado sem contribuir (art. 15 da Lei 8.213/1991): 12, 24 e 36 meses, facultativo, recluso e quem está em benefício.",
data="2026-12-20", produto="inss", tag="INSS", corpo="""
**Período de graça** é o tempo em que a pessoa **continua segurada** do INSS mesmo **sem contribuir** (art. 15 da Lei 8.213/1991). Durante esse período, ela e seus dependentes mantêm os direitos.

## A tabela

| Situação | Prazo |
|---|---|
| Quem está **recebendo benefício** (exceto auxílio-acidente) | **Sem limite** de prazo |
| Segurado que **deixa de exercer atividade** remunerada ou é suspenso ou licenciado sem remuneração | **12 meses** |
| ... com mais de **120 contribuições** sem perder a qualidade de segurado | + 12 meses (até **24**) |
| ... **desempregado**, com a situação registrada no órgão próprio | + 12 meses (até **36**) |
| Segurado acometido de **doença de segregação compulsória** | 12 meses após cessar a segregação |
| Segurado **retido ou recluso** | 12 meses após o livramento |
| Incorporado às **Forças Armadas** | 3 meses após o licenciamento |
| Segurado **facultativo** | **6 meses** após a última contribuição |

## Quando a qualidade de segurado se perde

No dia seguinte ao do **término do prazo** fixado para recolher a contribuição referente ao mês seguinte ao final do período de graça (na prática, por volta do dia **16 do segundo mês** depois do fim do período).

## Pegadinhas

- O **facultativo** tem só **6 meses**, e não 12.
- Os acréscimos (120 contribuições e desemprego) **somam**: o máximo é **36 meses**.
- O **auxílio-acidente** é a exceção do "sem limite": quem recebe só ele segue as regras normais.
"""),
dict(slug="juros-simples-e-compostos-concursos", titulo="Juros simples e compostos para concursos: fórmulas e exemplos resolvidos",
desc="Fórmulas de juros simples e compostos, taxas equivalentes, desconto comercial e SAC, com exemplos resolvidos no estilo de bancas como Cesgranrio e FGV.",
data="2026-12-20", produto="bb", tag="Matemática Financeira", corpo="""
Matemática Financeira cai em concursos de banco e também em provas fiscais. Estes são os cálculos que mais aparecem.

## Juros simples

- **J = C · i · t** e **M = C · (1 + i · t)**
- Os juros incidem **só sobre o capital inicial**: crescem em linha reta (progressão aritmética).

**Exemplo:** R$ 2.000 a 2% ao mês por 6 meses → J = 2.000 × 0,02 × 6 = **R$ 240**; M = **R$ 2.240**.

## Juros compostos

- **M = C · (1 + i)ᵗ**
- Os juros incidem sobre o **montante acumulado** ("juros sobre juros"): crescem em progressão geométrica.

**Exemplo:** R$ 1.000 a 10% ao mês por 2 meses → M = 1.000 × 1,1² = **R$ 1.210**.

## Taxas equivalentes (compostos)

- **(1 + i₁)ⁿ¹ = (1 + i₂)ⁿ²**
- 1% ao mês em um bimestre: (1,01)² − 1 = **2,01%**, e não 2%.

## Aumentos e descontos sucessivos

Multiplique os fatores: aumento de 20% e depois desconto de 20% → 1,2 × 0,8 = 0,96 → **queda de 4%**.

## Desconto comercial simples

- **D = N · i · t** (N = valor nominal do título).
- Título de R$ 5.000 descontado 3 meses antes, a 2% ao mês → D = **R$ 300**; valor recebido = **R$ 4.700**.

## Sistema de Amortização Constante (SAC)

- **Amortização** igual em todas as parcelas = valor ÷ número de parcelas.
- **Juros** caem a cada mês, então as **parcelas diminuem**.
- R$ 12.000 em 10 parcelas a 1% → amortização de R$ 1.200; 1ª parcela = 1.200 + 120 = **R$ 1.320**.
"""),
dict(slug="lavagem-de-dinheiro-etapas-concursos-bancarios", titulo="Lavagem de dinheiro para concursos de banco: etapas, COAF e Circular 3.978",
desc="Colocação, ocultação e integração, Lei 9.613/1998, COAF, pessoas expostas politicamente, comunicação de operações e guarda de registros: resumo de Conhecimentos Bancários.",
data="2026-12-20", produto="bb", tag="Conhecimentos Bancários", corpo="""
**Lavagem de dinheiro** é dar aparência legal a recursos que vêm de crime. O tema cai em praticamente todo concurso de banco.

## As três etapas

| Etapa | O que acontece | Exemplo |
|---|---|---|
| **1. Colocação** | O dinheiro "sujo" **entra** no sistema. É a fase **mais vulnerável** | Depósitos fracionados em espécie |
| **2. Ocultação** (dissimulação) | **Esconder o rastro** com muitas movimentações | Transferências em sequência, empresas de fachada, paraísos fiscais |
| **3. Integração** | O dinheiro **volta** à economia formal, parecendo legítimo | Investimento em imóveis e empresas |

## Lei 9.613/1998

- Desde 2012, **qualquer infração penal** pode ser crime antecedente.
- Pena: **reclusão de 3 a 10 anos e multa**.
- O **COAF** é a unidade de inteligência financeira do país, hoje vinculado ao **Banco Central**. Recebe as comunicações de operações suspeitas.

## Circular BCB 3.978/2020

- Os bancos devem ter **política de prevenção** aprovada pela alta administração, com **diretor responsável**.
- **Conheça seu cliente:** identificar, qualificar e classificar por risco, incluindo o **beneficiário final** e as **pessoas expostas politicamente (PEP)**.
- **Comunicar ao COAF** as operações suspeitas e as operações em **espécie a partir de R$ 50 mil**.
- **Guardar os registros por 10 anos**.

## A pegadinha

O funcionário **não pode avisar o cliente** de que a operação foi comunicada ao COAF. E quem comunica de **boa-fé** não responde por isso.
"""),
dict(slug="seguridade-social-principios-concursos", titulo="Seguridade social: conceito e princípios constitucionais (resumo)",
desc="Saúde, previdência e assistência social, os princípios do art. 194 da CF (universalidade, seletividade, irredutibilidade, equidade, diversidade da base) e o macete que cai.",
data="2026-12-20", produto="inss", tag="Direito Previdenciário", corpo="""
A **seguridade social** é o conjunto integrado de ações do poder público e da sociedade para garantir os direitos relativos à **saúde**, à **previdência** e à **assistência social** (art. 194 da CF).

## O macete das três áreas

- **Saúde é para todos** (universal, independe de contribuição).
- **Assistência é para quem precisa** (independe de contribuição, para quem dela necessitar).
- **Previdência é para quem paga** (caráter **contributivo** e filiação obrigatória).

## Os princípios do art. 194, parágrafo único

| Princípio | Significado |
|---|---|
| **Universalidade da cobertura e do atendimento** | Proteger todos os riscos sociais e todas as pessoas |
| **Uniformidade e equivalência** dos benefícios entre populações **urbanas e rurais** | Mesmos benefícios e mesmo valor |
| **Seletividade e distributividade** | Escolher os benefícios e quem mais precisa |
| **Irredutibilidade do valor dos benefícios** | Não reduzir o valor nominal (e, na previdência, preservar o valor real) |
| **Equidade na forma de participação no custeio** | Quem pode mais contribui mais |
| **Diversidade da base de financiamento** | Várias fontes de receita, identificadas por área |
| **Caráter democrático e descentralizado da administração** | Gestão **quadripartite**: trabalhadores, empregadores, aposentados e governo |

## Financiamento

A seguridade é financiada por **toda a sociedade**, de forma direta e indireta, com recursos dos orçamentos públicos e das **contribuições sociais** (art. 195): das empresas (sobre folha, receita e lucro), dos trabalhadores, sobre concursos de prognósticos e do importador. As contribuições de seguridade respeitam só a **noventena**.

## Pegadinha

Hoje, quem **arrecada e fiscaliza** as contribuições previdenciárias é a **Receita Federal**, e não o INSS. O INSS **concede e mantém** os benefícios.
"""),
]
