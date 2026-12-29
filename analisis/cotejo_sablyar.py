"""Compara nuestra copia de la cifra con la que publicó Thomas J. Sablyar (fleetfoundation.com), renglón a renglón.
La página se lee por la entrada estándar y no se guarda: curl -s URL | python3 -I analisis/cotejo_sablyar.py . 22-32
Cuenta letras iguales entre las dos copias y, donde difieren, cuál de las dos da la letra que pide la lectura."""
import sys,re,html,os
base=sys.argv[1]; a,b=map(int,sys.argv[2].split('-')); ver='-v' in sys.argv
ns={}; exec(open(os.path.join(base,'analisis/comparar.py'),encoding='utf-8').read().rsplit('main()',1)[0],ns)
A,IX,CL,norm,alinear=(ns[k] for k in('A','IX','CL','norm','alinear'))
t=sys.stdin.read()
t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>','',t); t=re.sub(r'<br\s*/?>|</p>|</tr>|</li>|</h\d>|</div>|</pre>','\n',t); t=re.sub(r'<[^>]+>','',t); t=html.unescape(t)
suyo={}; im=None
for l in t.split('\n'):
    l=l.strip(); m=re.fullmatch(r'(?i)(?:manuscript )?page (\d+)',l)
    if m: im=int(m.group(1)); nueva=im not in suyo and a<=im<=b; suyo.setdefault(im,[]) if nueva else None; act=im if nueva else None; continue
    if im and act:
        l=re.sub(r'^\d\d\s+','',l)
        if re.fullmatch(r'[a-z?.·\[\] ]{3,30}',re.sub(r'\d{3}','',l)): suyo[act]+=[re.sub('[^a-z?]','',x) for x in re.split(r'\d{3}',l)]   # «269» va en claro dentro de un renglón
        elif suyo[act]: act=None
corr={}
for l in open(f'{base}/transcripcion/correcciones.tsv',encoding='utf-8'):
    c=l.rstrip('\n').split('\t')
    if c[0].isdigit(): corr.setdefault((int(c[0]),int(c[1])),[]).append((int(c[2]),c[3],c[4]))
raw={}; con={}; cla={}; im=None
for l in open(f'{base}/transcripcion/lectura_v3.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    if l[0]=='@':
        im,k,ph=l[1:].split(); im=int(im); K=[IX[c] for c in CL[k]]; ph=int(ph); r=0
        cop=[x.strip() for x in open(f'{base}/transcripcion/img{im}.txt',encoding='utf-8') if x.strip()]; raw[im]=[];con[im]=[];cla[im]=[]; continue
    ci=cop[r]; raw[im].append(ci); r+=1
    for pos,de,x in sorted(corr.get((im,r),[]),reverse=True): ci=ci[:pos-1]+x.replace('-','')+ci[pos-1+len(de.replace('-','')):]
    con[im].append(ci); cl=norm(l); cost,ini,fin,ops=alinear(ci,cl,K,ph)
    cla[im].append({i:(A[(IX[cl[j]]+K[q])%25] if cl[j]!='?' else '?') for t_,i,j,q in ops if t_ in '=x'}); ph=fin
def ed(x,y):
    n,m=len(x),len(y); D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): D[i][0]=i
    for j in range(m+1): D[0][j]=j
    for i in range(1,n+1):
        for j in range(1,m+1): D[i][j]=min(D[i-1][j-1]+(x[i-1]!=y[j-1]),D[i-1][j]+1,D[i][j-1]+1)
    i,j=n,m; P=[]
    while i or j:
        if i and j and D[i][j]==D[i-1][j-1]+(x[i-1]!=y[j-1]): i-=1;j-=1;P.append((i,j))
        elif i and D[i][j]==D[i-1][j]+1: i-=1;P.append((i,None))
        else: j-=1;P.append((None,j))
    return P[::-1]
T=[0]*8; par={}
for im in range(a,b+1):
    if im not in con: continue
    s=suyo.get(im,[]); off=0
    if len(s)!=len(con[im]): print(f'imagen {im}: renglones suyos {len(s)}, nuestros {len(con[im])}')
    if len(s)>len(con[im]) and im==47: s=s[-len(con[im]):]
    for r,(n,c,k,y) in enumerate(zip(raw[im],con[im],cla[im],s),1):
        T[0]+=sum(1 for i,j in ed(n,y) if i is not None and j is not None and n[i]==y[j]); T[1]+=len(n)
        d=[]
        for i,j in ed(c,y):
            if i is None or j is None: T[7]+=1; d.append(f"{'falta' if i is None else 'sobra'}"); continue
            T[2]+=1
            if c[i]==y[j]: T[3]+=1; T[6]+= k.get(i,c[i])!=c[i]; continue
            e=k.get(i,'?'); T[4]+=c[i]==e; T[5]+=y[j]==e; par[tuple(sorted((c[i],y[j])))]=par.get(tuple(sorted((c[i],y[j]))),0)+1; d.append(f'{i+1}:{c[i]}/{y[j]}[{e}]')
        if ver: print(im,r,c,y,' '.join(d))
if '-tsv' in sys.argv: print('\t'.join(map(str,T))); sys.exit()
if T[2]:
    print(f'copia primera nuestra frente a la suya: iguales {T[0]} de {T[1]} ({T[0]/T[1]:.1%})')
    print(f'copia revisada: pares {T[2]}, iguales {T[3]} ({T[3]/T[2]:.1%}); donde difieren, la nuestra da la letra pedida {T[4]}, la suya {T[5]}; iguales las dos y distintas de la pedida {T[6]}; de más o de menos {T[7]}')
    print('confusiones más frecuentes:',', '.join(f'{x}/{y} {n}' for (x,y),n in sorted(par.items(),key=lambda z:-z[1])[:12]))
