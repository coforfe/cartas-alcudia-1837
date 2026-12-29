"""Cuántas palabras de nuestra lectura están ya, en el mismo orden, en la edición provisional de Thomas J. Sablyar.
La página no se guarda: curl -s URL | python3 -I analisis/cotejo_lectura_sablyar.py . 746   (-v: lista las diferencias)
Solo lo que va en cifra. Se cuentan también las que él da entre corchetes como dudosas. Se pasan por alto tildes, mayúsculas y la ortografía «Magestad/Majestad»."""
import sys,re,html,unicodedata,difflib
base,k=sys.argv[1:3]
def limpia(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c)).replace('magestad','majestad').replace('egemplo','ejemplo').replace('succes','suces')
    return re.findall(r'[a-z]+',s)
t=sys.stdin.read(); t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>','',t); t=re.sub(r'<br\s*/?>|</p>|</tr>|</li>|</h\d>|</div>|</pre>','\n',t); t=html.unescape(re.sub(r'<[^>]+>','',t))
o=re.search(f'<!-- {k} es -->(.*?)<!-- ',open(f'{base}/analisis/textos_alcudia.md',encoding='utf-8').read(),re.S).group(1)
O=limpia(re.sub(r'[{}\[\]]','',re.sub(r'\[\d+\]','',re.sub(r'_[^_]*_','',o))).replace('Usía','V S'))
i=max(t.find('Lectura española provisional'),t.find('decipherment (provisional)')); H=limpia(re.split(r'English translation|Texto computacional',t[i:i+16000])[0].replace('…',' xx '))
n=0
for op,a,b,c,d in difflib.SequenceMatcher(None,O,H,autojunk=False).get_opcodes():
    if op=='equal': n+=b-a
    elif '-v' in sys.argv and op!='delete': print('  ',' '.join(O[max(0,a-2):a]),'<',' '.join(O[a:b])[:90],'> |',' '.join(H[c:d])[:90])
print(f'carta {k}: {n} de {len(O)} palabras ({n/len(O):.0%})')
