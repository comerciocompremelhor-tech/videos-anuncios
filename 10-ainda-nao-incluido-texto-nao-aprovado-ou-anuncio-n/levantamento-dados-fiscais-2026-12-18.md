# Levantamento de dados fiscais por produto (18/12/2026)

Status: levantamento, sem preenchimento. Nada foi publicado, alterado ou preenchido em painel. Este arquivo só reúne o que a base já tem e o que falta, para o Rafael preencher os dados fiscais e atualizar o GitHub (REGRAS-DO-PROJETO.md, "Próximo trabalho").

Regra seguida: nenhum NCM, CEST, origem, CFOP, CST/CSOSN, alíquota ou regime foi inventado ou "corrigido" aqui. Cada valor abaixo foi copiado de uma fonte do repositório ou da área de trabalho, com a marca do que ela diz sobre a confiabilidade. O que não tem fonte está como PENDENTE.

## 1. Resumo

| Item | Resultado |
|---|---|
| Produtos com ficha de cadastro | 44 (B1 a B44; B44 criada em 18/12). Ficha = `11-.../NNN-bN-...md`. |
| Anúncios na planilha da parte 9 (`12-.../planilha-anuncios-todas-plataformas-2026-12-18.csv`) | 938: Mercado Livre 201 (painel 18/12), Shopee 274 (14/12), TikTok Shop 463 (15/12). Amazon fora do CSV (ver 3.5). |
| Anúncios ligados a B1 a B44 | 560 (ML 118, Shopee 141, TikTok 301). |
| Anúncios sem ficha (produto sem código B) | 349 (ML 55, Shopee 132, TikTok 162), em 191 títulos distintos (`10-.../sem-ficha-revisao-2026-12-17.md`). Mais 28 anúncios do ML marcados "nao consta" no CSV e 1 linha da Shopee com ficha "0". Para esses não há nenhum dado fiscal na base. |
| Os "188 anúncios sem dados fiscais" do ML | A origem do número é só a frase em REGRAS-DO-PROJETO.md (linha 56); não há lista dos 188 no repositório. Coincidência a confirmar: o CSV tem 201 linhas de ML, das quais 13 estão inativas, pausadas ou finalizadas; 201 menos 13 dá 188. Pode ser que os 188 sejam os anúncios ativos, mas isso é hipótese. |
| NCM | 40 de 43 produtos têm NCM só como SUGESTÃO DE IA (ChatGPT, 14/12), "não confirmado". 3 têm NCM com origem no Rafael: B37 (8518.90.90, sem marca de IA na ficha; `13-.../README.md` diz que o Rafael confirmou a espuma de fone), B38 e B39 (9602.00.90, "escolha do Rafael"). B44: PENDENTE. |
| CEST, origem fiscal, CST, CSOSN, CFOP, natureza, unidade | Mesma situação: todos sugestão de IA, exceto B37, B38 e B39 (sem marca de IA). B44: tudo PENDENTE. |
| Planilha do Rafael com NCM | `Precificação1.xlsx`, aba "NCM": só 3 linhas (ver seção 5). Um dos valores diverge da ficha. |
| País de origem (campo do anúncio) | Só 4 de 44 confirmados: B26 China, B30 China, B41 China (Rafael, Amazon) e B40 Lituânia (Rafael 13/12). 40 PENDENTES. |
| EAN/GTIN | Nenhum confirmado na embalagem. Casos: B2 "sem código universal" (anúncio criado sem GTIN); B26 sem GTIN (isenção aprovada na Amazon); B12 e B35 têm EAN herdado de catálogo/outro vendedor ("conferir na embalagem antes de usar"); B40 tem um número no anúncio do ML. O resto PENDENTE. |
| Regime tributário, CNPJ, contador, sistema emissor de NF-e | NÃO CONSTAM em nenhum arquivo lido. Há indícios indiretos (seção 4) e nenhuma confirmação. |
| Fornecedor | Diorgenes (tabela de outubro de 2026, `fornecedores/diorgenes/`). A tabela não traz CNPJ, NCM nem origem. |

## 2. Fontes lidas

Repositório: `REGRAS-DO-PROJETO.md`, `BASE-ATENDIMENTO-CLIENTES.md`, `GLOSSARIO-PRODUTOS.md`, as 44 fichas `11-...`, `13-.../README.md` e `003-campos-pendentes-por-produto.md`, o CSV da parte 9 e o README da parte 9, `10-.../lista-produtos-unicos-2026-12-18.md`, `custos-por-produto-2026-12-18.md`, `ml-vendas-ultimos-2-meses-2026-12-18.md`, `plano-criacao-anuncios-2026-12-18.md`, `insights-anuncios-2026-12-18.md`, `sem-ficha-revisao-2026-12-17.md`, `tiktok-cadastros/*.md`, `04-.../` (linhas "Dados fiscais na Shopee"), `fornecedores/diorgenes/tabela-precos-diorgenes-outubro-2026.md`, `conhecimento/` (nenhum campo fiscal de painel documentado).

Área de trabalho (leitura de cópias no scratchpad, originais intactos): `Precificação1.xlsx` (abas Planilha3, Shopee, Planilha1, Vendas, Planilha2, NCM), `Catalogo_Zirvano.xlsx` (abas Catálogo, Precificação), `planilha_com_skus (version 1).xlsx`, `Analisar.xlsx`, `Pedido_32418_comparativo.xlsx`, `Descrição de Produtos.docx`, `Descricao-de-Produtos-com-fotos.docx`, `Alterações Zirvano.docx`, e busca de texto em `CATALOGO OUTUBRO 2026.pdf` e `CATALOGO KIN.pdf`.

Não consegui verificar: `Compras BEL.pdf` (PDF sem texto extraível; não pude renderizar a imagem), o conteúdo dos arquivos de imagem da pasta `Importação`, e qualquer painel (ML, Shopee, TikTok, Amazon). Existe um arquivo `CertificadoCompreMelhor.pfx` na área de trabalho; só registrei o nome, não abri (é credencial).

## 3. Campos fiscais e de cadastro: o que a base tem e o que cada plataforma pede

### 3.1 Campos que a ficha `11-...` já prevê por produto
Natureza da operação, NCM, CEST, origem fiscal (código), CST PIS/COFINS, CSOSN (ICMS), CFOP, unidade; mais código de barras (EAN/GTIN), país de origem, ANVISA/registro, marca, SKU, medidas, peso e embalagem de envio. Fonte: `11-.../README.md` e as fichas.

### 3.2 Padrão sugerido pela IA e repetido nas fichas (não confirmado)
Origem 2 (estrangeira, adquirida no mercado interno; "confirmar na NF do fornecedor"); CST PIS/COFINS 49; CSOSN 102; CFOP 5102 (dentro do estado) / 6108 (fora do estado); natureza "Venda" (nas fichas B37 a B39: "Vendas (pedidos padrão)"); unidade UN; CEST "não se aplica". Exceções sugeridas pela IA, sempre "não confirmadas": CEST 20.055.00 e CSOSN 102 (ou 500 com ST) e CFOP 5102/6108 (ou 5405/6404 com ST) em B12 a B16; CEST 08.010.00 e as mesmas alternativas com ST em B32; CST 04 (monofásico) em B21 e B23. B38 e B39 trazem "Sem CEST". B37 traz CEST 21.057.00.

### 3.3 TikTok Shop (documentado em `tiktok-cadastros/`)
Os formulários já enviados em 16/12 (Conector Y, Gravador de voz, Carimbo) mostram os campos pedidos: NCM, natureza da operação, CFOP, CST, origem, CSOSN, unidade; peso e embalagem (C x L x A); marca; SKU; e, para eletrônicos, "Homologação ANATEL". Os NCM desses três estão marcados "sugerido, a confirmar" (Conector Y 8481.80.99; Gravador 8519.81.90; Carimbo 9611.00.00).

### 3.4 Shopee
Os 16 arquivos S41 a S56 da parte 3 dizem: "Dados fiscais na Shopee: não preenchidos (campo opcional na Shopee)". Quais campos o painel mostra: a confirmar no painel. ANVISA: B1 tem "Não se aplica" preenchido na Shopee.

### 3.5 Mercado Livre e Amazon
- Mercado Livre: a base só registra que 188 anúncios aparecem como "sem dados fiscais". Quais campos a ficha fiscal do ML pede: a confirmar no painel.
- Amazon: a base documenta EAN/GTIN (regra "oferta sem EAN confirmado não se publica", exceção B26 com isenção), país de origem, marca (Palaziun e Lanbena exigem aprovação/documento) e ANVISA do B22. Campos fiscais da Amazon: a confirmar no painel. A conta está "Em risco" (`amazon-estado-da-conta-2026-12-18.md`), e o CSV não traz Amazon.

## 4. Indícios sobre regime tributário (nenhum é confirmação)

- Todo CSOSN (102, 500) é código de Simples Nacional. Foi sugestão da IA nas fichas, mas o CSOSN 102 também está nas fichas B37 a B39 (sem marca de IA, confirmadas pelo Rafael segundo `13-./README.md`) e nos cadastros do TikTok. Isso sugere Simples Nacional, sem estar escrito.
- `Catalogo_Zirvano.xlsx`, aba Catálogo, coluna "Imposto Médio de 6%". `Precificação1.xlsx`, aba Shopee, coluna "Imposto de 5%". Duas premissas de imposto diferentes em planilhas de preço, nenhuma delas é alíquota de nota.
- `Precificação1.xlsx`, aba Planilha2, lista contas: Mercado Livre (Achados do Kin, Compre Melhor, Rafael, Bazinha, Dmafra, TelosShop), Shopee (Achados do Kin, Mundo Mix, Lojinha Smart), Magalu (Compre Melhor), TikTok (Compre Melhor), Amazon (Compre Melhor). A base não diz se são o mesmo CNPJ nem de qual conta são os 188 anúncios.
- Decisão do Rafael (18/12): "emitimos nota fiscal porque as plataformas exigem" (BASE-ATENDIMENTO-CLIENTES.md). A mesma base manda conferir cada anúncio "sem dados fiscais" antes de prometer nota fiscal no texto.
- `13-.../README.md` e `insights-anuncios-2026-12-18.md`: os dados fiscais vieram de ChatGPT e devem ser conferidos com o contador antes de emitir nota. A base não diz se existe contador nem qual sistema emite as notas.

## 5. Dados fiscais fora das fichas B1 a B44

| Produto / origem | Dado | Fonte | Observação |
|---|---|---|---|
| "Óculos" (na foto da planilha são almofadas/plaquetas de silicone para o nariz de óculos; não é o kit de óculos canudo B41) | NCM 9003.90.90 | `Precificação1.xlsx`, aba NCM, célula F4 | Produto sem ficha B. Há anúncio na Shopee (58271850093, "10 Pares Plaqueta Adesiva Silicone Nariz Óculos") no CSV. Quem definiu esse NCM não está registrado. |
| Removedor de espinhas (B22) | NCM 3005.10.90 | mesma aba, F11 | Igual à sugestão de IA da ficha B22. |
| Silicone colo (B17) | NCM 3926.90.90 | mesma aba, F19 | DIVERGE da ficha B17 (3919.90.90, sugestão de IA). Decidir qual vale; vale decidir B18, B19, B20, B35 e B36 juntos, que usam 3919.90.90. |
| Conector Y de latão 3/4 (sem ficha B) | NCM 8481.80.99 "sugerido, a confirmar"; origem 2; CSOSN 102; CST 49; CFOP 5102/6108; UN | `tiktok-cadastros/conector-y.md` | Enviado ao TikTok em 16/12, em análise. |
| Gravador de voz 8GB (sem ficha B) | NCM 8519.81.90 "sugerido, a confirmar"; mesmos demais campos; peso 100 g; embalagem 12 x 8 x 4 cm | `tiktok-cadastros/gravador-de-voz.md` | Em análise. |
| Carimbo almofada (B31) | NCM 9611.00.00; CFOP 5102/6108; CST 49; origem 2; CSOSN 102; UN | `tiktok-cadastros/carimbo-almofada.md` | TikTok rejeitou a categoria; os campos fiscais iguais aos da ficha B31. |
| Válvula redutora de pressão, torneira, piscina etc. (191 títulos sem ficha) | Nenhum dado fiscal na base | `sem-ficha-revisao-2026-12-17.md` | PENDENTE. Existe `Válvula Redutora Pressão P.docx` e pasta `Importação`, não lidos para dado fiscal (só texto de anúncio/imagem). |

Tabelas de custo e preço (`Catalogo_Zirvano.xlsx`, `planilha_com_skus`, aba Vendas de `Precificação1.xlsx`) não trazem NCM, CEST, origem nem GTIN. A decisão em `custos-por-produto-2026-12-18.md` é usar só a tabela Diorgenes como fonte de custo; não copiei os custos das planilhas.

## 6. Lista de produtos únicos: identificação e número de anúncios por plataforma

Código B e ficha: `11-.../NNN-bN-...md` (coluna Ficha = número do arquivo). SKU e marca como estão na ficha (várias fichas dizem "não há SKU único definido"; o texto longo foi cortado, ver a ficha). Contagem de anúncios: CSV `12-.../planilha-anuncios-todas-plataformas-2026-12-18.csv`, coluna ficha (inclui as ligações "pelo título"). ML: "ativos (total)", onde total inclui inativos, pausados e finalizados. Shopee é de 14/12 e TikTok de 15/12, então ainda mostram os envelopes, que foram excluídos em 18/12 (não entram nesta lista).

Observação: os números do CSV diferem em alguns casos dos de `lista-produtos-unicos-2026-12-18.md` (por exemplo B1: 6 no CSV, 5 na lista). Para o preenchimento vale o CSV, por ser o painel de 18/12.

| Cód. | Ficha | Produto | Marca | SKU (ficha) | ML ativos (total) | Shopee | TikTok | Total |
|---|---|---|---|---|---|---|---|---|
| B1 | 001 | Protetor bucal anti ronco e anti bruxismo com estojo (Goodsmile) | Goodsmile | DENT (anúncios #6429858546 e #6634305400; Shopee 58255235811/58216341… | 6 (6) | 5 | 13 | 24 |
| B2 | 002 | Protetor bucal alinhador anti ronco e anti bruxismo com estojo (DENTE… | DENTEFELIZ | PENDENTE | 2 (2) | 1 | 1 | 4 |
| B3 | 003 | Fita anti ronco para boca – 30 unidades | West&Month | ML: SKU 23094658066, SKU ANTIRONCO; Shopee: ANTIRONCO-001, fita (lido… | 3 (3) | 4 | 8 | 15 |
| B4 | 004 | Clip dilatador nasal anti ronco – kit com 2 unidades (1 de cada taman… | UtilKin | PENDENTE | 2 (2) | 2 | 6 | 10 |
| B5 | 005 | Adesivo nasal anti ronco – uso adulto (Respire Bem) | Respire Bem | FitaNasal (Shopee) | 1 (1) | 3 | 3 | 7 |
| B6 | 006 | Raspador de língua de cobre Palaziun (caixa "Tongue Scraper" + bolsin… | Palaziun | ML: SKU Raspador EUA na Caixa; Shopee: 22898443786, raspador de lingu… | 2 (2) | 2 | 0 | 4 |
| B7 | 007 | Raspador de língua de cobre premium – formato U, com bolsinha | Palaziun | 58250695121 / RASPADOR / RASPADOR1 | 6 (7) | 3 | 19 | 29 |
| B8 | 008 | Raspador de língua de cobre – adulto e infantil (mesmo raspador U) | Palaziun (ficha do ML: CLEANTONGUE) | Shopee: 15128378551 (lidos dos anúncios; não há SKU único definido) | 1 (1) | 2 | 0 | 3 |
| B9 | 009 | Raspador de língua 100% cobre ayurveda – formato U, embalagem zip | Palaziun | RASPADOR ZIP PALAZIUN | 2 (2) | 3 | 9 | 14 |
| B10 | 010 | Kit raspador de língua de cobre – 3 peças + estojo de metal | Palaziun (ficha do ML: CleanMouth) | ML: SKU limpador raspador; Shopee: Kit Raspador de Cobre, MLB40304695… | 1 (1) | 3 | 5 | 9 |
| B11 | 011 | Kit raspador de língua 100% aço inox – 2 peças + bolsinha de algodão | Palaziun (#4205163180429010) / CLEANMOU… | Shopee: 19197810908, 23419648820, raspador de lingua aço inox duplo a… | 2 (2) | 12 | 21 | 35 |
| B12 | 012 | Alicate cortador de unhas Palaziun – ponta curva, mola dupla, cabo em… | Palaziun | ALICATE | 5 (5) | 8 | 25 | 38 |
| B13 | 013 | Cortador de unhas Palaziun FUTURINOX – aço inox, abertura grande (bli… | Palaziun | FUTURINOX | 6 (6) | 5 | 14 | 25 |
| B14 | 014 | Kit cortador de unhas Palaziun – 3 cortadores + lixa + estojo de meta… | Palaziun | Shopee: alicate aebnçoado (lidos dos anúncios; não há SKU único defin… | 1 (1) | 1 | 0 | 2 |
| B15 | 015 | Kit alicate + desencravador de unha Palaziun – 2 peças, cabo preto | Palaziun | Shopee: alicate mais desencravador abençoado (lidos dos anúncios; não… | 2 (2) | 1 | 11 | 14 |
| B16 | 016 | Alicate de cutículas Palaziun Pro Level – inox 304, lâmina 5 mm | Palaziun (linha Pro Level) | Shopee: alicate novo abençoado (lidos dos anúncios; não há SKU único … | 1 (1) | 1 | 3 | 5 |
| B17 | 017 | Adesivo anti-rugas de silicone para colo/peito – 1 peça | Palaziun | SILICONECOLO | 6 (6) | 4 | 21 | 31 |
| B18 | 018 | Kit anti-rugas de silicone: testa e abaixo dos olhos – 3 peças | Palaziun | ADESIVO / TESTA | 6 (6) | 4 | 11 | 21 |
| B19 | 019 | Kit anti-rugas de silicone completo – 5 peças (colo, testa, 2 olhos, … | Palaziun | ADESIVO + TESTA + GARGANTA | 4 (4) | 2 | 0 | 6 |
| B20 | 020 | Adesivo anti-rugas de silicone para pescoço – 1 peça | Palaziun | GARGANTA | 4 (4) | 3 | 12 | 19 |
| B21 | 021 | Máscara removedora de cravos Lanbena 30 g + 60 papéis + pincel | Lanbena | SKU Lanbena / LANBENA | 6 (7) | 4 | 9 | 20 |
| B22 | 022 | Adesivo curativo para espinhas – 120 patches com ácido salicílico | PENDENTE | Shopee: anti espinha abençoado (lidos dos anúncios; não há SKU único … | 1 (1) | 1 | 5 | 7 |
| B23 | 023 | Pó capilar Palaziun 3 g – esconde falhas no couro cabeludo e na barba | Palaziun | Maquiagem [Cor] (#5669880087); Amazon 58252796317-[Cor] | 3 (3) | 5 | 12 | 20 |
| B24 | 024 | Tala ortopédica para polegar – ajustável, talas rígidas, direita ou e… | Palaziun | POLEGAR | 2 (2) | 6 | 0 | 8 |
| B25 | 025 | Tala para dedo mindinho e anelar – ajustável, talas rígidas | Palaziun | POLEGAR (no #7895056138, Rafael mandou deixar) | 1 (1) | 2 | 0 | 3 |
| B26 | 026 | Órtese inteligente para dedo (Tala Smart) – ajuste por parafuso | Palaziun (Amazon: Genérico) | TALA-SMART (Amazon); ML "Tala diferenciada abençoada" | 2 (2) | 1 | 0 | 3 |
| B27 | 027 | Munhequeira com tala Palaziun – tamanho único, serve nos dois pulsos | Palaziun (ficha do ML ainda OrtoBody) | PENDENTE | 1 (1) | 0 | 0 | 1 |
| B28 | 028 | Coador de café em aço inox reutilizável 103 | GoodCoffee (catálogo do ML) | ML: SKU MLB25209829-Inox, SKU café, SKU filtro de cafe 103 abençoado;… | 4 (4) | 2 | 7 | 13 |
| B29 | 029 | Coador de café em aço inox reutilizável 104 extra grande | Polska (Rafael) | Shopee: coador abeçoado (lidos dos anúncios; não há SKU único definid… | 2 (2) | 3 | 7 | 12 |
| B30 | 030 | Suporte organizador de vassouras em aço inox – 9 pontos (4 garras + 5… | NLQT (ficha do ML); Amazon: Genérico | VASSOURA | 2 (2) | 1 | 3 | 6 |
| B31 | 031 | Carimbo almofada para lembranças de bebê e pet | PENDENTE | 0000015 (Shopee) | 2 (2) | 2 | 0 | 4 |
| B32 | 032 | Cortador manual 2 em 1 para cerâmica, porcelanato, azulejo, vidro e e… | CorteFacil (Rafael) | ML: SKU cortador abençoado (lidos dos anúncios; não há SKU único defi… | 2 (2) | 1 | 5 | 8 |
| B33 | 033 | Meia de compressão 7/8 antiembolismo 18-23 mmHg, biqueira aberta, uni… | Genérica (ficha do ML) | PENDENTE | 2 (2) | 3 | 4 | 9 |
| B34 | 034 | Aplicador de fita adesiva (durex) para caixas – laranja, com 2 lâmina… | Fix Tape (ficha do ML) | Suporte para Fita Adesiva | 3 (3) | 1 | 2 | 6 |
| B35 | 035 | Kit anti-rugas de silicone: peito, testa e olhos – 4 peças | Palaziun | TESTA + ADESIVO | 3 (3) | 1 | 8 | 12 |
| B36 | 036 | Kit 2 adesivos anti-rugas de silicone para colo e peito | Palaziun | ADESIVO | 2 (2) | 1 | 0 | 3 |
| B37 | 037 | Kit espuma para fone (Tune600, T450, T450BT, T500, T500BT, T510BT, JR… | PENDENTE | PENDENTE | 4 (4) | 4 | 5 | 13 |
| B38 | 038 | Colar de âmbar báltico infantil 33 cm (cor mel) | Palaziun | PENDENTE | 1 (1) | 5 | 6 | 12 |
| B39 | 039 | Colar de âmbar báltico adulto 46 cm | Palaziun | PENDENTE | 1 (1) | 8 | 3 | 12 |
| B40 | 040 | Pulseira / tornozeleira de âmbar báltico adulto – nó de correr | Palaziun | Mel: "Pulseira ambar abençoada"; Conhaque: "ambar Conhaque abençoado" | 2 (2) | 3 | 8 | 13 |
| B41 | 041 | Kit 20 óculos canudo de festa | PENDENTE | CANUDO-20 (Amazon); CANUDO-5 (ML kit 5 e vários anúncios Shopee) | 3 (3) | 8 | 12 | 23 |
| B42 | 042 | Luva anti corte com fios de aço + luva de algodão | PENDENTE | 21197975440 (Shopee) | 1 (2) | 4 | 13 | 19 |
| B43 | 043 | Bico esguicho de mangueira (cobre/dourado), jato regulável | TopWater (ficha do ML) | Bico de Mangueira Compressão abençoado | 2 (2) | 6 | 10 | 18 |
| B44 | 044 | Tala ortopédica ajustável para dedos 002 (tala de dedo torto) | Palaziun (Shopee, anúncios 22199710614 … | Três SKU diferentes na Shopee para o mesmo produto: TALADEDO (2219971… | 0 (0) | 0 | 0 | 0 |

Não incluídos: produtos sem ficha (349 anúncios, 191 títulos), 28 anúncios do ML marcados "nao consta" (ex.: pó capilar, coador 103, kit 20 óculos, colar de âmbar adulto, adesivo anti-rugas de pescoço, suporte de vassouras, raspadores de calos, piscina inflável, Lanbena branca pausada #7378687766 e #7378687758; vários são de produtos que têm ficha B e só estão sem ligação no CSV, a conferir), e M1 (protetor moldável, ficha ainda a criar; `GLOSSARIO-PRODUTOS.md`). Antes de preencher dado fiscal em anúncio de "moldável", não copiar o fiscal do B1 (a proposta `ficha-moldavel-proposta-2026-12-18.md` diz: passar ao contador).

## 7. Dados fiscais por produto (todos com fonte: ficha do produto, campo da tabela)

Legenda da coluna "Situação do NCM": "IA 14/12, não confirmado" = sugestão do ChatGPT registrada na ficha em 14/12 a pedido do Rafael; "Rafael" = o Rafael escolheu ou confirmou; "PENDENTE" = sem dado. Coluna "Desvios do padrão": campos que diferem do bloco 3.2; "padrão" quer dizer que os outros campos são os do bloco 3.2, todos de IA. Observação do NCM: texto da própria ficha, abreviado.

| Cód. | NCM (da ficha) | Situação do NCM | Observação do NCM na ficha | Desvios do padrão (CEST, CST, CSOSN, CFOP etc.) |
|---|---|---|---|---|
| B1 | 3926.90.90 | IA 14/12, não confirmado | Artigo de silicone moldado; se for tratado como dispositivo odontológico, revisar o NCM. [IA] | padrão (ver bloco geral) |
| B2 | 3926.90.90 | IA 14/12, não confirmado | Mesmo enquadramento do protetor bucal. [IA] | padrão (ver bloco geral) |
| B3 | 6307.90.90 | IA 14/12, não confirmado | Tira têxtil adesiva, sem característica de curativo. [IA] | padrão (ver bloco geral) |
| B4 | 3926.90.90 | IA 14/12, não confirmado | Acessório plástico reutilizável. [IA] | padrão (ver bloco geral) |
| B5 | 3005.10.90 | IA 14/12, não confirmado | Se for só tira adesiva sem finalidade medicinal, avaliar 3919.90.90. Item de maior risco: validar. [IA] | padrão (ver bloco geral) |
| B6 | 7419.80.90 | IA 14/12, não confirmado | Artefato de cobre; bolsinha/caixa não muda a classificação. [IA] | padrão (ver bloco geral) |
| B7 | 7419.80.90 | IA 14/12, não confirmado | Artefato de cobre; bolsinha/caixa não muda a classificação. [IA] | padrão (ver bloco geral) |
| B8 | 7419.80.90 | IA 14/12, não confirmado | Artefato de cobre; bolsinha/caixa não muda a classificação. [IA] | padrão (ver bloco geral) |
| B9 | 7419.80.90 | IA 14/12, não confirmado | Artefato de cobre; bolsinha/caixa não muda a classificação. [IA] | padrão (ver bloco geral) |
| B10 | 7419.80.90 | IA 14/12, não confirmado | Kit classificado pelo item principal (cobre). [IA] | padrão (ver bloco geral) |
| B11 | 7323.93.00 | IA 14/12, não confirmado | Utensílio de aço inox. [IA] | padrão (ver bloco geral) |
| B12 | 8214.20.00 | IA 14/12, não confirmado | Utensílio de manicure: pode ter ICMS-ST conforme o estado (Convênio ICMS 142/2018). [IA] | CEST: 20.055.00 [IA]; CSOSN: 102 (ou 500 se o ICMS-ST já veio retido) [IA]; CFOP: 5102 / 6108 (ou 5405 / 6404 com ST) [IA] |
| B13 | 8214.20.00 | IA 14/12, não confirmado | Utensílio de manicure: conferir ICMS-ST no estado. [IA] | CEST: 20.055.00 [IA]; CSOSN: 102 (ou 500 com ST) [IA]; CFOP: 5102 / 6108 (ou 5405 / 6404 com ST) [IA] |
| B14 | 8214.20.00 | IA 14/12, não confirmado | Sortido de manicure: conferir ICMS-ST no estado. [IA] | CEST: 20.055.00 [IA]; CSOSN: 102 (ou 500 com ST) [IA]; CFOP: 5102 / 6108 (ou 5405 / 6404 com ST) [IA] |
| B15 | 8214.20.00 | IA 14/12, não confirmado | Kit de manicure; conferir se a espátula se classifica à parte. [IA] | CEST: 20.055.00 [IA]; CSOSN: 102 (ou 500 com ST) [IA]; CFOP: 5102 / 6108 (ou 5405 / 6404 com ST) [IA] |
| B16 | 8214.20.00 | IA 14/12, não confirmado | Utensílio de manicure: conferir ICMS-ST no estado. [IA] | CEST: 20.055.00 [IA]; CSOSN: 102 (ou 500 com ST) [IA]; CFOP: 5102 / 6108 (ou 5405 / 6404 com ST) [IA] |
| B17 | 3919.90.90 | IA 14/12, não confirmado | Placa autoadesiva de plástico; se não for autoadesiva, revisar. [IA] | padrão (ver bloco geral) |
| B18 | 3919.90.90 | IA 14/12, não confirmado | Placa autoadesiva de plástico; se não for autoadesiva, revisar. [IA] | padrão (ver bloco geral) |
| B19 | 3919.90.90 | IA 14/12, não confirmado | Placa autoadesiva de plástico; se não for autoadesiva, revisar. [IA] | padrão (ver bloco geral) |
| B20 | 3919.90.90 | IA 14/12, não confirmado | Placa autoadesiva de plástico; se não for autoadesiva, revisar. [IA] | padrão (ver bloco geral) |
| B21 | 3304.99.90 | IA 14/12, não confirmado | Cosmético para pele: PIS/COFINS monofásico na revenda (CST 04), se confirmado o NCM. [IA] | CST: 04 (monofásico) [IA] |
| B22 | 3005.10.90 | IA 14/12, não confirmado | Depende do registro e da finalidade; não presumir monofásico. Item de maior risco: validar. [IA] | padrão (ver bloco geral) |
| B23 | 3304.91.00 | IA 14/12, não confirmado | Pó cosmético: PIS/COFINS monofásico na revenda (CST 04), se confirmado o NCM. [IA] | CST: 04 (monofásico) [IA] |
| B24 | 9021.10.10 | IA 14/12, não confirmado | Só se for de fato aparelho ortopédico; faixa têxtil simples pode ser 6307.90.90. Item de maior risco: validar. [IA] | padrão (ver bloco geral) |
| B25 | 9021.10.10 | IA 14/12, não confirmado | Aparelho ortopédico com partes rígidas. Item de maior risco: validar. [IA] | padrão (ver bloco geral) |
| B26 | 9021.10.10 | IA 14/12, não confirmado | Aparelho ortopédico, conforme a função. Item de maior risco: validar. [IA] | padrão (ver bloco geral) |
| B27 | 9021.10.10 | IA 14/12, não confirmado | Se a finalidade ortopédica justificar. Item de maior risco: validar. [IA] | padrão (ver bloco geral) |
| B28 | 7323.93.00 | IA 14/12, não confirmado | Utensílio doméstico de aço inox. [IA] | padrão (ver bloco geral) |
| B29 | 7323.93.00 | IA 14/12, não confirmado | Utensílio doméstico de aço inox. [IA] | padrão (ver bloco geral) |
| B30 | 7326.90.90 | IA 14/12, não confirmado | Artefato de metal para organização doméstica. [IA] | padrão (ver bloco geral) |
| B31 | 9611.00.00 | IA 14/12, não confirmado | Carimbo manual; cartão e embalagem não mudam a classificação. [IA] | padrão (ver bloco geral) |
| B32 | 8205.59.00 | IA 14/12, não confirmado | Ferramenta manual: pode ter ICMS-ST conforme o estado. Item de maior risco: validar. [IA] | CEST: 08.010.00 [IA]; CSOSN: 102 (ou 500 com ST) [IA]; CFOP: 5102 / 6108 (ou 5405 / 6404 com ST) [IA] |
| B33 | 6115.10.00 | IA 14/12, não confirmado | Meia de compressão graduada. [IA] | padrão (ver bloco geral) |
| B34 | 3926.90.90 | IA 14/12, não confirmado | Dispenser manual de plástico. [IA] | padrão (ver bloco geral) |
| B35 | 3919.90.90 | IA 14/12, não confirmado | Placa autoadesiva de plástico; se não for autoadesiva, revisar. [IA] | padrão (ver bloco geral) |
| B36 | 3919.90.90 | IA 14/12, não confirmado | Placa autoadesiva de plástico; se não for autoadesiva, revisar. [IA] | padrão (ver bloco geral) |
| B37 | 8518.90.90 | Rafael (13-README; sem marca de IA na ficha) |  | CEST: 21.057.00; CST 49 (sem marca de IA); CSOSN: 102; CFOP: 5102 (dentro do estado) / 6108 (fora do estado); Unid.: UN; Origem: 2 – Estrangeira, adquirida no mercado in… |
| B38 | 9602.00.90 | Rafael | 9602.00.90 (escolha do Rafael) | CEST: Sem CEST; CST 49 (sem marca de IA); CSOSN: 102; CFOP: 5102 (dentro do estado) / 6108 (fora do estado); Unid.: UN; Origem: 2 – Estrangeira, adquirida no mercado int… |
| B39 | 9602.00.90 | Rafael | 9602.00.90 (mesmo dos colares, escolha do Rafael) | CEST: Sem CEST; CST 49 (sem marca de IA); CSOSN: 102; CFOP: 5102 (dentro do estado) / 6108 (fora do estado); Unid.: UN; Origem: 2 – Estrangeira, adquirida no mercado int… |
| B40 | 7117.90.00 | IA 14/12, não confirmado | Bijuteria de âmbar. ATENÇÃO: os colares de âmbar usam 9602.00.90 (escolha do Rafael); padronizar. [IA] | padrão (ver bloco geral) |
| B41 | 3926.90.90 | IA 14/12, não confirmado | Artigo plástico de festa. [IA] | padrão (ver bloco geral) |
| B42 | 7326.20.00 | IA 14/12, não confirmado | Artefato de arame de aço; kit pela característica essencial. [IA] | padrão (ver bloco geral) |
| B43 | 8481.80.99 | IA 14/12, não confirmado | Dispositivo de regulagem de fluxo; confirmar construção. [IA] | padrão (ver bloco geral) |
| B44 | PENDENTE | PENDENTE | PENDENTE . Para as talas B25 e B26, a IA sugeriu 9021.10.10 em 14/12, não confirmado. Validar com o contador. | CEST: PENDENTE; CST: PENDENTE; CSOSN: PENDENTE; CFOP: PENDENTE; Unid.: PENDENTE; Origem: PENDENTE; Natureza: PENDENTE |

### 7.1 Produtos agrupados por NCM (para preencher em bloco; NCM ainda não confirmado)

| NCM | Qtde | Produtos |
|---|---|---|
| 3005.10.90 | 2 | B5, B22 |
| 3304.91.00 | 1 | B23 |
| 3304.99.90 | 1 | B21 |
| 3919.90.90 | 6 | B17, B18, B19, B20, B35, B36 |
| 3926.90.90 | 5 | B1, B2, B4, B34, B41 |
| 6115.10.00 | 1 | B33 |
| 6307.90.90 | 1 | B3 |
| 7117.90.00 | 1 | B40 |
| 7323.93.00 | 3 | B11, B28, B29 |
| 7326.20.00 | 1 | B42 |
| 7326.90.90 | 1 | B30 |
| 7419.80.90 | 5 | B6, B7, B8, B9, B10 |
| 8205.59.00 | 1 | B32 |
| 8214.20.00 | 5 | B12, B13, B14, B15, B16 |
| 8481.80.99 | 1 | B43 |
| 8518.90.90 | 1 | B37 |
| 9021.10.10 | 4 | B24, B25, B26, B27 |
| 9602.00.90 | 2 | B38, B39 |
| 9611.00.00 | 1 | B31 |

Pontos de atenção que a própria base já marcou (não são conclusão minha):
- Itens que a ficha chama de "maior risco: validar": B5 (adesivo nasal, 3005.10.90 ou 3919.90.90), B22 (adesivo de espinhas, 3005.10.90), B24 a B27 (talas e munhequeira, 9021.10.10 ou 6307.90.90), B32 (cortador, 8205.59.00, pode ter ICMS-ST).
- Possível ICMS-ST conforme o estado (Convênio ICMS 142/2018, segundo a ficha): B12 a B16 e B32. A base não diz em que UF a empresa está.
- B1 e B2 são o mesmo produto (regra do Rafael): NCM e demais campos iguais; só mudam marca e SKU. B1 comenta "se for tratado como dispositivo odontológico, revisar o NCM".
- B40 está com 7117.90.00 (IA) e os colares B38 e B39 com 9602.00.90 (escolha do Rafael): a ficha pede padronizar.
- B21 e B23 (cosméticos): a ficha cita CST 04 monofásico "se confirmado o NCM".
- B17: conflito com a aba NCM da planilha (seção 5).
- B44 (tala 002): NCM PENDENTE; a ficha cita 9021.10.10 apenas como sugestão para B25 e B26.

## 8. Outros dados de cadastro (EAN, país, peso, medidas, embalagem) e custo

Fonte: mesmas fichas e, no custo, `10-.../lista-produtos-unicos-2026-12-18.md` (coluna "Custo catálogo", tabela Diorgenes de outubro de 2026, pedido mínimo 20 unidades). "PENDENTE" = a ficha diz que falta. Texto cortado com "…" está completo na ficha. ATENÇÃO: `custos-por-produto-2026-12-18.md` (mesma data) lista como "sem correspondência" B3, B16, B20, B22, B28, B30, B32 e B33, que a lista de produtos únicos traz com custo; as duas fontes divergem e não resolvi. Custo "candidato" ou [CONFIRMAR] não é valor confirmado.

| Cód. | EAN/GTIN | País de origem | Peso do produto | Medidas do produto | Embalagem de envio | Custo (lista de produtos únicos) |
|---|---|---|---|---|---|---|
| B1 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| não encontrado no catálogo |
| B2 | Sem código universal (anúncio #8117839280 criado sem GTIN) | PENDENTE | PENDENTE | PENDENTE | 13 x 5 x 17 cm, 0,07 kg (usado no anúncio #8117839280)| não encontrado no catálogo |
| B3 | PENDENTE | PENDENTE | PENDENTE | Cada fita 3,8 x 8,2 cm | PENDENTE| 14,90 (nome igual: "Mounth tape kit anti ronco 30 fitas") |
| B4 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| 6,00 (nome igual: "Clipe nasal anti ronco com estojo") |
| B5 | PENDENTE | PENDENTE | PENDENTE | Cada adesivo cerca de 66 x 19 mm (adulto) | PENDENTE| 8,00 (adesivo Respire Bem, **pack 10 tiras**) |
| B6 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| candidato 12,90 ("modelo 001") [CONFIRMAR] |
| B7 | PENDENTE | PENDENTE | Cerca de 15 g | 13,5 cm de comprimento, 8 cm de largura, ponta de 1 cm | PENDENTE| não definido |
| B8 | PENDENTE | PENDENTE | Cerca de 15 g | 13,5 x 8 cm, ponta de 1 cm | PENDENTE| candidato 15,90 ("modelo 002") [CONFIRMAR] |
| B9 | PENDENTE | PENDENTE | Cerca de 15 g | 13,5 x 8 cm, ponta de 1 cm | PENDENTE| não definido |
| B10 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| candidato 35,90 ("KIT RASPADOR DE LÍNGUA DE COBRE") [CONFIRMAR] |
| B11 | PENDENTE | PENDENTE | U 28 g; haste 13 g | U: 13,2 x 6,2 cm; haste: 14,7 cm, ponta 2,3 cm | PENDENTE| 14,90 (nome igual: "Raspador de língua de aço inox (2pcs)") |
| B12 | 7898973072055 é o EAN do alicate Palaziun no catálogo da Amazon (de o… | PENDENTE | PENDENTE | 13,5 x 5,8 cm | PENDENTE| candidato 18,00 ("ALICATE CORTADOR DE UNHAS") [CONFIRMAR] |
| B13 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| 29,90 ("CORTADOR DE UNHAS DE AÇO INOX") [CONFIRMAR: avulso, não kit] |
| B14 | PENDENTE | PENDENTE | PENDENTE | Cortadores 5,5 cm (mãos), 6 cm (encravada), 8 cm (pés); lix… | PENDENTE| não definido: 2 candidatos (39,90 "kit cortador e lixa de vidro"; 16,90 "k… |
| B15 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| 29,90 ("ALICATE DE UNHA COM DESENCRAVADOR") |
| B16 | PENDENTE | PENDENTE | 37 g | Comprimento 10,5 cm; lâmina 5 mm; abertura máxima 10 cm; la… | PENDENTE| 24,90 ("ALICATE PROFISSIONAL C/MOLA DE CUTÍCULAS") |
| B17 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| 20,00 ("ADESIVO SILICONE ANTI RUGAS COLO/PEITO", 1 peça) |
| B18 | PENDENTE | PENDENTE | PENDENTE | Testa 14,3 x 6 cm | PENDENTE| 19,00 ("KIT ADESIVO ANTI RUGAS ROSTO/TESTA 3 PCS") |
| B19 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | 22 x 2 x 18 cm, 0,2 kg (usado no ML)| não encontrado no catálogo |
| B20 | PENDENTE | PENDENTE | PENDENTE | 20 x 6 cm | PENDENTE| 15,90 ("ADESIVO ANTI RUGAS PARA PESCOÇO") |
| B21 | PENDENTE | PENDENTE | PENDENTE | Pote de 30 g | PENDENTE| candidato 30,90 ("LANBENA CREME REMOVEDOR DE CRAVOS COMPLETO") [CONFIRMAR] |
| B22 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| 27,90 ("PIMPLE PATCH ADESIVO SECA ESPINHA 120PCS") |
| B23 | PENDENTE | PENDENTE | 40 g (Rafael: "USE 40 G") | Pote de 4 g (Rafael 14/12: "A maquiagem tem 4g"). Descriçõe… | 6 x 4 x 6 cm, 40 g| não definido: 29,90 (SEVICH) ou 24,90 (BLON HAIR), marca não resolvida |
| B24 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| 26,00 ("TALA ORTOPÉDICA POLEGAR/PUNHO") |
| B25 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| 34,90 ("TALA ORTOPÉDICA MINDINHO E ANELAR") |
| B26 | Sem GTIN (isenção aprovada na Amazon) | China (Rafael 14/12) | 300 g (Rafael 14/12) | 8 x 6 x 2,5 cm | 18 x 12 x 4 cm (perfil da Amazon, medidas não confirmadas)| não encontrado no catálogo |
| B27 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| candidato 39,90 ("TALA MUNHEQUEIRA C/ HASTE METAL") [CONFIRMAR] |
| B28 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| 19,90 ("FILTRO DE CAFÉ EM AÇO INOX MODELO 103") |
| B29 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | 15 x 12 x 15 cm, 0,17 kg (usado no anúncio de catálogo)| 34,90 ("FILTRO DE CAFÉ EXTRA GRANDE AÇO INOX 104") |
| B30 | PENDENTE | China (Rafael confirmou na Amazon) | PENDENTE | 49 x 4 x 4 cm (Rafael 14/12; vale para ML, Shopee e Amazon)… | PENDENTE| 20,00 ("SUPORTE PORTA VASSOURAS") |
| B31 | PENDENTE | PENDENTE | PENDENTE | Externo 12,5 x 8 cm; área de impressão 9,5 x 5,7 cm | PENDENTE| candidato 24,90 ("MINI QUADRO/CARIMBO RECORDAÇÕES") [CONFIRMAR] |
| B32 | PENDENTE | PENDENTE | Cerca de 260 g | Comprimento 125 mm; altura ajustável 160 a 190 mm; cabeça 1… | PENDENTE| 44,90 ("RISCADOR/CORTADOR DE VIDROS E CERÂMICAS") |
| B33 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| 46,90 ("MEIA DE ALTA COMPRESSÃO 7/8") |
| B34 | PENDENTE | PENDENTE | PENDENTE | 15,5 x 9 x 5,5 cm; lâminas 5,5 x 1,5 cm; fitas até 50 mm de… | 15 x 7 x 27 cm, 0,223 kg (usado no anúncio de catálogo)| não encontrado no catálogo |
| B35 | 637241894435 (herdado do catálogo no #8141610824: conferir na embalag… | PENDENTE | PENDENTE | PENDENTE | 22 x 2 x 18 cm, 0,16 kg (usado no ML)| não encontrado no catálogo |
| B36 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| não definido: o 20,00 do catálogo é de 1 peça (B17) |
| B37 | PENDENTE | PENDENTE | PENDENTE | Almofada 7 x 7 cm (7 cm de diâmetro) | PENDENTE| candidato 16,00 ("ALMOFADA PARA FONES DE OUVIDO JBL") [CONFIRMAR] |
| B38 | PENDENTE | PENDENTE | PENDENTE | 33 cm (tabela de tamanho TikTok: 33 x 0,6 x 0,6 cm) | PENDENTE| 42,90 ("COLAR DE ÂMBAR INFANTIL 33CM") |
| B39 | PENDENTE | PENDENTE | PENDENTE | 46 cm | 18 x 5 x 15 cm, 0,3 kg (sugestão do ML, não confirmada)| 64,90 ("COLAR DE ÂMBAR ADULTO 46CM") |
| B40 | Mel: 947770803229 (no anúncio #5700580773) | Lituânia (Rafael confirmou 13/12) | PENDENTE | Ajustável de 18 a 25 cm | 18 x 5 x 15 cm, 0,3 kg (Rafael: "a mesma do colar")| não definido: 2 linhas (34,90 fecho rosca 17–19 cm; 34,90 fecho ajustável) |
| B41 | PENDENTE | China (Rafael confirmou na Amazon) | PENDENTE | PENDENTE | PENDENTE| candidato 3,00 ("CANUDINHO LÚDICO", unidade não confirmada) |
| B42 | PENDENTE | PENDENTE | PENDENTE | PENDENTE | PENDENTE| candidato 27,00 ("LUVA DE PROTEÇÃO AÇO INOX") [CONFIRMAR] |
| B43 | PENDENTE | PENDENTE | PENDENTE | 10 cm; mangueira de 1/2" (Rafael: igual ao concorrente do c… | PENDENTE| não encontrado no catálogo |
| B44 | PENDENTE | PENDENTE (a tabela da Diorgenes não informa) | 0,05 kg no anúncio Shopee 22199710614 [CONFIRMAR] | PENDENTE | 10 x 10 x 2 cm, 0,05 kg (Shopee 22199710614) [CONFIRMAR] | 15,00 ("Tala ortopédica ajustável dedos 002", tabela Diorgenes; ver ficha B44) |

ANVISA/registro: pendente na maioria das fichas de saúde e higiene (B3 a B11, B17 a B20, B24 a B27, B33, B35, B36; B22 sem número, segundo `insights-anuncios-2026-12-18.md`); B1 "Não se aplica" na Shopee; B2 "Não se aplica (Rafael)"; B26 "não aplicável (Rafael)". Isso não é dado fiscal, mas trava o cadastro em alguns painéis, então vale conferir junto.

## 9. Ordem sugerida para preencher

Critério: o que mais vendeu no ML primeiro, como pediu o Rafael. Fonte das vendas: `10-.../ml-vendas-ultimos-2-meses-2026-12-18.md` (84 vendas em 2 meses, lidas no painel em 18/12, agrupadas por título; vendas de anúncios com variação não entram por anúncio) e o ranking de anúncios do painel (todas as vendas, "desde sempre"). A ligação de cada anúncio ao código B foi feita pelo CSV (coluna ficha, pelo número do anúncio). Dentro de cada fase, agrupar por NCM para repetir o mesmo cadastro (seção 7.1).

| Fase | Produtos | Por quê | Cuidados que a base registra |
|---|---|---|---|
| 0. Quase pronto | B37, B38, B39 | Único trio com NCM e demais campos fiscais sem marca de IA (Rafael). B37 é o maior volume do TikTok (155 vendas no anúncio 1737561513634006456, `insights-anuncios-2026-12-18.md`). | Faltam peso, embalagem, EAN, país e, no B37, marca e SKU. B38/B39: SKU pendente. |
| 1a. Mais vendidos no ML | B21 (Lanbena; ML #6429180934, #4661327007, #6429105248; 6 un em 2 meses e 3 das primeiras posições do ranking) | Maior venda do ML. | Marca Lanbena aguarda aprovação na Amazon. NCM 3304.99.90 e CST 04 são sugestão de IA, a validar. |
| 1b. | B23 pó capilar (#3899858831189779 e #393269006354704; 7 un em 2 meses) e B22 adesivo de espinhas (#1206502372830866; 8 un) | Venda alta em 2 meses. | B22 é "maior risco" (3005.10.90) e não tem ANVISA/marca; B23 sem EAN/país. Peso do pó: 3 g no título e 4 g na ficha (`insights-anuncios-2026-12-18.md`). |
| 1c. | B12 (alicate de cabo preto, #6430427076; 6 un) e B13 (Futurinox, #6430375324) | 6 un em 2 meses e posições no ranking. | Possível ICMS-ST e CEST (B12 a B16): precisa da UF e do contador. EAN do B12 é de outro vendedor: não usar. |
| 1d. | B1 e B2 protetor bucal (#6546704231469906, #6429858546; 4+3+2 un) | Vendas em 2 meses. | Mesmo produto: um NCM só. Não confundir com o moldável (M1). |
| 1e. | B41 kit 20 óculos (#8731696155196879; 3 un), B30 suporte de vassouras (#6440021440, ranking), B24 tala de dedo (#4517126827; 2 un), B32 cortador de cerâmica (2 un), B3 anti ronco (#3933172899571664; 2 un), B6 kit raspador (#6430430222, ranking) | Vendas e ranking. | B24 é ortopédico: NCM de maior risco. B30, B41 têm país confirmado (China). |
| 2. Venda pequena (1 a 3 un) | B17 a B20, B35, B36 (anti-rugas), B33 (meia), B40 (pulseira âmbar), B15 (desencravador), B43 (bico) | Citados no painel com 1 a 3 un. Produtos de silicone (6 fichas) dividem o mesmo NCM sugerido. | Conflito do NCM de B17 (seção 5). B33: revisão humana de saúde nos títulos. |
| 3. Demais com ficha | B4, B5, B7, B8, B9, B10, B11, B14, B16, B25, B26, B27, B28, B29, B31, B34, B42, B44 | Sem venda registrada nas fontes lidas ou sem dado de venda. | Talas e munhequeira: NCM e ANVISA em aberto. B44 ainda sem SKU único. |
| 4. Sem ficha | 191 títulos, 349 anúncios, mais 28 do ML "nao consta" | Não há dado fiscal na base; precisam de ficha primeiro. | Começar pelos de mais anúncios sem ficha (piscina inflável 10, torneira curva 7, pazinha de gato 7 etc.). |

Ordem por plataforma sugerida: Mercado Livre (188 anúncios sem dados fiscais, exigência declarada pelo Rafael); TikTok Shop (maior base, 463 anúncios, e o formulário já pede NCM, CFOP, CST, origem, CSOSN e unidade); Shopee (campo opcional, segundo os arquivos S41 a S56); Amazon por último (conta em risco e sem EAN confirmado). Essa ordem é proposta, não decisão.

Registro no GitHub depois de preencher: para cada produto e plataforma, anotar campo, valor, fonte (quem confirmou), data e a lista de anúncios atualizados, como pede REGRAS-DO-PROJETO.md.

## 10. Perguntas para o Rafael

1. Qual é o regime tributário da empresa (Simples Nacional, MEI, outro)? As fichas usam CSOSN 102 (Simples), mas só como sugestão de IA.
2. Qual CNPJ emite a nota em cada conta (ML Compre Melhor, Achados do Kin, Rafael, Bazinha, Dmafra, TelosShop; Shopee; TikTok; Amazon; Magalu)? Os 188 anúncios sem dados fiscais são de qual conta? É a conta com os 201 anúncios do CSV (188 ativos)?
3. Existe contador? Quem confirma NCM, CEST, CST e CFOP: o contador, o Rafael ou o sistema emissor? Qual sistema emite as notas hoje?
4. Você tem as notas de compra (XML ou PDF) da Diorgenes? A nota de entrada traz NCM, origem e CFOP de cada item, e é a fonte mais segura para confirmar origem e NCM.
5. A origem 2 (importado, comprado no mercado interno) vale para todos os produtos da Diorgenes? Só o B37 está confirmado ("importado comprado no Brasil"). Algum produto é nacional (por exemplo B21 Lanbena, B31 carimbo)?
6. Em que estado a empresa está registrada? Preciso disso para ICMS-ST em B12 a B16 e B32 (alicates, cortadores e cortador de cerâmica).
7. NCM do silicone anti-rugas (B17 a B20, B35, B36): vale 3926.90.90 (sua aba NCM, só B17) ou 3919.90.90 (sugestão de IA nas seis fichas)? E a pulseira de âmbar B40 (7117.90.00 da IA) deve seguir os colares (9602.00.90, escolha sua)?
8. De onde veio o NCM 9003.90.90 das almofadas de nariz de óculos e o 9602.00.90 dos colares? Se vieram de nota ou do contador, registro como confirmado e com fonte.
9. Para os produtos de saúde (B1, B2, B3, B4, B5, B22, B24 a B27, B33, B44), o contador ou o fornecedor confirma o enquadramento (ortopédico, adesivo, têxtil, plástico) e o que a Shopee, o TikTok e o ML exigem de registro ANVISA?
10. Kits (B10, B14, B18, B19 etc.) entram como 1 UN com o NCM do item principal, como as fichas sugerem? E o EAN: usamos "sem GTIN" quando a embalagem não tem código, ou há códigos nas embalagens que posso registrar?
11. O país de origem (campo comercial) está pendente em 40 fichas. Você consegue confirmar pela embalagem ou pelo fornecedor?
12. Os produtos sem ficha (349 anúncios) entram nesta rodada fiscal ou depois de criar as fichas?
13. Posso tratar a hipótese "188 = 201 menos 13 inativos" como correta, ou você pode me dar a lista dos 188 do painel?

## Histórico

- 18/12/2026: arquivo criado a partir do levantamento de dados fiscais (fichas 11-, CSV da parte 9, arquivos de 10-, 13-, tiktok-cadastros, e planilhas da área de trabalho). Motivo: Rafael definiu como próximo trabalho preencher os dados fiscais e atualizar o GitHub. Nenhum outro arquivo foi alterado; nenhum dado foi inventado ou preenchido em painel.

## Respostas do Rafael (18/12/2026)
1. Regime: MEI. 2. Quem confirma NCM: ChatGPT (não há contador). 3. CNPJ 65.062.571/0001-04. 4. Tem as notas de compra, mas elas não trazem NCM. 5. Origem: importados, comprados no Brasil (origem 2). 6. Silicone anti-rugas: seguir as fichas do GitHub (3919.90.90). Perguntas 7 a 13 seguem em aberto (UF, EAN, saúde/ANVISA, kits, origem por produto, 349 sem ficha).

## Consulta ao ChatGPT, Fase 1 (18/12/2026)
Pedido enviado pelo Chrome do Rafael ao ChatGPT (conta do Rafael), só com nome e descrição dos produtos (sem CNPJ). **Premissas que o próprio ChatGPT assumiu: empresa em São Paulo (SP), venda a consumidor final.** A UF real não foi informada: confirmar com o Rafael. Resposta lida parcialmente (a tela ainda gerava o fim). **Validação pelo ChatGPT, sem contador.** Alertas do próprio ChatGPT: NCM, CEST e ICMS-ST são coisas diferentes; usar CSOSN 500 só se a nota de compra mostrar ICMS-ST já retido (senão 102).

| Produto (código) | NCM | CEST | CSOSN | PIS/COFINS | Certeza / observação |
|---|---|---|---|---|---|
| Creme removedor de cravos Lanbena (B21) | 3304.99.90 | 20.015.00 | 102 (500 se ST retido na compra) | CST 04 (monofásico, se confirmado o NCM) | NCM igual à ficha. Regularização ANVISA como cosmético a verificar |
| Pó de sombra capilar (B23) | 3304.91.00 | 20.013.00 | 102 (500 se ST retido) | CST 04 (monofásico) | NCM igual à ficha |
| Patch de espinhas com ácido salicílico (B22) | 3005.10.10 (ou 3005.10.90) | 13.010.00 / 13.010.01 | 102 | 49 (ou 04 se 3005.10.10) | **Divergência com a ficha (3005.10.90). Certeza baixa a média**; verificar se é dispositivo médico (ANVISA) |
| Alicate cortador de unha (B12) | 8214.20.00 | 20.055.00 | 102 ou 500 | 49 | NCM igual à ficha; sem ANVISA |
| Cortador de unhas grande com lixa (B13) | 8214.20.00 | 20.055.00 | 102 ou 500 | 49 | NCM igual à ficha |
| Protetor bucal de silicone (B1/B2) | **a confirmar** (a ficha tem 3926.90.90) | não determinado | 102 | 49 | ChatGPT não classificou; pode exigir regularização como dispositivo médico |

CFOP indicado: 5102 (venda dentro do estado) e 6108 (interestadual a consumidor final não contribuinte); 6102 se o comprador for contribuinte. Unidade: UN.

**Pendências desta consulta:** UF da empresa; confirmar CSOSN 102 ou 500 de cada produto pela nota de compra (se há ICMS-ST retido); decidir NCM do patch (B22) e do protetor bucal (B1/B2) antes de preencher; nada foi preenchido em painel ainda.

## Respostas do Rafael, parte 2 (18/12/2026) e formulário fiscal do ML
- UF: São Paulo. CSOSN: 102. Não é preciso nova consulta ao ChatGPT para o adesivo (B22) e o protetor (B1/B2): usar o NCM das fichas e marcar "validar".
- **Formulário do ML** (aberto só para leitura, a partir de uma venda; nada foi salvo): fica em "Cadastro de dados fiscais do produto" (por venda/anúncio), primeiro pergunta "apenas um produto" ou "kit/combo". Campos: Código (SKU), EAN/GTIN, Custo unitário (opcional), Nome do produto na NF-e, Peso líquido, Peso bruto, Unidade de medida comercial, NCM, CEST, Tipo de origem, Origem, Chave da FCI (opcional), Ex. da TIPI (opcional), CSOSN do ICMS (já vem 102), Código de Benefício Fiscal. Não há campo de PIS/COFINS no formulário.
- Dados que a base **não tem** e o formulário pede: peso líquido e peso bruto de quase todos os produtos, EAN/GTIN. O ML diz que o peso só aparece nas notas do Full.
