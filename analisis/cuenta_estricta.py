"""Cuenta estricta, palabra a palabra: cuántas da la clave enteras, y cuántas si además se dejan como huecos las que llevan una letra corregida por nosotros al volver a la foto.
La pidió Brice Dudout en el aviso 5213 de Cyphersolver (30-XII-2026). u/v e i/y cuentan como la misma letra. Sin el triplicado de la 728.
Uso: python3 -I analisis/cuenta_estricta.py .   -> resultados/cuenta_estricta.tsv"""
import contextlib, io, os, sys
B = sys.argv[1]; src = open(os.path.join(B, "analisis/generar_textos.py"), encoding="utf-8").read().split("# --- literal")[0]


def cambia(a, b):
    global src
    assert src.count(a) == 1, a; src = src.replace(a, b)


cambia("ci=ci[:pos-1]+a+ci[pos-1+len(de):]", "ci=ci[:pos-1]+a+ci[pos-1+len(de):]; MARCA.setdefault((im,r),[]).append((pos,len(a)))")
cambia("se.append('=' if ok else 'm' if mu else 'x')", "se.append(('c' if any(p-1<=a<p-1+n_ for p,n_ in MARCA.get((im,r),[])) else '=') if ok else 'm' if mu else 'x')")
cambia("e[2 if falta or 'x' in g else 1 if 'm' in g else 0]+=1", "e[2 if falta or 'x' in g else 1 if 'c' in g else 0]+=1")
ns = {"MARCA": {}, "__name__": "cuenta"}
with contextlib.redirect_stdout(io.StringIO()): exec(src, ns)
EX = ns["EX"]; T = [sum(v[i] for v in EX.values()) for i in range(3)]; n = sum(T)
o = ["carta\tpalabras\tla_clave_la_da_entera\tcon_una_letra_corregida\tcon_letra_distinta_o_que_falta"] + [f"{k}\t{sum(v)}\t{v[0]}\t{v[1]}\t{v[2]}" for k, v in EX.items()]
o += [f"total\t{n}\t{T[0]}\t{T[1]}\t{T[2]}", f"# con las correcciones aceptadas: {T[0] + T[1]} de {n} ({100 * (T[0] + T[1]) / n:.1f} %); con esas palabras como huecos: {T[0]} de {n} ({100 * T[0] / n:.1f} %)"]
open(os.path.join(B, "resultados/cuenta_estricta.tsv"), "w", encoding="utf-8").write("\n".join(o) + "\n"); print("\n".join(o))
