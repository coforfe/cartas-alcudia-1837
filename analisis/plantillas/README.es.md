# El hombre del día después: las cartas en cifra del conde de la Alcudia, Viena, 1837

[English](README.md) · **Español**

> **Estado: las seis cartas se leen enteras.** La clave no es nuestra: la encontraron antes Brice Dudout y Viktor Kvant. Aquí se copian y se leen las hojas que faltaban. Falta que la lectura la revise una persona experta. [Aquí está la lectura](lectura_alcudia_1837.md).

**Ir a:** [Qué es nuestro y qué no](#qué-es-nuestro-y-qué-no) · [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dicen](#qué-dicen-las-cartas-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Lo siguiente](#lo-siguiente) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 29 de diciembre de 2026.*

En septiembre de 1837 don Carlos estaba a las puertas de Madrid. Su embajador en Viena, el conde de la Alcudia, necesitaba que Austria, Prusia y Rusia lo reconocieran como rey. En estas cartas cuenta, en cifra, por qué no lo hacían: Metternich le decía una cosa a él y otra al embajador de Francia.

> «Je ne suis pas le homme de la veille, je suis le homme du jour après.» («No soy el hombre de la víspera, soy el hombre del día después.»)
>
> *Metternich al embajador de Francia, según Alcudia. Carta 746, en cifra y en el francés del original.*

Las cartas están en el Archivo Histórico Nacional, DIVERSOS-COLECCIONES,161,N.1, y se ven en [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3735700) (61 imágenes). Las hemos leído en su visor. No reproducimos aquí las fotos.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos de 1837.

### Lo que sabemos

- **Se leen enteras** las cartas 728, 746, 747, 750, 751 y 752, y el triplicado de la 728: %%PALABRAS%% palabras en cifra. «Enteras» quiere decir que no queda ningún trozo sin leer. **En la cuenta estricta son 1.813 de 1.922 palabras (94,3 %):** las que la clave da letra por letra. Las otras 109 tienen alguna letra equivocada o que falta. Si tampoco se cuentan las 104 palabras en que corregimos una letra al volver a la foto, son 1.709 (88,9 %) ([cuenta por cartas](resultados/cuenta_estricta.tsv)). La cuenta la pidió Brice Dudout.
- **Metternich jugaba con dos barajas.** A Alcudia le habla de órdenes ya dadas para reconocer a don Carlos. Al embajador de Francia le dice que no basta con que entre en Madrid.
- **Rusia no se movía sin Austria,** según Alcudia. El zar no había recibido al marqués de Villafranca ni contestaba a las cartas autógrafas de don Carlos.
- **Luis Felipe temía por su trono.** La carta 751 resume una larga conversación suya: si don Carlos gana, él cae.
- **El que cifraba tenía un error en su tabla.** Siempre que a la «u» le toca la letra «m» de la clave, escribe «i» y no «h»: %%UM%% veces de %%UM%%.

### Lo que no sabemos

- **Si lo que cuenta es verdad.** Es la versión de Alcudia, y a veces de tercera mano.
- **Qué es «269».** Está en claro dentro de la cifra: «particularmente al fin de 269». Creemos que es el número de otro despacho suyo (inferido).
- **Unas pocas letras** que tapa el margen. Van entre llaves.

## Qué es nuestro y qué no

| Quién | Qué hizo | Cuándo |
|:---|:---|:---:|
| **Brice Dudout** | Encontró la clave de la 728, que anuncia la siguiente ([aviso 367](https://github.com/dbourdeau/cyphersolver/issues/367)) | 9-XI-2026 |
| **Viktor Kvant** (@Precatio) | Halló y publicó las dos claves; leyó las cartas 728 y 752 (con un hueco), la primera hoja de la 746 y siete renglones de la 750 ([aviso 1714](https://github.com/dbourdeau/cyphersolver/issues/1714)) | 10-XII-2026 |
| **Thomas J. Sablyar** | Copió las seis cartas y publicó ediciones provisionales, con lagunas ([avisos 2051](https://github.com/dbourdeau/cyphersolver/issues/2051) y [2249](https://github.com/dbourdeau/cyphersolver/issues/2249)) | 10 a 13-XII-2026 |
| **Este proyecto** | Otra copia de la cifra y la primera lectura seguida, sin lagunas, de las cartas 746 y 751; el hueco de la 752; el error fijo de la tabla | 29-XII-2026 |

**La lectura de Sablyar es anterior.** Hicimos la nuestra sin usarla y la comparamos al terminar. Su edición tenía ya el 98 % de las palabras de la carta 747, el 90 % de la 750, el 58 % de la 751 y el 57 % de la 746. En un sitio de la 747 acertaba y nosotros no: «y que se entenderría **y muy bien** con Su Magestad». Está corregido. No hemos encontrado ninguna lectura anterior completa de la 746 ni de la 751.

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribieron.** Al morir Fernando VII en 1833, su hermano don Carlos disputó el trono a su sobrina Isabel II. Fue la [primera guerra carlista](https://es.wikipedia.org/wiki/Primera_guerra_carlista). Francia e Inglaterra apoyaban a Isabel. Austria, Prusia y Rusia simpatizaban con don Carlos, pero sin reconocerlo.

**Qué pasaba esos días.** Los carlistas tomaron Segovia el 3 de agosto de 1837, y la [Expedición Real](https://es.wikipedia.org/wiki/Expedici%C3%B3n_Real), con don Carlos al frente, llegó ante Madrid el 12 de septiembre. No la atacó y se retiró. Alcudia escribe entre el 2 y el 15 de septiembre, cuando en Viena todavía parecía posible que ganara.

**Quién es quién**

- *Escribe:* **[Antonio de Saavedra, conde de la Alcudia](https://es.wikipedia.org/wiki/Antonio_de_Saavedra_y_Jofr%C3%A9)**, embajador de don Carlos en Viena desde 1834; antes, ministro de Estado de Fernando VII.
- *Reciben:* **Wenceslao María de Sierra** (mayo) y **[José Arias Teijeiro](https://es.wikipedia.org/wiki/Jos%C3%A9_Arias_Teijeiro)** (septiembre), encargados de la Secretaría de Estado de don Carlos.
- *En Viena:* el **[príncipe de Metternich](https://es.wikipedia.org/wiki/Klemens_von_Metternich)**, canciller de Austria; **[Tatistschef](https://es.wikipedia.org/wiki/Dmitri_Pavlovich_Tatischeff)**, embajador de Rusia; y el **[duque de Blacas](https://en.wikipedia.org/wiki/Pierre_Louis_Jean_Casimir_de_Blacas)**, francés en el exilio, que adelantaba dinero.
- *En París:* **[Luis Felipe](https://es.wikipedia.org/wiki/Luis_Felipe_I_de_Francia)**, rey de los franceses; **[Molé](https://es.wikipedia.org/wiki/Louis-Mathieu_Mol%C3%A9)**, jefe de su gobierno; **[Thiers](https://es.wikipedia.org/wiki/Adolphe_Thiers)**, que lo había sido y era partidario de intervenir en España; y **[Campuzano](https://es.wikipedia.org/wiki/Joaqu%C3%ADn_Francisco_Campuzano)**, representante de Isabel II.
- *En Madrid:* **[Bardaxi](https://es.wikipedia.org/wiki/Eusebio_Bardaj%C3%AD_Azara)**, jefe del gobierno desde agosto; y la «Reyna viuda», **[María Cristina](https://es.wikipedia.org/wiki/Mar%C3%ADa_Cristina_de_Borb%C3%B3n-Dos_Sicilias)**.
- *Otros enviados de don Carlos:* el **[marqués de Villafranca](https://es.wikipedia.org/wiki/Pedro_de_Alc%C3%A1ntara_%C3%81lvarez_de_Toledo_y_Palafox)**, en San Petersburgo; el **marqués de Monasterio** (o Monesterio), camino de Berlín; y **[Pedro Labrador](https://es.wikipedia.org/wiki/Pedro_G%C3%B3mez_Labrador)**, en París.

**Palabras de la época.** «Estatutista» era el partidario del [Estatuto Real de 1834](https://es.wikipedia.org/wiki/Estatuto_Real_de_1834). El «partido de La Granja» son los que apoyaron el [motín de 1836](https://es.wikipedia.org/wiki/Mot%C3%ADn_de_La_Granja_de_San_Ildefonso) a favor de la Constitución de 1812. «Un representativo» es un gobierno representativo.

*Cada nombre lleva a su biografía, casi siempre en Wikipedia. Los nombres sin enlace son de personas de las que no hemos encontrado una segura.*

<!-- /contexto -->

## Qué dicen las cartas, en español y en inglés

Se conserva la ortografía del original («egemplo», «dige», «prehevision»); la puntuación, las tildes, las mayúsculas y las comillas son nuestras. El número entre corchetes es la imagen de PARES. `{x}` es una letra que tapa el margen; `[x]`, una que falta en el original. Lectura de un modelo de Claude, sin revisión experta.

<!-- cartas -->
<!-- /cartas -->

Con las dudas y las notas: [lectura en español](lectura_alcudia_1837.md) · [en inglés](lectura_alcudia_1837.en.md).

<!-- clave -->
## La clave y el sistema de cifrado

**Qué sistema es.** Una cifra de **Vigenère**: un abecedario que se corre un número distinto de casillas en cada letra, según una palabra secreta que se repite. No hay sílabas ni palabras con signo propio, y no se separan las palabras.

**El abecedario** tiene 25 letras, sin w ni ñ: `abcdefghijklmnopqrstuvxyz`.

**Las claves** son dos palabras:

| Clave | Cartas | Casillas que corre cada letra |
|:---:|:---:|:---:|
| **BABILONICO** | 728 y su triplicado, 29 de mayo | 1 · 0 · 1 · 8 · 11 · 14 · 13 · 8 · 2 · 14 |
| **AMABILISIMO** | 746, 747, 750, 751 y 752, septiembre | 0 · 12 · 0 · 1 · 8 · 11 · 8 · 18 · 8 · 12 · 14 |

**La segunda la anuncia la primera carta:** «La palabra que me propongo en lo succesivo usar para clave de la cifra es AMABILISIMO».

**Cómo se lee.** Se escribe la clave debajo de la cifra, sin interrumpirla al cambiar de renglón, y se resta. Así empieza la 728:

| Cifra | f | s | q | m | d | d | r | v | d | g | f | v | f |
|:---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Clave** | b | a | b | i | l | o | n | i | c | o | b | a | b |
| **Texto** | **e** | **s** | **p** | **e** | **r** | **o** | **e** | **n** | **b** | **r** | **e** | **v** | **e** |

**Las filas de la tabla.** Cada fila es una letra de la clave; se busca en ella la letra cifrada, y arriba está la del texto.

```text
texto  a b c d e f g h i j k l m n o p q r s t u v x y z
%%FILAS%%
```

**El error fijo del que cifraba.** En la fila «m» a la «u» le corresponde «h». En estas cartas sale siempre «i», que es la de la «v»: %%UM%% veces de %%UM%%, y ninguna «h». En las demás filas la «u» está bien. Parece que en esa fila de su tabla la «u» y la «v» compartían casilla (inferido). Sabiéndolo, muchas palabras que parecían erratas dejan de serlo.

**Cuánta seguridad hay.** Las dos claves leen todas las hojas sin cambiar nada. En nuestra copia, el %%PCT%% de las letras es la que pide la clave; el resto son descuidos del que cifraba o letras que no vemos bien.

<!-- /clave -->

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

### Primera lectura completa · 29 de diciembre de 2026

**En una frase:** con las claves ya conocidas, las cartas de septiembre se leen seguidas de principio a fin.

- **Se copiaron las 28 imágenes** que faltaban en Cyphersolver, desde el visor.
- **Se compararon con la copia de Sablyar,** hecha antes y por separado: %%SABPCT%% de letras iguales. Casi todas las diferencias son entre letras parecidas (g/q, c/e, n/u). Donde las dos copias coinciden en una letra que no es la de la clave, el descuido es del original: pasa %%SABERR%% veces.
- **Cuatro sitios cambiaron** después de compararla y de volver a la foto ([con sus motivos](transcripcion/cambios_v3.tsv)).
%%LECTOR2%%

**Lo que no se puede afirmar.** Que seamos los primeros en leerlas. Sus destinatarios tenían la clave, y Sablyar había publicado ya buena parte del texto.

## Todas las pruebas, en orden

| N.º | Pregunta | Resultado |
|:---:|:---|:---|
| 1 | ¿Da castellano la clave en nuestra primera copia, sin corregir nada? | **Sí.** AMABILISIMO, −2,79; la mejor de 200 claves con las mismas letras en otro orden, −3,74; el *Quijote*, −2,18. BABILONICO, −2,57; la mejor de 1.000, −3,39 |
| 2 | ¿Coincide nuestra copia con la de Sablyar? | %%SABPCT%% de las letras |
%%PRUEBA3%%

La nota mide cuánto se parecen las secuencias de letras a las del castellano del *Quijote*: cuanto más cerca de 0, más castellano. No se puede comparar con la de los otros proyectos. Ninguna de estas pruebas llevaba una predicción sellada.

## Lo siguiente

1. Que una persona experta en la época revise la lectura.
2. Leer las cartas en claro del mismo expediente (726, 727, 744 y 745).
3. Buscar el despacho 269.

## Límites

- **Las correcciones se miraron sabiendo qué letra se esperaba.** Fueron %%NCORR%%, y cada una lleva su motivo. Antes de ellas acertaba el 96,6 % de las letras.
- La fila «m» con «i» se vio después de leer; no se había previsto.
- Las fotos se han visto solo en la pantalla del visor.

## Dónde leer los resultados

| Archivo | Contenido |
|:---|:---|
| [`lectura_alcudia_1837.md`](lectura_alcudia_1837.md) | **Lectura** seguida, con dudas y notas |
| [`lectura_alcudia_1837.en.md`](lectura_alcudia_1837.en.md) | La misma lectura, en inglés |
| [`informe_alcudia_1837.md`](informe_alcudia_1837.md) | Registro de trabajo: pasos, pruebas y decisiones |
| [`transcripcion/`](transcripcion) | La cifra copiada (`imgNN.txt`), las correcciones y la lectura renglón a renglón |
| [`resultados/literal.txt`](resultados/literal.txt) | Cifra y texto que da la clave, línea a línea |
| [`resultados/`](resultados) | Lo que dan los programas |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origen de las fotos y de los textos de comparación |

## Cómo reproducirlo

Hace falta Python 3.11, sin nada más.

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/comparar.py . transcripcion/lectura_v3.txt transcripcion/correcciones.tsv
python3 -I analisis/generar_textos.py .
python3 -I analisis/control.py . RUTA_AL_QUIJOTE.txt
```

La primera orden compara huellas; la segunda coteja la copia con la lectura, letra a letra; la tercera rehace la página y las lecturas; la cuarta repite la prueba 1 (necesita el *Quijote* de [Project Gutenberg](https://www.gutenberg.org/ebooks/2000)). La copia de la cifra la hizo un modelo mirando las imágenes, así que no se repite con un programa.

## Créditos

- Cartas: Archivo Histórico Nacional, DIVERSOS-COLECCIONES,161,N.1, en [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3735700).
- Claves: Brice Dudout y Viktor Kvant. Primera copia y ediciones provisionales de las seis cartas: Thomas J. Sablyar ([fleetfoundation.com](https://fleetfoundation.com/category/cryptology/alcudia-carlist/)).
- El caso está en Cyphersolver ([`alcudia1837`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/alcudia1837), [entrada 2425](https://cyphersolver.com/solve/2425.html)).

Los análisis se escribieron y ejecutaron con ayuda de Claude (Anthropic) como asistente de programación.

Es un proyecto hermano de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).

## Licencia

- **Código** (`analisis/`): [MIT](LICENSE).
- **Informes, textos y resultados:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
