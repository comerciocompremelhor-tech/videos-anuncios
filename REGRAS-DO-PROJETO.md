# Regras do projeto de anúncios (Compre Melhor / Zirvano)

Atualizado em 18/12/2026. Estas regras também ficam no `CLAUDE.md` local; aqui elas acompanham o repositório. Em caso de dúvida entre uma regra e um pedido, perguntar ao Rafael.

## 00. Para que serve este repositório
- É a base de dados de produtos e anúncios e também a base para **responder aos clientes**. Todo fato confirmado de produto vai para a ficha (`11-...`) e para `BASE-ATENDIMENTO-CLIENTES.md`, com fonte e data. Não inventar: o que não está na base, perguntar ao Rafael.

## 0. Quem faz o trabalho
- Qualquer trabalho com anúncios (comparar, validar, propor mudanças) é feito pelo agente `especialista-marketplace` (definido em `.claude/agents/`, na pasta do projeto). Pedido do Rafael em 18/12/2026.

## 0b. Regra de coerência (todos os produtos)
- Título, descrição, fotos, ficha de cadastro e SKU de um anúncio precisam ser coerentes e do **mesmo produto**: mesmo tipo, quantidade ou kit, variação e conteúdo da embalagem. Vale para todos os anúncios e plataformas (Rafael, 18/12/2026). Produtos parecidos mas diferentes têm ficha e SKU próprios.

## 1. Alterações em anúncios
- Nunca editar um arquivo publicado sem pedido explícito do Rafael. Propostas vão em `10-ainda-nao-incluido.../` ou em arquivo `-proposta-AAAA-MM-DD.md`.
- Antes de mudar um arquivo oficial: guardar a versão anterior (pasta `10-.../versoes-anteriores-AAAA-MM-DD/`) e registrar um "Histórico" no fim do arquivo, com data e motivo.
- Nunca publicar, alterar preço, estoque, status, nem **apagar anúncio** em marketplace sem confirmação explícita. O Claude não tem acesso de escrita aos painéis: trocas de foto e exclusões são feitas pelo Rafael, e o banco só registra.
- Não apagar nem renomear arquivos do banco. O `03-...documento-original...` não se edita.
- Consultar `13-pendencias...` antes de propor mudanças.

## 2. Títulos protegidos
- Não mudar título de anúncio com visitas ou vendas, em nenhuma plataforma. A lista fica em `10-.../anuncios-protegidos-visitas-vendas-2026-12-17.md` (Shopee e TikTok lidos; **Mercado Livre ainda pendente**: ler visitas e vendas no painel).
- Nos anúncios protegidos, o Rafael liberou (18/12/2026) mexer só em **fotos e descrição**, mantendo o título. Mostrar a lista do que será feito antes de mexer.
- Sugestão de título no Mercado Livre só vale depois de ler visitas e vendas. Limite de 60 caracteres no ML: conferir no painel.

## 3. Conformidade (textos e fotos)
- Sem promessa de cura, tratamento, diagnóstico ou resultado. Preferir "ajuda a" e "pode ajudar".
- Fotos também contam: retirar "antes/depois", "satisfação garantida", "com garantia", "com nota fiscal", "melhora a apneia/o sono", "ficou 3 anos mais nova" e banners de outra loja ou outra plataforma, quando não houver base nos dados.
- Sem certificações, garantias, prazos, avaliações, números de vendas ou descontos sem base nos dados.
- **Garantia: 30 dias** (confirmada pelo Rafael em 18/12/2026, garantia com o fabricante). Pode ser citada como "30 dias" na descrição e nas fotos, **nunca no título**. Qualquer outra garantia ("1 ano", "de fábrica", "compra garantida", "satisfação garantida") não tem base: retirar da foto ou do texto. Se um produto tiver garantia diferente, o Rafael informa.
- Sem texto copiado de concorrentes.
- Texto e fotos devem ser do mesmo produto, na mesma quantidade e na mesma variação do título.
- TikTok não aceita emoji na descrição.
- Fatos que só o Rafael tem entram como pergunta, nunca como suposição.

## 4. Decisões do Rafael sobre produtos (18/12/2026)
- **Amazon (estado da conta "Em risco"):** pó capilar descartado da Amazon (ofertas encerradas em 18/12/2026; segue nas outras plataformas). Canguru exige conformidade ABNT NBR 16365 / ASTM F 2236 / EN 13209-2, sem documento fica removido. Palaziun: pedido de aprovação precisa de carta ou NF. Nunca usar EAN de outro produto. Ver `10-.../amazon-estado-da-conta-2026-12-18.md`.
- **Envelopes:** todos os anúncios de envelope foram excluídos em 18/12/2026 no ML, na Shopee e no TikTok; a Amazon não tinha envelope (verificado). Registro em `10-.../envelopes-para-excluir-2026-12-18.md`. Não criar anúncio de envelope.
- **Só é moldável quando o TÍTULO do anúncio tem a palavra "moldável".** O protetor bucal é de silicone semi-rígido e **não é moldável**; "protetor" ou "alinhador" sem "moldável" no título = protetor bucal (B1/B2). Ver `GLOSSARIO-PRODUTOS.md`. O moldável tem ficha e SKU próprios (não DENT); não aplicar a ele as regras do protetor transparente.
- **Protetor bucal Goodsmile (B1) e DENTEFELIZ (B2) são o mesmo produto:** protetor transparente, de silicone semi-rígido, 1 peça, com estojo para transporte, guarda e higiene.
  - Só existe a cor transparente. Foto de outra cor, de 2 a 4 peças ou de outro modelo está errada.
  - O estojo vai em cor aleatória: nenhum texto promete cor de estojo.
  - Não é moldável nem "alinhador ortodôntico": não prometer alinhamento dos dentes nem tratamento de apneia.
- ML22 (`#5798823944947026`): vende o cortador de abertura grande com lixa e tubo (B13); fotos e descrição corretas. **Título corrigido em 18/12/2026** para "Cortador De Unhas Aço Inox Abertura Grande Com Lixa De Vidro". Aberto: o que vem na caixa do kit.

## 5. Como validar título × descrição × fotos
- Montar uma imagem-contato por anúncio (fotos numeradas) e comparar com título e descrição. Conferência por miniaturas não confirma marca nem tamanho.
- **Conferência automática erra.** Antes de agir sobre um achado, abrir as fotos e conferir com o cadastro (`11-...`). Exemplo: ML16 foi dado como divergente e não era.
- Registrar o resultado em `10-.../validacao-titulo-descricao-fotos-AAAA-MM-DD.md` e as correções em arquivo de proposta.

## 6. Mapa rápido
- `02`: textos publicados no ML. `04`: Shopee. `05`: TikTok. `06` a `09`: bancos de fotos. `11`: cadastro por produto. `12`: catálogo e planilha de todas as plataformas. `13`: pendências. `14`: vídeos.
- Regras de plataforma verificadas: `conhecimento/regras-marketplaces-2026-12-17.md` (fora deste repositório, na pasta do projeto). Mercado Livre e Amazon ainda sem leitura oficial direta.

## Próximo trabalho (definido pelo Rafael em 18/12/2026)
- **Preencher os dados fiscais de todos os produtos** (nos painéis, começando pelo Mercado Livre, onde 188 anúncios aparecem como "sem dados fiscais") **e atualizar o GitHub** com o que foi preenchido, por produto e por plataforma.
- Antes de começar: listar os campos fiscais exigidos (NCM, origem, CFOP, CSOSN/CST, unidade etc.), levantar quais já existem na base (fichas B1 a B44, planilhas `Catalogo_Zirvano.xlsx` e `Precificação1.xlsx`) e pedir ao Rafael o que faltar. Não inventar NCM nem tributação: dado fiscal sem fonte vai como pendência.
- Registrar no GitHub cada produto preenchido (campo, valor, fonte, data) e as pendências.

### Dados fiscais: respostas do Rafael (18/12/2026)
- **Regime tributário:** MEI (Simples Nacional; compatível com CSOSN 102 sugerido nas fichas).
- **CNPJ:** 65.062.571/0001-04 (confere com o início "65.062.5..." exibido no painel do ML).
- **Contador:** não há. Quem confirma NCM e tributação é o **ChatGPT** (decisão do Rafael). Registrar sempre "validado pelo ChatGPT, sem contador" e manter os itens de maior risco (saúde/ortopédicos e possível ICMS-ST) marcados "validar".
- **Notas de compra:** o Rafael tem, mas **não trazem NCM**.
- **Origem:** os produtos são importados, comprados no mercado interno (Brasil): origem fiscal **2** (estrangeira, adquirida no mercado interno).
- **Silicone anti-rugas (B17 a B20, B35, B36):** seguir o NCM das fichas do GitHub (**3919.90.90**), não o da aba NCM da planilha (3926.90.90).
- Pendentes: UF da empresa (para ICMS-ST de B12 a B16 e B32), EAN/GTIN, peso e medidas, país de origem real de cada produto, lista dos 188 anúncios do ML sem dados fiscais.
- **UF da empresa:** São Paulo (SP) (Rafael, 18/12/2026). CFOP 5102 (dentro de SP) e 6108 (fora de SP, consumidor final). **CSOSN 102** como padrão (Rafael). Para o adesivo de espinhas e o protetor bucal usar o NCM já existente nas fichas (3005.10.90 e 3926.90.90), marcados "validar".

## Regra de descrição e medidas entre plataformas (Rafael, 19/12/2026)
- As descrições de um mesmo produto podem ser diferentes em cada plataforma (cada loja tem sua estratégia).
- As **medidas, o peso, o material, as cores e a quantidade de peças** têm que ser iguais em todas as plataformas. Se um dado mudar, muda em todas.
- Medida e peso de **embalagem de envio** não são medida do produto: registrar em campo separado.
