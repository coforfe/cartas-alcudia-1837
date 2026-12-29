"""Control de la clave sobre la PRIMERA copia, sin ninguna corrección posterior.
Descifra cada imagen con la clave y con claves barajadas (las mismas letras en otro orden; 200 y 1.000) y mide si sale castellano
(trigramas de una obra de referencia). La fase con que empieza cada imagen se elige igual para todas las claves: la mejor.
Uso: python3 -I analisis/control.py . RUTA_AL_QUIJOTE.txt   (Project Gutenberg, 2000)"""
import sys,math,random,collections,unicodedata
A='abcdefghijklmnopqrstuvxyz'; IX={c:i for i,c in enumerate(A)}; SEED=20280052
def norm(t):
    t=unicodedata.normalize('NFD',t.lower()); return [IX[c] for c in t.replace('w','v') if c in IX]
base=sys.argv[1]; Q=norm(open(sys.argv[2],encoding='utf-8').read()); corte=len(Q)*9//10
tri=collections.Counter(zip(Q[:corte],Q[1:corte],Q[2:corte])); bi=collections.Counter(zip(Q[:corte],Q[1:corte]))
LP=[[[math.log((tri[(a,b,c)]+.5)/(bi[(a,b)]+12.5)) for c in range(25)] for b in range(25)] for a in range(25)]
def nota(x): return sum(LP[a][b][c] for a,b,c in zip(x,x[1:],x[2:]))
def leer(im): return [IX.get(c,-1) for l in open(f'{base}/transcripcion/img{im}.txt',encoding='utf-8') for c in l.strip()]
G={'AMABILISIMO':[*range(22,33),*range(34,37),*range(47,59)],'BABILONICO':[42,43]}
for clave,ims in G.items():
    T={im:[c for c in leer(im) if c>=0] for im in ims}; K=[IX[c] for c in clave.lower()]; n=sum(len(t)-2 for t in T.values())
    def total(k):
        P=len(k); return sum(max(nota([(c-k[(ph+i)%P])%25 for i,c in enumerate(t)]) for ph in range(P)) for t in T.values())/n
    r=random.Random(SEED); real=total(K); N=1000 if len(ims)<3 else 200; bar=[]
    for _ in range(N):
        k=K[:]; r.shuffle(k); bar.append(total(k)) if k!=K else None
    q=[nota(Q[i:i+300])/298 for i in range(corte,len(Q)-300,3000)][:200]
    print(f'{clave}: letras {n}; la clave {real:.3f}; {len(bar)} barajadas: mejor {max(bar):.3f}, media {sum(bar)/len(bar):.3f}; Quijote (trozos de 300 letras) {sum(q)/len(q):.3f}')
