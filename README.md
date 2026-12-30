# The man of the day after: the Count of la Alcudia's cipher letters, Vienna, 1837

**English** · [Español](README.es.md)

> **Status: all six letters can be read in full.** The key is not ours: Brice Dudout and Viktor Kvant found it earlier. Here we copy and read the leaves that were missing. The reading still needs review by a human expert. [Here is the reading](lectura_alcudia_1837.en.md).

**Go to:** [What is ours and what is not](#what-is-ours-and-what-is-not) · [Context and people](#historical-context-and-people) · [What they say](#what-the-letters-say-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [Next](#next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 29 December 2026.*

In September 1837 Don Carlos stood at the gates of Madrid. His ambassador in Vienna, the Count of la Alcudia, needed Austria, Prussia and Russia to recognise him as king. In these letters he explains, in cipher, why they did not: Metternich was telling him one thing and the French ambassador another.

> "Je ne suis pas le homme de la veille, je suis le homme du jour après." ("I am not the man of the day before, I am the man of the day after.")
>
> *Metternich to the French ambassador, according to Alcudia. Letter 746, in cipher and in the French of the original.*

The letters are in the Archivo Histórico Nacional, Madrid, DIVERSOS-COLECCIONES,161,N.1, and can be seen in [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3735700) (61 images). We read them in its viewer. The photographs are not reproduced here.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to these texts of 1837.

### What we know

- **They can be read in full:** letters 728, 746, 747, 750, 751 and 752, and the triplicate of 728: 2,012 words in cipher. "In full" means that no passage is left unread. **The strict count is 1,813 of 1,922 words (94.3%):** those that the key gives letter by letter. The other 109 have a wrong or missing letter. If the 104 words in which we corrected a letter on going back to the photograph are not counted either, it is 1,709 (88.9%) ([count by letter](resultados/cuenta_estricta.tsv), in Spanish). Brice Dudout asked for this count.
- **Metternich played both sides.** To Alcudia he speaks of orders already given to recognise Don Carlos. He tells the French ambassador that entering Madrid is not enough.
- **Russia would not move without Austria,** according to Alcudia. The tsar had not received the Marquis of Villafranca, nor did he answer Don Carlos's autograph letters.
- **Louis Philippe feared for his throne.** Letter 751 sums up a long conversation of his: if Don Carlos wins, he falls.
- **The cipher clerk had an error in his table.** Whenever "u" meets the key letter "m", he writes "i" and not "h": 59 times out of 59.

### What we do not know

- **Whether what he reports is true.** It is Alcudia's version, sometimes at third hand.
- **What "269" is.** It stands in clear inside the cipher: «particularmente al fin de 269». We think it is the number of another dispatch of his (inferred).
- **A few letters** hidden by the margin. They are in curly brackets.

## What is ours and what is not

| Who | What they did | When |
|:---|:---|:---:|
| **Brice Dudout** | Found the key of 728, which announces the next one ([issue 367](https://github.com/dbourdeau/cyphersolver/issues/367)) | 9 Nov 2026 |
| **Viktor Kvant** (@Precatio) | Found and published both keys; read letters 728 and 752 (with one gap), the first leaf of 746 and seven lines of 750 ([issue 1714](https://github.com/dbourdeau/cyphersolver/issues/1714)) | 10 Dec 2026 |
| **Thomas J. Sablyar** | Copied all six letters and published provisional editions, with gaps ([issues 2051](https://github.com/dbourdeau/cyphersolver/issues/2051) and [2249](https://github.com/dbourdeau/cyphersolver/issues/2249)) | 10 to 13 Dec 2026 |
| **This project** | Another copy of the cipher and the first continuous reading, without gaps, of letters 746 and 751; the gap in 752; the fixed error in the table | 29 Dec 2026 |

**Sablyar's reading came first.** We made ours without using it and compared the two at the end. His edition already had 98% of the words of letter 747, 90% of 750, 58% of 751 and 57% of 746. In one place of 747 he was right and we were not: «y que se entenderría **y muy bien** con Su Magestad». It is corrected. We have found no earlier complete reading of 746 or 751.

<!-- contexto -->
## Historical context and people

**Why they were written.** When Ferdinand VII died in 1833, his brother Don Carlos disputed the throne with his niece Isabella II. This was the [First Carlist War](https://en.wikipedia.org/wiki/First_Carlist_War). France and England supported Isabella. Austria, Prussia and Russia sympathised with Don Carlos, but did not recognise him.

**What was happening in those days.** The Carlists took Segovia on 3 August 1837, and the [Royal Expedition](https://en.wikipedia.org/wiki/Royal_Expedition), led by Don Carlos, reached Madrid on 12 September. It did not attack the city and withdrew. Alcudia writes between 2 and 15 September, when in Vienna it still seemed possible that Don Carlos would win.

**Who is who**

- *The writer:* **[Antonio de Saavedra, Count of la Alcudia](https://es.wikipedia.org/wiki/Antonio_de_Saavedra_y_Jofr%C3%A9)**, Don Carlos's ambassador in Vienna from 1834; before that, minister of State of Ferdinand VII.
- *The recipients:* **Wenceslao María de Sierra** (May) and **[José Arias Teijeiro](https://es.wikipedia.org/wiki/Jos%C3%A9_Arias_Teijeiro)** (September), in charge of Don Carlos's Secretariat of State.
- *In Vienna:* **[Prince Metternich](https://en.wikipedia.org/wiki/Klemens_von_Metternich)**, chancellor of Austria; **[Tatishchev](https://en.wikipedia.org/wiki/Dmitry_Tatishchev)**, ambassador of Russia; and the **[Duke of Blacas](https://en.wikipedia.org/wiki/Pierre_Louis_Jean_Casimir_de_Blacas)**, a Frenchman in exile who advanced money.
- *In Paris:* **[Louis Philippe](https://en.wikipedia.org/wiki/Louis_Philippe_I)**, king of the French; **[Molé](https://en.wikipedia.org/wiki/Louis-Mathieu_Mol%C3%A9)**, head of his government; **[Thiers](https://en.wikipedia.org/wiki/Adolphe_Thiers)**, who had been head of it and favoured intervening in Spain; and **[Campuzano](https://es.wikipedia.org/wiki/Joaqu%C3%ADn_Francisco_Campuzano)**, the representative of Isabella II.
- *In Madrid:* **[Bardaxi](https://en.wikipedia.org/wiki/Eusebio_Bardaj%C3%AD_y_Azara)**, head of the government since August; and the "Queen Dowager", **[Maria Christina](https://en.wikipedia.org/wiki/Maria_Christina_of_the_Two_Sicilies)**.
- *Other envoys of Don Carlos:* the **[Marquis of Villafranca](https://en.wikipedia.org/wiki/Pedro_de_Alc%C3%A1ntara_%C3%81lvarez_de_Toledo,_13th_Marquess_of_Villafranca)**, in St Petersburg; the **Marquis of Monasterio** (or Monesterio), on his way to Berlin; and **[Pedro Labrador](https://en.wikipedia.org/wiki/Pedro_G%C3%B3mez_Labrador)**, in Paris.

**Words of the time.** An "estatutista" was a supporter of the [Royal Statute of 1834](https://en.wikipedia.org/wiki/Spanish_Royal_Statute_of_1834). The "party of La Granja" are those who backed the [mutiny of 1836](https://es.wikipedia.org/wiki/Mot%C3%ADn_de_La_Granja_de_San_Ildefonso) in favour of the Constitution of 1812. «Un representativo» is a representative government.

*Each name links to a biography, almost always on Wikipedia. Names without a link are people for whom we have found no certain one.*

<!-- /contexto -->

## What the letters say, in Spanish and English

The spelling of the original is kept («egemplo», «dige», «prehevision»); punctuation, accents, capitals and quotation marks are ours. The number in square brackets is the PARES image. `{x}` is a letter hidden by the margin; `[x]`, one missing in the original. Reading by a Claude model, without expert review.

<!-- cartas -->
*Click a letter to open it. In italics, what is in clear Spanish in the original.*

<details><summary><b>Letter 728 · 29 May 1837 · The next key</b></summary>

*To Wenceslao María de Sierra. Images 11-13. 78 words in cipher.*

| Spanish (original) | English |
|:---|:---|
| _[11] Muy Señor mío: Ruego a Vuestra Señoría tenga la bondad de ser el intérprete cerca del Rey nuestro Señor de los sentimientos de mi más sincero y respetuoso reconocimiento hacia Su Magestad por la bondosa generosidad propia de su magnánimo corazón y nueva marca para mí del favor que se digna dispensarme, de que se ha servido Vuestra Señoría darme conocimiento por su despacho de 11 del actual desde el Real de Estella, en contestación a mi n.º 707._ | _[11] My dear Sir: I beg Your Lordship to be so kind as to convey to the King our Lord my most sincere and respectful gratitude to His Majesty for the kind generosity of his magnanimous heart, a new mark to me of the favour he deigns to show me, of which Your Lordship has been pleased to inform me in your dispatch of the 11th of this month from the Royal headquarters at Estella, in answer to my No. 707._ |
| [12] Espero en breve al generosísimo Duque de Blacas, y tan luego como llegue, al realizar una de las partes que contiene el expresado oficio de Usía, cumpliré a la verbal y dándole conocimiento de ello, que de expresa orden de Su Magestad se sirve Usía prevenirme; lo cual, estoy seguro, conociendo su carácter ge[n]eroso y sus principios, le será en extremo lisongero. La palabra que me propongo en lo succesivo usar | [12] I expect the most generous Duke of Blacas shortly, and as soon as he arrives, on carrying out one of the parts contained in Your Lordship's said dispatch, I shall comply by word of mouth, informing him of it, as by express order of His Majesty Your Lordship is pleased to instruct me; which, I am sure, knowing his generous character and his principles, will be extremely flattering to him. The word I propose to use from now on |
| [13] para clave de la cifra es AMABILISIMO. _Dios guarde a Vuestra Señoría muchos años. Viena, 29 de mayo de 1837._ | [13] as the key of the cipher is AMABILISIMO. _God keep Your Lordship many years. Vienna, 29 May 1837._ |

</details>

<details><summary><b>Letter 746 · 2 September 1837 · Metternich says two things; Russia waits for Austria</b></summary>

*To José Arias Teijeiro. Images 21-33. 750 words in cipher.*

| Spanish (original) | English |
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

<details><summary><b>Letter 747 · 5 September 1837 · Paris seems to change its mind</b></summary>

*To José Arias Teijeiro. Images 34-37. 171 words in cipher.*

| Spanish (original) | English |
|:---|:---|
| _Muy Señor mío:_ | _My dear Sir:_ |
| [34] Anoche me leyó el Príncipe de Metternich varios despachos de París acabados de llegar por extraordinario. De ello resulta que no solo Luis Felipe, que siempre había dudado del triunfo del Rey nuestro Señor y decía no veía el término de la guerra civil de España, confiese su error y participa de nuestro convencimiento; sino, lo que es más, tod | [34] Last night Prince Metternich read me several dispatches from Paris that had just arrived by special courier. From them it appears that not only does Louis Philippe, who had always doubted the triumph of the King our Lord and said he saw no end to the civil war in Spain, confess his error and share our conviction, but, what is more, so does his whole |
| [35]o su ministerio, y en particular Molé. Dicen la experiencia les ha hecho ver que en España un representativo es imposible, ni moderado ni exaltado, y que solo el Rey, bajo un régimen absoluto, es el que puede restablecer el orden y cicatrizar las profundas llagas que sufre la España; que ellos, el Gobierno francés, estaban convenc | [35] ministry, and Molé in particular. They say experience has made them see that in Spain a representative government is impossible, whether moderate or radical, and that only the King, under an absolute regime, can restore order and heal the deep wounds from which Spain suffers; that they, the French Government, were convinced |
| [36]idos de esta verdad y que se entenderría y muy bien con Su Magestad. Mi contestación fue lacónica, reducida a que se avenían muy mal esas convicciones y esas esperanzas con que la bandera y la escarapela tricolor paseasen las calles de Madrid en unión con las de la usurpación revolucionaria que ellos mismos consideraban imposible. | [36] of this truth and that it would come to an understanding, and a very good one, with His Majesty. My answer was laconic: only that those convictions and those hopes agreed very badly with the tricolour flag and cockade parading through the streets of Madrid together with those of the revolutionary usurpation which they themselves considered impossible. |
| _[37] Pido a Vuestra Señoría se sirva dar cuenta de lo expuesto al Rey nuestro Señor. Viena, 5 de septiembre de 1837._ | _[37] I ask Your Lordship to be pleased to report this to the King our Lord. Vienna, 5 September 1837._ |

</details>

<details><summary><b>Letter 750 · 14 September 1837 · Money for the royal family</b></summary>

*To José Arias Teijeiro. Images 47-48. 110 words in cipher.*

| Spanish (original) | English |
|:---|:---|
| _Muy Señor mío:_ | _My dear Sir:_ |
| [47] Don Ambrosio de Plazaola me escribió con fecha de tres de éste se hallaba syn fondos ningunos para atender a las urgencias de la familia Real, y me pedía con urgencia le procurase siete mil florines e{n} buena moneda de Austria, o sean setenta mil reales, que mandé en el acto de recibir su carta; y de cuya suma, habiéndome remitido el recibo correspondiente a mi favor, lo he endosado y entregado, como en otra | [47] Don Ambrosio de Plazaola wrote to me, on the third of this month, that he was without any funds at all to meet the urgent needs of the Royal Family, and he urgently asked me to obtain for him seven thousand florins in good Austrian coin, that is, seventy thousand reales, which I sent the moment I received his letter; and, the corresponding receipt for that sum having been sent to me in my name, I have endorsed it and handed it over, as on other |
| [48]s ocasiones semejantes, al generosísimo Duque de Blacas, que es quien, como en aquellas, ha proporcionado graciosamente estos fondos; y para que esta nueba marca de la generosa adhesión e interés del Duque no quede ignorada, _ruego a Vuestra Señoría se sirva elevar lo expuesto al soberano conocimiento del Rey nuestro Señor. Viena, 14 de septiembre de 1837._ | [48] such occasions, to the most generous Duke of Blacas, who, as on those, is the one who has freely provided these funds; and so that this new mark of the Duke's generous attachment and interest should not remain unknown, _I beg Your Lordship to be pleased to bring this to the sovereign knowledge of the King our Lord. Vienna, 14 September 1837._ |

</details>

<details><summary><b>Letter 751 · 14 September 1837 · Louis Philippe fears for his throne; the envoy Campuzano speaks his mind</b></summary>

*To José Arias Teijeiro. Images 49-58. 747 words in cipher.*

| Spanish (original) | English |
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

<details><summary><b>Letter 752 · 15 September 1837 · Monasterio leaves for Berlin</b></summary>

*To José Arias Teijeiro. Images 60-61. 66 words in cipher.*

| Spanish (original) | English |
|:---|:---|
| _Muy Señor mío:_ | _My dear Sir:_ |
| [60] Suponiendo que el Marqués de Monesterio dará parte detallado del resultado de su misión en ésta, de lo[s] medios que se han empleado para conseguir poner en propias [manos] del Emperador la carta autógrafa de Su Magestad, [lo] cual se ha verificado, y anunciado su marcha para Berlín, yo me limito a poner en conocimiento de Usía que aquélla ha tenido lugar en la mañana de este día, _y me prometo_ | [60] Supposing that the Marquis of Monesterio will give a detailed account of the result of his mission here, of the means used to succeed in placing His Majesty's autograph letter in the Emperor's own hand, which has been done, and will have announced his departure for Berlin, I limit myself to informing Your Lordship that this departure took place this morning, _and I trust_ |
| _[61] dará cuenta de lo expuesto al Rey nuestro Señor. Viena, 15 de septiembre de 1837._ | _[61] you will report this to the King our Lord. Vienna, 15 September 1837._ |

</details>

<!-- /cartas -->

With doubts and notes: [reading in English](lectura_alcudia_1837.en.md) · [in Spanish](lectura_alcudia_1837.md).

<!-- clave -->
## The key and the cipher system

**What system it is.** A **Vigenère** cipher: an alphabet shifted by a different number of places at each letter, following a secret word that repeats. There are no syllables or words with a sign of their own, and words are not separated.

**The alphabet** has 25 letters, without w or ñ: `abcdefghijklmnopqrstuvxyz`.

**The keys** are two words:

| Key | Letters | Places each letter shifts |
|:---:|:---:|:---:|
| **BABILONICO** | 728 and its triplicate, 29 May | 1 · 0 · 1 · 8 · 11 · 14 · 13 · 8 · 2 · 14 |
| **AMABILISIMO** | 746, 747, 750, 751 and 752, September | 0 · 12 · 0 · 1 · 8 · 11 · 8 · 18 · 8 · 12 · 14 |

**The first letter announces the second key:** «La palabra que me propongo en lo succesivo usar para clave de la cifra es AMABILISIMO» ("The word I propose to use from now on as the key of the cipher is AMABILISIMO").

**How to read it.** Write the key under the cipher, without a break at the end of a line, and subtract. This is how 728 begins:

| Cipher | f | s | q | m | d | d | r | v | d | g | f | v | f |
|:---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Key** | b | a | b | i | l | o | n | i | c | o | b | a | b |
| **Text** | **e** | **s** | **p** | **e** | **r** | **o** | **e** | **n** | **b** | **r** | **e** | **v** | **e** |

**The rows of the table.** Each row is a letter of the key; find the cipher letter in it, and the text letter is at the top.

```text
text   a b c d e f g h i j k l m n o p q r s t u v x y z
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

**The clerk's fixed error.** In row "m", "u" should become "h". In these letters it is always "i", which belongs to "v": 59 times out of 59, and never "h". In the other rows "u" is right. It seems that in that row of his table "u" and "v" shared a box (inferred). Once this is known, many words that looked like slips are no longer slips.

**How sure it is.** The two keys read every leaf with nothing changed. In our copy, 98.2% of the letters are the one the key asks for; the rest are slips of the clerk or letters we do not see well.

<!-- /clave -->

## Recent changes and conclusions

*Latest first. Earlier sections stay below, as they were written.*

### First complete reading · 29 December 2026

**In one sentence:** with the keys already known, the September letters read continuously from beginning to end.

- **We copied the 28 images** still missing in Cyphersolver, from the viewer.
- **We compared them with Sablyar's copy,** made earlier and separately: 86.6% of the letters are the same. Almost all the differences are between similar letters (g/q, c/e, n/u). Where both copies agree on a letter that is not the one the key asks for, the slip is in the original: this happens 121 times.
- **Four places changed** after comparing it and going back to the photograph ([with the reasons](transcripcion/cambios_v3.tsv), in Spanish).
- **A second reader copied eight leaves blind,** without seeing the key or any reading. It agrees with our copy in 97.2% of the letters (three leaves drawn at random) and with Kvant's in 98.0% (his five leaves).
- **Cyphersolver was waiting for another reader for 49 of Kvant's words:** 41 are confirmed. In the other 8 there is one letter that the second reader sees differently ([which ones](resultados/cotejo_segundo_lector.txt), in Spanish); the meaning does not change.
- **The gap in letter 752 is closed.** It says «en propias [manos] del Emperador» ("into the Emperor's own [hands]"): the clerk left out «manos».

**What cannot be claimed.** That we are the first to read them. The recipients had the key, and Sablyar had already published much of the text.

## All the tests, in order

| No. | Question | Result |
|:---:|:---|:---|
| 1 | Does the key give Spanish on our first copy, with nothing corrected? | **Yes.** AMABILISIMO, −2.79; the best of 200 keys with the same letters in another order, −3.74; *Don Quixote*, −2.18. BABILONICO, −2.57; the best of 1,000, −3.39 |
| 2 | Does our copy agree with Sablyar's? | 86.6% of the letters |
| 3 | Does a second reader, working blind, copy the same? | **Yes.** 97.2% of the letters with us; 98.0% with Kvant |

The score measures how much the sequences of letters resemble those of the Spanish of *Don Quixote*: the closer to 0, the more Spanish. It cannot be compared with that of the other projects. None of these tests had a sealed prediction.

## Next

1. Have an expert in the period review the reading.
2. Read the clear letters in the same file (726, 727, 744 and 745).
3. Look for dispatch 269.

## Limits

- **The corrections were made knowing which letter was expected.** There are 134, each with its reason. Before them, 96.6% of the letters were right.
- Row "m" with "i" was seen after reading; it had not been predicted.
- The photographs were only seen on the viewer's screen.

## Where to read the results

| File | Contents |
|:---|:---|
| [`lectura_alcudia_1837.en.md`](lectura_alcudia_1837.en.md) | **Reading** as continuous text, with doubts and notes |
| [`lectura_alcudia_1837.md`](lectura_alcudia_1837.md) | The same reading, in Spanish |
| [`informe_alcudia_1837.md`](informe_alcudia_1837.md) | Working record: steps, tests and decisions (in Spanish) |
| [`transcripcion/`](transcripcion) | The cipher as copied (`imgNN.txt`), the corrections and the reading line by line |
| [`resultados/literal.txt`](resultados/literal.txt) | Cipher and key output, line by line |
| [`resultados/`](resultados) | Output of the programs |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photographs and of the comparison texts |

## How to reproduce it

Python 3.11 is needed, nothing else.

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/comparar.py . transcripcion/lectura_v3.txt transcripcion/correcciones.tsv
python3 -I analisis/generar_textos.py .
python3 -I analisis/control.py . PATH_TO_QUIXOTE.txt
```

The first command compares hashes; the second checks the copy against the reading, letter by letter; the third rebuilds this page and the readings; the fourth repeats test 1 (it needs *Don Quixote* from [Project Gutenberg](https://www.gutenberg.org/ebooks/2000)). The copy of the cipher was made by a model looking at the images, so no program can repeat it.

## Credits

- Letters: Archivo Histórico Nacional, DIVERSOS-COLECCIONES,161,N.1, in [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3735700).
- Keys: Brice Dudout and Viktor Kvant. First copy and provisional editions of the six letters: Thomas J. Sablyar ([fleetfoundation.com](https://fleetfoundation.com/category/cryptology/alcudia-carlist/)).
- The case is in Cyphersolver ([`alcudia1837`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/alcudia1837), [entry 2425](https://cyphersolver.com/solve/2425.html)).

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

It is a sister project of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, texts and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
