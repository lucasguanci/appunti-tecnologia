+++
date = "2020-03-06T15:21:49+01:00"
katex = true
draft = false
title = "Pi greco, π"
categories = [ "classi seconde", "classi terze" ]
tags = [ "informatica" ]
sidebar = false


+++

{{< insertImg align="center" url="pi-pi.png" >}}

# Pi greco, Wislawa Szymborska
_È degno di ammirazione il Pi greco
tre virgola uno quattro uno.
Anche tutte le sue cifre successive sono iniziali,
cinque nove due, poiché non finisce mai.
[...]
Il serpente più lungo della terra
dopo vari metri si interrompe.
Lo stesso, anche se un po' dopo,
fanno i serpenti delle fiabe.
Il corteo di cifre che compongono il Pi greco
non si ferma sul bordo della pagina,
È capace di srotolarsi sul tavolo, nell'aria,
attraverso il muro, la foglia, il nido, le nuvole,
diritto fino al cielo,
per quanto è gonfio e senza fondo il cielo.
[...]_

Wislawa Szymborska


# Circonferenza
Il __Pi greco__ può essere pensato come il rapporto tra la lunghezza di una circonferenza e il suo diametro, ovvero sia

$$\pi = {C \over D}$$

e il suo valore è di solito approssimato a 3.14159.

# Non solo circonferenze</h3>
Il Pi greco in realtà è un numero che compare in molti contesti diversi.
Per esempio Albert Einstein studiando il raggio di curvatura medio dei meandri di un fiume scoprì che questo era proprio uguale a Pi greco.

{{< insertImg align="center" url="pi-river-meandering-2.jpg" >}}

Pi greco compare inoltre nella formula di Eulero per i numeri complessi

$$e^{i \phi} = \cos \phi + i \sin \phi$$

che nel caso in cui $$\phi = \pi$$ si riduce a

$$e^{i \pi} + 1 = 0$$

# E' un numero irrazionale
Poiché Pi greco è un _numero irrazionale_ non può essere rappresentato in maniera esatta come una frazione, anche se a volte viene approssimato con 22/7.
La sua rappresentazione decimale prosegue all'infinito, per cui potremmo trovare qualsiasi numero nascosto in Pi greco, per esempio la nostra data di nascita, ma anche il nostro numero di telefono, etc.

# Come si calcola il valore di Pi greco?
Disegnamo delle linee su di un foglio spaziate di una distanza $$t$$ e poi lasciamo cadere degli aghi (_needle_) della stessa lunghezza $$l$$ sul foglio, con $$l \leq t$$.
Quale è la probabilità che l'ago tagli una linea?

{{< insertImg align="center" url="pi-buffon-needle.jpg" >}}

Questo problema fu posto per la prima volta dal matematico francese __Georges-Louis Leclerc__, conte di Buffon, nel 1733, che in seguito lo risolse e trovò che la probabilità che l'ago attraversi una linea è

$$p = \frac{2}{\pi} \frac{l}{t}$$


# Stima di Pi greco
L'idea è quella di effettuare una serie di lanci con dei fiammiferi e calcolare la probabilità di attraversamento come rapporto tra il numero di attraversamenti $$h$$ e il numero di fiammiferi caduti all'interno del foglio,

$$ p = \frac{h}{N-n}$$

dove $$N$$ è il totale dei fiammiferi e $$n$$ il numero di quelli caduti all'esterno del foglio.

Questo valore di $$p$$ ci permette di effettuare una stima di $$\pi$$, infatti

$$ \hat{\pi} = \frac{2}{l} \frac{t}{p}$$

e quindi, mediando tra i valori di $$\pi$$ ottenuti in una serie di lanci, stimare il valore di Pi greco.

<!-- ## Esperimento di Buffon in Turtle Graphics
L'idea è quella di fare una simulazione dell'esperimento di Buffon con Turtle Graphics. In pratica dobbiamo:
1. disegnare un rettangolo che sarà il nostro foglio;
2. disegnare le linee;
3. poi creare una funzione che ci permetta di disegnare i fiammiferi;
4. procedere al lancio dei fiammiferi e al conteggio
5. effettuare la stima di Pi greco

<b>(1) Disegnare il rettangolo-foglio</b>
La prima cosa da fare è il disegno del rettangolo che simula il foglio, per cui il problema che si pone è quello di passare dalle dimensioni reali in centimetri del foglio stampato alle dimensioni a schermo in pixel. Vi ricordo che i _pixel_ (abbreviati _px_) sono le unità di misura dello schermo (ripensate a quanto detto in prima a riguardo).

Il foglio di carta che avete utilizzato (20.7x21cm) è in formato A4 per cui il rapporto tra il lato lungo e quello corto del foglio è di radice(2), circa 1.41, infatti 29.7cm/1.41=21cm.
A questo punto, se fissiamo l'altezza che il foglio che disegneremo con Turtle Graphics deve avere nello schermo, per esempio scegliamo 500px, possiamo ricavare la base del foglio virtuale. Infatti, sapendo che il rapporto tra il lato lungo e quello corto del rettangolo deve essere di 1.41, basterà fare 500px/1.41=354px.

<b>(2) Disegnare le linee sul rettangolo-foglio</b>
Le linee sul foglio di carta, che è alto 30cm, sono spaziate di 6cm (sono più lunghe dei fiammiferi che erano di 5cm). Il rettangolo-foglio è alto 500px, quanto è la spaziatura tra le linee in pixel?
Per rispondere dobbiamo prima calcolare quale è il rapporto tra 30cm e 500px, 30cm/500px=0.06cm/px (se le unità di misura vi spaventano, mettetele un attimo in secondo piano). A questo punto, 6cm nella realtà, a quanti pixel equivalgono sul foglio virtuale? basta effettuare il rapporto 6cm / 0.06cm/px = 100px.
Sappiamo così che le linee che dovremo disegnare, lunghe tutto il foglio, per cui di lunghezza 354px, dovranno essere distanti tra loro in verticale 100px.
Rimane da calcolare quanto spazio lasciare in alto e in basso, ovvero sia tra margine superiore del foglio e prima riga, e tra ultima riga e margine inferiore del foglio.
Nella realtà, se ditribuaimo le linee in modo uniforme lasciando in alto e in basso lo stesso spazio, questo risulta di ( 30cm - 4*6cm ) / 2 = 3cm, trovate voi questi 3cm a quanti pixel corrispondono.

<b>(3) Funzione per il disegno dei fiammiferi</b>
Quando lanceremo il fiammifero troveremo un punto nel rettangolo-foglio in cui questo cadrà (supponiamo per ora che nessun fiammifero caschi fuori dal foglio).
Quel punto è il punto attorno al quale dobbiamo disegnare un rettangolo-fiammifero, equivalente al fiammifero reale di dimensioni 5cm x 0.025cm.
Il fiammifero poi risulterà inclinato di un angolo $$\alpha$$ rispetto all'orizzontale, per cui fate attenzione, il rettangolo-fiammifero dovrà essere disegnato inclinato (aiutatevi con un disegno su carta).
Dobbiamo applicare di nuovo le proporzioni per stabilire le dimensioni in pixel del fiammifero, ricordatevi che il rapporto tra dimensioni reali e in pixel del fiammifero è lo stesso che c'è tra lunghezza del lato in cm e in pixel, dunque 30cm/500px = 0.06cm/px, per cui per la lunghezza del fiammifero vale che 5cm / 0.06cm/px = 83px e per la larghezza procedete in maniera analoga.

 -->
## E utilizzando un algoritmo?
Sono stati sviluppati diversi algoritmi per il calcolo del valore numerico di Pi greco, che sfruttano diversi metodi matematici.
Prendiamone in considerazione due, il primo sfrutta l'__algoritmo di Wallis__,

$$\frac{\pi}{2} = (\frac{2\cdot2}{1 \cdot 3}) \cdot (\frac{4\cdot4}{3\cdot5}) \cdot (\frac{6\cdot6}{5\cdot7})\cdot\ldots$$

il secondo utilizza lo sviluppo in serie di __Taylor__, per cui

$$\frac{\pi}{4} = 1-\frac{1}{3}+\frac{1}{5}-\frac{1}{7}+\frac{1}{9}-\frac{1}{11}+\ldots$$

Possiamo implementare entrambi gli algortimi con un linguaggio di programmazione, per esempio in C oppure in Python, e determinare così un valore approssimato di Pi Greco.

Esempio di algoritmo per il calcolo di Pi Greco in C:
```C
#include <stdio.h>

int main(void) {
  int N = 1000;          // numero di passi
  double wallis = 1.0;   // prodotto di Wallis
  double taylor = 0.0;   // somma della serie di Taylor

  for (int k = 1; k <= N; k++) {
    // Wallis: si moltiplica per (2k * 2k) / ((2k-1) * (2k+1))
    wallis = wallis * (2.0*k) * (2.0*k) / ((2.0*k - 1) * (2.0*k + 1));
    // Taylor: si somma o si sottrae 1/(2k-1), alternando i segni
    if (k % 2 == 1)
      taylor = taylor + 1.0 / (2*k - 1);
    else
      taylor = taylor - 1.0 / (2*k - 1);
  }

  printf("Wallis: %f\n", 2 * wallis);
  printf("Taylor: %f\n", 4 * taylor);
  return 0;
}
```

Esempio di algoritmo per il calcolo di Pi Greco in Python:
```Python
N = int(input("Numero di passi: "))

wallis = 1   # prodotto di Wallis
taylor = 0   # somma della serie di Taylor

for k in range(1, N + 1):
  # Wallis: si moltiplica per (2k * 2k) / ((2k-1) * (2k+1))
  wallis = wallis * (2*k) * (2*k) / ((2*k - 1) * (2*k + 1))
  # Taylor: si somma o si sottrae 1/(2k-1), alternando i segni
  taylor = taylor + (-1)**(k + 1) / (2*k - 1)
  print(k, "Wallis:", 2 * wallis, "Taylor:", 4 * taylor)
```

Il programma in Python scrive a video, passo dopo passo, i valori approssimati di Pi greco ottenuti con i due metodi. Nei grafici seguenti questi valori sono riportati per 50 e per 10000 passi: entrambi si avvicinano a 3.14159…, quello di Taylor oscillando sopra e sotto il valore esatto, quello di Wallis crescendo lentamente:

{{< insertImg align="center" url="pi-calculation-50.png" >}}

{{< insertImg align="center" url="pi-calculation-10k.png" >}}


