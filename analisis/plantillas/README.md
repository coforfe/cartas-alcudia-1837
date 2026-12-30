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

- **They can be read in full:** letters 728, 746, 747, 750, 751 and 752, and the triplicate of 728: %%PALABRAS%% words in cipher. "In full" means that no passage is left unread. **The strict count is 1,813 of 1,922 words (94.3%):** those that the key gives letter by letter. The other 109 have a wrong or missing letter. If the 104 words in which we corrected a letter on going back to the photograph are not counted either, it is 1,709 (88.9%) ([count by letter](resultados/cuenta_estricta.tsv), in Spanish). Brice Dudout asked for this count.
- **Metternich played both sides.** To Alcudia he speaks of orders already given to recognise Don Carlos. He tells the French ambassador that entering Madrid is not enough.
- **Russia would not move without Austria,** according to Alcudia. The tsar had not received the Marquis of Villafranca, nor did he answer Don Carlos's autograph letters.
- **Louis Philippe feared for his throne.** Letter 751 sums up a long conversation of his: if Don Carlos wins, he falls.
- **The cipher clerk had an error in his table.** Whenever "u" meets the key letter "m", he writes "i" and not "h": %%UM%% times out of %%UM%%.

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
%%FILAS%%
```

**The clerk's fixed error.** In row "m", "u" should become "h". In these letters it is always "i", which belongs to "v": %%UM%% times out of %%UM%%, and never "h". In the other rows "u" is right. It seems that in that row of his table "u" and "v" shared a box (inferred). Once this is known, many words that looked like slips are no longer slips.

**How sure it is.** The two keys read every leaf with nothing changed. In our copy, %%PCT%% of the letters are the one the key asks for; the rest are slips of the clerk or letters we do not see well.

<!-- /clave -->

## Recent changes and conclusions

*Latest first. Earlier sections stay below, as they were written.*

### First complete reading · 29 December 2026

**In one sentence:** with the keys already known, the September letters read continuously from beginning to end.

- **We copied the 28 images** still missing in Cyphersolver, from the viewer.
- **We compared them with Sablyar's copy,** made earlier and separately: %%SABPCT%% of the letters are the same. Almost all the differences are between similar letters (g/q, c/e, n/u). Where both copies agree on a letter that is not the one the key asks for, the slip is in the original: this happens %%SABERR%% times.
- **Four places changed** after comparing it and going back to the photograph ([with the reasons](transcripcion/cambios_v3.tsv), in Spanish).
%%LECTOR2%%

**What cannot be claimed.** That we are the first to read them. The recipients had the key, and Sablyar had already published much of the text.

## All the tests, in order

| No. | Question | Result |
|:---:|:---|:---|
| 1 | Does the key give Spanish on our first copy, with nothing corrected? | **Yes.** AMABILISIMO, −2.79; the best of 200 keys with the same letters in another order, −3.74; *Don Quixote*, −2.18. BABILONICO, −2.57; the best of 1,000, −3.39 |
| 2 | Does our copy agree with Sablyar's? | %%SABPCT%% of the letters |
%%PRUEBA3%%

The score measures how much the sequences of letters resemble those of the Spanish of *Don Quixote*: the closer to 0, the more Spanish. It cannot be compared with that of the other projects. None of these tests had a sealed prediction.

## Next

1. Have an expert in the period review the reading.
2. Read the clear letters in the same file (726, 727, 744 and 745).
3. Look for dispatch 269.

## Limits

- **The corrections were made knowing which letter was expected.** There are %%NCORR%%, each with its reason. Before them, 96.6% of the letters were right.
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
