"""Compone README.es.md, README.md, las dos lecturas y resultados/literal.txt, y comprueba que el texto seguido es fiel a los renglones.
Uso: python3 -I analisis/generar_textos.py .
Fuentes: analisis/plantillas/ (las páginas), analisis/textos_alcudia.md (texto seguido y traducción), analisis/notas_alcudia.md,
transcripcion/ (copia, correcciones y lectura renglón a renglón) y resultados/ (cotejos). No se corrigen a mano los archivos que salen de aquí."""
import sys,re,os,unicodedata
B=sys.argv[1]; R=lambda *p: open(os.path.join(B,*p),encoding='utf-8').read()
def W(t,*p): open(os.path.join(B,*p),'w',encoding='utf-8').write(t)
ns={}; exec(R('analisis','comparar.py').rsplit('main()',1)[0],ns)
A,IX,CL,norm,alinear=(ns[k] for k in('A','IX','CL','norm','alinear'))
FU=[('lectura_v3.txt','',"correcciones.tsv"),('lectura_primeras_hojas.txt','segundo_lector/',None)]
# --- renglones
LIN={}; SEN={}; UM=UMT=TOT=DIS=MAS=NC=0
for f,d,cf in FU:
    corr={}
    for l in (R('transcripcion',cf).splitlines() if cf else []):
        c=l.split('\t')
        if c[0].isdigit(): corr.setdefault((int(c[0]),int(c[1])),[]).append((int(c[2]),c[3],c[4])); NC+=f=='lectura_v3.txt'
    for l in R('transcripcion',f).splitlines():
        if not l or l[0]=='#': continue
        if l[0]=='@':
            im,k,ph=l[1:].split(); im=int(im); K=[IX[c] for c in CL[k]]; ph=int(ph); r=0
            cop=[x for x in R('transcripcion',f'{d}img{im}.txt').split() if x]; continue
        ci=cop[r]; r+=1
        for pos,de,a in sorted(corr.get((im,r),[]),reverse=True):
            de,a=de.replace('-',''),a.replace('-',''); assert ci[pos-1:pos-1+len(de)]==de,(im,r,pos,de,ci); ci=ci[:pos-1]+a+ci[pos-1+len(de):]
        cl=norm(l); cost,ini,fin,ops=alinear(ci,cl,K,ph); sal='';llave=''; se=[]
        for t,a,b,q in ops:
            if t in '=x':
                ok=ci[a]=='?' or cl[b]=='?' or (IX[ci[a]]-K[q])%25==IX[cl[b]]
                sal+='?' if ci[a]=='?' else A[(IX[ci[a]]-K[q])%25]; llave+=A[K[q]]
                if f=='lectura_v3.txt':
                    TOT+=1; DIS+=not ok
                mu=A[K[q]]=='m' and cl[b]=='u' and ci[a]=='i'; se.append('=' if ok else 'm' if mu else 'x')
                if A[K[q]]=='m' and cl[b]=='u' and ci[a]!='?': UMT+=1; UM+=ci[a]=='i'
            elif t=='+': sal+='+'; llave+='.'; MAS+=f=='lectura_v3.txt'
            elif t=='-': se.append('x'); MAS+=f=='lectura_v3.txt'
        if (im,f) not in LIN: LIN[(im,f)]=[]; SEN[(im,f)]=[]
        SEN[(im,f)].append(''.join(se))
        LIN[(im,f)].append((ci,llave,sal,re.sub(r'\s+',' ',l.strip()))); ph=fin
# --- texto seguido
tx=R('analisis','textos_alcudia.md'); T={(k,g):s.strip() for k,g,s in re.findall(r'<!-- (\d+) (es|en) -->\n(.*?)\n(?=<!--)',tx,re.S)}
HOJ={'728':[12,13],'746':[21,*range(22,33)],'747':[34,35,36],'750':[47,48],'751':[*range(49,59)],'752':[60]}
def n(t):
    t=unicodedata.normalize('NFD',t.lower()); return ''.join(c for c in t if 'a'<=c<='z')
def cifra(s): s=re.sub(r'_[^_]*_','',s); return re.sub(r'\[\d+\]','',s)
def ren(im,k):
    P=LIN.get((im,'lectura_primeras_hojas.txt'),[]); V=LIN.get((im,'lectura_v3.txt'),[])
    return P[:5]+V if im==47 else (P or V)
def sen(im):
    P=SEN.get((im,'lectura_primeras_hojas.txt'),[]); V=SEN.get((im,'lectura_v3.txt'),[])
    return ''.join(P[:5]+V if im==47 else (P or V))
PAL={}; EX={}
for k,h in HOJ.items():
    s=cifra(T[(k,'es')]); PAL[k]=len(re.findall(r'[^\W\d_]+',re.sub(r'[{}\[\]]','',re.sub(r'(?<!\w)\[[a-z]+\](?!\w)','',s))))
    a=n(re.sub(r'\[[a-z]+\]','',s)); b=n(''.join(x[3] for im in h for x in ren(im,k)))
    # palabras que salen letra por letra; con la «u» de la fila «m» leída como tal; el resto
    q=''.join(sen(im) for im in h); i=0; e=[0,0,0]
    for w in re.findall(r'[^\s]+',re.sub(r'\[\d+\]','',re.sub(r'_[^_]*_',' ',T[(k,'es')]))):
        u=n(re.sub(r'\[[a-z]+\]','',w)); falta='[' in w and not re.fullmatch(r'\[[a-z]+\]\W*',w); m=re.sub(r'\W','',w)
        if not u: continue
        g=q[i:i+len(u)]; i+=len(u); e[2 if falta or 'x' in g else 1 if 'm' in g else 0]+=1
    EX[k]=e; assert i==len(q) and sum(e)==PAL[k],(k,i,len(q),e,PAL[k])
    if a!=b:
        i=next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b))); print(f'OJO, carta {k}: el texto seguido y los renglones difieren en',a[max(0,i-15):i+15],'|',b[max(0,i-15):i+15])
    else: print(f'carta {k}: {PAL[k]} palabras; texto y renglones iguales, letra por letra ({len(a)})')
TRI=len(re.findall(r'[a-z]+',' '.join(x[3] for im in (42,43) for x in LIN[(im,'lectura_v3.txt')])))
# --- literal
o=['# Renglón a renglón: cifra copiada (con las correcciones), letra de la clave debajo de cada una, lo que da la clave y la lectura.','# «+» = letra de más; {x} = letra que tapa el margen. Imágenes de PARES 3735700. Las hojas 12, 13, 21, 47 (1-5) y 60, de la copia del segundo lector.']
for k,h in [*HOJ.items(),('728, triplicado',[42,43])]:
    o.append(f'\n## Carta {k}')
    for im in h: o+= [f'{im},{i}\t{c}\t{l}\t{s}\t{t}' for i,(c,l,s,t) in enumerate(ren(im,k),1)]
W('\n'.join(o)+'\n','resultados','literal.txt')
# --- páginas
es=lambda x,d=0: f'{x:,.{d}f}'.replace(',','·').replace('.',',').replace('·','.')
en=lambda x,d=0: f'{x:,.{d}f}'
D={k:v for k,v in (l.split('\t') for l in R('resultados','cifras_cotejos.tsv').splitlines() if l and l[0]!='#')}
FIL='\n'.join(f'{k:<6} '+' '.join(A[(i+IX[k])%25] for i in range(25)) for k in sorted(set('amabilisimobabilonico')))
META={'728':('29-V-1837','29 May 1837','A Wenceslao María de Sierra','To Wenceslao María de Sierra','11-13','La próxima clave','The next key'),
'746':('2-IX-1837','2 September 1837','A José Arias Teijeiro','To José Arias Teijeiro','21-33','Metternich dice dos cosas; Rusia espera a Austria','Metternich says two things; Russia waits for Austria'),
'747':('5-IX-1837','5 September 1837','A José Arias Teijeiro','To José Arias Teijeiro','34-37','París parece cambiar de opinión','Paris seems to change its mind'),
'750':('14-IX-1837','14 September 1837','A José Arias Teijeiro','To José Arias Teijeiro','47-48','Dinero para la familia real','Money for the royal family'),
'751':('14-IX-1837','14 September 1837','A José Arias Teijeiro','To José Arias Teijeiro','49-58','Luis Felipe teme por su trono; el enviado Campuzano se confiesa','Louis Philippe fears for his throne; the envoy Campuzano speaks his mind'),
'752':('15-IX-1837','15 September 1837','A José Arias Teijeiro','To José Arias Teijeiro','60-61','Monasterio sale para Berlín','Monasterio leaves for Berlin')}
def bloques(g,abierto):
    i=g=='en'; o=[]
    for k,m in META.items():
        cab=(f'Letter {k} · {m[1]} · {m[6]}' if i else f'Carta {k} · {m[0]} · {m[5]}'); sub=(f'*{m[3]}. Images {m[4]}. {PAL[k]} words in cipher.*' if i else f'*{m[2]}. Imágenes {m[4]}. {PAL[k]} palabras en cifra.*')
        E,N=T[(k,'es')],T[(k,'en')]
        if abierto: o.append(f'## {cab}\n\n{sub}\n\n{N if i else E}\n')
        else:
            pe=re.split(r'(?=\[\d+\])',E); pn=re.split(r'(?=\[\d+\])',N); f=[]
            assert len(pe)==len(pn),(k,len(pe),len(pn))
            u=lambda x:x.strip().replace('\n',' ')
            filas=[(u(a),u(b)) for a,b in zip(pe,pn) if u(a) or u(b)]
            # la cursiva puede quedar partida entre dos hojas: se cierra y se vuelve a abrir
            def cose(xs):
                ab=False; r=[]
                for x in xs:
                    y=('_' if ab else '')+x; ab=(y.count('_')%2==1); r.append(y+('_' if ab else ''))
                return [re.sub(r'^_\s+','_',re.sub(r'\s+_$','_',re.sub(r'(^|\s)__($|\s)',' ',y))).strip() for y in r]
            c1,c2=cose([a for a,_ in filas]),cose([b for _,b in filas])
            tabla='\n'.join(f'| {a} | {b} |' for a,b in zip(c1,c2) if a or b)
            h='| Spanish (original) | English |' if i else '| Español (original) | Inglés |'
            o.append(f'<details><summary><b>{cab}</b></summary>\n\n{sub}\n\n{h}\n|:---|:---|\n{tabla}\n\n</details>\n')
    return '\n'.join(o)
nota=R('analisis','notas_alcudia.md'); N={'es':re.search(r'<!-- es -->\n(.*?)<!-- en -->',nota,re.S).group(1),'en':nota.split('<!-- en -->\n')[1]}
for g,rd,le,otro in (('es','README.es.md','lectura_alcudia_1837.md','lectura_alcudia_1837.en.md'),('en','README.md','lectura_alcudia_1837.en.md','lectura_alcudia_1837.md')):
    F=es if g=='es' else en; pc=lambda x: F(float(x),1)+(' %' if g=='es' else '%')
    V={'PALABRAS':F(sum(PAL.values())+TRI),'UM':str(UM),'PCT':pc(100*(1-DIS/TOT)),'NCORR':str(NC),'FILAS':FIL,'SABPCT':pc(D['sablyar_iguales_pct']),'SABERR':D['sablyar_mismo_descuido'],'LECTOR2':D[f'lector2_{g}'].replace('¶','\n'),'PRUEBA3':D[f'prueba3_{g}']}
    assert UM==UMT,(UM,UMT)
    p=R('analisis','plantillas',rd)
    for k,v in V.items(): p=p.replace(f'%%{k}%%',v)
    assert '%%' not in p,re.findall(r'%%\w+%%',p)
    p=p.replace('<!-- cartas -->\n','<!-- cartas -->\n*'+('Cada carta se abre al pulsar. En cursiva, lo que va en castellano corriente en el original.' if g=='es' else 'Click a letter to open it. In italics, what is in clear Spanish in the original.')+'*\n\n'+bloques(g,False)+'\n'); W(p,rd)
    if g=='es': c=f'# Lectura de las cartas en cifra del conde de la Alcudia, Viena, 1837\n\n[English]({otro}) · **Español** · [Volver a la página]({rd})\n\n'+'**Cómo leerla.** Se conserva la ortografía del original. La puntuación, las tildes, las mayúsculas, las comillas y los paréntesis son nuestros. En cursiva, lo que va en castellano corriente, con las abreviaturas desarrolladas. El número entre corchetes es la imagen de [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3735700). `{x}`: letra que tapa el margen. `[x]`: letra que falta en el original. Lectura de un modelo de Claude, **sin revisión experta**.\n\n**De quién es.** Las claves son de Brice Dudout y Viktor Kvant, y Kvant leyó antes las cartas 728 y 752, la primera hoja de la 746 y los siete primeros renglones de la 750. Thomas J. Sablyar publicó antes ediciones provisionales de las seis cartas. [Qué es de cada uno](README.es.md#qué-es-nuestro-y-qué-no).\n\n'
    else: c=f'# Reading of the Count of la Alcudia\'s cipher letters, Vienna, 1837\n\n**English** · [Español]({otro}) · [Back to the page]({rd})\n\n'+'**How to read it.** This is a translation; the [Spanish text]('+otro+') is the reading itself. In italics, what is in clear Spanish in the original. The number in square brackets is the image in [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3735700). Reading by a Claude model, **without expert review**.\n\n**Whose it is.** The keys are Brice Dudout\'s and Viktor Kvant\'s, and Kvant had already read letters 728 and 752, the first leaf of 746 and the first seven lines of 750. Thomas J. Sablyar had already published provisional editions of all six letters. [Who did what](README.md#what-is-ours-and-what-is-not).\n\n'
    W(c+bloques(g,True)+'\n'+N[g].strip()+'\n',le)
print("palabras: exactas, exactas con el error de la fila «m», con alguna letra distinta o que falta:",EX)
print(f'letras {TOT}; distintas de la pedida {DIS} ({1-DIS/TOT:.1%} iguales); de más o de menos {MAS}; correcciones {NC}; «u» con «m»: {UM} «i» de {UMT}; palabras {sum(PAL.values())} + {TRI} del triplicado')
