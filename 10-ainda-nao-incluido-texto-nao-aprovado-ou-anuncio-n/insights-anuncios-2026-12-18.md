# Precisão e insights sobre os anúncios – 18/12/2026

> **Correções posteriores (18/12/2026, decisões do Rafael):** (1) os anúncios com "moldável" são **produto diferente** dos protetores bucais; as menções nesta análise de que "moldável / 4 placas" contradiz a decisão do protetor ficam **sem efeito**. O que sobra é só a mistura de SKU (moldável usando DENT). Ver `GLOSSARIO-PRODUTOS.md`. (2) A pergunta 1 ao Rafael (o que o ML33 entrega) está respondida: é o moldável. (3) Os números de ML e de folha do lote 5 (ML13 a ML21) estão sendo reconferidos; usar sempre o número do anúncio (#).

**Status:** análise somente leitura. Nenhum arquivo existente foi editado e nada foi alterado em marketplace. Autor: agente `especialista-marketplace`.

## Resumo (5 linhas)

1. Reconferi 12 achados abrindo as imagens-contato e o cadastro: 7 confirmados, 1 refutado (ML17), 3 confirmados só em parte (ML90, ML35, ML123) e 1 ponto que continua incerto (o ML33 ser "o mesmo produto físico", embora a divergência com a decisão de 18/12 esteja confirmada).
2. A conferência automática errou também em ML17 e ML16: o lote 5 parece ter ficado deslocado em uma folha (168 e 169), e a validação usa numerações de arquivo que diferem do número do ML (ML160/161 são, de fato, ML161/162; "ML162" da tinta é o ML163). Agir sempre pelo número do anúncio (#).
3. O maior ponto de atenção é o protetor bucal: um produto só, com cerca de 34 anúncios nas 4 plataformas, SKUs e preços de catálogo muito diferentes e 6 anúncios de "moldável/4 placas" que contradizem a decisão de 18/12.
4. A mesma falha se repete por causa de clonagem de anúncio e de arte pronta: título de um produto com foto e descrição de outro, e fotos com "garantia de fábrica", "nota fiscal", "0% germes", "antes/depois". Dá para corrigir boa parte só em foto e descrição, sem tocar em título protegido.
5. O que mais trava a priorização é dado que não está nos arquivos: visitas e vendas do Mercado Livre (só 2 de 201 anúncios lidos) e fotos 2 a 9 de 84 dos 114 anúncios Shopee (só a capa foi conferida).

**Lido:** `REGRAS-DO-PROJETO.md`; `validacao-titulo-descricao-fotos-2026-12-18.md` (com anexos); `proposta-correcao-divergencias-2026-12-18.md`; `anuncios-protegidos-visitas-vendas-2026-12-17.md`; `analise-ml-179-anuncios-proposta-2026-12-17.md`; `sem-ficha-revisao-2026-12-17.md`; `envelopes-para-excluir-2026-12-18.md`; `13-pendencias` (001, 002, 003); cadastros B1 e B2; Shopee S37 e S52; `planilha-anuncios-todas-plataformas-2026-12-18.csv`; `004-amazon-ofertas-conhecidas.md`; `conhecimento/regras-marketplaces-2026-12-17.md` (só os pontos citados); imagens-contato 035, 112, 145, 168, 169, 170, 174, 175, 177, 185, 242, 275, 311, 312, 313, 314, 326.

**Não consegui verificar:** fotos 2 a 9 dos anúncios Shopee (as folhas só trazem a capa); texto lido dentro de miniaturas muito pequenas (listas de modelos compatíveis, medidas); motivo de bloqueio dos anúncios inativos do ML (não está nos arquivos); regras oficiais de título/atributos do ML, da Shopee e da Amazon (não confirmadas no projeto); preço real, estoque e visitas (o catálogo é de 14 e 15/12).

---

# Parte 1 – Precisão: reconferência dos achados

Legenda: CONFIRMADO, REFUTADO, INCERTO. "Em parte" quer dizer que a divergência existe, mas é menor ou diferente do que a validação descreveu. A numeração das fotos é a das imagens-contato.

| # | Achado | Veredito | Evidência (folha, foto nº, texto) | Observação / o que fazer |
|---|---|---|---|---|
| 1 | **ML22** `#5798823944947026`: título de alicate curvado mola dupla, fotos de outro produto | **CONFIRMADO** | Folha 174, fotos 1 a 8: cortador de abertura grande (cabo com furo oval) + lixa de vidro + tubo kraft "PALAZIUN"; foto 5 diz "Acompanha capinha protetora - lixa"; foto 8 traz as medidas do tubo e da lixa. Folha 175 (ML23): alicate preto de mola dupla (fotos 2 e 4 "13,5 x 5,8 cm", "Mola dupla"). O ML22 e o ML23 têm o mesmo título ("Alicate Profissional Para Corte De Unhas Curvadas Com Mola D") e vendem produtos diferentes. | Decisão aberta: o ML22 vende o kit (B13) ou o alicate (B12)? Se for o kit, as fotos estão certas e o título é que está errado. Não consigo ver o que vem na caixa (B13 marca o conteúdo como "visto nas fotos, não confirmado"). Título só muda depois de ler visitas e vendas. |
| 2 | **ML17** `#5857581538538258`: "e Lixa" no título, fotos sem lixa | **REFUTADO** (o achado como escrito) | Folha 169, fotos 1 a 6: kit Palaziun com 3 cortadores de unha + lixa ("MANICURE") + estojo metálico verde. A lixa aparece nas fotos 1, 2, 3, 4, 5 e 6; a foto 2 é "Conteúdo da embalagem". O texto do ML 014 liga este mesmo # ao kit B14. | **Nova divergência, diferente da registrada:** o título diz "Alicate Cortador **Desencravador** De Unhas Grossas E Lixa", e as fotos mostram um kit de 3 cortadores de alavanca, sem alicate e sem desencravador. A validação descreveu o ML17 como "só o alicate preto": isso é a folha 170 (ML18). Ver a nota sobre o deslocamento do lote 5 abaixo. |
| 3 | **ML33** `#6979838156992592` (moldável, 4 unidades): é o mesmo produto? | **CONFIRMADO** que difere do produto decidido. **INCERTO** se é o mesmo item físico | Folha 185: fotos 1 e 2 "Kit completo 4 unidades" (4 placas transparentes + estojo **preto**); foto 3 "Brinde estojo higiênico"; foto 4 "Alinhador anti bruxismo – silicone moldável premium, ajuste personalizável… molde em casa com água quente… morda por 15 s"; foto 5 mostra a placa em xícara de água ("antes/depois" do molde); foto 8 "Garantia de qualidade", "Compra garantida pelo Mercado Livre", "Atendimento disponível 24h". O título também diz "Moldável Premium". | Pelas regras de 18/12 (1 peça, transparente, não moldável), nada disso é o produto. Mas o B1 liga o ML33 ao SKU DENT, e a foto não prova qual produto chega ao cliente. **Pergunta ao Rafael:** o que o cliente do ML33 recebeu até hoje? Se a resposta for "1 protetor com estojo", foto e título estão errados; se for "4 placas moldáveis", é outro produto e precisa de cadastro. |
| 4 | **ML160/ML161**: tala de dedo × tala de punho | **CONFIRMADO** (com correção de numeração) | Folha 312 (`#4517126827`, ML161) e folha 313 (`#5283812781`, ML162): todas as fotos mostram tala **de punho com apoio de polegar**, cinza ("Como usar a tala de punho", foto 18 x 5 cm no ML162). A folha 311 (`#7895056138`, ML160, mindinho e anelar) mostra tala preta em dois dedos: está certa. | A validação escreveu "ML160/ML161", mas os anúncios afetados são **ML161 e ML162**. As fotos batem com o SKU POLEGAR (B24); quem diverge é o título "Tala para dedo da mão". O mesmo título existe na Shopee `58255234090` (1 venda, protegida): sinal de que o texto "dedo" vende, mas é o mesmo conjunto de fotos. |
| 5 | **ML162 (tinta capilar)** | **CONFIRMADO** (é o **ML163** `#3899858831189779`) | Folha 314: fotos 2 a 8, pó compacto com espelho e esponja em 7 tons; foto 9 "7 tons… Pó capilar Palaziun 3 g"; fotos 1, 10 e 11 mostram outro pote ("Hair Shadow Powder – Full Hair Instantly"). Título: "Tinta Capilar Palaziun Para Couro Cabeludo". | Produto é pó, não tinta. A foto 9 diz **3 g**, e a pendência 002 diz que o certo é 4 g. Há 3 outros anúncios de pó capilar no ML com status ruim (ver insight 5). |
| 6 | **Amazon pó capilar** (3 g) | **CONFIRMADO** | Folha 326: foto 5 = caixa "BLON HAIR – Maquiagem Capilar Instantânea – Pó Compacto 4 g – Unissex" (outra marca); foto 2 = pote "Hair Shadow Powder"; fotos 1, 3 e 4 = pó compacto em três cores. Título do arquivo: "3 g". | Duas pendências no mesmo anúncio: foto de marca de terceiro e gramagem 3 g contra 4 g. A foto 5 deve sair. O anúncio 327 (castanho, médio, loiro, grisalho) segue sem fotos no arquivo. |
| 7 | **ML25** espuma "genérico" × fotos JBL Quantum | **CONFIRMADO** | Folha 177, fotos 1 a 7: almofadas pretas com "L" e "R" laranja e tiara; foto 4 "Modelos compatíveis: JBL Quantum 100, 200, 300, 400, 600, 800, 810"; foto 6 "Peças de reposição headset Quantum – cor preto". Título: "Almofada Espuma Fone De Ouvido Genérico". | O comprador que lê "genérico" não sabe que serve só para Quantum. Extra: foto 2 "Com nota fiscal e garantia de fábrica" (ver insight 2). |
| 8 | **ML90** espuma Tune600 × fotos de modelos genéricos | **CONFIRMADO em parte / INCERTO no restante** | Folha 242: almofadas redondas de 7 cm (foto 5) em 5 cores (fotos 1, 8, 12); fotos 7 e 11 trazem lista de modelos Sony, Sennheiser e JBL; fotos 3 e 13 "Com nota fiscal e garantia de fábrica". | As fotos são de um anúncio multimarca. A lista é pequena demais: **não consigo dizer** se Tune600, T500 ou T510BT estão nela. O produto pode ser o mesmo da TikTok T1, mas só a lista legível resolve. |
| 9 | **ML35** kit anti-rugas 4 peças × fotos de 3 peças | **CONFIRMADO em parte** | Folha 035: foto 5 "Acompanha **3 peças**" (kit de testa e olhos). Foto 4 é "Modo de uso" na testa, sem número de peças: **não prova** 3 peças. Fotos 1 e 2 mostram "Peito, Testa, Abaixo dos olhos": são 3 formas, e eu não consigo contar se o par de olhos é 1 ou 2 peças. | Uma foto (a 5) contradiz o título. A foto 5 também traz "Ajuda a retardar o aparecimento das rugas" e "Qualidade garantida!". Contar as peças fisicamente (B35 diz 4). |
| 10 | **ML123** pinça com ventosa × estojo de lentes | **CONFIRMADO em parte** | Folha 275, fotos 1 a 8: estojo de lentes com espelho em várias cores; foto 7 "Itens inclusos": espelho, porta-lentes, frasco de soro, pinça e ventosa; foto 5 "Com nota fiscal e garantia de fábrica". Título: "Pinça Com Ventosa Para Lentes De Contato E Espelho". | É o mesmo kit, não outro produto: a divergência é de foco (o título esconde o estojo). Foto 2 "Várias cores para você escolher": confirmar se o comprador escolhe a cor ou se é aleatória (como o estojo do protetor). |
| 11 | **Shopee S37** (`58216337763`, `58221825218`): título × descrição | **CONFIRMADO** (capa) / **INCERTO** (fotos 2 a 9) | Folha 112 (capa): "kit completo" com cortador de abertura grande, lixa de vidro e tubo kraft: bate com a descrição (B13, "1 cortador + 1 lixa + 1 estojo em tubo"). Título: "Alicate Profissional para Corte de Unhas Curvadas com Mola Dupla… Caixa e Lixa". Campos do anúncio: marca **Dvz**, SKU "**sku alicate**". | O produto é o B13 com o título e os campos do B12 (indício de anúncio clonado). Só vi a capa; as outras 8 fotos não foram conferidas. |
| 12 | **Shopee S52** (`58216341058`): "Alinhador/Apneia" × descrição | **CONFIRMADO** (título × descrição); fotos 2 a 7 **INCERTO** | Arquivo S52: título "Anti E Apneia Ronco Protetor Bucal **Alinhador**…"; descrição "Protetor bucal anti ronco e anti bruxismo com estojo" (B1). Folha 145 (capa): protetor transparente + estojo azul, coerente com a descrição. | Com a decisão de 18/12, "Alinhador" e "Apneia" são alegações sem base. A planilha liga este anúncio ao B2 "pelo título", mas o texto é do B1; como B1 = B2, o vínculo deixa de importar, o que importa é tirar as alegações. O anúncio não consta como protegido; conferir vendas no painel antes. |
| C | *Controle:* **ML16** `#6430375324` | **Não divergente** (a correção de 18/12 está certa) | Folha 168, fotos 1 a 8: um cortador Palaziun de abertura grande, solto e em blister azul. | Bate com o B13. |

**Nota sobre o deslocamento do lote 5.** O veredito automático para o ML16 ("kit com 3 cortadores e lixa em estojo verde") descreve as fotos do ML17, e o veredito do ML17 ("só alicate preto") descreve as fotos do ML18. Isso indica que, nesse lote, as folhas 168 e 169 foram lidas deslocadas em uma posição. Sugiro reconferir os ids 165 a 173 (ML13 a ML21) antes de agir. Os outros ids que abri (174, 177, 185) estavam corretos.

**Nota sobre a numeração.** A validação mistura o número do arquivo do banco (`160-ml161-…`) com o número do ML (ML161). Isso produziu "ML160/ML161" para ML161/ML162 e "ML162" para o ML163. Para qualquer ação, usar o número do anúncio (#).

---

# Parte 2 – Insights (os 10 mais valiosos)

Cada insight tem evidência, por que importa, ação sugerida e quem decide. Quando a causa é hipótese, está dito. Dados de preço vêm do catálogo de 14 e 15/12 e precisam ser conferidos no painel.

## 1. O protetor bucal é um produto, mas hoje são cerca de 34 anúncios que competem entre si e se contradizem

- **Evidência.** Planilha `planilha-anuncios-todas-plataformas-2026-12-18.csv`: 8 anúncios no ML, 11 na Shopee, 14 no TikTok, mais o ASIN B0GTGJCQF1 na Amazon. SKUs usados no mesmo produto: DENT, GOODDENT, TOPDENT, "sku", "1", "jw9ufwjonewef", 23494626285 (o B2 está com SKU PENDENTE). Preços de catálogo: de R$ 32,99 (Shopee `23295174606`) a R$ 298,39 (Shopee `58216341084`, ML `#8947084806447630` e TikTok `1738237522525849016`); no meio, R$ 66,98, R$ 83,87 e R$ 238,00 (ML `#8117839280`). O próprio B1 marca o R$ 298,39 do ML como "preço a confirmar".
- **Contradiz a decisão de 18/12:** 6 anúncios de "moldável / 4 placas": ML33 e, na Shopee, `58216337832`, `22795375759`, `58221912675`, `58221867520` (mais `22799872136`, "ajustável"). Cinco desses estão "sem ficha" e quase todos usam o SKU **DENT**: o mesmo SKU de um produto de 1 peça transparente.
- **Por que importa.** O comprador vê o mesmo item com preços de R$ 33 a R$ 298 e promessas diferentes (alinhador, apneia, moldável, 4 placas). Isso gera devolução, reclamação ("não era o que eu vi") e risco de conformidade (alinhamento, apneia). O estoque (ex.: 496 un. na S52) pode estar misturado entre variações que não são o mesmo item.
- **Ação.** Definir, por plataforma, um conjunto-mestre de fotos do protetor transparente de 1 peça (com o estojo mostrado como "cor aleatória") e aplicá-lo nos anúncios que ficarem; revisar os 6 anúncios moldável/4 placas (corrigir, consolidar ou encerrar); padronizar o SKU. Nos anúncios protegidos (Shopee `58255235811`, 8 vendas; TikTok `1738045083038877112`, 9 vendas), mexer só em fotos e descrição.
- **Quem decide.** Rafael: quais anúncios ficam, qual preço vale, e o que o cliente do ML33 recebeu. **Falta:** peso, medidas, EAN e país de origem do B1 e B2 (pendências 003); vendas por anúncio do ML.

## 2. Selos de garantia e "nota fiscal" nas fotos: um problema de arte pronta, não de texto

- **Evidência (vistas por mim nas imagens).** "Com nota fiscal e garantia de fábrica": ML25 (foto 2), ML90 (fotos 3 e 13), ML123 (foto 5). "Qualidade garantida!" e "ajuda a retardar o aparecimento das rugas": ML35 (foto 5). "Garantia de qualidade / Compra garantida pelo Mercado Livre / Atendimento 24h": ML33 (foto 8). "0% germes" e "inox 0% de infecção": ML18 e ML23 (fotos 2 e 6). Na validação: "garantia de 30 dias" e "1 ano" na mesma ficha (ML63), "garantia de 1 ano" (Shopee S8), "satisfação garantida" e nota fiscal/garantia (Shopee S1), "ficou 3 anos mais nova".
- **Causa provável (hipótese, sem prova):** artes compradas ou geradas em série para vários produtos, com o mesmo rodapé de "nota fiscal e garantia de fábrica". Reforça a hipótese a presença de banners de outras lojas ("Holly Shopping") e de "Compre agora na Shopee" em fotos de ML.
- **Por que importa.** As regras do projeto exigem base para garantia e selos. Hoje o texto diz 30 dias (regra do Rafael, ainda sem confirmação do fornecedor) enquanto as fotos dizem 1 ano, "de fábrica" ou "garantida". Duas garantias diferentes no mesmo anúncio são um risco jurídico e de reclamação.
- **Ação.** Decidir uma política única de garantia e de nota fiscal; fazer um checklist de foto (sem selo, banner de outra loja, "antes/depois", "0%", garantia) e passá-lo nos anúncios, começando pelos de maior venda. Corrigir só foto e descrição nos protegidos.
- **Quem decide.** Rafael (qual garantia é real e se emite nota). **Falta:** confirmação de 30 dias com o fornecedor.

## 3. Título clonado com produto trocado: a mesma falha em pelo menos 7 anúncios

- **Evidência.** ML22 (título do ML23, fotos do kit B13); Shopee S37 (título do B12; marca "Dvz"; SKU "sku alicate"; descrição do B13); ML17 (título "Alicate… Desencravador", fotos do kit B14); ML161/ML162 (título "dedo", fotos de punho); ML163 ("tinta", produto é pó); Shopee S52 (título "Alinhador/Apneia", texto de protetor); ML65 (19x25 com SKU 40x50, já em exclusão).
- **Causa provável (hipótese):** o anúncio novo nasce de uma cópia de um anúncio antigo; trocam fotos e descrição, e o título, a marca e o SKU ficam do produto anterior. O SKU "sku alicate" num anúncio de cortador e a marca "Dvz" num produto Palaziun apontam para isso.
- **Por que importa.** Comprador de alicate curvado recebe cortador de abertura grande (devolução) e o anúncio compete com o original. O comprador que busca "cortador de unhas grossas" não encontra o produto certo.
- **Ação.** Para cada caso, o título e o SKU passam a seguir o cadastro B. Nos anúncios sem visitas e sem vendas (Shopee S37 e S52, a confirmar no painel), propor o título do B13 e do B1; no ML, só depois da leitura de visitas e vendas. Regra de trabalho a partir de agora: "título = ficha = foto 1", conferido antes de publicar.
- **Quem decide.** Rafael. **Falta:** vendas do S37 e S52; visitas e vendas dos anúncios ML.

## 4. Anúncios protegidos com risco de conformidade: o maior risco está no TikTok e dá para reduzir só com descrição e foto

- **Evidência.** Em `anuncios-protegidos-visitas-vendas-2026-12-17.md`, 12 anúncios do TikTok têm "Apneia" no título e somam **61 vendas**: fita anti ronco (24 + 10 + 5 + 1 = 40), protetor alinhador "Apneia, Bruxismo, Mal Hálito" (9), protetor "Anti Ronco e Apneia" (3 + 1 + 1), clip nasal (2 + 2 + 1) e mouth tape (2). Outros com vendas e termos de saúde: meias "Tratamento Varizes" e "Antitrombo Trombose" (2 e 6), meia-palmilha "Tratamento… Fascite Plantar Alívio de Dores" (1), "Corrige Falhas… Calvície" (maquiagem capilar, 4 + 1). Na Shopee: `58255233827` ("Estimulador de Colágeno"; a capa traz "Resultados visíveis ao dormir"), `58255234090` (tala com "Fraturas… Gatilho… Imobilizadora").
- **Base de regra.** O conhecimento do projeto traz como **oficial** apenas a política de **anúncios** do TikTok (sem alegação de cura, tratamento ou prevenção; sem alegação médica em cosméticos). As regras de listagem do TikTok Shop, do ML e da Shopee estão **não confirmadas**. Portanto trato como risco, e a decisão é humana.
- **Por que importa.** Esses são os anúncios que mais vendem. Uma retirada pela plataforma custa mais do que corrigir. A fita (B3) e o protetor (B1) já têm FAQ que diz "não trata apneia", que contradiz o título.
- **Ação.** Sem mudar título: (a) deixar a descrição explícita ("não é tratamento de apneia; ajuda a reduzir o ronco de quem respira pela boca"), (b) tirar das fotos e da descrição qualquer eco da promessa (antes/depois, "resultados visíveis ao dormir"), (c) manter o texto de segurança ("não usar com nariz entupido"). Rafael decide se algum título com "Apneia" deve mudar apesar das vendas.
- **Quem decide.** Rafael, com revisão humana de saúde. **Falta:** a regra oficial de listagem do TikTok Shop; as vendas do ML; o que a plataforma já notificou.

## 5. Pó capilar e Lanbena: onde o ML já mostrou sinal de problema

- **Evidência (catálogo 14/12).** Pó capilar no ML: `#393269006354704` "inativo (proibido)", `#4428266801066128` "finalizado pelo ML (categoria incorreta)", `#514579144689811` "inativo para revisar". O ativo `#3899858831189779` (ML163) se chama "Tinta Capilar". Lanbena no ML: `#6429105248` "ativo (com problemas)", `#7378687758` e `#7378687766` pausados, `#7863333732` "inativo para revisar". Também: raspador `#4614613685` pausado ("Melhora Hálito"), luva EPI `#4518133893` "inativo (revisar)", tornozeleira de âmbar `#4584966169841807` "finalizado (categoria incorreta)".
- **Pendências do mesmo produto:** pó capilar com 3 g (Amazon, ML foto 9) e 4 g; marca SEVICH (B23) × Palaziun (anúncios); foto da Blon Hair (Amazon); ML Lanbena com tempo de ação 3 a 5 min contra 15 a 20 min na caixa; Amazon pede aprovação da marca Lanbena.
- **Por que importa.** Não sei o motivo de cada status (não está nos arquivos), mas os padrões se repetem justo nos produtos com marca de terceiro, tempo de ação errado e nome de produto trocado. Publicar mais anúncios desses sem resolver isso tende a repetir o problema (hipótese).
- **Ação.** Ler o motivo de cada aviso no painel antes de mexer; corrigir tempo de ação, gramagem e nome ("pó", não "tinta"); retirar a foto "Blon Hair"; confirmar a marca.
- **Quem decide.** Rafael. **Falta:** os motivos do painel; confirmação de marca.

## 6. Canibalização no próprio ML: pares e grupos de anúncios iguais

- **Evidência.** Em `analise-ml-179-anuncios-proposta-2026-12-17.md`, 17 grupos de títulos idênticos e 7 pares com a mesma foto. Casos mais claros: ML22 e ML23 (mesmo título, produtos diferentes: o único par em que a identidade do produto é diferente); ML145 a ML148 (4 anúncios, título e fotos iguais, raspador de cobre premium); lentes de contato ML35, ML36, ML91 e ML123 (4 anúncios do mesmo kit, e ML35 e ML36 com as mesmas fotos); kits anti-rugas ML82/83, ML84/85, ML86/87, ML75/76; espuma ML88, ML89, ML90.
- **Por que importa.** Dois anúncios iguais dividem visitas e histórico. Pode haver razão legítima (variação, catálogo, frete). A política do ML sobre anúncio duplicado **não foi confirmada** no projeto.
- **Ação.** Separar, grupo a grupo, "variação intencional" de "esquecimento". Para o ML22/ML23, resolver primeiro o insight 3. Para os demais, só decidir depois da leitura de visitas e vendas.
- **Quem decide.** Rafael. **Falta:** visitas e vendas por anúncio.

## 7. Espuma de fone: o produto de maior venda registrado é o que tem a presença mais fraca no ML

- **Evidência.** TikTok `1737561513634006456` (kit Tune600/T500/T510BT/T450): **155 vendas**, a maior do arquivo; fotos conferidas e coerentes (id 151). Shopee: 3 + 1 vendas. No ML, 5 anúncios com o mesmo SKU de ficha (B37): ML25 (título "genérico", fotos Quantum), ML88, ML89, ML90 (fotos multimarca) e ML117; o ML90 repete o título do ML88 e do ML89. A ficha B37 lista 7 modelos (inclui JR300BT) e o título cita 4; marca e SKU do B37 estão PENDENTES.
- **Por que importa.** É onde há prova de demanda (no TikTok) e onde o ML ainda mostra o produto de forma confusa (hipótese: o ML poderia vender mais com o conjunto de fotos do TikTok; não há dado de vendas do ML para confirmar).
- **Ação.** Reusar no ML88/ML89/ML90 o conjunto de fotos do TikTok T1 (mesmo produto, fotos já conferidas), corrigir "genérico" e a lista de modelos, e tirar "nota fiscal e garantia de fábrica". Confirmar a lista de modelos antes de manter "compatível".
- **Quem decide.** Rafael. **Falta:** vendas do ML; lista oficial de compatibilidade; marca do kit.

## 8. Pendências de cadastro que travam outras plataformas

- **Evidência.** Amazon: Lanbena (B21) "aguarda aprovação da marca"; alicate curvo B12 "marca exige aprovação; pulado" (e o B12 é o produto com mais anúncios: 38 vinculados); B22 (adesivo de espinhas) sem número ANVISA; B41 (kit de 20 óculos) sem comprimento do canudo; B23 com 3 g contra 4 g; Tala Smart só em rascunho (peso de 300 g a conferir). Cadastro geral: **349 de 938 anúncios (37%) sem ficha** (ML 55, Shopee 132, TikTok 162); países de origem pendentes em 39 produtos e EAN em 38 (análise ML de 17/12). Fichas conflitantes: ML1 e ML26 (5 óculos) ligados ao kit de 20; ML79 ("Kit 4") ligado a 1 peça.
- **Por que importa.** Sem ficha, não há como checar atributo, medida, EAN nem origem, e a Amazon rejeita ou bloqueia sem marca e registro. O mesmo anúncio fica "pendente" em uma plataforma enquanto vende em outra.
- **Ação.** Ordem sugerida: (1) fichas dos produtos com mais anúncios sem ficha (piscina inflável, 10; torneira curva, 7+; pazinha de gato, 7; luvas antimordida, 7; afiador de faca, 7; lentes de contato, 6, segundo `sem-ficha-revisao-2026-12-17.md`); (2) marca e registro (Lanbena, Palaziun na Amazon, ANVISA do B22); (3) EAN e origem.
- **Quem decide.** Rafael preenche; contador para dados fiscais (a pendência 13 diz que os dados fiscais vieram de sugestão do ChatGPT e não estão confirmados). Não preencher valores sem fonte.

## 9. Os textos que mais prometem estão em títulos, e a "regra de 60 caracteres" esconde parte do problema

- **Evidência.** No catálogo, termos de risco no título (contagem simples por palavra): "apneia" 35 anúncios, "alinha…" 10, "dentes tortos / mau hálito" 6, "trombo / varizes" 10, "fratura" 9, "estimulador / rejuvenesc / elimin / botox" 36, "tratamento / correção" 25, "original" 34, "entrega / frete / envio imediato" 118. Os títulos do ML no relatório vêm cortados em 60 caracteres, e a análise de 17/12 já registra que não dá para avaliar o título completo.
- **Por que importa.** "Frete/entrega imediato" (118 anúncios) é uma promessa de prazo sem base nos dados; "original" também precisa de documento. São correções de texto de baixo esforço, mas só valem para os anúncios sem vendas ou, nos protegidos, na descrição.
- **Ação.** Primeiro exportar os títulos completos do ML. Depois, aplicar a lista T1 a T44 da análise de 17/12 apenas aos anúncios sem visitas e sem vendas, e ajustar descrição e foto nos protegidos.
- **Quem decide.** Rafael (após revisão humana de saúde). **Falta:** títulos completos do ML; confirmação do limite de caracteres no painel.

## 10. Dois dados que faltam bloqueiam a priorização e a confiança nas conferências

- **Evidência.** (a) ML: o relatório de 17/12 só leu visitas e vendas de 2 dos 201 anúncios do ML (`#4661327007`: 77 visitas e 1 venda; `#6429180934`: 3 visitas e 0 vendas). Pela regra, enquanto isso não for lido, **nenhum** título do ML pode ser alterado. (b) Fotos: das 114 entradas Shopee, só 30 (S1 a S10) tiveram todas as fotos conferidas; para as outras 84, só a capa. (c) O lote 5 do ML teve folhas deslocadas (Parte 1).
- **Por que importa.** Sem (a), as decisões de título do ML ficam paradas; sem (b), há anúncios Shopee que parecem "OK" só porque a capa está certa.
- **Ação.** Exportar a lista do ML com visitas e vendas (feito no painel pelo Rafael); gerar folhas com todas as fotos dos anúncios Shopee e reconferir os ids 165 a 173; manter a regra "abrir as imagens antes de agir" para os achados do lote automático.
- **Quem decide.** Rafael (exportação); eu refaço a conferência.

---

## Ordem sugerida por impacto × esforço

| Ordem | Insight | Impacto | Esforço | Dependência |
|---|---|---|---|---|
| 1 | 10. Exportar visitas e vendas do ML | Alto (destrava todos os títulos do ML) | Baixo | Rafael no painel |
| 2 | 2. Política de garantia e checklist de foto | Alto | Baixo a médio | Rafael define garantia |
| 3 | 4. Descrição e fotos dos protegidos (TikTok "Apneia") | Alto | Baixo | Revisão humana de saúde |
| 4 | 3. Títulos clonados (S37, S52 e os do ML após leitura) | Médio a alto | Baixo | Vendas no painel |
| 5 | 1. Consolidar o protetor bucal e padronizar SKU e fotos | Muito alto | Alto | Decisões do Rafael |
| 6 | 7. Espuma de fone no ML com as fotos do TikTok | Médio a alto | Baixo | Lista de compatibilidade |
| 7 | 5. Pó capilar e Lanbena | Médio | Médio | Motivos do painel, marca |
| 8 | 6. Canibalização no ML | Médio | Médio | Visitas e vendas |
| 9 | 9. Limpeza de promessas de prazo e "original" nos títulos | Médio | Médio | Títulos completos do ML |
| 10 | 8. Fichas e marcas nas plataformas | Alto no longo prazo | Alto | Rafael e fornecedor |

## Perguntas abertas para o Rafael

1. O que o cliente do ML33 recebe: 1 protetor transparente com estojo ou 4 placas moldáveis?
2. O ML22 vende o kit (cortador + lixa + tubo) ou o alicate? O que vem na caixa do kit?
3. Garantia: 30 dias vale, e o fornecedor cobre? O produto sai com nota fiscal em todas as vendas?
4. Qual preço vale para o protetor bucal (catálogo de R$ 32,99 a R$ 298,39)?
5. Posso reconferir as folhas do lote 5 (ML13 a ML21) e gerar folhas completas dos anúncios Shopee?

## Histórico

- 18/12/2026: arquivo criado com a reconferência de 12 achados da validação do dia e 10 insights. Nenhum arquivo existente foi editado.
