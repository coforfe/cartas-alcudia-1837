# Informe: las cartas en cifra del conde de la Alcudia, 1837

Registro de trabajo. La lectura está en [`lectura_alcudia_1837.md`](lectura_alcudia_1837.md) y el resumen, en [`README.es.md`](README.es.md).

## De qué se partía

- El caso estaba abierto en Cyphersolver ([`alcudia1837`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/alcudia1837)). Las dos claves eran conocidas: BABILONICO (Brice Dudout y Viktor Kvant) y AMABILISIMO (anunciada en la carta 728 y publicada por Kvant).
- Kvant había leído las imágenes 12, 13, 21, 60 y los siete primeros renglones de la 47. Quedaban por copiar las demás, y pedía un segundo lector para 49 palabras que tuvo que enmendar.
- Thomas J. Sablyar había publicado ediciones provisionales de las seis cartas, con lagunas. Supimos de ellas antes de empezar; no se abrieron sus textos hasta tener la lectura nuestra terminada.

## Cómo se hizo

1. **Copia.** Se copiaron las 28 imágenes que faltaban, letra a letra, en el visor de PARES: 22 a 32, 34 a 36, 42 y 43, 47 (renglones 6 a 18), 48 y 49 a 58. Esa copia está en `transcripcion/imgNN.txt` y no se ha corregido nunca.
2. **Clave.** Se aplicó la clave sin cambiar letras (`analisis/leer.py`). La clave sigue de un renglón a otro; un programa busca en qué letra empieza cada tramo.
3. **Vuelta a la foto.** Donde la copia no daba lo que pedía la clave, se volvió a mirar la foto. Si la foto admitía la letra pedida, se anotó en `transcripcion/correcciones.tsv` con su motivo. Si no, se dejó como descuido del original.
4. **Cotejo con lo ajeno.** Con la lectura ya hecha, se comparó con la copia y el texto de Sablyar y con los de Kvant. De ahí salieron cuatro cambios (`transcripcion/cambios_v3.tsv`): uno por la lectura de Sablyar, otro por la de Kvant y dos al volver a mirar la foto.
5. **Segundo lector.** Otro lector (un modelo de Claude que no vio ninguna lectura, ni la clave) copió ocho hojas. Tres eran de control, elegidas por sorteo (semilla 20280051).

## Pruebas

Ninguna llevaba predicción sellada. Las tres se podían haber perdido.

### Prueba 1 · ¿Da castellano la clave en la primera copia? (2026-12-29)

- **Programa:** `analisis/control.py`, semilla 20280052. **Resultado:** `resultados/control.txt`.
- **Qué la refutaría:** que alguna clave con las mismas letras en otro orden diera una nota parecida.
- **Resultado:** AMABILISIMO, −2,785 en 7.755 letras; la mejor de 200 barajadas, −3,741. BABILONICO, −2,568 en 346 letras; la mejor de 1.000, −3,394. El *Quijote*, en trozos de 300 letras, −2,181. **Pasa.**
- **Límite:** la clave ya se conocía. La prueba solo dice que nuestra copia, sin tocar, la confirma.

### Prueba 2 · ¿Coincide nuestra copia con la de Sablyar? (2026-12-29)

- **Programa:** `analisis/cotejo_sablyar.py`, que lee sus páginas sin guardarlas. **Resultado:** `resultados/cotejo_sablyar.txt`.
- **Resultado:** 6.942 letras iguales de 8.020 (86,6 %). Donde difieren, la nuestra da la letra pedida por la clave 1.050 veces y la suya, 7. En 121 letras las dos copias coinciden y no son la que pide la clave: son descuidos del original. Confusiones más frecuentes: g/q, c/e, n/u, m/n y h/k.
- **Límite:** nuestra copia revisada se corrigió mirando qué letra pedía la clave; por eso acierta más donde difieren. Con la primera copia, sin corregir, coinciden en el 85,3 %.

### Prueba 3 · ¿Copia lo mismo un segundo lector, a ciegas? (2026-12-29)

- **Programas:** `analisis/cotejo_segundo_lector.py` y `analisis/cotejo_cambios_kvant.py`. **Resultado:** `resultados/cotejo_segundo_lector.txt`. Su copia y sus dudas, en `transcripcion/segundo_lector/`.
- **Control:** en las imágenes 30, 36 y 49, sorteadas, coincide con nuestra primera copia en 806 letras de 829 (97,2 %).
- **Con la copia de Kvant** (imágenes 12, 13, 21, 47 renglones 1 a 7, y 60): 1.070 de 1.092 (98,0 %).
- **Las 49 palabras pendientes.** Kvant había cambiado 64 letras al volver a mirar las fotos conociendo ya el texto; por eso Cyphersolver esperaba a otro lector. El segundo lector copió la letra nueva en 56 y la antigua en 8. Quedan confirmadas 41 palabras. Las otras 8 son «palabra», «propongo», «Gobierno», «Magestad», «comunicado», «con», «marqués» y «Emperador».
- **Vuelta a la foto en esas ocho letras.** En cuatro la foto da la razón al segundo lector: hay una «i» con su punto en «palabra» y en «marqués», y una «p» clara en «Gobierno» y en «Magestad». Serían descuidos del que cifraba. En las otras cuatro (o/v, r/v, n/u) no se puede decidir en la pantalla. Las miramos sabiendo qué letra se esperaba.
- **Las 13 palabras que Kvant daba como erratas y su hueco.** Con la copia del segundo lector:

| Palabra | Qué pasa |
|:---|:---|
| suponiendo, su | Error fijo de la fila «m» |
| sucesivo | El original dice «succesivo», sin errata |
| Monasterio | El original dice «Monesterio» |
| propia + hueco | «propias del»; falta «manos» |
| Magestad, la cual | «Magestad cual»; falta el artículo |
| Berlín, limito | Salen exactas |
| no pudi[endo] | Es «me pedía», con una letra equivocada |
| generoso, después, los | Falta una letra en el original |

- **Límite:** el segundo lector también es un modelo de Claude. No vio ninguna lectura, pero puede compartir manías con el primero.

## Decisiones

- **El error fijo de la fila «m» no se corrige en la copia.** La «u» sale siempre «i». Se lee «u» y se cuenta aparte.
- **La ortografía del original se conserva.** Las palabras cortadas, las letras dobladas y las que faltan se señalan en la lectura.
- **Las hojas que leyó Kvant** se dan aquí para que las cartas estén enteras. La lectura es suya; nosotros la hemos contrastado con la copia del segundo lector.
- **No se copian los textos de Sablyar.** Solo se citan cifras de comparación, y la palabra que corregimos gracias a su lectura.

## Lo que no se ha hecho

- No se han leído las cartas en claro del expediente (726, 727, 744 y 745), que pueden aclarar qué es «269».
- No se ha identificado con seguridad al marqués de Monasterio o Monesterio ni a Wenceslao María de Sierra.
- No se han descargado las fotos. Todo se ha leído en la pantalla del visor.
