"""Compara la copia de un segundo lector, que no vio ninguna lectura, con otra copia de los mismos renglones.
Uso: python3 -I analisis/cotejo_segundo_lector.py .   (imágenes 30, 36 y 49, sorteadas con la semilla 20280051: contra nuestra primera copia)
     curl -s URL_DE_transcription.txt | python3 -I analisis/cotejo_segundo_lector.py . kvant   (12, 13, 21, 47 y 60: contra la de Viktor Kvant en Cyphersolver)"""
import sys,collections
base=sys.argv[1]
def alin(x,y):
    n,m=len(x),len(y); D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): D[i][0]=i
    for j in range(m+1): D[0][j]=j
    for i in range(1,n+1):
        for j in range(1,m+1): D[i][j]=min(D[i-1][j-1]+(x[i-1]!=y[j-1]),D[i-1][j]+1,D[i][j-1]+1)
    i,j=n,m; P=[]
    while i or j:
        if i and j and D[i][j]==D[i-1][j-1]+(x[i-1]!=y[j-1]): i-=1;j-=1;P.append((x[i],y[j]))
        elif i and D[i][j]==D[i-1][j]+1: i-=1;P.append((x[i],'-'))
        else: j-=1;P.append(('-',y[j]))
    return P[::-1]
def lee(f): return [l.strip() for l in open(f,encoding='utf-8') if l.strip()]
otra=collections.defaultdict(list)
if len(sys.argv)>2:
    ant=None
    for l in sys.stdin:
        if l[0]=='#': continue
        c=l.rstrip('\n').split('\t'); im=int(c[3][4:]); r=c[4].rstrip('ab')
        if (im,r)==ant: otra[im][-1]+=c[6]
        else: otra[im].append(c[6])
        ant=(im,r)
else:
    for im in (30,36,49): otra[im]=lee(f'{base}/transcripcion/img{im}.txt')
T=I=0; par=collections.Counter()
for im in sorted(otra):
    s=lee(f'{base}/transcripcion/segundo_lector/img{im}.txt'); o=otra[im]
    if len(s)!=len(o): print(f'imagen {im}: renglones {len(s)} y {len(o)}')
    t=i=0
    for r,(x,y) in enumerate(zip(s,o),1):
        P=alin(x,y); t+=len(P); i+=sum(a==b for a,b in P)
        d=[f'{k}:{a}/{b}' for k,(a,b) in enumerate(P,1) if a!=b]; par.update('/'.join(sorted(q.split(':')[1].split('/'))) for q in d)
        if d and '-v' in sys.argv: print(f'  {im} r{r} {x} {y} '+' '.join(d))
    T+=t; I+=i; print(f'imagen {im}: iguales {i} de {t} ({i/t:.1%})')
print(f'en total: iguales {I} de {T} ({I/T:.1%}); parejas: '+', '.join(f'{a} {n}' for a,n in par.most_common(10)))
