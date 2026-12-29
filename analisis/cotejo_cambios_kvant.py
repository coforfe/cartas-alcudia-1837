"""Las 64 letras que Viktor Kvant cambió al volver a mirar las fotos (relabel_checks.md, apartado 3) y que esperaban a otro lector:
¿qué copió en cada sitio nuestro segundo lector, que no vio ni la clave ni ninguna lectura? Agrupa por palabra de reading_words.tsv.
Uso: python3 -I analisis/cotejo_cambios_kvant.py . transcription.txt relabel_checks.md reading_words.tsv   (de targets/alcudia1837, en Cyphersolver)"""
import sys,re,collections
base,tr,rl,rw=sys.argv[1:5]
ns={}; exec(open(f'{base}/analisis/cotejo_segundo_lector.py',encoding='utf-8').read().split('def alin')[1].join(['def alin','']).split('def lee')[0],ns); alin=ns['alin']
seg={}; ren=collections.OrderedDict()
for l in open(tr,encoding='utf-8'):
    if l[0]=='#': continue
    c=l.rstrip('\n').split('\t'); k=(int(c[3][4:]),c[4].rstrip('ab')); ren.setdefault(k,''); seg[c[2]]=(k,len(ren[k]),c[6]); ren[k]+=c[6]
cop={}
for im in sorted({k[0] for k in ren}):
    f=[x.strip() for x in open(f'{base}/transcripcion/segundo_lector/img{im}.txt',encoding='utf-8') if x.strip()]; ks=[k for k in ren if k[0]==im]; assert len(f)==len(ks)
    for k,x in zip(ks,f):
        m=[]; 
        for a,b in alin(ren[k],x):
            if a!='-': m.append(b)
        cop[k]=m
palabra={}
for l in list(open(rw,encoding='utf-8'))[1:]:
    c=l.rstrip('\n').split('\t'); w=(c[0],int(c[2]),c[6],c[7]); ss=c[3].split('+'); letras=[x.split('_')[1] for x in c[4].split()]; palabra[w]=(ss,letras)
# posición de cada palabra: se recorren los segmentos en orden
donde={}
orden=collections.OrderedDict()
for s in seg: orden.setdefault(s.split('_L')[0],[]).append(s)
for d,ss in orden.items():
    tira=[(s,i) for s in ss for i in range(1,len(seg[s][2])+1)]; p=0
    for w in [w for w in palabra if w[0].split('_')[0]==d]:
        n=len(palabra[w][1]); txt=''.join(seg[s][2][i-1] for s,i in tira[p:p+n]); assert txt==''.join(palabra[w][1]),(w,txt,palabra[w])
        for q in tira[p:p+n]: donde[q]=w
        p+=n
C=collections.Counter(); W={}
for l in open(rl,encoding='utf-8'):
    m=re.match(r'\| `(\w+)` \| `(\w+)` \| (\d+) \| `(.)` -> `(.)` \|',l)
    if not m: continue
    s,p,de,a=m[2],int(m[3]),m[4],m[5]; k,o,t=seg[s]
    if t[p-1]!=a: print('OJO: la copia de Kvant no trae ahí la letra nueva',s,p,de,a,t); continue
    v=cop[k][o+p-1]; r='la nueva' if v==a else 'la antigua' if v==de else 'otra'; C[r]+=1; w=donde.get((s,p)); W.setdefault(w,[]).append(r)
    if r!='la nueva': print(f'  imagen {k[0]} {k[1]} letra {o+p}: Kvant {de} → {a}; el segundo lector, {v}  ({w[2] if w else "?"})')
print('letras cambiadas por Kvant:',sum(C.values()),dict(C))
W49={w:r for w,r in W.items() if w and w[3]=='W'}
print(f'palabras que pasan a leerse exactas: {len(W49)}; el segundo lector confirma todas sus letras cambiadas en {sum(all(x=="la nueva" for x in r) for r in W49.values())}')
# palabras de la lista: ¿trae el segundo lector todas las letras tal como están en la copia de Kvant?
ig=tot=0
for w in palabra:
    if w[3]!='W': continue
    qs=[q for q,x in donde.items() if x==w]; tot+=1; ig+=all(cop[seg[s][0]][seg[s][1]+i-1]==seg[s][2][i-1] for s,i in qs)
print(f'palabras exactas de Kvant: {tot}; copiadas igual, letra por letra, por el segundo lector: {ig}')
