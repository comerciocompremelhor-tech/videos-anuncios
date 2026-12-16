# Gera planilha de importação Magalu no MODELO NOVO (com CATEGORIA) a partir de /tmp/mg/rows_full.json
import json, openpyxl, sys, re
exec(open('/tmp/mg2/catmap.py').read())
CAT.update({12:'Bracelete',43:'Bracelete',106:'Bracelete',107:'Bracelete',108:'Bracelete',114:'Bracelete',13:'Filtro de Café',38:'Mangueira',
            53:'Massagem',70:'Massagem',121:'Massagem',122:'Massagem',87:'Rolo de Massagem',112:'Rolo de Massagem',95:'Conector Hidráulico',105:'Maleta de Manicure'})
EXTRA={92:[('Tipo de Bandeja','Decorativa'),('Formato','Oval'),('Tamanho','23 x 9,5 cm'),('Cor','Dourado')],
       96:[('Tipo de Escova','Manual'),('Classificação','Bebê'),('Cor','Transparente'),('Quantidade','1')],
       130:[('Gênero','Feminino')],35:[('Cor','Cobre')],76:[('Tamanho','12 cm')],66:[('Cor','Vermelho')]}
VARX={66:[('Cor','Vermelho')],96:[('Cor','Transparente')]}
FORA={34,100,125}   # meias (pedem tamanho do calçado) e trava cadeado (excluída)
rows=[x for x in json.load(open('/tmp/mg/rows_full.json')) if x['n'] not in FORA]
only=set(map(int,sys.argv[2].split(','))) if len(sys.argv)>2 else None
if only: rows=[x for x in rows if x['n'] in only]
cnt={}
for x in rows: cnt[x['n']]=cnt.get(x['n'],0)+1
wb=openpyxl.load_workbook('/tmp/mgm/magalu-modelo-16dez.xlsx')
for s in ['Consulta CATEGORIA|VARIAÇÃO','Consulta CATEGORIA|FICHATÉCNICA']: del wb[s]
ws=wb['PRODUTO']; we=wb['ESTOQUE']; wp=wb['PREÇO']
H=[c.value for c in ws[3]]; col={h.strip():i+1 for i,h in enumerate(H) if h}
def put(R,h,v): ws.cell(R,col[h]).value=v
def fix(v): v=v.strip(); v={'Marom':'Marrom','azul':'Azul'}.get(v,v); return v[:1].upper()+v[1:]
for k,x in enumerate(rows):
    R=5+k
    if cnt[x['n']]>1: put(R,'CÓDIGO PARA AGRUPAMENTO',x['grupo'])
    put(R,'SKU',x['sku']); put(R,'SUBSTITUICAO_TRIBUTARIA','Não'); put(R,'CATEGORIA  (Tipo de Produto)',CAT[x['n']])
    put(R,'TITULO_PRODUTO',x['title']); put(R,'DESCRICAO_ITEM',x['desc']); put(R,'MARCA / Editora',x['brand'])
    put(R,'ORIGEM_DO_PRODUTO','Importado'); put(R,'TIPO_DE_PRODUTO','Não perecível')
    if x['w']: put(R,'PESO',x['w'])
    d=x['dim'] or {}
    for h,k2 in (('ALTURA','height'),('LARGURA','width'),('COMPRIMENTO','length')):
        if d.get(k2): put(R,h,round(float(d[k2])/100,3))
    for i,u in enumerate(x['imgs'][:6],1): put(R,f'IMAGEM_{i}',u)
    attrs=[(a,fix(v)) for a,v in (x['attrs'] or [])][:3] if cnt[x['n']]>1 else []
    if not attrs and x['n'] in VARX: attrs=VARX[x['n']]
    for i,(a,v) in enumerate(attrs,1): put(R,f'Atributo_variacao_{i}',a); put(R,f'Valor_variacao_{i}',v)
    put(R,'Registro do produto ANVISA','Não se Aplica'); put(R,'Registro do produto Ministério da Agricultura (MAPA)','Não se Aplica')
    modelo=re.sub(r'\s*\(.*?\)','',x['nome']).strip()[:60]
    fic=[('Marca',x['brand']),('Modelo',modelo)]+EXTRA.get(x['n'],[])
    if x['n'] in (105,130): fic+= [('Cor',v) for a,v in attrs if a=='Cor']
    fic+=[('Garantia','30 dias')]
    for i,(a,v) in enumerate(fic[:9],1): put(R,f'Atributo_ficha_{i}',a); put(R,f'Valor_ficha_{i}',v)
    we.cell(4+k,1).value='Não aplicável'; we.cell(4+k,2).value='Magalu'; we.cell(4+k,3).value=x['sku']; we.cell(4+k,4).value=256
    wp.cell(4+k,1).value='Magalu'; wp.cell(4+k,2).value=x['sku']; wp.cell(4+k,3).value=round(x['preco'],2); wp.cell(4+k,4).value=round(x['preco'],2)
wb.save(sys.argv[1]); print('ok',len(rows),'linhas',len(cnt),'produtos')
