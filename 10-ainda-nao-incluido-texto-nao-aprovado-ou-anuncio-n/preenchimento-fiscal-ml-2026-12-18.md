# Preenchimento fiscal do Mercado Livre: proposta linha a linha (18/12/2026)

Status: PROPOSTA de preenchimento, não aprovada. Nada foi preenchido na planilha, em painel ou em marketplace. Este arquivo só liga cada linha da planilha fiscal do ML ao produto da base (B1 a B44) e propõe os valores por coluna, com a fonte de cada um.

Planilha lida (cópia, original intacto): `Dados_Fiscais-2026_12_19.xlsx`, aba "Produtos únicos", 429 linhas de dados (linhas 4 a 432), cabeçalho na linha 2, ajuda na linha 3. Abas do arquivo: "Ajuda", "Produtos únicos" e duas abas ocultas ("hidden" e "list-data", que guardam as listas de opções). As abas são protegidas: só as células brancas (desbloqueadas) aceitam edição.

Fontes da base: `REGRAS-DO-PROJETO.md` (seção "Dados fiscais: respostas do Rafael", 18/12/2026), `levantamento-dados-fiscais-2026-12-18.md`, fichas `11-...` (seções "Histórico – Dados fiscais" de B1, B2, B12, B13, B21, B22, B23 e a tabela de cadastro de B1 a B44) e o CSV `12-.../planilha-anuncios-todas-plataformas-2026-12-18.csv` (coluna ficha).

Regra seguida: nenhum NCM, CEST, peso ou EAN foi inventado. Valor que não está na base ficou vazio e entrou nas pendências. Linhas já preenchidas na planilha NÃO são alteradas aqui; as divergências delas estão na seção 6.

Premissas do Rafael (18/12/2026) usadas em todas as linhas a preencher: regime MEI (Simples Nacional), CNPJ 65.062.571/0001-04, UF São Paulo, produtos importados comprados no Brasil (origem 2), CSOSN 102, unidade UN, NCM validado pelo ChatGPT e sem contador. Validação sempre registrada como "validada pelo ChatGPT, sem contador".

## 1. Resumo e totais

A planilha tem 429 linhas (426 anúncios MLB distintos; só o anúncio MLB4518133893, a luva, tem 4 variações P, M, G e GG, em 4 linhas). Das 429 linhas, 15 já estavam preenchidas (colunas K a W) e 414 estão vazias. As colunas I (CSOSN de transferência) e Z (Revenda) já vêm com 400 e "Não" em todas as linhas e não precisam de ação.

| Grupo | O que é | Fichas | Linhas | A preencher (vazias) | Já preenchidas |
|---|---|---|---|---|---|
| A1 | NCM igual entre ficha e ChatGPT (consulta de 18/12) | B12, B13, B21, B23 | 60 | 58 | 2 (B21) |
| A2 | NCM decidido pelo Rafael, sem consulta ao ChatGPT | B17, B18, B19, B20, B35, B36 (silicone 3919.90.90), B37, B38, B39 | 62 | 60 | 2 (B17) |
| **A (total)** | pode preencher já | 13 fichas | **122** | **118** | 4 |
| B-PROT | protetor bucal, NCM da ficha, "validar" | B1, B2 | 11 | 4 | 7 |
| B-ADES | adesivo de espinhas, NCM da ficha, "validar" | B22 | 2 | 2 | 0 |
| B-SAUDE | saúde e ortopédicos, "validar" | B3, B4, B5, B24, B25, B26, B27, B33 | 46 | 46 | 0 |
| B-ST | possível ICMS-ST em SP, "validar" | B14, B15, B16, B32 | 17 | 17 | 0 |
| B-IA | NCM só de sugestão da IA em 14/12, sem consulta de 18/12 | B6 a B11, B28 a B31, B34, B40, B41, B42, B43 | 82 | 80 | 2 (B42) |
| **B (total)** | preencher marcando "validar" | 30 fichas | **158** | **149** | 9 |
| C-SEMFICHA | produto sem ficha B (não preencher) | nenhuma | 146 | 146 | 0 |
| C-M1 | protetor moldável (sem ficha; não copiar o fiscal do B1) | M1 | 2 | 0 | 2 |
| C-B44 | tem ficha, mas NCM PENDENTE | B44 | 1 | 1 | 0 |
| **C (total)** | não preencher | | **149** | **147** | 2 |
| **Total** | | 44 fichas + sem ficha | **429** | **414** | **15** |

Todas as 44 fichas (B1 a B44) aparecem na planilha. Ligação linha a ficha: 281 linhas ligadas a uma ficha, 2 do moldável M1 e 146 sem ficha. Das 281, 224 vêm da ligação já feita no CSV (193 pelo identificador do anúncio ou da família, 31 "pelo título" do próprio CSV) e 57 foram ligadas aqui por título e SKU (47 delas em anúncios que o CSV marca como "sem ficha" ou "nao consta"; a coluna "Ligação" da seção 8 mostra o caso de cada linha).

Atenção ao grupo B-IA: o Rafael definiu que quem confirma o NCM é o ChatGPT. Dos 44 produtos, a consulta de 18/12 (Fase 1) cobriu só B1, B2, B12, B13, B21, B22 e B23. Os demais NCM vêm da sugestão do ChatGPT de 14/12 que está nas fichas. Recomendo uma consulta "Fase 2" ao ChatGPT para o grupo B antes do envio da planilha, e registrar "validado pelo ChatGPT, sem contador" na ficha.

## 2. Como a planilha funciona

### 2.1 Colunas (linha 2 = cabeçalho)

| Col. | Cabeçalho | Edição | Regra lida no arquivo |
|---|---|---|---|
| A | Erros | ML | vazia; o ML preenche após o envio |
| B a G | Código do anúncio, descrição, User product id, Family Id, Variedade, VARIATION_ID | travadas | só leitura |
| H | Código do produto (SKU) | editável | ajuda: "se tiver, é importante informar; caso contrário, definiremos um". Já vem preenchido em 412 das 429 linhas; 17 linhas sem SKU |
| I | CSOSN de transferência | travada | 400 em todas as linhas |
| J | EAN | editável (texto) | 8 a 14 dígitos |
| K | Tipo de origem | editável, lista fechada | ver 2.3 |
| L | Origem | editável, lista fechada | ver 2.3 |
| M | NCM | editável (texto) | ajuda: "na nota fiscal de compra do fornecedor". Nas linhas já preenchidas está com 8 dígitos sem pontos |
| N | Exceção da tabela IPI | editável | 3 números, opcional |
| O | CEST | editável (texto) | nas linhas já preenchidas está com 7 dígitos sem pontos (ex.: 2804000). Duas linhas preenchidas estão sem CEST |
| P | Código do produto na Anvisa | editável | consultar o serviço da Anvisa |
| Q | Motivo da isenção | editável | se o produto está isento de código na Anvisa |
| R | Descrição do produto para NF-e | editável | só aparece na NF-e |
| S | Unidade de medida comercial | editável (texto) | "até 6 caracteres" |
| T | Peso líquido | editável, formato 0.000 | só o produto, sem embalagem |
| U | Peso bruto | editável, formato 0.000 | produto com a embalagem de envio |
| V | Custo do produto | editável, formato 0.00 | usado em NF de transferência e seguro |
| W | CSOSN de venda | editável, lista fechada | ver 2.3 |
| X | Chave da FCI | editável | 36 dígitos, opcional |
| Y | Regra tributária | editável | regra IBS/CBS, IPI e ICMS; pensada para quem muda para o Regime Normal (não se aplica ao MEI) |
| Z | Revenda | editável, lista "Sim,Não" | já vem "Não" |
| AA a AF | ICMS-ST retido anteriormente (base, ICMS próprio, ICMS ST, FCP, UFs) | editáveis | só se a nota de compra tiver ICMS-ST retido |
| AG | Desconto de PIS/COFINS | editável | só para CST 40, 41, 50 e 60 |

O arquivo não diz a unidade do peso: o formato é 0.000 e os valores já preenchidos (0.1 e 0.12) indicam quilos. Conferir no painel antes de enviar. A aba "Kit" citada na ajuda não existe neste arquivo (só "Produtos únicos"), então kits como B10, B14, B15, B18, B19, B35, B36, B37 e B41 entram como produto único, 1 UN. Confirmar se o ML pede composição do kit.

### 2.2 O que a planilha EXIGE e os erros que o ML apontaria

O arquivo não traz marca de "obrigatório" nem mensagens de erro (a coluna A "Erros" só é preenchida pelo ML depois do envio). Dois sinais dentro do arquivo:

- As colunas K (Tipo de origem), L (Origem), W (CSOSN de venda) e Z (Revenda) têm lista fechada com bloqueio ("errorStyle stop"): só aceitam o texto exato da lista, e há formatação condicional que destaca os valores de partida "Selecione" (L e W), "00" (K) e "null" (Z). Tratar K, L, W e Z como exigidas. Em 414 linhas, K, L e W estão vazias; Z já está "Não".
- O formulário do ML aberto pelo Rafael pede: nome do produto na NF-e, peso líquido, peso bruto, unidade, NCM, CEST, tipo de origem, origem, CSOSN. Marcados como opcionais no formulário: custo unitário, chave da FCI e Ex. da TIPI. Nas 15 linhas já preenchidas há 11 sem EAN e 2 sem CEST; se o ML aceitou essas linhas como completas, não sei: [não verificado].

Conjunto mínimo que proponho preencher por linha: K, L, M, R, S, W; mais T, U e O só quando a base tem o valor. Deixar vazias: H (o ML define), J, N, P, Q, V, X, Y, AA a AG.

Erros que o ML provavelmente apontaria se enviássemos hoje (hipóteses, não verificadas):
1. K, L, W vazias ou fora da lista (414 linhas).
2. NCM vazio ou com pontos/menos de 8 dígitos (M).
3. Descrição para NF-e e unidade vazias (R, S); unidade acima de 6 caracteres.
4. Peso líquido e bruto vazios (T, U): a base só tem peso para 16 das 44 fichas (seção 7).
5. EAN fora de 8 a 14 dígitos (J), se algum for colado.
6. Código da Anvisa (P) ou motivo de isenção (Q) para saúde e cosméticos: a base não tem (seção 7).

### 2.3 Opções válidas das listas (extraídas da planilha)

Tipo de origem (coluna K; lista fixa da validação):
1. Nacional
2. Revendedor
3. Fabricação própria
4. Importação direta
5. Importado adquirido no Brasil
6. Fabricante

Origem (coluna L; lista = aba "list-data", linha 1, células A1 a I1):
- 0 - Nacional, exceto as indicadas nos códigos 3 a 5
- 1 - Estrangeira - Importação direta, exceto a indicada no código 6
- 2 - Estrangeira - Adquirida no mercado interno, exceto a indicada no código 7
- 3 - Nacional, mercadoria ou bem com conteúdo de importação superior a 40%
- 4 - Nacional, produção conforme processos produtivos básicos
- 5 - Nacional, mercadoria ou bem com conteúdo de importação menor ou igual a 40%
- 6 - Estrangeira - Importação direta, sem similar nacional, incluída na lista da Resolução CAMEX
- 7 - Estrangeira - Adquirida no mercado interno, sem similar nacional, incluída na lista da Resolução CAMEX
- 8 - Nacional, mercadoria ou bem com conteúdo de importação superior a 70%

(A aba oculta "hidden" tem uma versão mais longa dos mesmos 9 textos; a validação usa a de "list-data". Para o código 2 os dois textos são iguais.)

CSOSN de venda (coluna W; "list-data", células A2 a C2). O código 500 (ICMS-ST já retido) NÃO existe na lista:
- 102 - Tributada pelo Simples Nacional sem permissão de crédito
- 300 - Imune
- 400 - Não tributada pelo Simples Nacional

Revenda (coluna Z): Sim, Não.

## 3. Valores padrão para toda linha a preencher (grupos A e B)

| Coluna | Valor exato | Fonte |
|---|---|---|
| K Tipo de origem | `Importado adquirido no Brasil` | Rafael 18/12: importados, comprados no Brasil; mesmo texto já usado nas linhas preenchidas |
| L Origem | `2 - Estrangeira - Adquirida no mercado interno, exceto a indicada no código 7` | Rafael 18/12 (origem 2) |
| S Unidade | `UN` | Rafael 18/12; fichas |
| W CSOSN de venda | `102 - Tributada pelo Simples Nacional sem permissão de crédito` | Rafael 18/12 |
| Z Revenda | `Não` (já preenchido) | planilha |
| M NCM | 8 dígitos sem pontos (seção 4) | ficha / ChatGPT / Rafael |
| O CEST | 7 dígitos sem pontos, só onde a base tem (seção 4) | ficha / ChatGPT |
| R Descrição NF-e | texto curto da seção 4, sem marca inventada | proposta desta análise |
| T, U Pesos | só onde a base tem (seção 4) | fichas |
| J EAN, N, P, Q, V, X, Y, AA a AG | vazio | sem dado na base |

Observação sobre CFOP, CST de PIS/COFINS e natureza da operação: não existem na planilha (o ML calcula). Ficam apenas registrados nas fichas (CFOP 5102 em SP e 6108 fora de SP; CST 49, ou 04 monofásico em B21 e B23).

## 4. Perfil fiscal por ficha

"Linhas" = total na planilha / a preencher (vazias) / já preenchidas. Peso em quilos. "vazio" = a base não tem o valor.

| Ficha | Produto | Grupo | M NCM | O CEST | R Descrição NF-e | T Peso líquido | U Peso bruto | Linhas | Fonte e observação |
|---|---|---|---|---|---|---|---|---|---|
| B1 | Protetor bucal anti ronco e anti bruxismo com estojo (Goodsmile) | B-PROT | 39269090 | vazio | Protetor bucal de silicone com estojo | vazio | 0.070 | 8 / 1 / 7 | bruto: embalagem 13x5x17 cm 0,07 kg (ficha B2/B1) |
| B2 | Protetor bucal alinhador anti ronco e anti bruxismo com estojo (DENTEFELIZ) | B-PROT | 39269090 | vazio | Protetor bucal de silicone com estojo | vazio | 0.070 | 3 / 3 / 0 | bruto: embalagem 13x5x17 cm 0,07 kg (ficha B2, anúncio #8117839280) |
| B3 | Fita anti ronco para boca, 30 un | B-SAUDE | 63079090 | vazio | Fita adesiva para boca, 30 unidades | vazio | vazio | 4 / 4 / 0 |  |
| B4 | Clip dilatador nasal, kit 2 un | B-SAUDE | 39269090 | vazio | Clip dilatador nasal reutilizável | vazio | vazio | 24 / 24 / 0 |  |
| B5 | Adesivo nasal anti ronco (Respire Bem) | B-SAUDE | 30051090 | vazio | Adesivo nasal em tira | vazio | vazio | 7 / 7 / 0 | NCM alternativo na ficha: 3919.90.90 se for só tira adesiva |
| B6 | Raspador de língua de cobre (caixa Tongue Scraper) | B-IA | 74198090 | vazio | Raspador de língua de cobre | vazio | vazio | 2 / 2 / 0 |  |
| B7 | Raspador de língua de cobre premium, formato U | B-IA | 74198090 | vazio | Raspador de língua de cobre | 0.015 | vazio | 12 / 12 / 0 | líquido: "cerca de 15 g" (ficha B7) |
| B8 | Raspador de língua de cobre adulto e infantil | B-IA | 74198090 | vazio | Raspador de língua de cobre | 0.015 | vazio | 4 / 4 / 0 | líquido: "cerca de 15 g" (ficha B8) |
| B9 | Raspador de língua 100% cobre ayurveda, embalagem zip | B-IA | 74198090 | vazio | Raspador de língua de cobre | 0.015 | vazio | 2 / 2 / 0 | líquido: "cerca de 15 g" (ficha B9) |
| B10 | Kit raspador de língua de cobre 3 peças + estojo | B-IA | 74198090 | vazio | Kit raspador de língua de cobre, 3 peças | vazio | vazio | 2 / 2 / 0 |  |
| B11 | Kit raspador de língua de aço inox 2 peças | B-IA | 73239300 | vazio | Kit raspador de língua de aço inox, 2 peças | 0.041 | vazio | 6 / 6 / 0 | líquido derivado: 28 g (U) + 13 g (haste) da ficha B11, sem a bolsinha; conferir |
| B12 | Alicate cortador de unhas, ponta curva, mola dupla | A1 | 82142000 | 2005500 | Alicate cortador de unhas | vazio | vazio | 9 / 9 / 0 | EAN da ficha é de outro vendedor: não usar |
| B13 | Cortador de unhas inox, abertura grande (Futurinox) | A1 | 82142000 | 2005500 | Cortador de unhas de aço inox | vazio | 0.030 | 9 / 9 / 0 | bruto: embalagem 8x1x1 cm 0,03 kg (painel ML22, 18/12) |
| B14 | Kit cortador de unhas 3 cortadores + lixa + estojo | B-ST | 82142000 | 2005500 | Kit cortador de unhas com lixa e estojo | vazio | vazio | 4 / 4 / 0 |  |
| B15 | Kit alicate + desencravador de unha, 2 peças | B-ST | 82142000 | 2005500 | Kit alicate e desencravador de unhas | vazio | vazio | 5 / 5 / 0 |  |
| B16 | Alicate de cutículas Pro Level inox 304 | B-ST | 82142000 | 2005500 | Alicate de cutículas | 0.037 | vazio | 4 / 4 / 0 | líquido: 37 g (ficha B16) |
| B17 | Adesivo de silicone para colo e peito, 1 peça | A2 | 39199090 | vazio | Adesivo de silicone reutilizável para colo e peito | vazio | vazio | 13 / 11 / 2 |  |
| B18 | Kit de silicone testa e olhos, 3 peças | A2 | 39199090 | vazio | Kit adesivos de silicone para testa e olhos, 3 peças | vazio | vazio | 7 / 7 / 0 |  |
| B19 | Kit de silicone completo, 5 peças | A2 | 39199090 | vazio | Kit adesivos de silicone, 5 peças | vazio | 0.200 | 4 / 4 / 0 | bruto: embalagem 22x2x18 cm 0,2 kg (usado no ML, ficha B19) |
| B20 | Adesivo de silicone para pescoço, 1 peça | A2 | 39199090 | vazio | Adesivo de silicone reutilizável para pescoço | vazio | vazio | 7 / 7 / 0 |  |
| B21 | Máscara removedora de cravos Lanbena 30 g + 60 papéis + pincel | A1 | 33049990 | 2001500 | Máscara removedora de cravos 30 g com papéis | vazio | vazio | 10 / 8 / 2 | CEST: certeza média (ChatGPT 18/12) |
| B22 | Adesivo curativo para espinhas, 120 patches | B-ADES | 30051090 | vazio | Adesivo para espinhas, 120 unidades | vazio | vazio | 2 / 2 / 0 | CEST na base é incerto (13.010.00 / 13.010.01): vazio |
| B23 | Pó capilar Palaziun (falhas no cabelo e na barba) | A1 | 33049100 | 2001300 | Pó capilar para falhas no cabelo e na barba | vazio | 0.040 | 32 / 32 / 0 | bruto: embalagem 6x4x6 cm 40 g (ficha B23; Rafael "usar 40 g"); líquido pendente (pote de 4 g x 40 g) |
| B24 | Tala ortopédica para polegar | B-SAUDE | 90211010 | vazio | Tala ajustável para dedo | vazio | vazio | 2 / 2 / 0 | Ficha: faixa têxtil simples seria 6307.90.90 |
| B25 | Tala para dedo mindinho e anelar | B-SAUDE | 90211010 | vazio | Tala ajustável para dedo mindinho e anelar | vazio | vazio | 1 / 1 / 0 |  |
| B26 | Órtese inteligente para dedo (Tala Smart) | B-SAUDE | 90211010 | vazio | Órtese ajustável para dedo | 0.300 | vazio | 2 / 2 / 0 | líquido: 300 g (Rafael 14/12, Amazon); parece alto para 8x6x2,5 cm: conferir |
| B27 | Munhequeira com tala | B-SAUDE | 90211010 | vazio | Munhequeira com tala | vazio | vazio | 2 / 2 / 0 |  |
| B28 | Coador de café em aço inox 103 | B-IA | 73239300 | vazio | Coador de café em aço inox | vazio | vazio | 7 / 7 / 0 |  |
| B29 | Coador de café em aço inox 104 extra grande | B-IA | 73239300 | vazio | Coador de café em aço inox, extra grande | vazio | 0.170 | 3 / 3 / 0 | bruto: embalagem 15x12x15 cm 0,17 kg (anúncio de catálogo, ficha B29) |
| B30 | Suporte organizador de vassouras em aço inox, 9 pontos | B-IA | 73269090 | vazio | Suporte para vassouras em aço inox | vazio | vazio | 3 / 3 / 0 |  |
| B31 | Carimbo almofada para lembranças de bebê e pet | B-IA | 96110000 | vazio | Carimbo almofada para lembranças | vazio | vazio | 2 / 2 / 0 |  |
| B32 | Cortador manual 2 em 1 para cerâmica e vidro | B-ST | 82055900 | 0801000 | Cortador manual de cerâmica e vidro | 0.260 | vazio | 4 / 4 / 0 | líquido: "cerca de 260 g" (ficha B32) |
| B33 | Meia de compressão 7/8 18-23 mmHg | B-SAUDE | 61151000 | vazio | Meia de compressão 7/8 | vazio | vazio | 4 / 4 / 0 |  |
| B34 | Aplicador de fita adesiva (durex) para caixas | B-IA | 39269090 | vazio | Aplicador manual de fita adesiva | vazio | 0.223 | 3 / 3 / 0 | bruto: embalagem 15x7x27 cm 0,223 kg (anúncio de catálogo, ficha B34) |
| B35 | Kit de silicone peito, testa e olhos, 4 peças | A2 | 39199090 | vazio | Kit adesivos de silicone, 4 peças | vazio | 0.160 | 3 / 3 / 0 | bruto: embalagem 22x2x18 cm 0,16 kg (usado no ML, ficha B35); EAN herdado do catálogo: não usar |
| B36 | Kit 2 adesivos de silicone para colo e peito | A2 | 39199090 | vazio | Kit 2 adesivos de silicone para colo e peito | vazio | vazio | 2 / 2 / 0 |  |
| B37 | Kit espuma para fone (Tune600, T450, T500...) | A2 | 85189090 | 2105700 | Kit espuma para fone de ouvido | vazio | vazio | 20 / 20 / 0 |  |
| B38 | Colar de âmbar báltico infantil 33 cm | A2 | 96020090 | vazio | Colar de âmbar báltico infantil | vazio | vazio | 2 / 2 / 0 |  |
| B39 | Colar de âmbar báltico adulto 46 cm | A2 | 96020090 | vazio | Colar de âmbar báltico adulto | vazio | vazio | 4 / 4 / 0 | bruto 0,3 kg é só sugestão do ML (não confirmada): vazio |
| B40 | Pulseira/tornozeleira de âmbar báltico adulto | B-IA | 71179000 | vazio | Pulseira de âmbar báltico | vazio | 0.300 | 13 / 13 / 0 | bruto: 0,3 kg, Rafael "a mesma do colar"; NCM em conflito com os colares (9602.00.90): padronizar antes |
| B41 | Kit 20 óculos canudo de festa | B-IA | 39269090 | vazio | Kit óculos canudo para festa | vazio | vazio | 8 / 8 / 0 |  |
| B42 | Luva anti corte com fios de aço + luva de algodão | B-IA | 73262000 | vazio | Luva anti corte com fios de aço | vazio | vazio | 10 / 8 / 2 | Já há 2 linhas preenchidas com NCM 73269090 e origem Nacional: conflito |
| B43 | Bico esguicho de mangueira (cobre/dourado) | B-IA | 84818099 | vazio | Bico esguicho para mangueira | vazio | vazio | 5 / 5 / 0 |  |
| B44 | Tala ortopédica ajustável para dedos 002 | C-B44 | vazio | vazio | vazio | vazio | vazio | 1 / 1 / 0 | NCM PENDENTE na ficha |

## 5. Os três grupos

### Grupo A: pode preencher já (122 linhas; 118 vazias)

Critério: o NCM tem uma decisão registrada (ChatGPT em 18/12 igual à ficha, ou decisão do Rafael).

- A1, NCM confirmado pelo ChatGPT (Fase 1, 18/12) e igual ao da ficha: B12 e B13 (8214.20.00, CEST 20.055.00), B21 (3304.99.90, CEST 20.015.00, certeza média) e B23 (3304.91.00, CEST 20.013.00).
- A2, decisão do Rafael: B17, B18, B19, B20, B35 e B36 (silicone anti-rugas, 3919.90.90: "seguir o das fichas do GitHub", 18/12, e não os 3926.90.90 da aba NCM da planilha de preços); B37 (8518.90.90, CEST 21.057.00), B38 e B39 (9602.00.90, sem CEST), com NCM e CEST sem marca de IA nas fichas (13-README). Para o silicone a ficha ainda avisa "se não for autoadesiva, revisar"; B37 a B39 não passaram pela consulta de 18/12.
- Cuidados que valem mesmo no grupo A: B12 e B13 podem ter ICMS-ST em SP; o ChatGPT disse para usar CSOSN 500 só se a nota de compra mostrar ICMS-ST já retido, e a planilha não oferece 500 (seção 2.3). B21 e B23 são cosméticos: ANVISA a verificar (seção 7). B23: o peso do pote (4 g) e o "usar 40 g" estão em conflito para o peso líquido; usei 40 g só como peso bruto.

### Grupo B: preencher, marcando "validar" (158 linhas; 149 vazias)

- B-PROT (B1 e B2, mesmo produto): NCM 3926.90.90 da ficha, como o Rafael mandou usar. O ChatGPT NÃO classificou e avisou que pode ser dispositivo médico/odontológico (regularização ANVISA). CEST não determinado: vazio. Há 7 linhas já preenchidas com outros valores (seção 6).
- B-ADES (B22, adesivo de espinhas): NCM 3005.10.90 da ficha, como o Rafael mandou. O ChatGPT indicou 3005.10.10 ou 3005.10.90, certeza baixa a média; CEST 13.010.00 ou 13.010.01 incerto: vazio. Pode ser dispositivo médico.
- B-SAUDE: B3, B4, B5 (adesivo nasal; a ficha cita 3919.90.90 como alternativa), B24 a B27 (talas e munhequeira, 9021.10.10; a ficha cita 6307.90.90 para faixa têxtil simples) e B33 (meia de compressão). Itens de "maior risco" nas fichas.
- B-ST: B14, B15, B16 (8214.20.00, CEST 20.055.00) e B32 (8205.59.00, CEST 08.010.00). Mesmo NCM do B12 e B13, mas sem consulta de 18/12, e possível ICMS-ST em SP.
- B-IA: B6 a B11 (cobre 7419.80.90; aço inox 7323.93.00), B28 e B29 (7323.93.00), B30 (7326.90.90), B31 (9611.00.00), B34 (3926.90.90), B40 (7117.90.00), B41 (3926.90.90), B42 (7326.20.00) e B43 (8481.80.99). NCM só de sugestão de IA em 14/12. Dois conflitos pedem decisão antes: B40 está com 7117.90.00 enquanto os colares B38 e B39 usam 9602.00.90 (a ficha pede padronizar), e B42 tem 2 linhas já preenchidas com 7326.90.90 e origem "Nacional".

### Grupo C: não preencher (149 linhas)

- Sem ficha (146 linhas): a base não tem nenhum dado fiscal (ver `sem-ficha-revisao-2026-12-17.md`). Exemplos: torneira curva, piscina inflável, colar cachecol para gatos, estojo de lentes, meia 3/4 branca, válvula redutora, mangueira, aliança, cinto isofix. Só preencher depois de criar a ficha.
- Moldável M1 (2 linhas, 202 e 203): só é moldável o anúncio com "moldável" no título; não copiar o fiscal do B1 (proposta da ficha do moldável: passar ao contador; aqui, ao ChatGPT). As duas linhas já estão preenchidas com o mesmo fiscal do B1 (seção 6).
- B44 (1 linha, 102): a ficha tem NCM PENDENTE e o anúncio ML não está associado ao B44 na ficha (a ligação aqui é por SKU TALADEDO e título).
- Meia de compressão 3/4 branca (linhas 271 a 274 e 306 a 309): o CSV liga as linhas 306 a 309 ao B33 "pelo título", mas é produto diferente do B33 (7/8, 18-23 mmHg); ficam sem ficha.

## 6. Linhas já preenchidas na planilha (não alteradas; divergências a decidir)

São 15 linhas. Nada foi sobrescrito. Se a planilha for enviada como está, esses valores seguem como estão.

| Linhas | Ficha | O que está na planilha | O que a base diz | Sugestão (a decidir) |
|---|---|---|---|---|
| 28, 117, 118, 180, 181, 426, 427 | B1/B2 (protetor) | NCM 90211010, CEST 2805700, Origem 7 (sem similar nacional, CAMEX), unidade UNID, peso 0.1 e 0.1, custo 53.99, descrição "PROTETOR ANTO BRUXISMO E RONCO" (erro de digitação) | NCM da ficha 3926.90.90 (ChatGPT não classificou); origem 2; CEST não determinado; unidade UN; bruto 0,070 kg; a base não tem custo confirmado | Decidir o NCM do protetor (3926.90.90 da ficha ou 9021.10.10 já lançado) e passar a origem para 2. Corrigir "ANTO" para "ANTI" na descrição |
| 202, 203 | M1 (moldável, sem ficha) | mesmos valores do protetor acima | não copiar o fiscal do B1 para o moldável | tratar à parte (consulta ao ChatGPT) |
| 112, 113 | B17 (silicone colo e peito) | NCM 39269090, CEST 2805700, Origem 7, unidade UNID, peso 0.1 e 0.1 | Rafael: NCM 3919.90.90 e origem 2; CEST "não se aplica" | ajustar NCM, origem e retirar CEST se o Rafael concordar |
| 259, 260 | B21 (Lanbena) | origem 2 e NCM 33049990 corretos; CEST vazio; EAN 7891841870180; descrição "LAMBENA"; unidade "CREME"; peso 0.3 e 0.3; custo 35.0 | CEST 20.015.00 (ChatGPT, certeza média); o nome correto é Lanbena; unidade UN; pote de 30 g; EAN não consta na base | completar o CEST; corrigir "LAMBENA" e a unidade; conferir o peso 0.3 kg (um pote de 30 g sugere 0.03) e o EAN na embalagem |
| 6, 18 | B42 (luva) | Origem 0 Nacional, tipo "Nacional", NCM 73269090, CEST 2804000, unidade "1", peso 0.1 e 0.12, EAN 7893690187006 | Rafael: produtos importados, origem 2; ficha B42: NCM 7326.20.00 (IA 14/12); CEST "não se aplica"; EAN não consta na base | decidir antes de completar as outras 6 linhas da luva (4, 5, 7, 15, 16, 17), para ficarem iguais |

A origem desses preenchimentos anteriores não está na base (podem ser sugestões automáticas do ML ou um preenchimento antigo): [CONFIRMAR com o Rafael].

## 7. Pendências

### 7.1 Peso líquido e peso bruto (colunas T e U)

A base tem peso para 16 das 44 fichas (valores na seção 4). Sem nenhum peso na base (T e U vazios): B3, B4, B5, B6, B10, B12, B14, B15, B17, B18, B20, B21, B22, B24, B25, B27, B28, B30, B31, B33, B36, B37, B38, B39, B41, B42, B43 e B44. Notas:

- B39: 0,3 kg é só "sugestão do ML, não confirmada" (ficha): não usei.
- B44: 0,05 kg no anúncio da Shopee, marcado [CONFIRMAR] na ficha, e o NCM está pendente: não usei.
- B26: 300 g de "peso do produto" (Rafael 14/12) para um produto de 8 x 6 x 2,5 cm parece alto; confirmar se não é o peso com embalagem.
- B11: 0,041 kg é a soma das duas peças da ficha (U 28 g e haste 13 g), sem a bolsinha; conferir.
- B23: pote de 4 g e "usar 40 g" (Rafael) divergem; peso líquido fica vazio.
- Para os demais, vale pesar uma unidade embalada de cada produto (a base registra que o ML diz que o peso só aparece nas notas do Full).

### 7.2 EAN (coluna J)

Nenhum EAN está confirmado na embalagem; deixar vazio em todas as linhas a preencher. Números que existem na base mas NÃO devem ser usados: B12 (7898973072055, EAN de outro vendedor no catálogo da Amazon), B35 (637241894435, herdado do catálogo no #8141610824) e B40 (947770803229, só consta no anúncio #5700580773). B2 foi criado sem GTIN ("sem código universal"). Nas linhas já preenchidas há dois EAN que a base não tem: 7893690187006 (luva) e 7891841870180 (Lanbena); conferir nas embalagens.

### 7.3 CEST (coluna O)

Proposto só onde a base tem: B12, B13, B14, B15, B16 (2005500), B21 (2001500), B23 (2001300), B32 (0801000) e B37 (2105700). Vazio onde a ficha diz "não se aplica", "sem CEST" ou "não determinado" (a maioria) e em B22, cujo CEST (13.010.00 ou 13.010.01) está incerto. A ficha de B21 mostra "não se aplica" na tabela de cadastro e 20.015.00 no histórico fiscal de 18/12; usei o mais recente.

### 7.4 ANVISA (colunas P e Q) e saúde

A planilha tem colunas para o código da Anvisa e o motivo da isenção. A base não tem número de registro para nenhum produto; B2 consta como "Não se aplica (Rafael)" e B26 como "não aplicável (Rafael)", mas o ChatGPT avisou em 18/12 que B1 e B2 podem exigir regularização como dispositivo médico, e que B21 (cosmético) e B22 (possível dispositivo médico) têm regularização a verificar. Se o ML apontar erro em P ou Q, decidir com o Rafael produto a produto. Itens de saúde para revisão humana: B1, B2, B3, B4, B5, B22, B24 a B27, B33 e B44.

### 7.5 Decisões que o Rafael precisa tomar

1. NCM do protetor (B1 e B2): 3926.90.90 da ficha ou 9021.10.10 já lançado nas 7 linhas; e o moldável (M1).
2. B40 (pulseira de âmbar): 7117.90.00 da IA ou 9602.00.90 dos colares.
3. B42 (luva): origem 2 e NCM 7326.20.00, ou manter as 2 linhas atuais (Nacional, 7326.90.90).
4. NCM de B5 (3005.10.90 ou 3919.90.90) e de B24 a B27 (9021.10.10 ou 6307.90.90 para faixa têxtil).
5. ICMS-ST em SP para B12 a B16 e B32 (nota de compra): se houver ICMS-ST retido, o CSOSN certo seria 500, que a planilha não aceita; nesse caso revisar com o ChatGPT.
6. Fase 2 de consulta ao ChatGPT para o grupo B (30 fichas), registrando "validado pelo ChatGPT, sem contador".
7. Linhas com ligação incerta (coluna Obs. da seção 8): B4 (1 un x kit de 2 un, 24 linhas), B17 x B36 (13 linhas com SKU "ADESIVO"), B37 (20 linhas: kit, par com arco e almofada genérica), B15 x B12 (linhas 97 e 98), B20 (linha 108, título diz "Kit 4"), B44 (linha 102).
8. Aba "Kit": confirmar se o ML quer a composição dos kits.

## 8. Linha a linha (429 linhas)

Legenda: Grupo = A1, A2, B-PROT, B-ADES, B-SAUDE, B-ST, B-IA ou C-...; Situação = estado atual das colunas K a W ("vazio" ou "preenchido"); Ligação = como a linha foi ligada à ficha ("CSV (id/família)" pela ligação do CSV; "CSV (pelo título)" ligação do CSV feita pelo título; "título/SKU" feita aqui). Variação só existe nas 4 linhas da luva MLB4518133893.

| Linha | Código MLB | Título | Variação | Ficha | Grupo | Situação | Ligação | Obs. |
|---|---|---|---|---|---|---|---|---|
| 4 | MLB4518133893 | Luva Epi Luva De Aço Segurança Do Trabalho | P | B42 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 5 | MLB4518133893 | Luva Epi Luva De Aço Segurança Do Trabalho | M | B42 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 6 | MLB4518133893 | Luva Epi Luva De Aço Segurança Do Trabalho | G | B42 | B-IA | preenchido | título/SKU (CSV: nao consta) |  |
| 7 | MLB4518133893 | Luva Epi Luva De Aço Segurança Do Trabalho | GG | B42 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 8 | MLB4614428695 | Alicate Cortador De Unha Grossa Grande Encravada Pé E Mão -  | - | B13 | A1 | vazio | CSV (id/família) |  |
| 9 | MLB4614600559 | Raspador De Língua De Cobre Premium | - | B7 | B-IA | vazio | CSV (id/família) |  |
| 10 | MLB7880272060 | Silicone Anti Rugas Reutilizável Peito Colo Estimulador Natu | - | B17 | A2 | vazio | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 11 | MLB7880422010 | Silicone Anti Rugas Reutilizável Peito Colo Estimulador Natu | - | B17 | A2 | vazio | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 12 | MLB5457319431 | Silicone Anti Rugas Reutilizável Peito Colo Estimulador Natu | - | B17 | A2 | vazio | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 13 | MLB8150467480 | Aplicador De Fita Adesiva 50mm Lelong Manual Azul E Laranja | - | B34 | B-IA | vazio | CSV (id/família) |  |
| 14 | MLB5283808861 | Lanbena Removedor De Cravos 30g + 60 Pcs Papel Normal Facial | - | B21 | A1 | vazio | CSV (id/família) |  |
| 15 | MLB7762025910 | Luva Epi Luva De Aço Segurança Do Trabalho Cinza Metálico | - | B42 | B-IA | vazio | CSV (pelo título) |  |
| 16 | MLB7762025904 | Luva Epi Luva De Aço Segurança Do Trabalho Cinza Metálico | - | B42 | B-IA | vazio | CSV (pelo título) |  |
| 17 | MLB7762025906 | Luva Epi Luva De Aço Segurança Do Trabalho Cinza Metálico | - | B42 | B-IA | vazio | CSV (pelo título) |  |
| 18 | MLB7762025908 | Luva Epi Luva De Aço Segurança Do Trabalho Cinza Metálico | - | B42 | B-IA | preenchido | CSV (pelo título) |  |
| 19 | MLB5441546581 | Anti Ronco Para Nariz Boca Aparelho Para Ronco E Apneia Tapi | - | B3 | B-SAUDE | vazio | CSV (id/família) |  |
| 20 | MLB7863651064 | Anti Ronco Para Nariz Boca Aparelho Para Ronco E Apneia Tapi | - | B3 | B-SAUDE | vazio | CSV (id/família) |  |
| 21 | MLB5433096297 | Raspador Limpador De Língua 100% Cobre Kit 3 Peças C/estojo  | - | B10 | B-IA | vazio | CSV (id/família) |  |
| 22 | MLB7423661544 | Raspador Limpador De Lingua Aço Inox Kit Com 2 Peças Raspadores Com Bolsa Algodão | - | B11 | B-IA | vazio | CSV (id/família) |  |
| 23 | MLB7423661728 | Raspador Limpador De Lingua Aço Inox Kit Com 2 Peças Raspadores Com Bolsa Algodão | - | B11 | B-IA | vazio | CSV (id/família) |  |
| 24 | MLB7423648898 | Raspador Limpador De Lingua Aço Inox Kit Com 2 Peças Raspadores Com Bolsa Algodão | - | B11 | B-IA | vazio | CSV (id/família) |  |
| 25 | MLB7423661576 | Raspador Limpador De Lingua Aço Inox Kit Com 2 Peças Raspadores Com Bolsa Algodão | - | B11 | B-IA | vazio | CSV (id/família) |  |
| 26 | MLB5434247441 | Adesivo Curativo De Espinhas Acne 120 Patch Ácido Salicílico | - | B22 | B-ADES | vazio | CSV (id/família) |  |
| 27 | MLB5434264589 | Adesivo Curativo De Espinhas Acne 120 Patch Ácido Salicílico | - | B22 | B-ADES | vazio | CSV (id/família) |  |
| 28 | MLB6429858546 | Proteção Anti Bruxismo, Ronco, Dentes Tortos | - | B1 | B-PROT | preenchido | CSV (id/família) |  |
| 29 | MLB7855941282 | Alicate Profissional Para Corte De Unhas Curvadas Com Mola D | - | B12 | A1 | vazio | CSV (id/família) |  |
| 30 | MLB4614563929 | Tinta Capilar Palaziun Para Couro Cabeludo Preto | - | B23 | A1 | vazio | CSV (id/família) |  |
| 31 | MLB4614615631 | Tinta Capilar Palaziun Para Couro Cabeludo Castanho Médio | - | B23 | A1 | vazio | CSV (id/família) |  |
| 32 | MLB8118226248 | Tinta Capilar Palaziun Para Couro Cabeludo Grisalho | - | B23 | A1 | vazio | CSV (id/família) |  |
| 33 | MLB4614530145 | Tinta Capilar Palaziun Para Couro Cabeludo Castanho | - | B23 | A1 | vazio | CSV (id/família) |  |
| 34 | MLB4614577087 | Tinta Capilar Palaziun Para Couro Cabeludo Castanho Escuro | - | B23 | A1 | vazio | CSV (id/família) |  |
| 35 | MLB8118226246 | Tinta Capilar Palaziun Para Couro Cabeludo Loiro | - | B23 | A1 | vazio | CSV (id/família) |  |
| 36 | MLB4614506011 | Tinta Capilar Palaziun Para Couro Cabeludo Castanho Claro | - | B23 | A1 | vazio | CSV (id/família) |  |
| 37 | MLB5444449137 | Mochila Guia De Segurança Anti Perda Infantil Coleira Human | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 38 | MLB7866374148 | Mochila Guia De Segurança Anti Perda Infantil Coleira Human | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 39 | MLB5462574199 | Torneira Curva Monocomando Premium Banheiro Aço Inox Com Man Prata | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 40 | MLB5462607873 | Torneira Curva Monocomando Premium Banheiro Aço Inox Com Man Dourado | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 41 | MLB5462572417 | Torneira Curva Monocomando Premium Banheiro Aço Inox Com Man Prata | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 42 | MLB6634305400 | Kits Completos - Bruxismo, Dentes Tortos, Ronco, Mau Hálito, | - | B1 | B-PROT | vazio | CSV (id/família) |  |
| 43 | MLB7855778814 | Aplicador De Lentes De Contato Com Ventosa, Pinça E Estojo | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 44 | MLB5669880091 | Pó Capilar Para Esconder Falhas No Cabelo E Barba Palaziun Preto | - | B23 | A1 | vazio | CSV (id/família) |  |
| 45 | MLB8118587238 | Pó Capilar Para Esconder Falhas No Cabelo E Barba Palaziun Castanho Claro | - | B23 | A1 | vazio | CSV (id/família) |  |
| 46 | MLB5669868793 | Pó Capilar Para Esconder Falhas No Cabelo E Barba Palaziun Castanho Escuro | - | B23 | A1 | vazio | CSV (id/família) |  |
| 47 | MLB5669868791 | Pó Capilar Para Esconder Falhas No Cabelo E Barba Palaziun Castanho Médio | - | B23 | A1 | vazio | CSV (id/família) |  |
| 48 | MLB5669880087 | Pó Capilar Para Esconder Falhas No Cabelo E Barba Palaziun Castanho | - | B23 | A1 | vazio | CSV (id/família) |  |
| 49 | MLB5669880089 | Pó Capilar Para Esconder Falhas No Cabelo E Barba Palaziun Loiro | - | B23 | A1 | vazio | CSV (id/família) |  |
| 50 | MLB5669880093 | Pó Capilar Para Esconder Falhas No Cabelo E Barba Palaziun Grisalho | - | B23 | A1 | vazio | CSV (id/família) |  |
| 51 | MLB5434458779 | Cortador De Unhas Aço Inox Abertura Grande Com Lixa De Vidro | - | B13 | A1 | vazio | CSV (id/família) |  |
| 52 | MLB5434458915 | Cortador De Unhas Aço Inox Abertura Grande Com Lixa De Vidro | - | B13 | A1 | vazio | CSV (id/família) |  |
| 53 | MLB7855968008 | Navalhete Profissional Para Barbeiro Acabamento Barba Cabelo | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 54 | MLB5457176705 | Porta Trecos Banco Carro Acessórios Organizador Suporte Tabl | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 55 | MLB5457176515 | Porta Trecos Banco Carro Acessórios Organizador Suporte Tabl | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 56 | MLB5457141973 | Porta Trecos Banco Carro Acessórios Organizador Suporte Tabl | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 57 | MLB5457142231 | Porta Trecos Banco Carro Acessórios Organizador Suporte Tabl | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 58 | MLB4614613685 | Limpeza E Raspagem Da Lingua - Melhora Halito E Higiene - En Dourado | - | B10 | B-IA | vazio | título/SKU (CSV: nao consta) | TikTok liga a B7; Shopee liga a B10 |
| 59 | MLB6430348864 | Pazinha De Gato Inox, Frete Imediato | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 60 | MLB7855271374 | Filtro De Café Coador Aço Inox 104 Extra Grande Reutilizável | - | B29 | B-IA | vazio | CSV (id/família) |  |
| 61 | MLB7855293582 | Filtro De Café Coador Aço Inox 104 Extra Grande Reutilizável | - | B29 | B-IA | vazio | CSV (id/família) |  |
| 62 | MLB5432964709 | Kit 20 Oculos Canudo Longo Colorido Infantil Festa Aniversar 15 Peças | - | B41 | B-IA | vazio | título/SKU |  |
| 63 | MLB5432952489 | Kit 20 Oculos Canudo Longo Colorido Infantil Festa Aniversar 10 Peças | - | B41 | B-IA | vazio | título/SKU |  |
| 64 | MLB7854431576 | Kit 20 Oculos Canudo Longo Colorido Infantil Festa Aniversar 20 Peças | - | B41 | B-IA | vazio | título/SKU |  |
| 65 | MLB7854431438 | Kit 20 Oculos Canudo Longo Colorido Infantil Festa Aniversar 5 Peças | - | B41 | B-IA | vazio | título/SKU |  |
| 66 | MLB5471950641 | Massageador De Mão Facial Relaxa Tensão Roller Boa Circulaçã Único | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 67 | MLB7867367796 | Colar Ambar Báltico Original E Certificado - Bolsa Infantil Infantil Amarelo | - | B38 | A2 | vazio | CSV (id/família) |  |
| 68 | MLB5434070163 | Colar Ambar Báltico Original E Certificado - Bolsa Infantil Infantil Amarelo | - | B38 | A2 | vazio | CSV (id/família) |  |
| 69 | MLB7900059598 | Tala Dedo Torto Lesão Gatilho Martelo Ortopédica Correção  | - | sem ficha | C-SEMFICHA | vazio | título/SKU | possível B44, mas a ficha B44 diz não associado (fotos de dedo do pé) |
| 70 | MLB7420847298 | Protetor Alinhador Bucal Anti Ronco, Bruxismo, Mal Hálito | - | B2 | B-PROT | vazio | CSV (id/família) |  |
| 71 | MLB7423635794 | Protetor Alinhador Bucal Anti Ronco, Bruxismo, Mal Hálito | - | B2 | B-PROT | vazio | CSV (id/família) |  |
| 72 | MLB5694674417 | Kit 2 Adesivo Anti Rugas Rejuvenescedor Reutilizável Decote | - | B36 | A2 | vazio | CSV (id/família) |  |
| 73 | MLB5700358701 | Adesivo Anti Rugas Silicone Pescoço Reutilizável Palaziun | - | B20 | A2 | vazio | título/SKU (CSV: nao consta) |  |
| 74 | MLB7855295260 | Pó De Sombra Para Cabelo - Concelador Unissex Com Cobertura  Preto Preto | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 75 | MLB7855273198 | Pó De Sombra Para Cabelo - Concelador Unissex Com Cobertura  Castanho Castanho | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 76 | MLB8118561244 | Pó De Sombra Para Cabelo - Concelador Unissex Com Cobertura  Grisalho Grisalho | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 77 | MLB5669869645 | Pó De Sombra Para Cabelo - Concelador Unissex Com Cobertura  Loiro Loiro | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 78 | MLB7855295238 | Pó De Sombra Para Cabelo - Concelador Unissex Com Cobertura  Castanho Castanho | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 79 | MLB7855285426 | Pó De Sombra Para Cabelo - Concelador Unissex Com Cobertura  Castanho Claro Castanho Claro | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 80 | MLB7880560618 | Afiador De Faca Profissional, Amolador Rápido Em Aço Inox | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 81 | MLB7880537274 | Afiador De Faca Profissional, Amolador Rápido Em Aço Inox | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 82 | MLB7880606098 | Afiador De Faca Profissional, Amolador Rápido Em Aço Inox | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 83 | MLB5475600415 | Bico De Mangueira Compressão De Agua Regulável - Esguicho | - | B43 | B-IA | vazio | CSV (id/família) |  |
| 84 | MLB5441485651 | Pá Coletora Premium Para Areia De Gato  Limpeza Rápida E Hig | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 85 | MLB5441544069 | Pá Coletora Premium Para Areia De Gato  Limpeza Rápida E Hig | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 86 | MLB5434245013 | Colar Difusor Essência Corrente Aço Inox Ajustável Rápido Co | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 87 | MLB7885611806 | Colar Cachecol Protetor De Pescoço Para Gatos Mchucado Ferid M Verde | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 88 | MLB7885550526 | Colar Cachecol Protetor De Pescoço Para Gatos Mchucado Ferid M Azul | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 89 | MLB7885542420 | Colar Cachecol Protetor De Pescoço Para Gatos Mchucado Ferid P Azul | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 90 | MLB7885550514 | Colar Cachecol Protetor De Pescoço Para Gatos Mchucado Ferid P Verde | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 91 | MLB7885539662 | Colar Cachecol Protetor De Pescoço Para Gatos Mchucado Ferid M Verde | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 92 | MLB7885597160 | Colar Cachecol Protetor De Pescoço Para Gatos Mchucado Ferid P Azul | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 93 | MLB7885611746 | Colar Cachecol Protetor De Pescoço Para Gatos Mchucado Ferid P Verde | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 94 | MLB7885553630 | Colar Cachecol Protetor De Pescoço Para Gatos Mchucado Ferid M Azul | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 95 | MLB7863507468 | Kit Espuma Fone Esponja Compatível Tune600 T500 T510bt T450 Branco | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 96 | MLB7863680562 | Kit Espuma Fone Esponja Compatível Tune600 T500 T510bt T450 Preto | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 97 | MLB5441750519 | Desencravador De Unha Inox - Alicate De Aço Profissional Preto | - | B15 | B-ST | vazio | CSV (pelo título) | CSV liga a B12 (Shopee) e B15 (TikTok); mesmo NCM |
| 98 | MLB7863721874 | Desencravador De Unha Inox - Alicate De Aço Profissional Preto | - | B15 | B-ST | vazio | CSV (pelo título) | CSV liga a B12 (Shopee) e B15 (TikTok); mesmo NCM |
| 99 | MLB5433018875 | Raspador Limpador De Língua De Cobre 100% Puro Higienizador  | - | B9 | B-IA | vazio | CSV (id/família) |  |
| 100 | MLB4614526839 | Anti Rugas De Colo, Peito, Busto Para Todas As Peles, Reutil | - | B17 | A2 | vazio | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 101 | MLB4614603159 | Anti Rugas De Colo, Peito, Busto Para Todas As Peles, Reutil | - | B17 | A2 | vazio | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 102 | MLB4614613889 | Tala De Dedo Torto Fraturas Dor Lesão Ajustável Correção Mar | - | B44 | C-B44 | vazio | título/SKU (CSV: nao consta) | provável por SKU TALADEDO e título; a ficha B44 diz sem anúncio ML associado: conferir |
| 103 | MLB5471870003 | Kit Espuma Fone Esponja Compatível Tune600 T500 T510bt T450  Azul | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 104 | MLB5471892159 | Kit Espuma Fone Esponja Compatível Tune600 T500 T510bt T450  Branco | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 105 | MLB7895866982 | Kit Espuma Fone Esponja Compatível Tune600 T500 T510bt T450  Preto | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 106 | MLB5471892269 | Kit Espuma Fone Esponja Compatível Tune600 T500 T510bt T450  Roxo | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 107 | MLB7895867032 | Kit Espuma Fone Esponja Compatível Tune600 T500 T510bt T450  Rosa | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 108 | MLB5695746511 | Kit 4 Adesivo Silicone Premium Luxo Uso Noturno Reutilizável Normal Dia/noite | - | B20 | A2 | vazio | CSV (id/família) | título diz Kit 4 (1 peça na ficha B20): CSV liga a B20, conferir |
| 109 | MLB5471289271 | Colar Cone Elizabetano Coleira Ajustável Macio Gatos E Cães  M | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 110 | MLB5471254825 | Colar Cone Elizabetano Coleira Ajustável Macio Gatos E Cães  P | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 111 | MLB7863659522 | Porta Ovos 3 Andares Rolante Em Plástico Para Geladeira Desl | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 112 | MLB5065476461 | Anti Rugas De Colo - Todas Peles - Lavável | - | B17 | A2 | preenchido | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 113 | MLB7557665060 | Adesivo Anti Rugas Colo Peito Silicone Médico Reutilizável Todos Tipos Pele | - | B17 | A2 | preenchido | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 114 | MLB4614612829 | Kit Completo Anti-rugas Silicone Premium  Evite Rugas | - | B19 | A2 | vazio | CSV (id/família) |  |
| 115 | MLB5691385739 | Kit Completo Anti-rugas Silicone Premium  Evite Rugas | - | B19 | A2 | vazio | CSV (id/família) |  |
| 116 | MLB7863658404 | Meia Palmilha Ortopédica Anatômica Correção Tratamento Pé Ch | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 117 | MLB5444422917 | Protetor Bucal Anti Ronco Com Estojo Kit Completo | - | B1 | B-PROT | preenchido | CSV (id/família) |  |
| 118 | MLB5444420473 | Protetor Bucal Anti Ronco Com Estojo Kit Completo | - | B1 | B-PROT | preenchido | CSV (id/família) |  |
| 119 | MLB7901016366 | Gravador De Voz Profissional Grava Até 96 Horas 8gb Original | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 120 | MLB4614603065 | Colar Ambar Baltico Adulto 46cm Femino Masculino Mel Polido  Mel Claro 46cm | - | B39 | A2 | vazio | CSV (id/família) |  |
| 121 | MLB4614615943 | Colar Ambar Baltico Adulto 46cm Femino Masculino Mel Polido  Conhaque 46cm | - | B39 | A2 | vazio | CSV (id/família) |  |
| 122 | MLB4568848333 | Meia De Compressão Média 7/8 Antitrombo Trombose Pós Operato M | - | B33 | B-SAUDE | vazio | CSV (id/família) |  |
| 123 | MLB8164464746 | Meia De Compressão Média 7/8 Antitrombo Trombose Pós Operato Gg | - | B33 | B-SAUDE | vazio | CSV (id/família) |  |
| 124 | MLB4568857827 | Meia De Compressão Média 7/8 Antitrombo Trombose Pós Operato P | - | B33 | B-SAUDE | vazio | CSV (id/família) |  |
| 125 | MLB6534566272 | Meia De Compressão Média 7/8 Antitrombo Trombose Pós Operato G | - | B33 | B-SAUDE | vazio | CSV (id/família) |  |
| 126 | MLB7900057122 | Filtro Coador Inox 103 Premium Reutilizável Café Fica Forte  | - | B28 | B-IA | vazio | CSV (id/família) |  |
| 127 | MLB7880781466 | Aplicador De Lentes De Contato Com Ventosa E Estojo | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 128 | MLB7880781308 | Aplicador De Lentes De Contato Com Ventosa E Estojo | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 129 | MLB7880781610 | Aplicador De Lentes De Contato Com Ventosa E Estojo | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 130 | MLB5065502787 | Kit Adesivo Anti Rugas Para Rosto Facial Reutilizável Pálpebras Bochecha Olhos Testa Anti Envelhecimento | - | B18 | A2 | vazio | CSV (id/família) |  |
| 131 | MLB5065478317 | Kit Adesivo Anti Rugas Para Rosto Facial Reutilizável Pálpebras Bochecha Olhos Testa Anti Envelhecimento | - | B18 | A2 | vazio | CSV (id/família) |  |
| 132 | MLB5471121471 | Par Espuma+arco Fone Tune600 T500 T510bt T450 T450bt Branco | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 133 | MLB5471109187 | Par Espuma+arco Fone Tune600 T500 T510bt T450 T450bt Rosa | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 134 | MLB5471099793 | Par Espuma+arco Fone Tune600 T500 T510bt T450 T450bt Preto | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 135 | MLB5471121531 | Par Espuma+arco Fone Tune600 T500 T510bt T450 T450bt Azul | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 136 | MLB7880611596 | Alicate Cortador De Unha E Lixa De Vidro Delicada Premium | - | B13 | A1 | vazio | CSV (id/família) |  |
| 137 | MLB7880612254 | Alicate Cortador De Unha E Lixa De Vidro Delicada Premium | - | B13 | A1 | vazio | CSV (id/família) |  |
| 138 | MLB7895127902 | Pulseira Adulta Unissex Âmbarbáltico Original Fecho De Rosca Mel 17cm | - | B40 | B-IA | vazio | CSV (id/família) |  |
| 139 | MLB5471292373 | Pulseira Adulta Unissex Âmbarbáltico Original Fecho De Rosca Conhaque 17cm | - | B40 | B-IA | vazio | CSV (id/família) |  |
| 140 | MLB7855741408 | Válvula Redutora Diminui Pressão Para Filtro Ou Purificador  | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 141 | MLB7863333732 | Lanbena Removedor De Cravos 30g + 60 Pcs Papel Normal Facial | - | B21 | A1 | vazio | CSV (id/família) |  |
| 142 | MLB8118107942 | Coador De Café Em Aço Inox 104 Gg - Não Precisa Filtro Papel | - | B29 | B-IA | vazio | CSV (id/família) |  |
| 143 | MLB7863651870 | Kit 2 Adesivo Anti Rugas Rejuvenescedor Reutilizável Decote | - | B36 | A2 | vazio | CSV (id/família) |  |
| 144 | MLB7885552534 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço M Azul | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 145 | MLB7885540406 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço P Azul | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 146 | MLB7885599098 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço M Verde | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 147 | MLB7885551296 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço M Verde | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 148 | MLB7885552478 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço P Azul | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 149 | MLB7885551210 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço P Verde | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 150 | MLB7885551320 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço M Azul | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 151 | MLB7885541522 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço P Verde | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 152 | MLB7880067364 | Estojo Conjunto Ferramentas Retira Cera 100% Aço Inox | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 153 | MLB7880067242 | Estojo Conjunto Ferramentas Retira Cera 100% Aço Inox | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 154 | MLB5457078993 | Estojo Conjunto Ferramentas Retira Cera 100% Aço Inox | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 155 | MLB7895056138 | Tala Ortese Para Dedos Da Mão Esquerda Direita Suporte Em Me Mindinho E Anelar | - | B25 | B-SAUDE | vazio | CSV (id/família) |  |
| 156 | MLB7420885508 | Fita Anti Ronco Para Boca, Sono Tranquilo, Disposição | - | B3 | B-SAUDE | vazio | CSV (id/família) |  |
| 157 | MLB5457109989 | Bico Pont Mangueira Pulverizador Cobre Ajustável Altapressão | - | B43 | B-IA | vazio | CSV (id/família) |  |
| 158 | MLB5457087429 | Bico Pont Mangueira Pulverizador Cobre Ajustável Altapressão | - | B43 | B-IA | vazio | CSV (id/família) |  |
| 159 | MLB5457168769 | Bico Pont Mangueira Pulverizador Cobre Ajustável Altapressão | - | B43 | B-IA | vazio | CSV (id/família) |  |
| 160 | MLB5457109837 | Bico Pont Mangueira Pulverizador Cobre Ajustável Altapressão | - | B43 | B-IA | vazio | CSV (id/família) |  |
| 161 | MLB5457609017 | Alicate De Unha Corte Profissional Manicure Pedicure Salão | - | B12 | A1 | vazio | CSV (id/família) |  |
| 162 | MLB7881017542 | Clip Dilatador Nasal Anti-ronco Melhora Respiração Noturno Transparente, 1 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 163 | MLB5458079293 | Clip Dilatador Nasal Anti-ronco Melhora Respiração Noturno Laranja, 1 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 164 | MLB7881027630 | Clip Dilatador Nasal Anti-ronco Melhora Respiração Noturno Transparente, 1 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 165 | MLB5458015245 | Clip Dilatador Nasal Anti-ronco Melhora Respiração Noturno Azul, 2 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 166 | MLB5458014771 | Clip Dilatador Nasal Anti-ronco Melhora Respiração Noturno Azul, 1 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 167 | MLB7881017110 | Clip Dilatador Nasal Anti-ronco Melhora Respiração Noturno Azul, 2 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 168 | MLB7881038112 | Clip Dilatador Nasal Anti-ronco Melhora Respiração Noturno Laranja, 2 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 169 | MLB7881038122 | Clip Dilatador Nasal Anti-ronco Melhora Respiração Noturno Azul, 1 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 170 | MLB7881037636 | Clip Dilatador Nasal Anti-ronco Melhora Respiração Noturno Laranja, 1 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 171 | MLB7881027574 | Clip Dilatador Nasal Anti-ronco Melhora Respiração Noturno Laranja, 2 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 172 | MLB7881037722 | Clip Dilatador Nasal Anti-ronco Melhora Respiração Noturno Transparente, 2 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 173 | MLB7881028094 | Clip Dilatador Nasal Anti-ronco Melhora Respiração Noturno Transparente, 2 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 174 | MLB5441711779 | Adesivo Anti Rugas Reutilizável Para Decote Colo Silicone Es | - | B17 | A2 | vazio | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 175 | MLB5441712501 | Adesivo Anti Rugas Reutilizável Para Decote Colo Silicone Es | - | B17 | A2 | vazio | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 176 | MLB5441713011 | Adesivo Anti Rugas Reutilizável Para Decote Colo Silicone Es | - | B17 | A2 | vazio | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 177 | MLB5441711857 | Adesivo Anti Rugas Reutilizável Para Decote Colo Silicone Es | - | B17 | A2 | vazio | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 178 | MLB4614526291 | Rugas?velhice? Adesivo De Silicone Anti Rugas Para Pescoço G | - | B20 | A2 | vazio | CSV (id/família) |  |
| 179 | MLB8117839280 | Protetor Bucal Alinhador Anti Ronco E Bruxismo Com Estojo | - | B2 | B-PROT | vazio | CSV (id/família) |  |
| 180 | MLB5444418179 | Anti Ronco Protetor Bucal Alinhador Com Estojo Incluso | - | B1 | B-PROT | preenchido | CSV (id/família) | título aponta B2, CSV liga a B1 (mesmo NCM) |
| 181 | MLB5444443915 | Anti Ronco Protetor Bucal Alinhador Com Estojo Incluso | - | B1 | B-PROT | preenchido | CSV (id/família) | título aponta B2, CSV liga a B1 (mesmo NCM) |
| 182 | MLB5456922009 | Escova Dente Gengiva  Bebe Nenem Infantil Cerdas Suaves | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 183 | MLB5456900339 | Escova Dente Gengiva  Bebe Nenem Infantil Cerdas Suaves | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 184 | MLB5441487967 | Afiador De Faca 3 Estágios Profissional, Amolador Rápido | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 185 | MLB7863501052 | Afiador De Faca 3 Estágios Profissional, Amolador Rápido | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 186 | MLB7867132160 | Suporte Porta Controle Xbox One X / S Ps4 Ps5 Fone Preto Mdf Preto&branco | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 187 | MLB7423632528 | Limpador Raspador De Língua 100% Cobre Puro Ayurveda - Model | - | B7 | B-IA | vazio | CSV (id/família) |  |
| 188 | MLB5457625091 | Alicate Cortador De Unha Grossa Grande Encravada Pé E Mão | - | B13 | A1 | vazio | CSV (id/família) |  |
| 189 | MLB5457573555 | Alicate + Desencravador De Unha Profissional Encravada | - | B15 | B-ST | vazio | CSV (id/família) |  |
| 190 | MLB5457573697 | Alicate + Desencravador De Unha Profissional Encravada | - | B15 | B-ST | vazio | CSV (id/família) |  |
| 191 | MLB7880599452 | Alicate + Desencravador De Unha Profissional Encravada | - | B15 | B-ST | vazio | CSV (id/família) |  |
| 192 | MLB4614501327 | Raspador Limpador De Língua De 100% Cobre Ayurveda Com Bolsi | - | B9 | B-IA | vazio | CSV (id/família) |  |
| 193 | MLB7881471690 | Mangueira De Jardim 30 Metros Expansível Borracha Polyester  | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 194 | MLB7881505352 | Mangueira De Jardim 30 Metros Expansível Borracha Polyester  | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 195 | MLB7881514540 | Mangueira De Jardim 30 Metros Expansível Borracha Polyester  | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 196 | MLB7881494930 | Mangueira De Jardim 30 Metros Expansível Borracha Polyester  | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 197 | MLB5500327643 | Conector Y De Latão 3/4 Para Torneira Jardim Divisor De Água | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 198 | MLB4517129307 | 5 Óculos Para Festra De Plastico Para Beber Coloridos | - | B41 | B-IA | vazio | CSV (id/família) |  |
| 199 | MLB5434238477 | Ferramenta De Corte Manual De Cerâmica Vidro Faca Pisos Pedr | - | B32 | B-ST | vazio | CSV (id/família) |  |
| 200 | MLB5462195025 | Par De Anel Aliança Casal Namorados Sol E Lua Com Caixinha Prata 10 A 19 | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 201 | MLB7885362490 | Par De Anel Aliança Casal Namorados Sol E Lua Com Caixinha Prata 20 A 28 | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 202 | MLB5444421451 | Aparelho Moldável Premium Protetor Bucal Bruxismo Silicone M | - | sem ficha (moldável M1) | C-M1 | preenchido | CSV + título | título diz moldável (M1); o CSV liga a B1: não copiar o fiscal do B1 |
| 203 | MLB5444436091 | Aparelho Moldável Premium Protetor Bucal Bruxismo Silicone M | - | sem ficha (moldável M1) | C-M1 | preenchido | CSV + título | título diz moldável (M1); o CSV liga a B1: não copiar o fiscal do B1 |
| 204 | MLB4614428617 | Kit Ferramenta P Limpar Língua De Cobre Raspagem Lingual Lim | - | B6 | B-IA | vazio | CSV (id/família) |  |
| 205 | MLB7881500284 | Meia Palmilha Ortopédica Correção Tratamento Pé Chato Preto | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 206 | MLB7881466488 | Meia Palmilha Ortopédica Correção Tratamento Pé Chato Cinza | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 207 | MLB4614589961 | Pó Capilar Para Esconder Falhas No Cabelo E Barba Palaziun Castanho Claro | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 208 | MLB4614615739 | Pó Capilar Para Esconder Falhas No Cabelo E Barba Palaziun Castanho | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 209 | MLB4614589985 | Pó Capilar Para Esconder Falhas No Cabelo E Barba Palaziun Castanho Médio | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 210 | MLB4614530239 | Pó Capilar Para Esconder Falhas No Cabelo E Barba Palaziun Castanho Escuro | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 211 | MLB5065485721 | Carimbo Almofada Para Lembranças De Bebe E Pet - Nao Toxico | - | B31 | B-IA | vazio | CSV (id/família) |  |
| 212 | MLB7855723804 | Par Luvas Antimordida Manga Longa Petshop Couro + Pu Proteçã | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 213 | MLB6429105248 | Lanbena Creme Removedor De Cravos 60 Pcs Papel Qualquer Pele Todo Tipo De Pele | - | B21 | A1 | vazio | CSV (id/família) |  |
| 214 | MLB6429180934 | Máscara Facial Lanbena Removedor De Cravos 30ml 30g Normal | - | B21 | A1 | vazio | CSV (id/família) |  |
| 215 | MLB7880721906 | Alicate Para Tirar Cutícula Profissional Aço Inox Entrega Já | - | B16 | B-ST | vazio | CSV (id/família) |  |
| 216 | MLB5457658829 | Alicate Para Tirar Cutícula Profissional Aço Inox Entrega Já | - | B16 | B-ST | vazio | CSV (id/família) |  |
| 217 | MLB7880732708 | Alicate Para Tirar Cutícula Profissional Aço Inox Entrega Já | - | B16 | B-ST | vazio | CSV (id/família) |  |
| 218 | MLB7880735868 | Alicate Para Tirar Cutícula Profissional Aço Inox Entrega Já | - | B16 | B-ST | vazio | CSV (id/família) |  |
| 219 | MLB8171571012 | Adesivo Nasal Anti Ronco Respire Bem Adulto Congestão Rinite | - | B5 | B-SAUDE | vazio | título/SKU (CSV: nao consta) |  |
| 220 | MLB5717109981 | Adesivo Nasal Anti Ronco Respire Bem Adulto Congestão Rinite | - | B5 | B-SAUDE | vazio | título/SKU (CSV: nao consta) |  |
| 221 | MLB5717042007 | Adesivo Nasal Anti Ronco Respire Bem Adulto Congestão Rinite | - | B5 | B-SAUDE | vazio | título/SKU (CSV: nao consta) |  |
| 222 | MLB5717107257 | Adesivo Nasal Anti Ronco Respire Bem Adulto Congestão Rinite | - | B5 | B-SAUDE | vazio | título/SKU (CSV: nao consta) |  |
| 223 | MLB5717047787 | Adesivo Nasal Anti Ronco Respire Bem Adulto Congestão Rinite | - | B5 | B-SAUDE | vazio | título/SKU (CSV: nao consta) |  |
| 224 | MLB8174455336 | Kit Espuma Fone Esponja Compatível Tune600 T500 T510bt T450 | - | B37 | A2 | vazio | título/SKU (CSV: nao consta) | conferir (arco / genérico) |
| 225 | MLB8171909952 | Placa De Massagem Gua Sha Em Aço Inox Rosto E Corpo Prateado | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 226 | MLB5461469617 | Pulseira Tornozeleira Âmbar Báltico Adulto Nó De Correr Mel | - | B40 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 227 | MLB5461506483 | Pulseira Tornozeleira Âmbar Báltico Adulto Nó De Correr Mel | - | B40 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 228 | MLB5461525599 | Pulseira Tornozeleira Âmbar Báltico Adulto Nó De Correr Conhaque | - | B40 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 229 | MLB5461469599 | Pulseira Tornozeleira Âmbar Báltico Adulto Nó De Correr Conhaque | - | B40 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 230 | MLB5461469565 | Pulseira Tornozeleira Âmbar Báltico Adulto Nó De Correr Mel | - | B40 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 231 | MLB5461506291 | Pulseira Tornozeleira Âmbar Báltico Adulto Nó De Correr Mel | - | B40 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 232 | MLB5461515497 | Pulseira Tornozeleira Âmbar Báltico Adulto Nó De Correr Conhaque | - | B40 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 233 | MLB5461469633 | Pulseira Tornozeleira Âmbar Báltico Adulto Nó De Correr Conhaque | - | B40 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 234 | MLB7895920284 | Munhequeira Tala Ortopédica Para Ambos Pulsos Epicondilite Esquerdo | - | B27 | B-SAUDE | vazio | CSV (id/família) |  |
| 235 | MLB7895872684 | Munhequeira Tala Ortopédica Para Ambos Pulsos Epicondilite Direito | - | B27 | B-SAUDE | vazio | CSV (id/família) |  |
| 236 | MLB5700348657 | Kit Adesivo Anti Rugas Silicone Testa E Olhos 3 Peças | - | B18 | A2 | vazio | CSV (id/família) |  |
| 237 | MLB7855781142 | Kit Ferramenta P Limpar Língua 100% Aço Inox Raspagem Lingua | - | B11 | B-IA | vazio | CSV (id/família) |  |
| 238 | MLB7855733372 | Kit Ferramenta P Limpar Língua 100% Aço Inox Raspagem Lingua | - | B11 | B-IA | vazio | CSV (id/família) |  |
| 239 | MLB7731533112 | Adesivo Pad Anti-idade Rugas Facial Testa Rosto Silicone Reutilizável | - | B18 | A2 | vazio | CSV (pelo título) |  |
| 240 | MLB6430337244 | Adesivo Anti Rugas Reutilizável Para Testa E Olhos | - | B18 | A2 | vazio | CSV (id/família) |  |
| 241 | MLB4517126827 | Tala Para Dedo Da Mão Ajustável Imobilizadora Ortopédica | - | B24 | B-SAUDE | vazio | CSV (id/família) |  |
| 242 | MLB4517143781 | Pendurador Moderno De Vassouras E Utensílios Prateado | - | B30 | B-IA | vazio | CSV (id/família) |  |
| 243 | MLB6440021440 | Suporte Pendurador 9 Acessórios Para Vassouras E Esfregões Prateado | - | B30 | B-IA | vazio | CSV (id/família) |  |
| 244 | MLB7881016136 | Cinto Isofix Segurança Para O Bebê Nenêm Cadeirinha Assento | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 245 | MLB7881026678 | Cinto Isofix Segurança Para O Bebê Nenêm Cadeirinha Assento | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 246 | MLB7881026354 | Cinto Isofix Segurança Para O Bebê Nenêm Cadeirinha Assento | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 247 | MLB5458013621 | Cinto Isofix Segurança Para O Bebê Nenêm Cadeirinha Assento | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 248 | MLB7856023590 | Pulseira Colete Segurança Anti Perda Infantil Criança De Pas | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 249 | MLB8157037276 | Pó Capilar Para Esconder Falhas No Cabelo E Barba 4g Castanho Claro | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 250 | MLB8156976984 | Pó Capilar Para Esconder Falhas No Cabelo E Barba 4g Castanho | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 251 | MLB8156964652 | Pó Capilar Para Esconder Falhas No Cabelo E Barba 4g Castanho Médio | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 252 | MLB8157037274 | Pó Capilar Para Esconder Falhas No Cabelo E Barba 4g Grisalho | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 253 | MLB8156964648 | Pó Capilar Para Esconder Falhas No Cabelo E Barba 4g Castanho Escuro | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 254 | MLB8156976986 | Pó Capilar Para Esconder Falhas No Cabelo E Barba 4g Preto | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 255 | MLB8156964650 | Pó Capilar Para Esconder Falhas No Cabelo E Barba 4g Loiro | - | B23 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 256 | MLB4614563813 | Anti Ronco Para Nariz Boca Aparelho Para Ronco E Apneia Tapi | - | B3 | B-SAUDE | vazio | CSV (id/família) |  |
| 257 | MLB8029461322 | Coador De Café Modelo 103 Filtro Permanente Em Aço Inox Pene | - | B28 | B-IA | vazio | título/SKU |  |
| 258 | MLB5624710739 | Coador De Café Modelo 103 Filtro Permanente Em Aço Inox Pene | - | B28 | B-IA | vazio | CSV (id/família) |  |
| 259 | MLB7378687758 | Máscara Facial Lanbena Removedor De Cravos 30ml Normal Normal | - | B21 | A1 | preenchido | título/SKU (CSV: nao consta) |  |
| 260 | MLB7378687766 | Lanbena Facial Removedor De Cravos Lanbena White. Normal | - | B21 | A1 | preenchido | título/SKU (CSV: nao consta) |  |
| 261 | MLB4574616839 | Aquario 100x40x50cm 10mm + Sump + Hidraulica + Móvel Branco 0 | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 262 | MLB7420883730 | Kit 20 Oculos Canudo Longo Colorido Infantil Festa Aniversar | - | B41 | B-IA | vazio | CSV (id/família) |  |
| 263 | MLB7420883926 | Kit 20 Oculos Canudo Longo Colorido Infantil Festa Aniversar | - | B41 | B-IA | vazio | CSV (id/família) |  |
| 264 | MLB5475746823 | Protetor De Som Alto E Ventos. Macio Para Bebês E Crianças | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 265 | MLB8174483740 | Raspador Removedor De Calos Calcanhar Mãos Pés Eficiente Não Se Aplica | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 266 | MLB7880689412 | Alicate Profissional Para Corte De Unhas Curvadas Mola Dupla | - | B12 | A1 | vazio | CSV (id/família) |  |
| 267 | MLB7880725170 | Alicate Profissional Para Corte De Unhas Curvadas Mola Dupla | - | B12 | A1 | vazio | CSV (id/família) |  |
| 268 | MLB7880725540 | Alicate Profissional Para Corte De Unhas Curvadas Mola Dupla | - | B12 | A1 | vazio | CSV (id/família) |  |
| 269 | MLB7880688768 | Alicate Profissional Para Corte De Unhas Curvadas Mola Dupla | - | B12 | A1 | vazio | CSV (id/família) |  |
| 270 | MLB5457661847 | Alicate Profissional Para Corte De Unhas Curvadas Mola Dupla | - | B12 | A1 | vazio | CSV (id/família) |  |
| 271 | MLB5717271969 | Meia De Compressão 3/4 Branca Anti Trombo Melhora Circulação M | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 272 | MLB5717271971 | Meia De Compressão 3/4 Branca Anti Trombo Melhora Circulação G | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 273 | MLB5715532269 | Meia De Compressão 3/4 Branca Anti Trombo Melhora Circulação P | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 274 | MLB5717271967 | Meia De Compressão 3/4 Branca Anti Trombo Melhora Circulação Gg | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 275 | MLB7880692698 | Almofada Espuma Fone De Ouvido Genérico | - | B37 | A2 | vazio | título/SKU | conferir (arco / genérico) |
| 276 | MLB7880774308 | Almofada Espuma Fone De Ouvido Genérico | - | B37 | A2 | vazio | título/SKU | conferir (arco / genérico) |
| 277 | MLB7880774678 | Almofada Espuma Fone De Ouvido Genérico | - | B37 | A2 | vazio | título/SKU | conferir (arco / genérico) |
| 278 | MLB7880728428 | Almofada Espuma Fone De Ouvido Genérico | - | B37 | A2 | vazio | título/SKU | conferir (arco / genérico) |
| 279 | MLB6430414630 | Kit Anti Rugas Silicone Peito Testa Olhos Lavável | - | B35 | A2 | vazio | CSV (id/família) |  |
| 280 | MLB7866373302 | Piscina Inflável 500 Litros Crianças 152cm Colorida Praia Ve Colorida | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 281 | MLB5444263289 | Piscina Inflável 500 Litros Crianças 152cm Colorida Praia Ve Azul | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 282 | MLB5434270125 | Escova De Dente De Dedo Para Bebe Nenem Infantil Cerdas Suav | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 283 | MLB5457582581 | Alicate Cortador Desencravador De Unhas Grossas E Lixa | - | B14 | B-ST | vazio | CSV (id/família) |  |
| 284 | MLB5457651761 | Alicate Cortador Desencravador De Unhas Grossas E Lixa | - | B14 | B-ST | vazio | CSV (id/família) |  |
| 285 | MLB5457583111 | Alicate Cortador Desencravador De Unhas Grossas E Lixa | - | B14 | B-ST | vazio | CSV (id/família) |  |
| 286 | MLB5457582605 | Alicate Cortador Desencravador De Unhas Grossas E Lixa | - | B14 | B-ST | vazio | CSV (id/família) |  |
| 287 | MLB5475595633 | Pá Coletora Premium Areia De Gato  Praticidade E Limpeza Preto | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 288 | MLB5475582611 | Pá Coletora Premium Areia De Gato  Praticidade E Limpeza Preto | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 289 | MLB5475582893 | Pá Coletora Premium Areia De Gato  Praticidade E Limpeza Preto | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 290 | MLB4547954433 | Kit Anti-rugas Silicone Amenize As Marcas De Expressão | - | B19 | A2 | vazio | CSV (id/família) |  |
| 291 | MLB6430415064 | Raspador De Língua De Cobre Premium | - | B7 | B-IA | vazio | CSV (id/família) |  |
| 292 | MLB8142978136 | Kit Anti-rugas Silicone Amenize As Marcas De Expressão | - | B19 | A2 | vazio | CSV (id/família) |  |
| 293 | MLB8070463766 | Pulseira Âmbar Báltico Com Regulador De Tamanho Mel 17cm | - | B40 | B-IA | vazio | CSV (id/família) |  |
| 294 | MLB7867435928 | Pó De Sombra Para Cabelo - Concelador Unissex Com Cobertura Castanho Claro | - | B23 | A1 | vazio | CSV (pelo título) |  |
| 295 | MLB5457139865 | Corte De Vidro Pisos Pedras Espelho Profissional | - | B32 | B-ST | vazio | CSV (id/família) |  |
| 296 | MLB5457174625 | Corte De Vidro Pisos Pedras Espelho Profissional | - | B32 | B-ST | vazio | CSV (id/família) |  |
| 297 | MLB5457139729 | Corte De Vidro Pisos Pedras Espelho Profissional | - | B32 | B-ST | vazio | CSV (id/família) |  |
| 298 | MLB7863502082 | Placa De Massagem Em Aço Inox Profissional Massagem Linfátic | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 299 | MLB4614599625 | Adesivo Anti Rugas Silicone Testa E Olhos Kit 3 Peças | - | B18 | A2 | vazio | CSV (pelo título) |  |
| 300 | MLB7863411054 | Torneira Curva Monocomando Premium Banheiro Aço Inox Com Man Dourado Brilhante | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 301 | MLB5441384999 | Torneira Curva Monocomando Premium Banheiro Aço Inox Com Man Prata Cromado | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 302 | MLB5441383709 | Torneira Curva Monocomando Premium Banheiro Aço Inox Com Man Prata Cromado | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 303 | MLB5441456131 | Torneira Curva Monocomando Premium Banheiro Aço Inox Com Man Dourado | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 304 | MLB7863411074 | Torneira Curva Monocomando Premium Banheiro Aço Inox Com Man Preto Brilhante | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 305 | MLB5441480059 | Torneira Curva Monocomando Premium Banheiro Aço Inox Com Man Preto Brilhante | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 306 | MLB5475593035 | Meia De Compressão 3/4 Branca Anti Trombo Melhora Circulação Branco M | - | sem ficha | C-SEMFICHA | vazio | título | CSV liga a B33 pelo título, mas é meia 3/4 (B33 é 7/8 18-23 mmHg): produto diferente |
| 307 | MLB5704218113 | Meia De Compressão 3/4 Branca Anti Trombo Melhora Circulação Branco Gg | - | sem ficha | C-SEMFICHA | vazio | título | CSV liga a B33 pelo título, mas é meia 3/4 (B33 é 7/8 18-23 mmHg): produto diferente |
| 308 | MLB5475618759 | Meia De Compressão 3/4 Branca Anti Trombo Melhora Circulação Branco P | - | sem ficha | C-SEMFICHA | vazio | título | CSV liga a B33 pelo título, mas é meia 3/4 (B33 é 7/8 18-23 mmHg): produto diferente |
| 309 | MLB5475580105 | Meia De Compressão 3/4 Branca Anti Trombo Melhora Circulação Branco G | - | sem ficha | C-SEMFICHA | vazio | título | CSV liga a B33 pelo título, mas é meia 3/4 (B33 é 7/8 18-23 mmHg): produto diferente |
| 310 | MLB7881018202 | Coador De Café Filtro Em Aço Inox Reutilizável Inox | - | B28 | B-IA | vazio | CSV (id/família) |  |
| 311 | MLB5065470505 | Raspador De Língua De Cobre Premium | - | B7 | B-IA | vazio | CSV (id/família) |  |
| 312 | MLB5163513779 | Raspador De Língua Ayurveda Premium Em Cobre Para Higiene Bucal | - | B7 | B-IA | vazio | CSV (id/família) |  |
| 313 | MLB5462146275 | Par Anel Aliança Casal Namorados Sol E Lua Com Caixinha Prata 10 A 19 | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 314 | MLB5462191721 | Par Anel Aliança Casal Namorados Sol E Lua Com Caixinha Prata 20 A 28 | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 315 | MLB5471124039 | Trava De Segurança P/ Portas E Janelas Deslizantes Basculant Cinza | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 316 | MLB5471111587 | Trava De Segurança P/ Portas E Janelas Deslizantes Basculant Preto | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 317 | MLB5471123935 | Trava De Segurança P/ Portas E Janelas Deslizantes Basculant Marrom | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 318 | MLB5434116499 | Par Luva Anti-corte Proteção Profissional Resistente Multius | - | B42 | B-IA | vazio | CSV (pelo título) |  |
| 319 | MLB7855722114 | Par Luva Anti-corte Proteção Profissional Resistente Multius | - | B42 | B-IA | vazio | CSV (pelo título) |  |
| 320 | MLB7881491434 | Trava Portátil De Segurança De Hotel Motel Casa | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 321 | MLB7881491702 | Trava Portátil De Segurança De Hotel Motel Casa | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 322 | MLB7881491402 | Trava Portátil De Segurança De Hotel Motel Casa | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 323 | MLB5458441471 | Trava Portátil De Segurança De Hotel Motel Casa | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 324 | MLB7899776930 | Kit Espuma Fone Esponja Compatível Tune600 T500 T510bt T450  Azul | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 325 | MLB7899776904 | Kit Espuma Fone Esponja Compatível Tune600 T500 T510bt T450  Rosa | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 326 | MLB7899802944 | Kit Espuma Fone Esponja Compatível Tune600 T500 T510bt T450  Preto | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 327 | MLB7899802978 | Kit Espuma Fone Esponja Compatível Tune600 T500 T510bt T450  Branco | - | B37 | A2 | vazio | CSV (pelo título) | conferir (arco / genérico) |
| 328 | MLB5065483969 | Removedor Raspador Calos Pele Morta Mão/ Pé Ralador Aço Inox | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 329 | MLB7731533060 | Removedor Raspador Calos Pele Morta Mão/ Pé Ralador Aço Inox Cor Branco | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 330 | MLB5065471119 | Removedor Raspador Calos Pele Morta Mão/ Pé Ralador Aço Inox | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 331 | MLB5458081017 | Coador De Café 103 Filtro Aço Inox Reutilizável Sem Papel | - | B28 | B-IA | vazio | CSV (id/família) |  |
| 332 | MLB5458081223 | Coador De Café 103 Filtro Aço Inox Reutilizável Sem Papel | - | B28 | B-IA | vazio | CSV (id/família) |  |
| 333 | MLB7880260578 | Silicone Anti Rugas Reutilizável Peito Colo Estimulador Natu | - | B17 | A2 | vazio | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 334 | MLB7880260190 | Silicone Anti Rugas Reutilizável Peito Colo Estimulador Natu | - | B17 | A2 | vazio | CSV (id/família) | conferir nº de peças: SKU ADESIVO também é do B36 |
| 335 | MLB6430375324 | Alicate Cortador De Unha Profissional Aço Inox | - | B13 | A1 | vazio | CSV (id/família) |  |
| 336 | MLB7895905362 | Kit Estojo Lentes De Contato Completo Com Espelho Roxo | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 337 | MLB7895869830 | Kit Estojo Lentes De Contato Completo Com Espelho Branco | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 338 | MLB7895905406 | Kit Estojo Lentes De Contato Completo Com Espelho Azul | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 339 | MLB7895870106 | Kit Estojo Lentes De Contato Completo Com Espelho Água | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 340 | MLB7895869888 | Kit Estojo Lentes De Contato Completo Com Espelho Preto | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 341 | MLB5471894923 | Kit Estojo Lentes De Contato Completo Com Espelho Rosa | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 342 | MLB5700580773 | Pulseira Tornozeleira Âmbar Báltico Adulto Nó De Correr Conhaque 25 Cm | - | B40 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 343 | MLB8152922424 | Pulseira Tornozeleira Âmbar Báltico Adulto Nó De Correr Mel 25 Cm | - | B40 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 344 | MLB7880783242 | Aplicador Pro Durex Fita Adesiva Caixas Reforçado Dispenser | - | B34 | B-IA | vazio | CSV (pelo título) |  |
| 345 | MLB7863718426 | Cortador De Unhas De Abertura Grande, Cortador Portátil Resi | - | B13 | A1 | vazio | CSV (id/família) |  |
| 346 | MLB5441678563 | Cortador De Unhas De Abertura Grande, Cortador Portátil Resi | - | B13 | A1 | vazio | CSV (id/família) |  |
| 347 | MLB8171917494 | Coador De Café 103 Filtro Aço Inox Reutilizável Sem Papel | - | B28 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 348 | MLB4614503335 | Verdadeiro Kit Anti Rugas Silicones Para Peito Testa Olhos L | - | B35 | A2 | vazio | CSV (id/família) |  |
| 349 | MLB5275416855 | Aplicador Durex Fita Adesiva Caixas Reforçado Dispenser Prof | - | B34 | B-IA | vazio | CSV (id/família) |  |
| 350 | MLB5065470427 | Raspador De Língua De Cobre Premium | - | B7 | B-IA | vazio | CSV (id/família) |  |
| 351 | MLB7866399974 | Adesivo Pad Anti Idade Rugas Facial Testa Rosto Silicone De | - | B18 | A2 | vazio | título/SKU |  |
| 352 | MLB7880551058 | Adesivo Nasal Para Ronco Congestão Rinite Nariz 20pcs 50pcs | - | B5 | B-SAUDE | vazio | CSV (id/família) |  |
| 353 | MLB7880526884 | Adesivo Nasal Para Ronco Congestão Rinite Nariz 20pcs 50pcs | - | B5 | B-SAUDE | vazio | CSV (id/família) |  |
| 354 | MLB5283783687 | Lanbena Removedor De Cravos 30g + 60 Pcs Papel Normal Máscar | - | B21 | A1 | vazio | CSV (id/família) |  |
| 355 | MLB8078596418 | Lanbena Removedor De Cravos 30g 60 Folha Tipo De Pele Normal | - | B21 | A1 | vazio | CSV (id/família) |  |
| 356 | MLB5283812781 | Tala Para Dedo Da Mão Proteção Fraturas Fixação Ajustável Ga | - | B24 | B-SAUDE | vazio | CSV (id/família) |  |
| 357 | MLB5717388267 | Lanbena Removedor De Cravos 30g + 60 Pcs Papel Normal Facial Todo Tipo De Pele | - | B21 | A1 | vazio | título/SKU (CSV: nao consta) |  |
| 358 | MLB7867353366 | Clip Dilatador Nasal Plástico Flexível Anti Ronco Sono Laranja, 1 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 359 | MLB7867354954 | Clip Dilatador Nasal Plástico Flexível Anti Ronco Sono Laranja, 1 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 360 | MLB5434442999 | Clip Dilatador Nasal Plástico Flexível Anti Ronco Sono Transparente, 2 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 361 | MLB5434543285 | Clip Dilatador Nasal Plástico Flexível Anti Ronco Sono Azul, 2 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 362 | MLB5434442911 | Clip Dilatador Nasal Plástico Flexível Anti Ronco Sono Azul, 1 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 363 | MLB5434468331 | Clip Dilatador Nasal Plástico Flexível Anti Ronco Sono Laranja, 2 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 364 | MLB5434542681 | Clip Dilatador Nasal Plástico Flexível Anti Ronco Sono Transparente, 1 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 365 | MLB5434493305 | Clip Dilatador Nasal Plástico Flexível Anti Ronco Sono Laranja, 2 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 366 | MLB5434442945 | Clip Dilatador Nasal Plástico Flexível Anti Ronco Sono Azul, 2 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 367 | MLB5434493331 | Clip Dilatador Nasal Plástico Flexível Anti Ronco Sono Azul, 1 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 368 | MLB5434543337 | Clip Dilatador Nasal Plástico Flexível Anti Ronco Sono Transparente, 2 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 369 | MLB5434493377 | Clip Dilatador Nasal Plástico Flexível Anti Ronco Sono Transparente, 1 Unidade | - | B4 | B-SAUDE | vazio | CSV (id/família) | conferir 1 un x kit 2 un |
| 370 | MLB4661327007 | Máscara Removedora De Cravos Lanbena Com 60 Tiras 30g Todo Tipo De Pele | - | B21 | A1 | vazio | CSV (id/família) |  |
| 371 | MLB7881466384 | Meia Palmilha Ortopédica Correção Tratamento Pé Chato | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 372 | MLB7881466658 | Meia Palmilha Ortopédica Correção Tratamento Pé Chato | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 373 | MLB7881500008 | Meia Palmilha Ortopédica Correção Tratamento Pé Chato | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 374 | MLB7863678304 | Fita Adesiva Capilar Walker Tape Original Alta Aderência Lac | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 375 | MLB7855974772 | Pulseira De Obsidiana 8mm E Estilo Em Uma Só Peça | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 376 | MLB7423634542 | Raspador De Língua De Cobre  Original - Adulto E Infantil Raspador | - | B8 | B-IA | vazio | CSV (id/família) |  |
| 377 | MLB7423647566 | Raspador De Língua De Cobre  Original - Adulto E Infantil Raspador Com Bolsa | - | B8 | B-IA | vazio | CSV (id/família) |  |
| 378 | MLB7423660404 | Raspador De Língua De Cobre  Original - Adulto E Infantil Raspador Com Bolsa | - | B8 | B-IA | vazio | CSV (id/família) |  |
| 379 | MLB7423634520 | Raspador De Língua De Cobre  Original - Adulto E Infantil Raspador | - | B8 | B-IA | vazio | CSV (id/família) |  |
| 380 | MLB8141610824 | Kit Anti Rugas Silicone Peito Testa Olhos Lavável | - | B35 | A2 | vazio | CSV (id/família) |  |
| 381 | MLB5700358093 | Colar Âmbar Báltico Adulto 46 Cm Feminino Masculino Palaziun Mel Claro | - | B39 | A2 | vazio | título/SKU (CSV: nao consta) |  |
| 382 | MLB8152730760 | Colar Âmbar Báltico Adulto 46 Cm Feminino Masculino Palaziun Conhaque | - | B39 | A2 | vazio | título/SKU (CSV: nao consta) |  |
| 383 | MLB7881034088 | Carimbo Almofada Para Lembranças De Bebe E Pet - Nao Toxico  | - | B31 | B-IA | vazio | CSV (id/família) |  |
| 384 | MLB6602044970 | Animafest Canudo - 5 Unidades Rosa | - | B41 | B-IA | vazio | CSV (id/família) |  |
| 385 | MLB7863677996 | Massageador Manual Liberação Miofascial Muscular Massoterapi | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 386 | MLB7881011716 | Bolsa Canguru Ergonomica Bebe Nenem Infantil Com Cinto Forte | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 387 | MLB7880988450 | Bolsa Canguru Ergonomica Bebe Nenem Infantil Com Cinto Forte | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 388 | MLB7881022320 | Bolsa Canguru Ergonomica Bebe Nenem Infantil Com Cinto Forte | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 389 | MLB7881032154 | Bolsa Canguru Ergonomica Bebe Nenem Infantil Com Cinto Forte | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 390 | MLB5461174745 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço M Verde&m | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 391 | MLB5461164495 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço M Azul&p | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 392 | MLB7884290678 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço P Verde&m | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 393 | MLB7884266942 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço P Verde&p | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 394 | MLB7884267028 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço M Azul&m | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 395 | MLB5461164627 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço M Verde&p | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 396 | MLB5461174483 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço P Azul&p | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 397 | MLB7884266926 | Colar Cachecol Pós-cirúrgico Para Gatos Protetor De Pescoço P Azul&m | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 398 | MLB8155766830 | Suporte Organizador De Vassouras Inox 9 Pontos 49 Cm Parede Prateado | - | B30 | B-IA | vazio | título/SKU (CSV: nao consta) |  |
| 399 | MLB5457090251 | Pinça Com Ventosa Para Lentes De Contato E Espelho | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 400 | MLB5457137137 | Pinça Com Ventosa Para Lentes De Contato E Espelho | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 401 | MLB7900038004 | Ralo Vedado Anti Odor, Barata, Rato  E Cheiro - Aço Inox  | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 402 | MLB5441462419 | Adesivo De Silicone Anti-rugas Para Pescoço Premium Lavável | - | B20 | A2 | vazio | CSV (pelo título) |  |
| 403 | MLB5441486763 | Adesivo De Silicone Anti-rugas Para Pescoço Premium Lavável | - | B20 | A2 | vazio | CSV (pelo título) |  |
| 404 | MLB5457446087 | Anti-rugas Para Pescoço Premium Lavável Reutilizáveis  | - | B20 | A2 | vazio | CSV (pelo título) |  |
| 405 | MLB5457423073 | Anti-rugas Para Pescoço Premium Lavável Reutilizáveis  | - | B20 | A2 | vazio | CSV (pelo título) |  |
| 406 | MLB5434267635 | Cinto Isofix Fixação Carro Segurança Cadeirinha Bebê Assento | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 407 | MLB5475597543 | Aliança Para Casal Sol E Lua Compromisso 2 Alianças + Brinde | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 408 | MLB5441489677 | Placa De Massagem Em Aço Inox Profissional Massagem Linfátic | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 409 | MLB7881513568 | Raspador Removedor De Calos Calcanhar Mãos Pés Eficiente | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 410 | MLB7881470400 | Raspador Removedor De Calos Calcanhar Mãos Pés Eficiente | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 411 | MLB7881504156 | Raspador Removedor De Calos Calcanhar Mãos Pés Eficiente | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 412 | MLB7881504132 | Raspador Removedor De Calos Calcanhar Mãos Pés Eficiente | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 413 | MLB7423647712 | Limpador Raspador De Língua 100% Cobre Puro Ayurveda - Model Cobre Raspador De Lingua | - | B7 | B-IA | vazio | CSV (id/família) |  |
| 414 | MLB7423647806 | Limpador Raspador De Língua 100% Cobre Puro Ayurveda - Model Cobre Raspador De Lingua | - | B7 | B-IA | vazio | CSV (id/família) |  |
| 415 | MLB7423660556 | Limpador Raspador De Língua 100% Cobre Puro Ayurveda - Model Cobre Raspador De Lingua Com Bolsa | - | B7 | B-IA | vazio | CSV (id/família) |  |
| 416 | MLB7423634666 | Limpador Raspador De Língua 100% Cobre Puro Ayurveda - Model Cobre Raspador De Lingua | - | B7 | B-IA | vazio | CSV (id/família) |  |
| 417 | MLB7423634824 | Limpador Raspador De Língua 100% Cobre Puro Ayurveda - Model Cobre Raspador De Lingua Com Bolsa | - | B7 | B-IA | vazio | CSV (id/família) |  |
| 418 | MLB7423647724 | Limpador Raspador De Língua 100% Cobre Puro Ayurveda - Model Cobre Raspador De Lingua Com Bolsa | - | B7 | B-IA | vazio | CSV (id/família) |  |
| 419 | MLB6430430222 | Kit Ferramenta P Limpar Língua De Cobre Importado Eua | - | B6 | B-IA | vazio | CSV (id/família) |  |
| 420 | MLB7881023640 | Brinquedo Sensorial Estrela Feliz Grande Articulada Autismo | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 421 | MLB7881033384 | Brinquedo Sensorial Estrela Feliz Grande Articulada Autismo | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 422 | MLB7881023858 | Brinquedo Sensorial Estrela Feliz Grande Articulada Autismo | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 423 | MLB7881013074 | Brinquedo Sensorial Estrela Feliz Grande Articulada Autismo | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 424 | MLB7866371854 | Canguru Carregador Ergonômico Bebê Com Assento Hipseat Cinto | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 425 | MLB7866397502 | Canguru Carregador Ergonômico Bebê Com Assento Hipseat Cinto | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 426 | MLB5444418941 | Placa Bucal Anti Ronco Bruxismo Alinhamento Dentes Aparelho | - | B1 | B-PROT | preenchido | CSV (id/família) |  |
| 427 | MLB5444432141 | Placa Bucal Anti Ronco Bruxismo Alinhamento Dentes Aparelho | - | B1 | B-PROT | preenchido | CSV (id/família) |  |
| 428 | MLB7863652914 | Estojo Conjunto De Ferramentas Limpeza Retira Cera 100% Aço | - | sem ficha | C-SEMFICHA | vazio | - |  |
| 429 | MLB6634331482 | Alicate De Unha Corte Profissional Unhas Manicure Pedicure-c | - | B12 | A1 | vazio | CSV (id/família) |  |
| 430 | MLB7863503994 | Órtese Inteligente Para Dedo: Alinhador Ajustável Entorses A | - | B26 | B-SAUDE | vazio | CSV (id/família) |  |
| 431 | MLB8122734578 | Órtese Inteligente Para Dedo: Alinhador Ajustável Entorses Branco P | - | B26 | B-SAUDE | vazio | CSV (id/família) |  |
| 432 | MLB6430427076 | Alicate De Unha Cortador Profissional Manicure Pedicure | - | B12 | A1 | vazio | CSV (id/família) |  |

## Histórico

- 18/12/2026: arquivo criado. Motivo: o Rafael pediu levantar os dados e produtos para o preenchimento das informações fiscais no ML. Ligação de cada linha da planilha `Dados_Fiscais-2026_12_19.xlsx` (cópia lida; original em Downloads intacto) às fichas B1 a B44, perfil fiscal por ficha e pendências. Somente leitura do repositório; este é o único arquivo criado. Nenhum dado foi inventado, nenhuma planilha foi alterada e nada foi preenchido ou enviado ao ML.
- Não consegui verificar: os erros que o ML apontaria (só aparecem após o envio), se as 15 linhas já preenchidas foram aceitas, a unidade do peso na planilha, e a origem dos preenchimentos anteriores.

## Histórico – Grupo A preenchido na cópia da planilha (19/12/2026)

Por pedido do Rafael ("vai"), o grupo A foi preenchido numa CÓPIA da planilha do ML. **Nada foi enviado ao Mercado Livre.** O original em Downloads (`Dados_Fiscais-2026_12_19.xlsx`) não foi alterado. Versão anterior deste arquivo: `versoes-anteriores-2026-12-18/preenchimento-fiscal-ml-2026-12-18-versao-anterior.md`.

- Arquivo preenchido: `planilha-fiscal-ml-grupoA-preenchida-2026-12-19.xlsx`. Registro linha a linha: `planilha-fiscal-ml-grupoA-registro-2026-12-19.csv`.
- Linhas preenchidas: 118 (as vazias do grupo A). Colunas escritas: K (Importado adquirido no Brasil), L (origem 2), M (NCM), O (CEST, em 78 linhas), R (descrição NF-e), S (UN), U (peso bruto, em 48 linhas: B13 0,030; B19 0,200; B23 0,040; B35 0,160), W (CSOSN 102).
- Peso líquido (T), EAN (J) e demais colunas: vazios, porque a base não tem o dado.
- Nas 32 linhas com ligação incerta à ficha (B17 x B36: 11 linhas; B37: 20 linhas; B20: linha 108) usei descrição genérica e não coloquei peso.
- Conferência após salvar: só as colunas acima mudaram; as 15 linhas que já estavam preenchidas não foram tocadas.
- Pendente: aprovação do Rafael para enviar ao ML (upload permitido uma vez por download); decisões sobre protetor (B1/B2), B40 e luva B42; grupo B depois de nova consulta ao ChatGPT.
