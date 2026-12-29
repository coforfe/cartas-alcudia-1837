"""Lee renglones con la clave fija; elige la fase de cada tramo con un modelo de 4 letras del Quijote. No cambia ninguna letra.
Uso: QUIJOTE=ruta.txt python3 analisis/leer.py a|b fase|- transcripcion/imgNN.txt ...   (a = AMABILISIMO, b = BABILONICO)"""
import sys,math,collections,unicodedata,pickle,os
A='abcdefghijklmnopqrstuvxyz'; IX={c:i for i,c in enumerate(A)}
CL={'a':'amabilisimo','b':'babilonico'}
def norm(t):
    t=unicodedata.normalize('NFD',t.lower()); return ''.join(c for c in t.replace('w','v') if c in IX)
if os.path.exists('lm.pkl'): LM=pickle.load(open('lm.pkl','rb'))
else:
    t=norm(open(os.environ['QUIJOTE'],encoding='utf-8').read())
    C={n:collections.Counter(t[i:i+n] for i in range(len(t)-n+1)) for n in (1,2,3,4)}; LM=(C,len(t)); pickle.dump(LM,open('lm.pkl','wb'))
C,N=LM
def lp(ctx,c):
    p=(C[1][c]+1)/(N+25)
    for n in (2,3,4):
        if len(ctx)>=n-1:
            k=ctx[-(n-1):]; d=C[n-1][k]; p=(C[n][k+c]+8*p)/(d+8)
    return math.log(p)
def viterbi(txt,clave='a',ph0=None,slip=11.0,slipeol=2.5):
    """txt: letras, '/' fin de renglón, '?' ilegible. Devuelve [(letra clara, fase)] ."""
    K=[IX[c] for c in CL[clave]]; P=len(K)
    st={ph:(0.0 if (ph0 is None or ph==ph0) else -6.0,'',[]) for ph in range(P)}  # fase de la próxima letra
    for ch in txt:
        if ch=='/':
            nu={}
            for ph in range(P):
                b=max(((s-(0 if q==ph else slipeol+0.6*min((ph-q)%P,(q-ph)%P)),q) for q,(s,_,_) in st.items()))
                s,q=b; nu[ph]=(s,st[q][1],st[q][2]+[('/',ph)] )
            st=nu; continue
        # desliz interno
        nu={}
        best=max(st.items(),key=lambda kv:kv[1][0])
        for ph in range(P):
            s,ctx,h=st[ph]
            if best[1][0]-slip>s: s,ctx,h=best[1][0]-slip,best[1][1],best[1][2]+[('|',ph)]
            if ch=='?': nu[(ph+1)%P]=(s-3,ctx[-3:],h+[('·',ph)])
            else:
                c=A[(IX[ch]-K[ph])%25]; nu[(ph+1)%P]=(s+lp(ctx,c),(ctx+c)[-3:],h+[(c,ph)])
        st=nu
    return max(st.items(),key=lambda kv:kv[1][0])
if __name__=='__main__':
    clave=sys.argv[1]; ph=None if sys.argv[2]=='-' else int(sys.argv[2])
    for f in sys.argv[3:]:
        L=[l.split('#')[0].strip() for l in open(f) if l.strip() and l[0]!='#']
        fin,(s,_,h)=viterbi('/'.join(L),clave,ph)
        out=''.join(c for c,_ in h).split('/'); fi=[]; prim=True
        for c,p in h:
            if c=='/': prim=True
            elif prim: fi.append(p); prim=False
        print(f'== {f} empieza en fase {fi[0]}, acaba en {fin}; nota {s/sum(len(l) for l in L):.2f}')
        e=fi[0]
        for i,(l,o) in enumerate(zip(L,out)):
            print(f'{i+1:2d} {fi[i]:2d}{"*" if fi[i]!=e else " "} {l:22s} {o}'); e=(fi[i]+len(l))%len(CL[clave])
        ph=fin
