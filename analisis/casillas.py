"""Por cada casilla (letra de la clave, letra clara): qué letra de cifra se copió. Busca casillas que fallan siempre igual."""
import sys,collections,runpy,os
sys.argv=['comparar.py']+sys.argv[1:]
src=open(os.path.join(sys.argv[1],'analisis/comparar.py'),encoding='utf-8').read().rsplit('main()',1)[0]
ns={}; exec(src,ns)
A,IX,CL,norm,alinear=ns['A'],ns['IX'],ns['CL'],ns['norm'],ns['alinear']
base,lec=sys.argv[1],sys.argv[2]
C=collections.defaultdict(collections.Counter); donde=collections.defaultdict(list)
for l in open(lec,encoding='utf-8'):
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    if l[0]=='@':
        im,k,ph=l[1:].split(); K=[IX[c] for c in CL[k]]; ph=int(ph); r=0
        cop=[x.strip() for x in open(f'{base}/transcripcion/img{im}.txt') if x.strip()]; continue
    r+=1; cl=norm(l); cost,ini,fin,ops=alinear(cop[r-1],cl,K,ph)
    for t,a,b,q in ops:
        if t in '=x' and cl[b]!='?' and cop[r-1][a]!='?':
            C[(A[K[q]],cl[b])][cop[r-1][a]]+=1; donde[(A[K[q]],cl[b],cop[r-1][a])].append(f'{im}r{r}')
    ph=fin
for (k,p),c in sorted(C.items(),key=lambda kv:-sum(v for x,v in kv[1].items() if x!=A[(IX[kv[0][0]]+IX[kv[0][1]])%25])):
    e=A[(IX[k]+IX[p])%25]; mal=sum(v for x,v in c.items() if x!=e)
    if mal>=2: print(f'clave {k} claro {p}: esperada {e}; copiado',dict(c.most_common()),[donde[(k,p,x)][:6] for x in c if x!=e])
