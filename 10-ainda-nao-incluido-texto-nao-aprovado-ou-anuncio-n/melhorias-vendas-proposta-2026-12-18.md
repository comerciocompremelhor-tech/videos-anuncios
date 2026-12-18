# Melhorias para vender mais: proposta priorizada (18/12/2026)

**Status: PROPOSTA.** Nada foi alterado em anúncio, preço, estoque, status ou campanha. Nada foi publicado. Nenhum arquivo oficial foi editado. Este arquivo complementa `melhorias-vendas-2026-12-18.md` (mesma pasta), sem substituí-lo.

## 0. Fontes lidas e limites dos dados

**Lidas:**
- `../12-parte-9-catalogo-completo-de-anuncios-todas-as-pla/planilha-anuncios-todas-plataformas-2026-12-18.csv` (ML: preço, taxa, frete, status e ficha; Shopee 14/12; TikTok 15/12).
- `custos-por-produto-2026-12-18.md` (custo Diorgenes, correspondências [CONFIRMAR]).
- `lista-produtos-unicos-2026-12-18.md` (presença por loja e custo por produto).
- `melhorias-vendas-2026-12-18.md` (contagem de vendas por produto, protegidos, duplicados).
- `anuncios-protegidos-visitas-vendas-2026-12-17.md` (anúncios com venda, ML com 2 leituras).
- `insights-anuncios-2026-12-18.md` (conferência de fotos e títulos).
- `amazon-estado-da-conta-2026-12-18.md`.
- `../11-parte-8-base-de-cadastro-por-produto-para-anunciar/` (fichas B1 e B44, entre outras).
- `../REGRAS-DO-PROJETO.md`, `../BASE-ATENDIMENTO-CLIENTES.md`, `../../conhecimento/regras-marketplaces-2026-12-17.md`.
- Catálogos `../12-.../002-shopee...` (colunas Vendas e Fotos).

**Não consta nos arquivos (não inventado):**
- **Impressões:** nenhum arquivo tem essa coluna. Não é possível medir "anúncio sem venda com impressões". Usei "anúncio ativo sem venda" como aproximação.
- **Visitas e vendas do Mercado Livre:** só 2 anúncios têm leitura (#4661327007: 77 visitas e 1 venda; #6429180934: 3 visitas e 0 vendas). Nenhuma venda do ML está em arquivo.
- **Período das vendas:** a coluna "Vendas" da Shopee (14/12) e do TikTok (15/12) não tem período. "Vendas (30 dias)" não aparece em nenhum arquivo lido. Os bancos 06, 07 e 09 não têm colunas de vendas nem visitas.
- **Taxas da Shopee e do TikTok:** são estimativas de terceiros (Shopee: 20% + R$ 4 por item). Ficam [CONFIRMAR] no Seller Center. Não há cálculo de preço no TikTok, porque a taxa não está confirmada.
- **Taxa e frete do ML:** usei os valores da planilha (painel de 18/12) só onde a coluna tem valor. "Valor recebido" = preço − taxa − frete, conferido em cinco linhas.
- **Custo:** só a tabela Diorgenes. Sem custo: B1, B2, B5, B19, B22, B23, B35, B36, B43. O custo da tala dedos 002 (B44, R$ 15,00) está só na ficha `044-...`, fora do `custos-por-produto`. Os [CONFIRMAR] estão no próprio `custos-por-produto`.

**Conflito com o arquivo anterior:** `melhorias-vendas-2026-12-18.md` (melhoria 1) trata a diferença de preço entre anúncios como erro. A memória do projeto diz que **preço diferente por plataforma é estratégia**. Por isso, esta proposta **não** aponta faixa de preço como problema. Aponta só (a) preço abaixo de custo mais taxas e (b) valores que o próprio cadastro marca como "a confirmar".

---

## 1. Diagnóstico

### 1.1 Onde estão as vendas (Shopee e TikTok; ML sem dado)

Total de vendas registradas: cerca de 356 (Shopee 14/12 + TikTok 15/12). ML: não consta.

| Código | Produto | Vendas | Ativos ML / Shopee / TikTok |
|---|---|---|---|
| B37 | Kit espuma para fone (Tune600, T450 etc.) | 160 (45%) | 4 / 4 / 5 |
| B3 | Fita anti ronco para boca 30 un. | 42 | 3 / 4 / 8 |
| B21 | Máscara removedora de cravos Lanbena | 28 | 6 / 4 / 9 |
| B38 | Colar de âmbar infantil 33 cm | 17 | 1 / 5 / 6 |
| B1 | Protetor bucal (Goodsmile, transparente) | 16 | 6 / 5 / 13 |
| B42 | Luva anti corte | 11 | 1 / 4 / 13 |
| B7 | Raspador de língua premium (formato U) | 10 | 6 / 3 / 19 |
| B2 | Protetor bucal alinhador (DENTEFELIZ) | 9 | 2 / 1 / 1 |
| B12 | Alicate cortador Palaziun | 9 | 5 / 8 / 25 |
| B33 | Meia de compressão 7/8 | 8 | 2 / 3 / 4 |

**Leitura:** a venda está muito concentrada em um produto (B37). Ele tem fotos conferidas no TikTok e fotos multimarca no ML. Tem também a maior cadência registrada.

### 1.2 Anúncios ativos sem venda registrada (muitas ligações, pouca venda)

| Código | Produto | Ativos (ML / Shopee / TikTok) | Vendas |
|---|---|---|---|
| B13 | Cortador de unhas Futurinox | 6 / 5 / 14 (25) | 0 |
| B43 | Bico esguicho de mangueira | 2 / 6 / 10 (18) | 0 |
| B9 | Raspador ayurveda formato U | 2 / 3 / 9 (14) | 0 |
| B15 | Kit alicate + desencravador | 2 / 1 / 11 (14) | 0 |
| B32 | Cortador manual 2 em 1 | 2 / 1 / 5 (8) | 0 |
| B22 | Adesivo para espinhas | 1 / 1 / 5 (7) | 0 |
| B5 | Adesivo nasal (Respire Bem) | 1 / 3 / 3 (7) | 0 |
| B34 | Aplicador de fita durex | 3 / 1 / 2 (6) | 0 |
| B19 | Kit anti-rugas 5 peças | 4 / 2 / 0 (6) | 0 |

**Leitura:** os produtos de cima têm muitos anúncios e nenhuma venda registrada. Os números do TikTok são ligação **por título** (nenhuma ligação por ficha confirmada). Por isso, qualquer consolidação depende de conferir a ligação antes.

### 1.3 Duplicados e repetição

- Grupos com título idêntico no TikTok: 110 grupos e 398 anúncios (fonte: `melhorias-vendas-2026-12-18.md`).
- Maior repetição de ficha: B12 (38 anúncios, 9 vendas). Vários ML com o mesmo título "Alicate Profissional Para Corte De Unhas Curvadas Mola Dupla" (ML22 e ML23 têm mesmo título e produtos diferentes).
- Canibalização no ML: pares com mesma foto ou mesmo título (ML145 a ML148; ML35/ML36; ML82/83; ML84/85; ML86/87; ML88/89/90), a conferir.
- **B2 = B1 (regra do Rafael).** O protetor é um só produto. Há ao menos 34 anúncios de protetor entre ML, Shopee e TikTok (regra de 18/12).

### 1.4 Preço abaixo de custo mais taxas (cálculo já feito no repositório)

**Mercado Livre** (recebido = preço − taxa − frete, da planilha de 18/12):

| Anúncio | Produto | Status | Preço | Recebido | Custo | Situação |
|---|---|---|---|---|---|---|
| #5065485721 | B31 carimbo | ganhando | R$ 41,98 | R$ 24,20 | R$ 24,90 [CONFIRMAR candidato] | **Recebe menos que o custo (−R$ 0,70)** |
| #8150467480 | B34 aplicador durex | ganhando | R$ 22,00 | R$ 5,51 | não consta | **Qualquer custo acima de R$ 5,51 dá prejuízo** |
| #5275416855 | B34 aplicador durex | ativo | R$ 24,24 | R$ 7,48 | não consta | Idem |
| #6429858546 | B1 protetor (DENT) | ativo | R$ 35,99 | R$ 18,72 | não consta | Custo do protetor precisa ser conferido |
| #4661327007 | B21 Lanbena (protegido, 77 visitas, 1 venda) | competindo (perdendo) | R$ 58,26 | R$ 38,32 | R$ 30,90 [CONFIRMAR candidato] | Margem ~R$ 7,42 antes de embalagem e Ads |
| #8174455336 | B37 espuma | ativo | R$ 39,98 | R$ 21,83 | R$ 16,00 [CONFIRMAR candidato] | Margem ~R$ 5,83 |
| #7731533112 e #6430337244 | B18 adesivo testa | sincronizados | R$ 43,82 | R$ 25,61 | R$ 19,00 | Margem ~R$ 6,61 |
| #4517126827 | B24 tala polegar | ativo | R$ 59,99 | R$ 34,74 | R$ 26,00 | Margem ~R$ 8,74 (fotos não batem, ver 2.9) |

**Shopee** (cálculo: taxa 20% + R$ 4 por item; estimativa de terceiros, [CONFIRMAR]):

| Anúncio | Produto | Preço | Recebe (estim.) | Custo | Situação |
|---|---|---|---|---|---|
| 58271840935 (ficha B14) | B14 kit com 3 cortadores e lixa | R$ 49,90 | R$ 35,92 | R$ 39,90 (candidato) ou R$ 16,90 | **Se o custo for R$ 39,90, prejuízo de R$ 3,98.** Custo do B14 não está definido. |
| 58217778668 (ficha B18) | B18 kit anti-rugas testa e olhos | R$ 29,90 | R$ 19,92 | R$ 19,00 | **Margem de R$ 0,92 (3%)**, abaixo da margem de 10% da regra |

**TikTok:** não calculado (taxa não confirmada).

### 1.5 Presença por loja

- **Sem TikTok** (planilha de 15/12): B6, B8, B14, B19, B24, B25, B26, B27, B31, B36.
- **Sem Shopee:** B27 (munhequeira, só ML).
- **Amazon:** conta **"Em risco"** (classificação 198, meta 0; `amazon-estado-da-conta-2026-12-18.md`). Pó capilar encerrado na Amazon. Canguru removido (sem documento de conformidade). Palaziun precisa de carta ou NF. **Antes de qualquer oferta nova, a prioridade na Amazon é conformidade, não venda.**
- **B44 (tala ortopédica ajustável dedos 002):** 3 anúncios na Shopee (R$ 35,00, R$ 35,00 e R$ 45,00), 234 un. cada, 0 vendas, 3 SKUs diferentes. Sem ML e sem TikTok. Ficha existe em `../11-.../044-tala-ortopedica-ajustavel-dedos-002.md`, com muitos pendentes. Produto fora da lista de 43, então depende de decisão do usuário.

### 1.6 Coerência entre título, foto, ficha e quantidade (bloqueia venda e gera devolução)

- **Kit espuma (B37):** ML #8174455336 e outros com título "Genérico" e fotos de JBL Quantum (ML25) ou de várias marcas (ML90). A lista de modelos da ficha (7 modelos) não bate com o título (4 modelos). Marca e SKU pendentes.
- **Tala polegar (B24):** ML #4517126827 e #5283812781 (título "Tala para dedo da mão") têm fotos de tala de **punho** com apoio de polegar.
- **ML #6602044970** ("Animafest Canudo - 5 Unidades Rosa", ganhando) está ligado a B41 (kit de **20** óculos). Quantidade diferente.
- **ML #5857581538538258** (título "Alicate Cortador Desencravador E Lixa") tem fotos do kit de 3 cortadores (B14). Ficha e foto de produtos diferentes.
- **ML #3899858831189779** ("Tinta Capilar Palaziun") tem fotos de pó compacto (B23).
- **ML22 #5798823944947026** (título corrigido em 18/12 para cortador de abertura grande, B13). Falta confirmar o que vem na caixa do kit.
- **Shopee 58271840995** (clip, B4) diz "silicone"; o produto é plástico flexível, 2 tamanhos.
- **Shopee 58271841688** tem texto da tala de mindinho e anelar (B25), mas é tala de anelar e indicador.
- **Lanbena:** texto diz 3 a 5 min de ação; a caixa diz 15 a 20 min (pendência 002).
- **Pó capilar:** 3 g em alguns textos e 4 g no modelo (pendência 002 diz 4 g). Marca SEVICH (cadastro) × Palaziun (anúncios).

### 1.7 Conformidade que trava a venda (sem alegação de cura, garantia só 30 dias, sem "nota fiscal" nem "envio imediato")

- **Garantia e nota fiscal em fotos:** "Com nota fiscal e garantia de fábrica" (ML25 foto 2; ML90 fotos 3 e 13; ML123 foto 5); "Qualidade garantida" (ML35 foto 5); "Garantia de qualidade, compra garantida" (ML33 foto 8); "1 ano" (Shopee S8); "satisfação garantida" (Shopee S1). **Regra: só 30 dias (do fornecedor), fora do título.** Nota fiscal e "de fábrica" não têm base.
- **"Envio imediato", "frete imediato", "entrega imediata"** aparecem em cerca de 118 títulos. A regra do usuário proíbe "envio imediato" e o cadastro proíbe "entrega imediata". **Conflito:** o Rafael só liberou mexer em foto e descrição nos protegidos. Ver decisão 4.
- **Termos de saúde nos títulos** (apneia, bruxismo, trombose, tratamento, rinite, congestão, acne, botox): 91 anúncios ativos (ML 19, Shopee 25, TikTok 47). "Apneia" em título fica fora (decisão do Rafael, 18/12).
- **Promessas de efeito:** "Disposição no dia seguinte" (TikTok 1734424966539478456, 24 vendas), "resultados visíveis ao dormir" (Shopee 58255233827), "estimulador de colágeno natural" (Shopee 58255233827).
- **Marca:** "Goodsmile" fica no texto dos anúncios que estão no ar (regra: manter enquanto no ar). **Não usar em texto novo.** Palaziun: ver Amazon.

---

## 2. Melhorias priorizadas

Ordem: (1) risco de prejuízo imediato, (2) produto que já vende, (3) conformidade que pode derrubar anúncio, (4) limpeza. Para cada uma: alvo, o que mudar, por que (dado), risco, quem decide, e se exige confirmação (regra do CLAUDE.md: preço, título com visitas ou vendas, publicação, status e exclusão exigem confirmação explícita).

### Melhoria 1. Confirmar custo antes de vender mais nos anúncios que podem dar prejuízo
- **Alvo:** ML #5065485721 (B31 carimbo, ganhando, recebe R$ 24,20 contra custo candidato de R$ 24,90); ML #8150467480 (B34 aplicador, ganhando, recebe R$ 5,51) e #5275416855 (B34, recebe R$ 7,48); ML #6429858546 (B1, recebe R$ 18,72).
- **O que mudar:** (a) confirmar o custo do carimbo e do aplicador na tabela Diorgenes ou no fornecedor; (b) se confirmado, o usuário decide o preço mínimo; (c) o preço do protetor (B1) só depois de confirmar o custo.
- **Por que:** vender abaixo do custo dá prejuízo a cada pedido e pode aumentar a venda sem lucro. O anúncio "ganhando" do carimbo já está nessa situação se o custo candidato estiver certo.
- **Risco:** o custo do carimbo é candidato (sem confirmação). O custo do aplicador não está em nenhuma fonte.
- **Quem decide:** usuário (preço) e Rafael (custo).
- **Confirmação:** **sim**. Preço não muda sem confirmação explícita.

### Melhoria 2. Kit espuma para fone (B37): alinhar o ML ao que já vende no TikTok
- **Alvo:** TikTok 1737561513634006456 (155 vendas, maior venda registrada, fotos conferidas, não mexer no título). ML #8174455336, #166780373193619, #4062620616368147, #5862329235654865, #6924968393157649, #4077..., mais os anúncios de título "genérico" (ML25) e multimarca (ML88, ML89, ML90, ML117).
- **O que mudar:** (a) no ML, retirar "Genérico" do título **só depois de ler visitas e vendas** (título com venda não muda); (b) usar nas fotos as que já estão conferidas no TikTok (T1), sem marca de outra loja; (c) na descrição, listar só os modelos confirmados (B37 tem 7 modelos; o título cita 4); (d) tirar "nota fiscal e garantia de fábrica"; (e) SKU e marca ficam PENDENTES até o Rafael confirmar.
- **Por que:** B37 representa 45% das vendas registradas e tem prova de demanda. No ML, o produto aparece "genérico" e com fotos de outras marcas, o que gera dúvida de compatibilidade.
- **Risco:** lista de compatibilidade não confirmada. "Compatível" sem lista confirmada pode gerar devolução.
- **Quem decide:** Rafael (fotos, lista de modelos, SKU e marca).
- **Confirmação:** **sim** para alterar foto, descrição ou título no painel. Para o título no ML, só após leitura de visitas e vendas.

### Melhoria 3. Protetor bucal (B1 e B2): um produto só, conteúdo limpo, moldável fora
- **Alvo:** 34 anúncios de protetor transparente (ML: #6546704231469906, #1891615162789011, #6634305400, #6429858546, #8947084806447630, #8117839280 e outros; Shopee 58255235811 (8 vendas), 58216341084, 58216337735, 22999676213, 23295174606; TikTok 1738045083038877112 (9 vendas) e outros). Mais os 6 anúncios "moldável / 4 placas" (ML #6979838156992592 e Shopee 58216337832, 22795375759, 58221912675, 58221867520, 22799872136), que pertencem a **outro produto** (M1).
- **O que mudar (conjunto-mestre):** (a) mesmo conjunto de fotos do protetor transparente, 1 peça, sem 2 a 4 peças, sem cor azul, sem antes e depois, sem foto de alinhador; (b) estojo mostrado como "cor aleatória" (nenhum texto promete cor); (c) tirar "alinhador", "apneia", "frete imediato", "kit completo" e "anti bruxismo" do título dos anúncios sem venda (T1 e T10 da `melhorias-vendas-2026-12-18.md`, após revisão humana); (d) tirar do ML #6979838156992592 o vínculo com B1 (pertence a M1); (e) confirmar o "R$ 298,39" (ML #8947084806447630, TikTok 1738237522525849016 e Shopee 58216341084), que o próprio cadastro B1 marca como "preço a confirmar".
- **Por que:** B1 + B2 somam 25 vendas. Os anúncios se contradizem (alinhador, apneia, moldável, 4 placas) e o cliente pode receber produto diferente do que viu. Isso gera devolução e reclamação. Regra da base: "Não alinha os dentes e não trata apneia".
- **Risco:** alta. Mudança em 34 anúncios e nos protegidos (8 e 9 vendas) só com foto e descrição.
- **Quem decide:** Rafael (qual anúncio fica, qual preço, o que o cliente do ML33 recebeu até hoje).
- **Confirmação:** **sim**. Título, foto, descrição e preço de anúncio com venda exigem aprovação anúncio por anúncio.

### Melhoria 4. Fita anti ronco para boca (B3): descrição explícita e sem promessa de efeito
- **Alvo:** B3 (42 vendas). Protegidos: TikTok 1734424966539478456 (24), 1734518649221449144 (10), 1736974815038113208 (5), 1736974789092804024 (1); ML #7420885508 (67,67) e #4614563813.
- **O que mudar:** (a) na descrição, dizer que não é tratamento de apneia e que ajuda a reduzir o ronco de quem respira pela boca (texto de segurança: não usar com nariz entupido); (b) tirar "disposição no dia seguinte" e "sono tranquilo" das fotos e descrição; (c) título fica como está. A decisão de tirar "Apneia" do título (mesmo com venda) é do Rafael.
- **Por que:** é o produto com mais vendas depois do B37 e, nos 4 anúncios protegidos, o título tem "Apneia". A descrição precisa ser coerente com o que o produto faz.
- **Risco:** a plataforma pode remover o anúncio. Não há regra oficial confirmada do TikTok para listagem (só política de anúncios). Revisão humana de saúde.
- **Quem decide:** Rafael (título), revisão humana (descrição e fotos).
- **Confirmação:** **sim**.

### Melhoria 5. Lanbena (B21): corrigir texto e revisar preço
- **Alvo:** ML #4661327007 (protegido: 77 visitas e 1 venda); ML #6429105248 ("ativo com problemas"); #5283783687 e #8078596418 (sincronizados, possível duplicado); TikTok 1737695391381620152 (protegido, 28 vendas; é a fonte das 28 vendas registradas do B21).
- **O que mudar:** (a) corrigir o tempo de ação para 15 a 20 min, conforme a caixa, nos textos do ML e da Shopee (descrição, não título); (b) ler no painel o motivo do aviso "com problemas" antes de mexer; (c) confirmar a marca Lanbena (Amazon exige aprovação); (d) decidir se o duplicado sincronizado fica ou sai (exclusão exige confirmação).
- **Por que:** 28 vendas registradas. Texto diferente da caixa gera reclamação. A margem no ML (#4661327007) é de cerca de R$ 7,42 com custo candidato (R$ 30,90), o que é pouco para embalagem e Ads.
- **Risco:** médio. Custo do Lanbena é candidato. Marca precisa de documento.
- **Quem decide:** Rafael (texto, marca, duplicado) e usuário (preço).
- **Confirmação:** **sim**. Descrição, preço e exclusão exigem confirmação. Título do protegido não muda.

### Melhoria 6. Garantia e "nota fiscal" fora das fotos e descrições
- **Alvo:** ML25, ML90, ML123, ML35, ML33 e Shopee S1, S8 (fotos e descrições).
- **O que mudar:** retirar "com nota fiscal", "garantia de fábrica", "1 ano", "compra garantida", "qualidade garantida", "satisfação garantida". Deixar só "garantia de 30 dias (do fornecedor)" na descrição, nunca no título.
- **Por que:** a regra do projeto e a regra do usuário não permitem essas frases sem base. Duas garantias diferentes no mesmo anúncio geram reclamação e risco jurídico.
- **Quem decide:** Rafael confirma se há nota fiscal em todas as vendas (pergunta em aberto). Foto é trocada fora pelo Rafael (o agente não edita imagem).
- **Confirmação:** **sim** para descrição e foto. Não é preciso confirmação para registrar a regra no banco.

### Melhoria 7. Ligar corretamente os anúncios com ficha errada ou sem ficha (interno)
- **Alvo:** ML #6602044970 (5 óculos, ligado a B41 de 20 óculos); ML #8155766830 (B30), #8906440480182866 (B5), #8174455336 (B37), #4289079901439441 e #8606768575893840 (B39, B40), #5700358701 (B20), #5717388267 (B21).
- **O que mudar:** ligação interna à ficha (B) correta, para o anúncio aparecer na base. Não altera o anúncio no marketplace.
- **Por que:** sem ficha, o anúncio fica sem medidas, peso, EAN e atributos, e não entra em filtros de busca.
- **Quem decide:** nenhuma decisão para a ligação interna. Para qualquer alteração no painel, o Rafael decide.
- **Confirmação:** **não** para a ligação interna no repositório. **Sim** para qualquer alteração do anúncio no painel.

### Melhoria 8. Termos de saúde nos títulos (sem venda): trocar após revisão humana
- **Alvo:** 91 anúncios ativos com termo de saúde no título (ML 19, Shopee 25, TikTok 47). Destes, 53 não têm venda e 19 são protegidos (com venda). Esta melhoria trata os 53.
- **O que mudar:** propor títulos sem "apneia", "bruxismo", "trombose", "tratamento", "botox", "rejuvenesce", "curativo" para espinhas. Exemplos já prontos em `melhorias-vendas-2026-12-18.md`, seção 5.1 (T1 a T10). Limite de caracteres: conferir no painel (não consta nos arquivos).
- **Por que:** é o principal risco de remoção ou penalização da loja. Títulos mais curtos e com produto primeiro são lidos mais rápido.
- **Quem decide:** revisão humana de saúde, depois o Rafael.
- **Confirmação:** **sim**. ML só depois de ler visitas e vendas.

### Melhoria 9. Consolidar duplicados (um anúncio principal por produto)
- **Alvo:** B13 (25 ativos, 0 vendas), B43 (18, 0), B9 (14, 0), B15 (14, 0), B12 (38, 9 vendas: consolidar as ligações "pelo título" antes), B11 (35, 6 vendas), B17 (31, 6 vendas).
- **O que mudar:** escolher, por produto, o anúncio principal (com vendas ou melhor foto). Os demais: manter o de menor preço e recomendar pausar ou excluir os outros (regra do Rafael, 08/12). Só depois de confirmar a ligação de cada anúncio.
- **Por que:** a venda se divide entre anúncios iguais e o comprador vê repetição.
- **Risco:** anúncio com venda não se fecha sem aprovação. TikTok: nenhuma ligação por ficha confirmada.
- **Quem decide:** Rafael (qual fica) e usuário (pausar ou excluir).
- **Confirmação:** **sim**. Pausar, excluir e mudar status exigem confirmação explícita. Exclusão é sempre recomendação (regra [PENDENTE] do Rafael, 12/12).

### Melhoria 10. Coerência de fotos, título e ficha nos casos já identificados
- **Alvos e ação:**
  - ML #4517126827 e #5283812781 (B24, fotos de punho): trocar fotos por tala de polegar, ou trocar o título, conforme o produto real. Título só após visitas.
  - ML #5857581538538258 (título "alicate desencravador e lixa", fotos do kit B14): ver o que é o produto de verdade antes de qualquer ação.
  - ML #3899858831189779 (título "tinta", produto pó B23): título e ficha conferidos pelo Rafael.
  - ML22 #5798823944947026 (B13 com título corrigido): confirmar o que vem na caixa do kit.
  - Shopee 58271840995 (clip): "silicone" → plástico flexível, 2 tamanhos (confirmar material).
  - Shopee 58271841688: texto próprio para tala de anelar e indicador (não é a de mindinho e anelar).
  - Pó capilar: 4 g (pendência 002), ML #5669880087 e Shopee.
- **Por que:** título, foto e ficha de produtos diferentes geram devolução e derrubam a avaliação. Regra de coerência (18/12).
- **Quem decide:** Rafael (fatos do produto).
- **Confirmação:** **sim** para mudar anúncio. Não para registrar a dúvida.

### Melhoria 11. Tala de dedo 002 (B44): fechar a ficha antes de criar anúncio em outras lojas
- **Alvo:** Shopee 22199710614, 58266404232 e 58255931601 (3 anúncios, 0 vendas, 234 un. cada).
- **O que mudar:** (a) decidir o SKU único (hoje são 3); (b) confirmar material (texto diz "placa de alumínio", sem base na tabela do fornecedor); (c) medidas, quantidade por embalagem, mão e serve nos 4 dedos; (d) decidir se entra na lista de 43 (B44); (e) só então avaliar ML e TikTok.
- **Por que:** 3 anúncios com 0 vendas e SKU dividido. Não há cadastro completo para anunciar em outra loja.
- **Risco:** produto ortopédico. ANVISA e registro pendentes (revisão humana). Não usar "fratura", "lesão", "dor", "correção", "gatilho", "martelo" em texto.
- **Quem decide:** Rafael (SKU, ANVISA, lista), usuário (entrada de produto novo).
- **Confirmação:** **sim** para criar ou publicar anúncio novo. Não para completar a ficha.

### Melhoria 12. Ler visitas e vendas do Mercado Livre (coleta, não mudança)
- **Alvo:** todos os anúncios ativos do ML (186).
- **O que mudar:** exportar do painel visitas e vendas (últimos 7 dias e, se possível, 30 dias). Sem isso, nenhum título do ML pode mudar e nenhuma duplicata do ML pode ser decidida.
- **Por que:** só 2 de 186 foram lidos. Este é o dado que mais destrava a priorização.
- **Quem decide:** Rafael (exporta). Não exige confirmação: é leitura.

### Melhoria 13. Amazon: conformidade antes de venda
- **Alvo:** conta "Em risco" (198).
- **O que mudar:** não criar oferta nova; não contestar o canguru sem documento (ABNT NBR 16365, ASTM F 2236 ou EN 13209-2); Palaziun precisa de carta ou NF; pó capilar já encerrado (decisão do Rafael).
- **Por que:** a conta pode ser suspensa. Venda na Amazon agora não tem base.
- **Quem decide:** Rafael.
- **Confirmação:** **sim** para qualquer oferta, status ou contestação.

### Melhoria 14. Preço do Shopee B18 (58217778668) e B14 (58271840935)
- **Alvo:** Shopee 58217778668 (R$ 29,90, margem R$ 0,92 com custo R$ 19,00) e Shopee 58271840935 (R$ 49,90, prejuízo de R$ 3,98 se o custo do B14 for R$ 39,90).
- **O que mudar:** confirmar custo e decidir o preço mínimo. Sem decisão, nada muda.
- **Quem decide:** usuário (preço) e Rafael (custo do B14).
- **Confirmação:** **sim** (preço).

### Melhoria 15. Ads: nada por enquanto
- Ads só depois que os anúncios estiverem corrigidos (regra do Rafael). Anúncio com nota abaixo de 7 não entra em Ads. Nenhuma campanha é recomendada nesta rodada.

---

## 3. Ações imediatas que NÃO precisam de decisão (repositório)

Estas ações não tocam em marketplace. Ficam como proposta e podem ser feitas quando o usuário pedir:

1. Ligar internamente os anúncios sem ficha listados na Melhoria 7.
2. Registrar em `../13-pendencias.../` os custos candidatos (B6, B8, B9, B10, B14, B21, B37, B28) e o custo ausente de B1, B2, B5, B19, B22, B23, B34, B35, B36, B43 e B44.
3. Registrar em `../13-pendencias.../` a decisão de garantia (30 dias) e a dúvida "nota fiscal em todas as vendas?".
4. Confirmar em `../BASE-ATENDIMENTO-CLIENTES.md` que cada fato já está lá (garantia 30 dias, protetor não alinha e não trata apneia, estojo em cor aleatória, moldável é outro produto, ML22 é B13). Nenhum fato novo nesta rodada.
5. Montar a lista para o Rafael exportar visitas e vendas do ML (Melhoria 12).
6. Preparar, sem publicar, a versão limpa do protetor (B1) e da espuma (B37) como proposta em arquivo separado, para aprovação.
7. Corrigir erros de digitação que aparecem em textos (ex.: "Respiráveis" no 58220714890; "Festra" no ML #4517129307). **Não editar arquivo publicado sem pedido.** Fica registrado aqui.

---

## 4. Regras que não podem ser violadas nas melhorias

- Sem promessa de cura, tratamento, diagnóstico ou resultado. Usar "ajuda a", "pode ajudar". Protetor não alinha dentes e não trata apneia.
- Sem "nota fiscal", "envio imediato", "frete imediato" ou "entrega imediata" como promessa (regra do usuário e do cadastro).
- Garantia só "30 dias (do fornecedor)", na descrição e nas fotos. **Nunca no título.** Sem "de fábrica", "1 ano", "compra garantida".
- "Goodsmile": marca inventada. **Não usar em texto novo.** Manter nos anúncios que estão no ar até decisão.
- Não mudar título de anúncio com visitas ou vendas, em nenhuma plataforma. ML: só após leitura de visitas e vendas. Nos protegidos, o Rafael liberou mexer só em foto e descrição.
- Preço diferente entre plataformas é estratégia (memória do projeto). Não tratar como erro. Só preço abaixo de custo mais taxas e valores marcados "a confirmar" pelo cadastro entram aqui.
- "Apneia" fora do título (decisão do Rafael, 18/12).
- Garantia, prazo, "mais vendido", número de vendas ou avaliação só com base nos arquivos. Sem base: não escrever.
- Moldável = produto moldável (com "moldável" no título). Protetor transparente não é moldável.
- Nenhuma publicação, alteração de preço, estoque, status ou exclusão sem confirmação explícita do usuário.

---

## 5. Confirmar antes de executar

- Custo do carimbo (B31) em R$ 24,90 e preço do ML #5065485721 (R$ 41,98).
- Custo do aplicador durex (B34) e preço dos ML #8150467480 (R$ 22,00) e #5275416855 (R$ 24,24).
- Custo do protetor (B1) e preço do ML #6429858546 (R$ 35,99).
- Custo do B14 (39,90 ou 16,90) e preço da Shopee 58271840935 (R$ 49,90).
- Preço da Shopee 58217778668 (B18, R$ 29,90).
- Custo do Lanbena (B21, candidato R$ 30,90) e preço do ML #4661327007 (R$ 58,26), que é protegido.
- Texto e fotos do kit espuma (B37) no ML #8174455336 e nos demais anúncios de espuma, incluindo a lista de modelos.
- Conjunto de fotos e texto do protetor (B1 e B2) em todos os anúncios, e quais anúncios ficam.
- Preço R$ 298,39 do protetor (ML #8947084806447630, TikTok 1738237522525849016, Shopee 58216341084).
- Retirar "Apneia" do título dos anúncios com venda (fita B3: 4 anúncios protegidos no TikTok; protetor B1: Shopee 58255235811 e TikTok 1738045083038877112). Decisão do Rafael.
- Retirar "envio imediato" e "frete imediato" dos títulos, incluindo os protegidos (regra do usuário × liberação de foto e descrição).
- Trocar título dos anúncios sem venda com termo de saúde (após revisão humana).
- Fotos de garantia e nota fiscal (ML25, ML90, ML123, ML35, ML33; Shopee S1, S8), feitas fora pelo Rafael.
- Nota fiscal em todas as vendas (pergunta ao Rafael). Só então "nota fiscal" pode aparecer em texto.
- Consolidar duplicados: qual anúncio fica em B13, B43, B9, B15, B12, B11, B17. Pausar ou excluir os demais.
- Fotos e título do ML #4517126827 e #5283812781 (B24, fotos de punho).
- Título e ficha do ML #6602044970 (5 óculos ligado a B41).
- Título e produto do ML #5857581538538258 (alicate ou kit de 3 cortadores, B14).
- Título e ficha do ML #3899858831189779 (tinta ou pó, B23).
- Confirmar o que vem na caixa do ML22 #5798823944947026 (cortador com lixa e tubo, B13).
- Tala dedos 002 (B44): SKU único, material, medidas, lista de 43 e criação de anúncio no ML e TikTok.
- Amazon: nenhuma oferta nova, nenhuma contestação e nenhuma alteração de status até a conta sair de "Em risco".
- Pausar ou excluir anúncios duplicados do Lanbena (#5283783687 ou #8078596418).
- Exportar do painel do ML as visitas e vendas dos 186 anúncios ativos (leitura, para o Rafael).
- Ads: nenhuma campanha até a correção dos anúncios.

---

## 6. Dados que faltam (não inventados)

- Impressões de anúncio (nenhum arquivo).
- Visitas e vendas do ML (só 2 anúncios lidos).
- Período das vendas da Shopee e do TikTok.
- Taxa real da Shopee e do TikTok (Seller Center).
- Custos sem correspondência: B1, B2, B5, B19, B22, B23, B34, B35, B36, B43. O custo do B44 (R$ 15,00) está só na ficha, a confirmar com o fornecedor.
- Custos candidatos a confirmar: B6, B8, B9, B10, B14, B21, B28, B31, B33, B37, B38, B39, B40.
- Peso, medidas, EAN, país de origem e NCM (pendências de cada ficha).
- Limite de caracteres de título por plataforma (não consta nos arquivos).
- Motivo dos avisos "inativo (proibido)", "com problemas" e "finalizado (categoria incorreta)" no ML (não consta).
- Se há nota fiscal em todas as vendas (pergunta ao Rafael).

---

## Histórico

- 18/12/2026: proposta criada, a partir da planilha da parte 9, dos custos Diorgenes, da lista de produtos únicos, de `melhorias-vendas-2026-12-18.md`, de `insights-anuncios-2026-12-18.md`, de `anuncios-protegidos-visitas-vendas-2026-12-17.md`, de `amazon-estado-da-conta-2026-12-18.md` e das fichas B1 e B44. Nenhum anúncio, preço, estoque, status ou arquivo oficial foi alterado. Motivo: pedido do usuário para uma proposta priorizada de melhorias para aumentar as vendas em todas as lojas.
