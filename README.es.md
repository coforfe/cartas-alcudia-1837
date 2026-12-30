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

- **Se leen enteras** las cartas 728, 746, 747, 750, 751 y 752, y el triplicado de la 728: 2.012 palabras en cifra. «Enteras» quiere decir que no queda ningún trozo sin leer. **En la cuenta estricta son 1.813 de 1.922 palabras (94,3 %):** las que la clave da letra por letra. Las otras 109 tienen alguna letra equivocada o que falta. Si tampoco se cuentan las 104 palabras en que corregimos una letra al volver a la foto, son 1.709 (88,9 %) ([cuenta por cartas](resultados/cuenta_estricta.tsv)). La cuenta la pidió Brice Dudout.
- **Metternich jugaba con dos barajas.** A Alcudia le habla de órdenes ya dadas para reconocer a don Carlos. Al embajador de Francia le dice que no basta con que entre en Madrid.
- **Rusia no se movía sin Austria,** según Alcudia. El zar no había recibido al marqués de Villafranca ni contestaba a las cartas autógrafas de don Carlos.
- **Luis Felipe temía por su trono.** La carta 751 resume una larga conversación suya: si don Carlos gana, él cae.
- **El que cifraba tenía un error en su tabla.** Siempre que a la «u» le toca la letra «m» de la clave, escribe «i» y no «h»: 59 veces de 59.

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
*Cada carta se abre al pulsar. En cursiva, lo que va en castellano corriente en el original.*

<details><summary><b>Carta 728 · 29-V-1837 · La próxima clave</b></summary>

*A Wenceslao María de Sierra. Imágenes 11-13. 78 palabras en cifra.*

| Español (original) | Inglés |
|:---|:---|
| _[11] Muy Señor mío: Ruego a Vuestra Señoría tenga la bondad de ser el intérprete cerca del Rey nuestro Señor de los sentimientos de mi más sincero y respetuoso reconocimiento hacia Su Magestad por la bondosa generosidad propia de su magnánimo corazón y nueva marca para mí del favor que se digna dispensarme, de que se ha servido Vuestra Señoría darme conocimiento por su despacho de 11 del actual desde el Real de Estella, en contestación a mi n.º 707._ | _[11] My dear Sir: I beg Your Lordship to be so kind as to convey to the King our Lord my most sincere and respectful gratitude to His Majesty for the kind generosity of his magnanimous heart, a new mark to me of the favour he deigns to show me, of which Your Lordship has been pleased to inform me in your dispatch of the 11th of this month from the Royal headquarters at Estella, in answer to my No. 707._ |
| [12] Espero en breve al generosísimo Duque de Blacas, y tan luego como llegue, al realizar una de las partes que contiene el expresado oficio de Usía, cumpliré a la verbal y dándole conocimiento de ello, que de expresa orden de Su Magestad se sirve Usía prevenirme; lo cual, estoy seguro, conociendo su carácter ge[n]eroso y sus principios, le será en extremo lisongero. La palabra que me propongo en lo succesivo usar | [12] I expect the most generous Duke of Blacas shortly, and as soon as he arrives, on carrying out one of the parts contained in Your Lordship's said dispatch, I shall comply by word of mouth, informing him of it, as by express order of His Majesty Your Lordship is pleased to instruct me; which, I am sure, knowing his generous character and his principles, will be extremely flattering to him. The word I propose to use from now on |
| [13] para clave de la cifra es AMABILISIMO. _Dios guarde a Vuestra Señoría muchos años. Viena, 29 de mayo de 1837._ | [13] as the key of the cipher is AMABILISIMO. _God keep Your Lordship many years. Vienna, 29 May 1837._ |

</details>

<details><summary><b>Carta 746 · 2-IX-1837 · Metternich dice dos cosas; Rusia espera a Austria</b></summary>

*A José Arias Teijeiro. Imágenes 21-33. 750 palabras en cifra.*

| Español (original) | Inglés |
|:---|:---|
| _Muy Señor mío:_ | _My dear Sir:_ |
| [21] En repetidos de mis despachos tengo dado parte al Gobierno de Su Magestad, des[p]ués de la reunión de soberanos el año treinta y cinco en Toeplitz y Praga, que, acordada allí definitivamente la época y caso para el reconocimiento ostensible del Rey nuestro Señor, se habían comunicado las órdenes correspondientes a las embajadas de Austria, Prusia y Rusia en París para que, | [21] In several of my dispatches I have informed His Majesty's Government, since the meeting of sovereigns at Toeplitz and Prague in the year thirty-five, that, the time and the occasion for the open recognition of the King our Lord having been finally agreed there, the corresponding orders had been sent to the embassies of Austria, Prussia and Russia in Paris so that, |
| [22] llegadas aquellas circunstancias, estubiesen prontos a dar aviso simultáneo a Luis Felipe del paso que se proponían dar las potencias. Esto mismo me lo volvió a repetir el Príncipe de Metternich al llegar la noticia de la ocupación de Segovia por las tropas reales. Sin embargo, acabo de saber positivamente que en una larga conferencia que ha tenido con el Embajador de Francia sobre reconocimiento l | [22] once those circumstances came about, they should be ready to give Louis Philippe simultaneous notice of the step the powers intended to take. Prince Metternich repeated this very thing to me when the news came that the royal troops had occupied Segovia. However, I have just learned for certain that in a long conference he has had with the Ambassador of France about recognition |
| [23]e ha dicho: «je ne suis pas le homme de la veille, je suis le homme du jour après; il ne me suffit pas qui il entre a Madrid, il faut qui il se consolide». Difícil es estar en lo cierto sobre dos proposiciones tan opuestas. El secreto que he prometido y la conveniencia, considerando perjudicial a los intereses de Su Magestad romper abiertamente, me obligan a no reconvenir cual mis sentimientos y carácter me impelen al Príncipe; | [23] he told him: "I am not the man of the day before, I am the man of the day after; it is not enough for me that he enters Madrid, he must consolidate his position." It is hard to be sure of the truth between two such opposite statements. The secrecy I have promised and expediency, since I consider an open break harmful to His Majesty's interests, oblige me not to reproach the Prince as my feelings and character urge me to; |
| [24] aunque me propongo n{o} perder ocasión indirecta que se me presente para hacerle sentir {l}a mala fe que sus espresiones al Embajador de Francia arguien contra lo que me tiene dicho; si bien, atendidas las grandes confianzas q{u}e siempre me ha dispensado, manifestádome la línea de conducta que en sus escritos co{n} Luis Felipe había observado, debo suponer las espresiones con su Embajador conforme | [24] though I intend to lose no indirect occasion that offers to make him feel the bad faith which his words to the Ambassador of France imply against what he has told me. Even so, given the great confidence he has always shown me, making known to me the line of conduct he had followed in his writings to Louis Philippe, I must suppose his words to the Ambassador to agree |
| [25]s con aquella; pero el no habérmelas él mismo manifestado como en otras ocasiones, me hacen temer las dixera de buena fe por estar en sus principios de no comprometerse y hacer lo menos posible. El mismo Príncipe me dijo: «ya sabrá usted que Villafranca no ha sido recibido en Rusia por el Emperador, que le han dicho bellas y gordas frases como siempre, pero nada de hacer». Mi contestación fue que la Rusia si | [25] with it; but the fact that he did not tell me of them himself, as on other occasions, makes me fear that he spoke them in good faith, since it is among his principles not to commit himself and to do as little as possible. The Prince himself said to me: "You will already know that Villafranca has not been received in Russia by the Emperor; they have told him fine fat phrases, as always, but nothing of doing anything." My answer was that Russia had |
| [26]empre se había declarado como subalterna en la cuestión española y solo dispuesta a seguir el egemplo del Austria, como más vecina e interesada en la cuestión, siempre y cuando la de ésta fuese franca, ostensible y en público; sin que no obstante su voluntad y sentimientos particulares la inclinasen a obrar con otra energía y extensión. Al dicho del Príncip | [26] always declared herself subordinate in the Spanish question and only ready to follow the example of Austria, as the nearer and more interested in the matter, so long as Austria's action was frank, open and public; without, for all that, her own will and private feelings inclining her to act with other energy and breadth. To what the Prince said |
| [27]e añadiré que el Marqués de Villafranca en sus comunicaciones particulares no solo se queja de no haber sido recibido por el Emperador, sino que tiene motivos para creer que su presencia incomode allí por las reclamaciones que puedan hacer la Ynglaterra y la Francia. Esto dará una prueba al Gobierno de Su Magestad de lo que hay que esperar de las potencias, | [27] I shall add that the Marquis of Villafranca, in his private letters, not only complains of not having been received by the Emperor, but has reason to believe that his presence there is awkward because of the protests that England and France may make. This will give His Majesty's Government a proof of what is to be expected of the powers, |
| [28] y particularmente de la Rusia, en que tanta confianza se ponía por los asertos de don Pedro Labrador, haciendo ver que la nueva gestión que se ha puesto por obra para el reconocimiento de Su Magestad, sin adelantar en nada aquel acto de justicia, solo le ha procurado el nuevo desaire de que sus representantes no hayan sido considerados cual por todo | [28] and particularly of Russia, in which so much trust was placed on the assertions of Don Pedro Labrador, showing that the new approach made to obtain His Majesty's recognition, without advancing that act of justice in the least, has only earned him the new slight that his representatives have not been treated as in every way |
| [29]s títulos debieran, y que las nuevas cartas autógrafas de Su Magestad queden sin contestación como tantas otras. A todo esto debo añadir, para que el Gobierno de Su Magestad pueda completamente rectificar su idea sobre la Rusia, que en una conversación muy reciente que he tenido con Tatistschef, éste me ha manifestado haber oído de boca de su amo | [29] they should have been, and that His Majesty's new autograph letters remain unanswered like so many others. To all this I must add, so that His Majesty's Government may completely correct its idea of Russia, that in a very recent conversation with Tatishchev he told me he had heard from his master's own lips |
| [30] que cuando las cuestiones de Turquía él expuso su egército, su marina, y ga{s}tó cinquenta mill{o}nes, sin pedir un cuarto a nadie porque le tocaba de cerca; que si nuestra causa sucumbe, la Lombardía y toda la Italia es perdida; que en esta cuestión interesa al Austria, que de consiguiente es a ella a seguir su ege | [30] that in the Turkish questions he had risked his army and his navy and spent fifty millions, without asking anyone for a penny, because it touched him closely; that if our cause succumbs, Lombardy and all Italy are lost; that in this question it is Austria that is concerned, and so it is for her to follow his example. |
| [31]mplo. A esto le contesté que, si la revolución de Italia y de la Hungría era una consecuencia de haberse aquélla establecido en España, el reino de Polonia no dejaría de seguir el egemplo de la Italia y de la Hungría; a que se encogió de hombros. Pero la manifestación de Tatistschef provará al Gobierno de Su Magestad lo que tantas veces | [31] To this I answered that, if the revolution in Italy and Hungary was a consequence of revolution having taken hold in Spain, the kingdom of Poland would not fail to follow the example of Italy and Hungary; at which he shrugged his shoulders. But Tatishchev's statement will prove to His Majesty's Government what I have said so many times, |
| [32] tengo dicho, y particularmente al fin de 269, de la política de la Rusia en la cuestión española con respecto a sus aliados. De todo esto he dado conocimiento al Marqués de Monasterio, para que pueda servirle de norma en la negociación de que está privativamente encargado. _Y rogando a Vuestra Señoría se sirva elevarlo todo al co_ | [32] and particularly at the end of 269, about Russia's policy in the Spanish question with regard to her allies. Of all this I have informed the Marquis of Monasterio, so that it may serve him as a rule in the negotiation with which he alone is charged. _And begging Your Lordship to be pleased to bring it all_ |
| _[33]nocimiento del Rey nuestro Señor, le incluyo al mismo tiempo la adjunta del Señor Marqués de Villafranca. Viena, 2 de septiembre de 1837._ | _[33] to the knowledge of the King our Lord, I enclose at the same time the attached letter from the Marquis of Villafranca. Vienna, 2 September 1837._ |

</details>

<details><summary><b>Carta 747 · 5-IX-1837 · París parece cambiar de opinión</b></summary>

*A José Arias Teijeiro. Imágenes 34-37. 171 palabras en cifra.*

| Español (original) | Inglés |
|:---|:---|
| _Muy Señor mío:_ | _My dear Sir:_ |
| [34] Anoche me leyó el Príncipe de Metternich varios despachos de París acabados de llegar por extraordinario. De ello resulta que no solo Luis Felipe, que siempre había dudado del triunfo del Rey nuestro Señor y decía no veía el término de la guerra civil de España, confiese su error y participa de nuestro convencimiento; sino, lo que es más, tod | [34] Last night Prince Metternich read me several dispatches from Paris that had just arrived by special courier. From them it appears that not only does Louis Philippe, who had always doubted the triumph of the King our Lord and said he saw no end to the civil war in Spain, confess his error and share our conviction, but, what is more, so does his whole |
| [35]o su ministerio, y en particular Molé. Dicen la experiencia les ha hecho ver que en España un representativo es imposible, ni moderado ni exaltado, y que solo el Rey, bajo un régimen absoluto, es el que puede restablecer el orden y cicatrizar las profundas llagas que sufre la España; que ellos, el Gobierno francés, estaban convenc | [35] ministry, and Molé in particular. They say experience has made them see that in Spain a representative government is impossible, whether moderate or radical, and that only the King, under an absolute regime, can restore order and heal the deep wounds from which Spain suffers; that they, the French Government, were convinced |
| [36]idos de esta verdad y que se entenderría y muy bien con Su Magestad. Mi contestación fue lacónica, reducida a que se avenían muy mal esas convicciones y esas esperanzas con que la bandera y la escarapela tricolor paseasen las calles de Madrid en unión con las de la usurpación revolucionaria que ellos mismos consideraban imposible. | [36] of this truth and that it would come to an understanding, and a very good one, with His Majesty. My answer was laconic: only that those convictions and those hopes agreed very badly with the tricolour flag and cockade parading through the streets of Madrid together with those of the revolutionary usurpation which they themselves considered impossible. |
| _[37] Pido a Vuestra Señoría se sirva dar cuenta de lo expuesto al Rey nuestro Señor. Viena, 5 de septiembre de 1837._ | _[37] I ask Your Lordship to be pleased to report this to the King our Lord. Vienna, 5 September 1837._ |

</details>

<details><summary><b>Carta 750 · 14-IX-1837 · Dinero para la familia real</b></summary>

*A José Arias Teijeiro. Imágenes 47-48. 110 palabras en cifra.*

| Español (original) | Inglés |
|:---|:---|
| _Muy Señor mío:_ | _My dear Sir:_ |
| [47] Don Ambrosio de Plazaola me escribió con fecha de tres de éste se hallaba syn fondos ningunos para atender a las urgencias de la familia Real, y me pedía con urgencia le procurase siete mil florines e{n} buena moneda de Austria, o sean setenta mil reales, que mandé en el acto de recibir su carta; y de cuya suma, habiéndome remitido el recibo correspondiente a mi favor, lo he endosado y entregado, como en otra | [47] Don Ambrosio de Plazaola wrote to me, on the third of this month, that he was without any funds at all to meet the urgent needs of the Royal Family, and he urgently asked me to obtain for him seven thousand florins in good Austrian coin, that is, seventy thousand reales, which I sent the moment I received his letter; and, the corresponding receipt for that sum having been sent to me in my name, I have endorsed it and handed it over, as on other |
| [48]s ocasiones semejantes, al generosísimo Duque de Blacas, que es quien, como en aquellas, ha proporcionado graciosamente estos fondos; y para que esta nueba marca de la generosa adhesión e interés del Duque no quede ignorada, _ruego a Vuestra Señoría se sirva elevar lo expuesto al soberano conocimiento del Rey nuestro Señor. Viena, 14 de septiembre de 1837._ | [48] such occasions, to the most generous Duke of Blacas, who, as on those, is the one who has freely provided these funds; and so that this new mark of the Duke's generous attachment and interest should not remain unknown, _I beg Your Lordship to be pleased to bring this to the sovereign knowledge of the King our Lord. Vienna, 14 September 1837._ |

</details>

<details><summary><b>Carta 751 · 14-IX-1837 · Luis Felipe teme por su trono; el enviado Campuzano se confiesa</b></summary>

*A José Arias Teijeiro. Imágenes 49-58. 747 palabras en cifra.*

| Español (original) | Inglés |
|:---|:---|
| _Muy Señor mío:_ | _My dear Sir:_ |
| [49] Un correo de gabinete llegado ayer de París ha traído despachos y comunicaciones en extremo interesantes, de que me ha dado conocimiento el Príncipe. El principal es una larga conversación de Luis Felipe, toda sobre los asuntos de España. En ella ha repetido con expresiones las más amargas lo difícil y crítico de su posición, suplicando no se la agrabe más; que la Franci | [49] A cabinet courier who arrived yesterday from Paris has brought extremely interesting dispatches and communications, of which the Prince has informed me. The main one is a long conversation of Louis Philippe's, all of it on the affairs of Spain. In it he has repeated, in the bitterest terms, how difficult and critical his position is, begging that it should not be made worse; that France |
| [50]a y la Europa, a la vista de los horrores que se cometen en España, deben ver ahora el fruto de sus sacrificios de haber admitido la corona, sin el cual la Francia y la Europa se verían sumidas en los mismos horrores. Éste es el fuerte principal de Luis Felipe, que, devorado por los remordimientos de su conciencia, quiere hacerse ilusión y alucinar a los demás: ha hecho un sacrificio en subir al trono franc | [50] and Europe, in view of the horrors being committed in Spain, must now see the fruit of his sacrifices in having accepted the crown, without which France and Europe would find themselves plunged into the same horrors. This is Louis Philippe's strong point: devoured by the remorse of his conscience, he wants to deceive himself and dazzle the rest: he has made a sacrifice in ascending the French throne, |
| [51]és, que nadie ignora ha sido siempre la mira de su familia, y el modo infame con que él lo ha obtenido. Asegura Luis Felipe se ve combatido por todos: unos le reconvienen diciendo ser responsable de la sangre que se vierte en España por no haber intervenido; otros le amenazan y quieren forzar a que intervenga; otros le hacen ver que el día que el Rey nuestro Señor suba a su trono caerá él del suyo, que no le queda otro que le pueda sal | [51] which, as everyone knows, has always been his family's aim, and so is the infamous way in which he obtained it. Louis Philippe declares that he is attacked by all: some reproach him, saying he is responsible for the blood being shed in Spain because he has not intervened; others threaten him and want to force him to intervene; others make him see that the day the King our Lord ascends his throne he will fall from his own, and that nothing else is left that can save him |
| [52]var que su ministro Thiers y su sistema; que unos le dicen que Metternich le seduce y engaña; que otros suponen que él engaña a Metternich; que él ve los adelantos del Rey, pero que cree no pueda establecer su gobierno de un modo estable y duradero, porque ve demasiado entronizadas la anarquía y espíritu republicano; que lo que pasa en España es la copia del segundo sistema americano, que allí el primero fue bueno, el de los Estados | [52] but his minister Thiers and his system; that some tell him that Metternich seduces and deceives him; that others suppose that he deceives Metternich; that he sees the King's progress, but believes he cannot establish his government in a stable and lasting way, because he sees anarchy and the republican spirit too firmly enthroned; that what is happening in Spain is a copy of the second American system: there the first was good, that of the United States, |
| [53] Unidos, el segundo pésimo e inextinguible, el de nuestras colonias; pero que él está resuelto a continuar en su sistema de no mezclarse en nada en los asuntos de España, que harto siente la parte que por su posición ha tenido que tomar; que Thiers y su sistema son imposibles, y que él perezerá mil veces antes que un tal hombre vuelva a los negocios; que nunca ha dudado de la prudencia del Príncipe, y que sus manifestaciones de espera (esto sin d | [53] the second dreadful and inextinguishable, that of our colonies; but that he is resolved to continue in his system of not meddling at all in the affairs of Spain, for he deeply regrets the part that his position has obliged him to take; that Thiers and his system are impossible, and that he will perish a thousand times before such a man returns to office; that he has never doubted the Prince's prudence, and that his statements about waiting (this no doubt |
| [54]uda alude a lo que dige para obrar) le tranquil{i}zaban hasta cierto p{u}nto; porque un recono{c}imiento en el día de Su M{a}gestad no influiría n{a}{d}a en la esencia de su triunfo, y complicaría {i}nfinito la posición d{e} Luis Felipe, por lo que {h}ablarían los periódicos, la oposición y {e}xigencias de la Yn{g}{l}aterra, que contra su voluntad, su convicci{ó}n y sus intereses podría{n} obligarle a variar su sistema. El Príncipe, en su {ú}ltima expedición a Lu{i}s Felipe, que he vis{t}{o} | [54] alludes to what I said about acting) reassured him up to a point; because a recognition of His Majesty at present would have no influence at all on the substance of his triumph, and would complicate Louis Philippe's position infinitely, because of what the newspapers and the opposition would say and the demands of England, which against his will, his conviction and his interests might force him to change his system. The Prince, in his last dispatch to Louis Philippe, which I have seen |
| [55] y leído, tiene contestados ventajosamente y con prehevisión a todos estos puntos, que debe haberle llegado a estas horas. Sin embargo, va a disponer otra, que me ha dicho me manifestará. Otra comunicación es una conversación del infame Campuzano con una persona de toda su confianza. En ella pinta a su modo de ver el estado actual de la España; manifiesta haberse calmado sus inquietudes de que el nuevo ministerio le quitase de París, pero que una carta confidencial y las instruccion | [55] and read, has answered all these points well and with foresight, and it must have reached him by now. However, he is going to prepare another, which he has told me he will show me. Another communication is a conversation of the infamous Campuzano with a person of his full confidence. In it he paints, from his own point of view, the present state of Spain; he declares that his fears that the new ministry would remove him from Paris have been calmed, a confidential letter and the instructions |
| [56]es que acababa de recibir de su antiguo amigo Ba{r}daxi le había tranquilizado. Se queja de la conducta de la Francia: no está por la intervención; desea solo que ésta garantize un empréstito de quince millones para su gobierno, y que si no lo hace, éste tendrá que echarse de nuevo en los brazos de la Ynglaterra. Que es el amigo de Bardaxi por lo que éste había sido cuando con puñales y venenos trataba de deshacerse de sus enemigos, com{o} | [56] he had just received from his old friend Bardaxi having reassured him. He complains of the conduct of France: he is not for intervention; he only wants her to guarantee a loan of fifteen millions for his government, and if she does not, it will have to throw itself again into the arms of England. That he is Bardaxi's friend because of what Bardaxi had been when with daggers and poisons he tried to get rid of his enemies, as he |
| [57] dijo en una sesión de Cortes de Cádiz, que cita, quando era también ministro; pero que en el día, como hombre público, era estatutista como sus colegas; y que él, Campuzano, siendo clubista y del partido de La Granja, no podía ser amigo de Bardaxi como hombre público; pero que para conservar su destino y no volver por ahora a España, que era lo que principalmente le interesaba, tendría que dejarse ir con la corriente el poco tiempo de vida que tendría ese ministerio, hasta que fuese reemp | [57] said in a session of the Cortes of Cádiz, which he cites, when he was also a minister; but that at present, as a public man, he was an "estatutista" [a supporter of the Royal Statute] like his colleagues; and that he, Campuzano, being a "clubista" [a man of the political clubs] and of the party of La Granja, could not be a friend of Bardaxi as a public man; but that, to keep his post and not to return to Spain for now, which was what chiefly interested him, he would have to let himself go with the current for the short time that ministry had to live, until it was replaced |
| [58]lazado por los de su partido, lo cual no tardaría en suceder. Campuzano y Luis Felipe manifiestan grandes temores sobre la existencia de la Reyna viuda y de toda la familia Real residente en Madrid. _Ruego a Vuestra Señoría se sirva elevar todo lo expuesto al soberano conocimiento del Rey nuestro Señor. Viena, 14 de septiembre de 1837._ | [58] by men of his own party, which would not be long in happening. Campuzano and Louis Philippe show great fears for the life of the Queen Dowager and of all the Royal Family living in Madrid. _I beg Your Lordship to be pleased to bring all this to the sovereign knowledge of the King our Lord. Vienna, 14 September 1837._ |

</details>

<details><summary><b>Carta 752 · 15-IX-1837 · Monasterio sale para Berlín</b></summary>

*A José Arias Teijeiro. Imágenes 60-61. 66 palabras en cifra.*

| Español (original) | Inglés |
|:---|:---|
| _Muy Señor mío:_ | _My dear Sir:_ |
| [60] Suponiendo que el Marqués de Monesterio dará parte detallado del resultado de su misión en ésta, de lo[s] medios que se han empleado para conseguir poner en propias [manos] del Emperador la carta autógrafa de Su Magestad, [lo] cual se ha verificado, y anunciado su marcha para Berlín, yo me limito a poner en conocimiento de Usía que aquélla ha tenido lugar en la mañana de este día, _y me prometo_ | [60] Supposing that the Marquis of Monesterio will give a detailed account of the result of his mission here, of the means used to succeed in placing His Majesty's autograph letter in the Emperor's own hand, which has been done, and will have announced his departure for Berlin, I limit myself to informing Your Lordship that this departure took place this morning, _and I trust_ |
| _[61] dará cuenta de lo expuesto al Rey nuestro Señor. Viena, 15 de septiembre de 1837._ | _[61] you will report this to the King our Lord. Vienna, 15 September 1837._ |

</details>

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
a      a b c d e f g h i j k l m n o p q r s t u v x y z
b      b c d e f g h i j k l m n o p q r s t u v x y z a
c      c d e f g h i j k l m n o p q r s t u v x y z a b
i      i j k l m n o p q r s t u v x y z a b c d e f g h
l      l m n o p q r s t u v x y z a b c d e f g h i j k
m      m n o p q r s t u v x y z a b c d e f g h i j k l
n      n o p q r s t u v x y z a b c d e f g h i j k l m
o      o p q r s t u v x y z a b c d e f g h i j k l m n
s      s t u v x y z a b c d e f g h i j k l m n o p q r
```

**El error fijo del que cifraba.** En la fila «m» a la «u» le corresponde «h». En estas cartas sale siempre «i», que es la de la «v»: 59 veces de 59, y ninguna «h». En las demás filas la «u» está bien. Parece que en esa fila de su tabla la «u» y la «v» compartían casilla (inferido). Sabiéndolo, muchas palabras que parecían erratas dejan de serlo.

**Cuánta seguridad hay.** Las dos claves leen todas las hojas sin cambiar nada. En nuestra copia, el 98,2 % de las letras es la que pide la clave; el resto son descuidos del que cifraba o letras que no vemos bien.

<!-- /clave -->

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

### Primera lectura completa · 29 de diciembre de 2026

**En una frase:** con las claves ya conocidas, las cartas de septiembre se leen seguidas de principio a fin.

- **Se copiaron las 28 imágenes** que faltaban en Cyphersolver, desde el visor.
- **Se compararon con la copia de Sablyar,** hecha antes y por separado: 86,6 % de letras iguales. Casi todas las diferencias son entre letras parecidas (g/q, c/e, n/u). Donde las dos copias coinciden en una letra que no es la de la clave, el descuido es del original: pasa 121 veces.
- **Cuatro sitios cambiaron** después de compararla y de volver a la foto ([con sus motivos](transcripcion/cambios_v3.tsv)).
- **Un segundo lector copió ocho hojas a ciegas,** sin ver la clave ni ninguna lectura. Con nuestra copia coincide en el 97,2 % de las letras (tres hojas sorteadas); con la de Kvant, en el 98,0 % (sus cinco hojas).
- **Cyphersolver esperaba a otro lector para 49 palabras de Kvant:** se confirman 41. En las otras 8 hay una letra que el segundo lector ve de otra manera ([cuáles](resultados/cotejo_segundo_lector.txt)); el sentido no cambia.
- **Se cierra el hueco de la carta 752.** Dice «en propias [manos] del Emperador»: el que cifraba se saltó «manos».

**Lo que no se puede afirmar.** Que seamos los primeros en leerlas. Sus destinatarios tenían la clave, y Sablyar había publicado ya buena parte del texto.

## Todas las pruebas, en orden

| N.º | Pregunta | Resultado |
|:---:|:---|:---|
| 1 | ¿Da castellano la clave en nuestra primera copia, sin corregir nada? | **Sí.** AMABILISIMO, −2,79; la mejor de 200 claves con las mismas letras en otro orden, −3,74; el *Quijote*, −2,18. BABILONICO, −2,57; la mejor de 1.000, −3,39 |
| 2 | ¿Coincide nuestra copia con la de Sablyar? | 86,6 % de las letras |
| 3 | ¿Copia lo mismo un segundo lector, a ciegas? | **Sí.** 97,2 % de las letras con nosotros; 98,0 % con Kvant |

La nota mide cuánto se parecen las secuencias de letras a las del castellano del *Quijote*: cuanto más cerca de 0, más castellano. No se puede comparar con la de los otros proyectos. Ninguna de estas pruebas llevaba una predicción sellada.

## Lo siguiente

1. Que una persona experta en la época revise la lectura.
2. Leer las cartas en claro del mismo expediente (726, 727, 744 y 745).
3. Buscar el despacho 269.

## Límites

- **Las correcciones se miraron sabiendo qué letra se esperaba.** Fueron 134, y cada una lleva su motivo. Antes de ellas acertaba el 96,6 % de las letras.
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
