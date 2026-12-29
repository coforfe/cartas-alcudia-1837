"""Compara la copia del visor con la lectura propuesta y dice qué letra tendría que haber en la foto.
Uso: python3 -I analisis/comparar.py . transcripcion/lectura_v3.txt transcripcion/correcciones.tsv [copia=transcripcion/segundo_lector]
Alinea cada renglón: letra igual 0, distinta 1, de más o de menos 1.6; un salto de clave dentro del renglón 3; entre renglones 1.5."""
import sys,re,os,unicodedata
A='abcdefghijklmnopqrstuvxyz'; IX={c:i for i,c in enumerate(A)}
CL={'a':'amabilisimo','b':'babilonico'}
def norm(t):
    t=unicodedata.normalize('NFD',t.lower()); t=re.sub(r'\{(.)\}',r'\1',t)
    return ''.join(c for c in t if c in IX or c=='?')
def alinear(ci,cl,K,ph0):
    P=len(K); n,m=len(ci),len(cl); INF=1e9
    S={}
    for ph in range(P): S[(0,0,ph)]=(0 if ph==ph0 else 1.5,None)
    for i in range(n+1):
        for j in range(m+1):
            for ph in range(P):
                b=S.get((i,j,ph),(INF,None))
                if i and j:
                    q=(ph-1)%P; c,o=ci[i-1],cl[j-1]
                    ok=0 if (c=='?' or o=='?' or (IX[c]-K[q])%25==IX[o]) else 1
                    v=S[(i-1,j-1,q)][0]+ok
                    if v<b[0]: b=(v,(i-1,j-1,q,'='if not ok else 'x'))
                if i:   # letra de más en la copia (no gasta clave)
                    v=S[(i-1,j,ph)][0]+1.6
                    if v<b[0]: b=(v,(i-1,j,ph,'+'))
                if j:   # letra que falta en la copia (gasta clave)
                    q=(ph-1)%P; v=S[(i,j-1,q)][0]+1.6
                    if v<b[0]: b=(v,(i,j-1,q,'-'))
                S[(i,j,ph)]=b
            best=min(range(P),key=lambda p:S[(i,j,p)][0]); bv=S[(i,j,best)][0]
            if i or j:
                for ph in range(P):
                    if bv+3<S[(i,j,ph)][0]: S[(i,j,ph)]=(bv+3,(i,j,best,'|'))
    ph=min(range(P),key=lambda p:S[(n,m,p)][0]); cost=S[(n,m,ph)][0]; fin=ph
    i,j=n,m; ops=[]
    while S[(i,j,ph)][1]:
        a,b,q,t=S[(i,j,ph)][1]; ops.append((t,a,b,q)); i,j,ph=a,b,q
    return cost,ph,fin,ops[::-1]
def main():
    copia=next((a[6:] for a in sys.argv if a.startswith('copia=')),'transcripcion'); sys.argv=[a for a in sys.argv if not a.startswith('copia=')]
    base,lec=sys.argv[1],sys.argv[2]; corr={}
    if len(sys.argv)>3:
        for l in open(sys.argv[3],encoding='utf-8'):
            if l.strip() and l[0]!='#':
                im,r,pos,de,a,*_=l.rstrip('\n').split('\t')
                if im!='imagen': corr.setdefault((int(im),int(r)),[]).append((int(pos),de,a))
    ver='-v' in sys.argv; T=X=D=0; im=None; lin=[]; sal=[]
    for l in open(lec,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l or l[0]=='#': continue
        if l[0]=='@': im,k,ph=l[1:].split(); im=int(im); K=[IX[c] for c in CL[k]]; ph=int(ph); r=0; cop=[x.strip() for x in open(os.path.join(base,copia,f'img{im}.txt'),encoding='utf-8') if x.strip()]; continue
        r+=1; ci=cop[r-1]
        for pos,de,a in sorted(corr.get((im,r),[]),reverse=True):
            assert ci[pos-1:pos-1+len(de.replace('-',''))]==de.replace('-',''),(im,r,pos,de,ci)
            ci=ci[:pos-1]+a.replace('-','')+ci[pos-1+len(de.replace('-','')):]
        cl=norm(l); cost,ini,fin,ops=alinear(ci,cl,K,ph)
        dif=[]
        for t,a,b,q in ops:
            if t=='=': T+=1
            if t=='x': need=A[(IX[cl[b]]+K[q])%25]; dif.append(f'{a+1}:{ci[a]}->{need}({cl[b]})'); X+=1; T+=1
            if t=='+': dif.append(f'{a+1}:sobra {ci[a]}'); D+=1
            if t=='-': need=A[(IX[cl[b]]+K[q])%25] if cl[b]!='?' else '?'; dif.append(f'{a+1}:falta {need}({cl[b]})'); D+=1
            if t=='|': dif.append(f'{a+1}:salto a {(q)}')
        if ini!=ph: dif.insert(0,f'empieza en {ini}, no en {ph}')
        if dif or ver: print(f'{im} r{r:<2d} {ci:23s} {l:28s} '+'; '.join(dif))
        ph=fin
    print(f'letras {T}; distintas {X}; de más o de menos {D}')
main()
