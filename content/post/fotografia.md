+++
date = "2017-05-18T20:53:45+02:00"
draft = false
title = "Fotografia"
categories = [ "classi terze" ]
tags = [ "fotografia", "elettro-magnetismo" ]
sidebar = false

+++

## Fotografia e visione
Il termine **fotografia** deriva dai termini greci *phos* e *graphé*, e significa *scrittura con la luce*.

{{< insertImg align="center" url="fotografia-abati-luoghi-del-mutamento.jpg" caption="Figura 1. Andrea Abati, I luoghi del mutamento, Prato viale Galilei 1990.">}}

La luce è un'[*onda elettromagnetica*](https://www.idrovolante.org/post/onde/) e lo spettro del visibile ha una frequenza di circa 10<sup>15</sup> Hz.

Il nostro occhio riesce a percepire la radiazione elettromagnetica come combinazionie di _luminosità_ e _cromatismo_ e le immagini che si formano sulla retina vengono poi elaborate dal nostro cervello. 
Nella zona centrale della _retina_ si trovano dei particolari **fotorecettori**, i _coni_, che esistono di tre tipi diversi, ciascuno dei quali è sensibile a una particolare componente della luce, quella del _rosso_, del _verde_ oppure del _blu_ – **modello RGB** (red, green, blue).

In realtà il nostro occhio è più sensibile alle variazioni di luminosità presenti in una scena che non alle differenze di colore (cromatismi): per questo ci è più facile distinguere il soggetto in una foto in bianco e nero (che conserva le informazioni sulle diverse luminosità di una scena), che in un'immagine che contenga solo la componente di colore, vedi Figura 2.

{{< insertImg align="center" url="fotografia-luminance-vs-chrominance-luminosita-colore.png" caption="Figura 2. Un'immagine (sulla destra) scomposta nella componente di luminosità (sulla sinistra) e di colore (al centro).">}}

Con la visione le immagini che si formano sulla retina hanno la caratteristicha di essere _latenti_, si formano per un istante e il successivo sono già state sostituite da altre che hanno preso il loro posto: il nostro occhio non ha la capacità di fissare un'immagine.

## La macchina fotografica
La **macchina fotografica** è lo strumento tecnologico che è in grado di rispondere a questa esigenza, possiede cioè la capacita di _fissare un'immagine su un supporto_.

{{< insertImg align="center" url="fotografia-lf-camera.jpg" caption="Figura 3. Un banco ottico.">}}

Storicamente nella **fotografia analogica** il supporto è un supporto *analogico*, ovvero sia una *pellicola* di celluloide su si trova spalmata un'*emulsione chimica* in cui i sali di alcuni elementi (cristalli di cloruro e bromuro di argento) sono in grado di *reagire all'esposizione alla luce* per aggregarsi e formare l'analogo chimico di un'immagine.
In Figura 4 si può vedere come i sali di bromuro di argento si scuriscono proporzionalmente alla quantità di luce ricevuta e possono così costituire il meccanismo di base per sviluppare una fotocamera in grado di registrare solo le differenti luminosità presenti in una scena – fotografia in _bianco e nero_.

{{< insertImg align="center" url="fotografia-salts.jpg" caption="Figura 4. Sali di argento prima di essere impressionati (sulla sinistra) e una volta che hanno reagito con la radiazione luminosa (sulla destra).">}}

Nelle **fotocamere digitali** il supporto è un *sensore*, ovvero sia un dispositivo in grado di trasformare l'energia luminosa in un [*segnale elettrico*](https://www.idrovolante.org/post/segnali-elettrici/#segnali-elettrici), che viene successivamente elaborato da un *processore* per trasformarlo in una *sequenza di simboli* (codice binario) che possono essere immagazzinati come file su un supporto di archiviazione (scheda SD etc).


Un **sensore** è formato da molte cavità disposte in righe e colonne a formare una _matrice di **fotositi**_, delle cavità in cui vengono "intrappolati" i _fotoni_ che raggiungono il sensore.

{{< insertImg align="center" url="fotografia-sensore-cavity-array-bayer-filtro.png" caption="Figura 5. Un sensore digitale è formato dalla matrice delle cavità (a sinistra). La radiazione luminosa viene scomposta nelle componenti rosso verde e blu attraveso dei filtri colorati – filtro di Bayer (al centro e sulla destra).">}}

Sul fondo di ciascuna cavità è presente un _fotodiodo_, un elemento di silicio che reagisce alla radiazione luminosa convertendo i **fotoni** (costituenti ultimi della luce) che lo colpiscono in elettroni: tanto maggiore è il numero dei fotoni che raggiungono la cavità, tanto maggiore sarà l'intensità della corrente elettrica che si genera.
Se il sensore fosse fatto semplicemente in questo modo sarebbe in grado di misurare l'intensità della radiazione luminosa ma non la componente di colore. Per ottenere questa informazione sopra ciascun fotodiodo si può mettere un filtro colorato che permetta il passaggio (_assorbimento_) solo dei fotoni con lunghezza d'onda corriposndente alla componente rossa, verde o blu della luce. I filtri sono disposti a formare una scacchiera come in Figura 5.

L'immagine in uscita dal sensore è una scacchiera colorata che un processore dovrà interpretare per convertirla in immagine visualizzile a monitor o pronta per essere stampata su supporto cartaceo.

## In pricipio era la _camera obscura_
Il principio di funzionamento di una macchina fotografica da un punto di vista ottico è analogo a quello della __camera obscura__: i raggi luminosi attraversano l'_ottica_ (o obiettivo) che li focalizza sul piano della pellicola (o del sensore) dove si forma l'immagine.

{{< insertImg align="center" url="fotografia-principio-funaionamento-camera-obscura.jpg" caption="Figura 6. Principio di funzionamento della camera obscura." >}}

Durante il suo percorso la luce all'interno dell'ottica attraversa il __diaframma__, un meccanismo formato da una serie di lamelle disposte a ventaglio rovesciato, che possono aprirsi (chiudersi) per lasciar passare una maggiore (minore) quantità di luce. 

{{< insertImg align="center" url="fotografia-macchina-fotografica-diaframma-otturatore.jpg" caption="Figura 7. Il diaframma di una macchina fotografica (sulla sinistra) e l'otturatore (sulla destra)." >}}

La pellicola è protetta dalla luce dalla __tendina dell'otturatore__, altrimenti verrebbe continuamente impressionata: questa si alza per un istante quando viene premuto il tempo di scatto, rimane aperta per un tempo pari al _tempo di esposizione_ durante il quale la pellicola si impressiona, dopo di che torna a chiudersi.

{{< insertImg align="center" url="fotografia-esposizione.jpg"  caption="Figura 8. Il risultato di diverse esposizioni alla luce: al centro l'immagine esposta correttamente, sulla sinistra l'immagine sovra-esposta e sulla destra l'immagine sotto-esposta." >}}

La quantità di luce che arriva sul supporto determina l'esposizione della fotografia. Per avere una "buona" fotografia, ovvero sia una fotografia correttamente esposta, la quantità di luce che raggiunge il supporto deve essere uguale a quella della scena inquadrata, vedi Figura 8. Per misurare la quantità di luce presente in una scena si utilizza l'__esposimetro__, uno strumento che misura la luce e ci indica quale diaframma impostare sulla macchina fotografica e quale tempo di scatto utilizzare. La coppia tempo/diaframma determina la quantità di luce che raggiungerà il supporto.


## Dall'antichità a oggi – storia della fotografia
L'antecedente della macchina fotografica è la **camera obscura**, già conosciuta nel 450 aC dai cinesi, conosciuta da Euclide e Aristotele nell'antica Grecia (ca. 350 aC) e studiata in maniera approfondita dal fisico arabo Ibn al-Haytham nel 1027.
La camera obscura è stata utilizzata anche da Leonardo da Vinci e dai pittori paesaggisti.

{{< insertImg align="center" url="fotografia-camera-obscura.jpg"  caption="Figura 9. Una camera obscura in una rapresentazione d'epoca." >}}

Nel frattempo gli _alchimisti_ già dal XII secolo avevano scoperto che alcuni sali di argento, per esempio il cloruro di argento, se esposti alla luce, reagivano scurendosi.

Nel 1826 a Le Gras, in Francia, **Josef Niepce** realizzò la prima fotografia, un'immagine dei tetti degli edifici visibili dalla finestra del suo studio (vedi Figura 10). La fotografia richiese un'esposizione di 8-12 ore e l'immagine si formava su una lastra di vetro su cui era stato spalmato del bitume di Giudea, una sostanza in grado di schiarirsi leggermente se esposta alla luce.

{{< insertImg align="center" url="fotografia-niepce.jpg"  caption="Figura 10. La prima fotografia scattata da Josef Niepce a Le Gras dai tetti del suo studio." >}}

Negli stessi anni anche **Louis Daguerre** in Francia, e **Henry Fox-Talbot** in Inghilterra, lavoravano allo sviluppo di supporti fotografici. In particolare Daguerre sviluppò il *dagherrotipo*, una lastra di vetro che veniva trattata con sostanze chimiche e successivamente sviluppata con vapori di mercurio, mentre Fox-Talbot mise a punto un metodo, basato su sali di cloruro di argento, che portava a realizzare un negativo su carta.

{{< insertImg align="center" url="fotografia-negativo.jpg"  caption="Figura 11. Il processo di sviluppo di una pellicola negativa." >}}

Nella fotografia si è poi affermato un negativo sotto forma di pellicola fotografica (vedi Figura 11), una lamina di plastica trattata con sostanze chimiche che viene successivamente sviluppata per ricavare un negativo riproducibile teoricamente un numero infinito di volte su un supporto cartaceo.


<!-- bibliografia
https://courses.lumenlearning.com/boundless-physics/chapter/the-human-eye/ 
https://photo.stackexchange.com/questions/26624/what-is-the-structure-of-a-photosite
https://www.cambridgeincolour.com/tutorials/camera-sensors.htm
-->