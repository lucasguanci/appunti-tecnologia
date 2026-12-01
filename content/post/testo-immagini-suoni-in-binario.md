+++
date = "2026-12-01T16:30:00+01:00"
draft = false
title = "Testi, immagini e suoni in binario"
categories = [ "classi seconde" ]
tags = [ "informatica", "onde", "elettronica" ]
sidebar = false

+++

## Testo in binario

È possibile rappresentare un testo come una sequenza di 0 e 1?

Un testo è una sequenza di **caratteri**. Per semplicità, supponiamo che sia composto solo dalle 26 lettere dell'alfabeto esteso (le 21 lettere dell'alfabeto italiano più J, K, W, X e Y). Per trasformarlo in 0 e 1 possiamo usare i numeri binari, ma prima dobbiamo associare un numero a ciascuna lettera. Il modo più semplice è usare la posizione della lettera nell'alfabeto: A = 1, B = 2, … Z = 26. Poi convertiamo questo numero in binario.

### Quanti bit servono?

Con 4 bit si scrivono solo 2⁴ = 16 numeri diversi: non bastano per 26 lettere. Con 5 bit se ne scrivono 2⁵ = 32, quindi bastano (e ne avanzano 6). Usiamo perciò 5 bit per ogni lettera, anche quando ne basterebbero meno: A = 1 si scrive 00001, non semplicemente 1.

Perché tutte le lettere con lo stesso numero di bit? Perché chi legge la sequenza deve sapere dove finisce una lettera e dove inizia la successiva. Se ogni lettera occupa sempre 5 bit, basta dividere la sequenza in gruppi da 5.

{{< insertImg align="center" url="binario-testo-in-binario.png" caption="Figura 1. Ogni lettera corrisponde alla sua posizione nell'alfabeto, scritta in binario con 5 bit. La parola CIAO diventa 00011 01001 00001 01111." >}}

### E nei computer veri?

Un testo vero contiene anche maiuscole e minuscole, spazi, cifre, punteggiatura e lettere accentate: 26 caratteri non bastano. Per questo i computer usano tabelle di corrispondenza standard, uguali per tutti. La più famosa è il codice **ASCII**, che usa 7 bit e rappresenta 128 caratteri. In ASCII la lettera A corrisponde al numero 65, cioè 1000001. Curiosità: per le maiuscole il codice ASCII è proprio 64 + la posizione nell'alfabeto!

Oggi si usa soprattutto **Unicode** (con la codifica UTF-8), che comprende le lettere di quasi tutte le lingue del mondo, i simboli matematici e persino le emoji.

## Immagini in binario

Che cos'è un'immagine digitale? È formata da tanti piccoli quadratini colorati, i **pixel** (da *picture element*, "elemento d'immagine"), organizzati in righe e colonne. Per esempio, con 4000 colonne e 3000 righe otteniamo 4000 × 3000 = 12 milioni di pixel: un'immagine da 12 megapixel.

Se ingrandiamo molto una foto, i pixel diventano visibili: ognuno è un quadratino di un solo colore.

{{< insertImg align="center" url="binario-giraffa-pixel.png" caption="Figura 2. Ingrandendo la foto, l'immagine si sgrana fino a mostrare i singoli pixel. Ogni pixel ha un solo colore, descritto da tre numeri." ref="Muhammad Mahdi Karim, Giraffe Mikumi National Park, Wikimedia Commons, licenza GNU FDL 1.2" refUrl="https://commons.wikimedia.org/wiki/File:Giraffe_Mikumi_National_Park.jpg" >}}

### Il colore di un pixel

Il colore di ogni pixel si ottiene mescolando tre luci: rosso (*red*), verde (*green*) e blu (*blue*), da cui la sigla **RGB**. Attenzione: qui si mescola luce, non tempera! Si parla infatti di **sintesi additiva**. Rosso e verde insieme danno il giallo, e i tre colori al massimo danno il bianco.

{{< insertImg align="center" url="binario-sintesi-additiva-rgb.png" caption="Figura 3. Nella sintesi additiva si sommano luci: ogni colore primario accende il proprio canale. Senza luce si ha il nero, con tutte e tre al massimo il bianco." >}}

Di solito per ciascun *canale colore* si usano 8 bit. Con 8 bit si possono scrivere 2⁸ = 256 numeri diversi, da 0 (colore spento) a 255 (colore al massimo). Alcuni esempi:

| Colore | Terna RGB |
|---|---|
| nero | (0, 0, 0) |
| bianco | (255, 255, 255) |
| rosso puro | (255, 0, 0) |
| giallo | (255, 255, 0) |

Combinando i tre canali si ottengono 256 × 256 × 256 = 16.777.216 colori diversi!

### Dal colore al binario

Prendiamo il pixel marrone della giraffa nella figura 2, con colore (106, 83, 65). Per scriverlo in binario basta convertire in base 2 ciascuna componente, usando 8 bit:

| Canale | Decimale | Binario (8 bit) |
|---|---|---|
| Rosso (R) | 106 | 01101010 |
| Verde (G) | 83 | 01010011 |
| Blu (B) | 65 | 01000001 |

Il pixel diventa quindi la sequenza `01101010 01010011 01000001`.

Un altro esempio: un pixel rosa acceso con colore (237, 14, 119) diventa (11101101, 00001110, 01110111).

Quest'operazione va ripetuta per tutti gli altri… milioni di pixel!

### Quanto spazio occupa un'immagine?

Ogni pixel usa 3 × 8 = 24 bit, cioè 3 byte. Un'immagine da 12 milioni di pixel richiede quindi:

{{< center >}}
12.000.000 × 3 byte = 36.000.000 byte ≈ 36 MB
{{< /center >}}

Ecco perché le immagini occupano tanto spazio, e perché si usano formati *compressi* come JPEG o PNG, che riducono la dimensione dei file.

## Suono in binario

Che cos'è un suono digitale? Per rispondere, partiamo dal suono "vero".

Un suono è una perturbazione di pressione che si propaga in un mezzo elastico, per esempio un gas, un liquido o un solido. Le particelle del mezzo vibrano avanti e indietro e trasmettono la vibrazione fino al nostro orecchio.

Il numero di oscillazioni al secondo si chiama **frequenza** e si misura in Hertz (Hz). L'orecchio umano percepisce frequenze comprese circa tra 20 Hz e 20 kHz (20.000 Hz).

### Registrare un suono

Per registrare un suono si usa un **microfono**, che trasforma le variazioni di pressione in un segnale elettrico che varia nel tempo allo stesso modo. Un **convertitore analogico-digitale** trasforma poi questo segnale in numeri.

Il risultato è una *registrazione sonora*. Una registrazione non è un suono: sono dati – numeri – che descrivono un suono e che possono servire a rigenerarlo, per esempio attraverso un altoparlante.

La trasformazione in numeri avviene in due passaggi:

1. **Campionamento**: il segnale viene misurato a intervalli di tempo regolari, e ogni misura si chiama *campione*. Il numero di campioni al secondo è la *frequenza di campionamento*. Nei CD audio è di 44.100 campioni al secondo (44,1 kHz)<sup><a href="#nota-1">1</a></sup>.
2. **Quantizzazione**: ogni campione viene arrotondato al livello più vicino tra un numero finito di livelli. Con 8 bit si hanno 2⁸ = 256 livelli; con 16 bit, come nei CD, 2¹⁶ = 65.536.

### Il suono su un diagramma

Possiamo rappresentare un suono digitale su un diagramma, con il tempo sull'asse delle ascisse e il valore di ciascun campione su quello delle ordinate. I valori stanno sopra e sotto lo zero, perché la pressione sale e scende rispetto a quella dell'aria ferma.

{{< insertImg align="center" url="binario-campionamento-quantizzazione.png" caption="Figura 4. Dal segnale continuo del microfono (1) ai campioni presi a intervalli regolari (2), fino all'arrotondamento su un numero finito di livelli (3). Per leggibilità la figura usa solo 3 bit, cioè 8 livelli: con 16 bit i livelli sarebbero 65.536." >}}

### Dal campione al binario

Con 8 bit i livelli vanno da 0 a 255 e il silenzio corrisponde al livello centrale, 128. Un campione di valore 200 si scrive in binario 11001000. Una registrazione è quindi una lunghissima sequenza di numeri, uno per ogni campione.

### Quanto spazio occupa un suono?

Un CD registra 44.100 campioni al secondo, da 16 bit ciascuno, per 2 canali (stereo: destra e sinistra). Ogni secondo servono quindi:

{{< center >}}
44.100 × 16 × 2 = 1.411.200 bit ≈ 176 kB
{{< /center >}}

Un minuto di musica occupa circa 10,6 MB, una canzone di 3 minuti circa 32 MB. Ecco perché si usano formati *compressi* come l'MP3, che riducono la dimensione a circa un decimo.

## Note

<a id="nota-1"></a>**1. Perché 44.100 campioni al secondo? Il teorema del campionamento**

Per scegliere la frequenza di campionamento non serve sapere in anticipo com'è fatta l'onda: si misura "alla cieca", a intervalli fissi. A garantire che basti è il **teorema del campionamento**, detto anche teorema di Nyquist–Shannon dai nomi di Harry Nyquist e Claude Shannon.

Il teorema dice che se un segnale non contiene frequenze superiori a un certo valore F, i suoi campioni presi con una frequenza maggiore di 2F bastano a ricostruirlo esattamente. In altre parole servono più di due campioni per ogni oscillazione, qualunque sia il punto in cui cadono.

Con meno campioni succede qualcosa di strano: un'onda veloce e un'onda lenta danno gli stessi campioni e non si possono più distinguere. Il segnale ricostruito è un'onda più lenta che non c'era. Questo fenomeno si chiama **aliasing**. È lo stesso effetto per cui, nei film, le ruote di un'auto a volte sembrano girare all'indietro: la cinepresa fa troppo poche foto al secondo.

Per questo, prima del convertitore, un filtro elimina le frequenze troppo alte. Poiché l'orecchio umano arriva a circa 20 kHz, servono più di 2 × 20.000 = 40.000 campioni al secondo: i 44.100 dei CD lasciano un piccolo margine per il filtro.

{{< insertImg align="center" url="binario-aliasing.png" caption="Figura 5. A sinistra i campioni sono abbastanza fitti e l'onda si ricostruisce correttamente; a destra sono troppo pochi e gli stessi punti descrivono un'onda più lenta (linea tratteggiata)." >}}
