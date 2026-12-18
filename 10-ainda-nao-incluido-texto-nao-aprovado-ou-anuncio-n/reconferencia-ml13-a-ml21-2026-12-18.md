# Reconferência ML13 a ML21 (ids 165 a 173 do lote 5) – 18/12/2026

Motivo: a conferência automática teria lido as folhas de fotos deslocadas em uma posição. Reconferido abrindo as folhas 164 a 174 e comparando com `06-.../` (fotos), `02-.../` (texto publicado) e `11-.../` (cadastro B12, B13, B14, B16). Citar sempre o número do anúncio (#).

## Resultado da correspondência id × folha
Não houve deslocamento nas folhas: cada folha mostra o anúncio do seu id, e o número de fotos de cada folha bate com o campo "Fotos" do arquivo 06 (9, 8, 8, 8, 6, 6, 6, 6, 9). A folha 164 (ML12, 2 fotos) e a folha 174 (ML22, 8 fotos) também estão no lugar certo. O erro estava na leitura automática, não nas fotos.

## Tabela

| id | Anúncio (#) | Título | Fotos (por número) | Produto no cadastro | Veredito |
|---|---|---|---|---|---|
| 165 (ML13) | #4725618828428241 | Alicate Cortador De Unha E Lixa De Vidro Delicada Premium | 1 a 9: cortador de abertura grande Palaziun + lixa de vidro + tubo kraft com tampa branca (foto 2 "lixa de vidro", foto 3 "estojo portátil", foto 4 "100% aço inox") | B13 (kit com lixa e tubo; R$ 72,61) | COERENTE |
| 166 (ML14) | #5457625091 | Alicate Cortador De Unha Grossa Grande Encravada Pé E Mão | 1, 7, 8: cortador abertura grande; 2 e 6: blister azul; 3 e 4: arte com texto "não lasca, corte preciso, corta unhas grossas"; 5: mãos usando | B13 (avulso, blister; SKU FUTURINOX) | COERENTE |
| 167 (ML15) | #4614428695 | Alicate Cortador De Unha Grossa Grande Encravada Pé E Mão - | 1 e 5: blister; 2 e 3: artes de texto; 4: mãos; 6 e 7: cortador; **8: banner "COMPRA 100% SEGURA"** | B13 (avulso; SKU FUTURINOX) | COERENTE no produto; foto 8 fora das regras |
| 168 (ML16) | #6430375324 | Alicate Cortador De Unha Profissional Aço Inox | 1 e 8: cortador; 2 a 4: blister e artes; 5: mãos; 6: blister; 7: cortador na lateral | B13 (avulso; SKU FUTURINOX) | COERENTE (só o título usa "alicate" para um cortador) |
| 169 (ML17) | #5857581538538258 | Alicate Cortador Desencravador De Unhas Grossas E Lixa | 1: 3 cortadores + lixa; 2: "conteúdo da embalagem"; 3: medidas; 4 a 6: estojo de metal verde Palaziun | B14 (kit 3 cortadores + lixa + estojo verde) | **INCOERENTE (título)**: fotos e descrição são do kit B14; o título fala em "Alicate... Desencravador" no singular e não diz que é kit de 3 cortadores com estojo |
| 170 (ML18) | #6430427076 | Alicate De Unha Cortador Profissional Manicure Pedicure | 1: alicate preto ponta curva; 2: medidas 13,5 x 5,8 cm; 3: "aço de alta utilidade"; 4: "mola dupla"; 5: "perfeito para você"; 6: mão segurando | B12 (SKU ALICATE) | COERENTE (fotos 2 e 6 trazem "0% germes" e "0% de infecção": revisar) |
| 171 (ML19) | #5457609017 | Alicate De Unha Corte Profissional Manicure Pedicure Salão | 1: arte de benefícios com alicate B12; 2 a 6: as mesmas artes de ML18 | B12 (SKU 58252908107) | COERENTE (mesma ressalva de "0% germes") |
| 172 (ML20) | #6634331482 | Alicate De Unha Corte Profissional Unhas Manicure Pedicure-c | 1: medidas e "0% germes"; 2 a 5: artes B12; **6: banner "COMPRA 100% SEGURA"** | B12 (SKU ALICATE) | COERENTE no produto; foto 6 fora das regras |
| 173 (ML21) | #3463809665067216 | Alicate Para Tirar Cutícula Profissional Aço Inox Entrega Já | 1 a 9: alicate de cutícula com mola em espiral, blister "Pro Level" (7), medidas (6: 10,5 cm, 5 mm, 37 g), mãos usando (3 e 8) | B16 (cutículas Pro Level; medidas batem com a ficha) | COERENTE (foto 4 e talvez 5 têm ícones de "garantia/nota fiscal": revisar) |

## Incoerentes e pontos de atenção

1. **#5857581538538258 (ML17):** o erro é o **título**, não a foto. Fotos, descrição (`02-014`) e cadastro B14 concordam: kit de 3 cortadores (6, 5,5 e 8 cm) + lixa + estojo de metal verde. O título "Alicate Cortador Desencravador De Unhas Grossas E Lixa" promete um alicate desencravador e não menciona kit. Como título com visitas ou vendas não muda, o título só pode ser alterado depois de ler visitas e vendas no painel do ML (pendente). Até lá, reforçar kit, 3 cortadores e estojo nas fotos e na descrição, que já estão certas.
2. **Fotos com banner de loja** ("COMPRA 100% SEGURA", com "garantia", "nota fiscal", "produto original", "envio imediato", "rastreio"): #4614428695 (ML15, foto 8) e #6634331482 (ML20, foto 6). Pela regra 3 do projeto, retirar, pois não há base nos dados. Rafael troca a foto no painel.
3. **Alegações sanitárias nas artes B12** ("0% germes", "inox 0% de infecção"): #6430427076 (ML18, fotos 2 e 6), #5457609017 (ML19, fotos 2 e 6) e #6634331482 (ML20, fotos 1 e 5). Sem base nos dados: revisão humana. Fotos 3 mostram dedos inflamados: tema de saúde, revisão humana.
4. **#3463809665067216 (ML21):** a foto 4 traz ícones que parecem dizer "garantia de fábrica" e "nota fiscal", e a foto 5 tem texto de especificações. A miniatura é pequena demais para ler com certeza: INCERTO, conferir a foto original.
5. **Texto pequeno nos blisters** de #5457625091, #4614428695 e #6430375324 (ML14, ML15, ML16): a marca no blister não ficou legível na folha. INCERTO quanto à marca do blister (as artes e o cortador mostram "Palaziun").

## Anúncio vizinho fora do pedido (só leitura da folha 174)
- **#5798823944947026 (ML22):** 8 fotos do cortador B13 com tubo kraft e lixa de vidro; descrição publicada e cadastro (B13) concordam com as fotos, mas o título é "Alicate Profissional Para Corte De Unhas Curvadas Com Mola Dupla...", que descreve o B12. O erro provável é o **título** (palavras do B12 em produto B13). Conferir visitas e vendas antes de agir. Já é a pendência aberta sobre o que o ML22 vende.

## O que li e o que não consegui verificar
- Li: `REGRAS-DO-PROJETO.md`, `GLOSSARIO-PRODUTOS.md`, `manifest.json`, folhas 164 a 174, arquivos 06 (013 a 021), textos 02 (012, 013, 014, 016) e cadastros 11 (B12, B13, B14, B16).
- Não verifiquei: visitas e vendas do ML, o conteúdo real do pacote enviado, textos pequenos nas fotos (marca do blister, ícones da foto 4 do #3463809665067216), nem as imagens originais em alta resolução.
- Depende de decisão humana: trocar fotos, mexer em títulos e retirar alegações sanitárias.

## Histórico
- 18/12/2026: arquivo criado. Motivo: reconferir ML13 a ML21 depois do aviso de leitura deslocada das folhas do lote 5.
