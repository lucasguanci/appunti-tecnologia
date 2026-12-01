+++
date = "2024-10-25T14:46:48+02:00"
draft = false
title = "Elementi di elettronica"
categories = [ "classi prime", "classi seconde", "classi terze" ]
tags = [ "elettronica", "laboratorio", "elettricità" ]
sidebar = false
+++

# Elementi di Elettronica 1

## Atomi
Gli **atomi** sono i costituenti di base di tutto ciò che si trova nel mondo.
sono particelle piccolissime (10<sup>-10</sup>m=100pm) – un capello è largo come un milione di atomi di carbonio – ma fondamentali, perché sono gli ingredienti di base di cui è fatta l'aria che respiriamo, il cibo che mangiamo, gli oggetti che utilizziamo quotidianamente. 
Gli atomi si possono combinare assieme per dar luogo a sostanze diverse quali acqua, metalli, ma anche esseri viventi quali piante e animali e.. anche noi siamo costituiti da miliardi di miliardi di atomi!
Gli atomi a loro volta sono fatti da particelle ancora più piccole chiamate _elettroni_, _protoni_ e _neutroni_.

In realtà la maggior parte dell'atomo è costituita di vuoto, infatti il 99.99% della massa di un atomo è condensato nel **nucleo**, che occupa una parte infinitesimale dell'atomo ed è costituito da particelle con carica elettrica positiva, i **protoni**, e da particelle elettricamente neutre, i **neutroni**; nello spazio vuoto attorno al nucleo si muovono gli **elettroni**, particelle con carica elettrica negativa, legati al nucleo da _forze elettromagnetiche_ – protoni e neutroni nel nucleo sono tenuti assieme da _forze nucleari_. 
I vari elementi presenti in natura (specie chimiche) si distinguono in base al numero di protoni presenti nel loro nucleo.

## Thomson e la scoperta dell'elettrone
Nel 1897 **J. J. Thomson** scoprì che i _raggi catodici_ potevano essere deflessi da campi elettrici e magnetici, il che significa che i raggi catodici non sono una forma di luce ma sono costituiti da particelle elettricamente cariche, e la loro carica, data la direzione in cui venivano deviati, era negativa. Queste particelle furono in seguito chiamate elettroni, poiché sono le particelle che trasportano l'elettricità.

Thomson mostrò che la **corrente elettrica** è un flusso ordinato di elettroni che si spostano da un atomo a un altro e che, quando non è presente alcuna corrente elettrica, la carica negativa deve essere bilanciata da una qualche sorgente di carica positiva – atomo _elettricamente neutro_.

L'esistenza di un nucleo, in cui fosse concentrata la carica positiva, fu scoperta da un allievo di Thomson, **Ernest Rutherford**, in una serie di esperimenti condotti tra il 1908 e il 1913.
Il neutrone infine, venne scoperto dal **James Chadwick** nel 1932.

## Elettroni in movimento nei metalli
Nei **metalli** gli atomi che costituiscono il materiale sono disposti nello spazio secondo una struttura  ordinata, se immaginiamo una griglia possiamo pensare che gli atomi occupino i nodi del reticolo. Inoltre gli _elettroni esterni_ di ciascun atomo sono liberi di muoversi nello spazio intorno all'atomo: il moto è di fatto un moto con direzione casuale ma, in certe condizioni, gli atomi possono iniziare a muoversi in maniera ordinata all'interno del materiale, seguendo tutti la stessa direzione e lo stesso verso di movimento. 

{{< insertImg align="center" url="elementi-elettronica--atomi-metalli.png" caption="Nei metalli gli atomi sono disposti in maniera ordinata. Sulla sinistra, gli elettroni esterni sono liberi di muoversi; sulla destra, sotto l'azione di un campo elettrico gli elettroni iniziano a muoversi in maniera ordinata.">}}


Questo avviene per esempio quando alle estremità di un conduttore metallico viene applicato un _campo elettrico_, per esempio grazie alla **differenza di potenziale**, **V** [V] (o **tensione**), generata da una __batteria__: in queste condizioni gli atomi iniziano a muoversi in maniera ordinata all'interno del conduttore. 
Questo _movimento ordinato di elettroni_ è una **corrente elettrica** e l'intensità del movimento (data dal numero di elettroni in movimento e dalla velocità con sui si muovono), determina l'**intensità della corrente**, **I** [A].

Ciascun materiale offre una resistenza al fluire degli elettroni, questa resistenza è specifica del materiale e si chiama **resistenza elettrica**, **R** [Ohm].

Le tre **grandezze elettriche fondamentali** – tensione, intensità di corrente e resistenza – sono legate da una relazione, la **legge di Ohm**, introdotta dal fisico tedesco _Georg Ohm_ nel 1837, che stabilisce che l'intensità di corrente è data dal rapporto tra la tensione applicata agli estremi del conduttore e la sua resistenza, 

{{< center >}}
I = V / R
{{< /center >}}


## Batteria
Una **batteria** è un dispositivo elettro-chimico in cui gli elettroni liberi vengono concentrati in una regione dello spazio, **polo negativo** della batteria, lasciando gli atomi presenti all'altra estremità della batteria con una mancanza (_difetto_) di elettroni (ioni positivi).

{{< insertImg align="center" url="elementi-elettronica--batteria.png" caption="In una batteria si creano due regioni con diversa carica elettrica, il polo negativo, dove si addensano gli elettroni liberi di muoversi e il polo positivo, caratterizzato dalla presenza di ioni positivi.">}}

Se i due poli della batteria vengono connessi tramite un conduttore metallico (quale per esempio un cavo elettrico), gli elettroni presenti nel conduttore si muoveranno, in direzione opposta al polo negativo, come a cercare di riequilibrare lo sbilanciamento di carica creato dalla batteria.
Questo flusso di elettroni – **corrente elettrica** – prosegue fino a quando la batteria riesce a separare due regioni dello spazio, una in cui è presente un eccesso di elettroni da una in cui gli elettroni sono in difetto, in pratica fin quando la batteria è carica.

<!-- La differenza di potenziale è la quantità di lavoro necessaria per spostare una carica elettrica all'interno di un campo elettrico, tra due punti nello spazio. -->

## Breadboard
La **breadboard**, o **basetta sperimentale**, permette di realizzare dei prototipi di circuiti elettronici inserendo i componenti direttamente nella basetta, senza bisogno di effettuare saldature.

{{< insertImg align="center" url="elementi-elettronica--breadboard.png" caption="Una basetta di prototipazione, o breadboard. In basso a destra, un circuito realizzato su un tagliere per il pane.">}}

Una breadboard in generale ha in alto (e in basso) due _linee di alimentazione_ (_power rails_), i cui fori, per ciascuna riga, sono collegati assieme sotto la breadboard da una piastra di rame.
Gli altri punti sono disposti per metà nella parte superiore e per metà nella parte inferiore della basetta. I fori che appartengono alla stessa colonna sono collegati tra di loro, in pratica rappresentano lo stesso punto.


# Laboratorio di elettronica 1

## Circuito
Affinchè la corrente possa scorrere è necessario avere un __percorso chiuso__ lungo il quale gli elettroni possano muoversi.

{{< insertImg align="center" url="elementi-elettronica--batteria-corrente-elettrica.png" caption="Un conduttore unisce il polo positivo e quello negativo di una batteria realizando un percorso chiuso lungo il quale possono scorrere gli elettroni. Notare la presenza di una resistenza per limitare la corrente di corto circuito.">}}

In tutti i **circuiti elettrici** dovrà quindi essere realizzato un percorso chiuso che parte dal __polo positivo__ della batteria per chiudersi sulla __terra__ (o massa) – rappresentata in genere dal polo negativo della batteria.

## Circuito con batteria, LED e resistenza
Un circuito di base che possiamo realizzare è quello costituito dagli elementi necessari all'accensione di un **LED** (_Light Emitting Diode_).

{{< insertImg align="center" url="elementi-elettronica--circuito-R-led.png" caption="Il circuito per l'accensione di un LED; sulla sinistra lo schema del circuito, sulla destra il circuito montato su breadboard.">}}

In particolare possiamo utilizzare due batterie tipo AA da 1.5V (_V<sub>cc</sub>_), una resistenza _R1_ da 48 Ohm e un LED (rosso, verde o giallo).
Affinché il LED si accenda è necessario che tra i suoi _piedi_ sia presente una tensione maggiore a circa 1.8V e per limitare la corrente che lo attraversa inseriamo una resistenza in serie al LED.

## Circuito con batteria, interruttore, LED e resistenza
Modifichiamo adesso il cricuito precedente in modo che si possa regolare l'accensione del LED agendo su un __interruttore__.
L'interruttore è del tipo _momentaneo_, ovvero sia permette il passaggio della corrente solo mentre è premuto.
Scopo dell'interruttore è dunque quello di interrompere (_aprire_) il circuito, impedendo il passaggio degli elettroni.

{{< insertImg align="center" url="elementi-elettronica--circuito-switch-R-led.png" caption="Il circuito per l'accensione di un LED comandato da un interruttore; sulla sinistra lo schema del circuito, sulla destra il circuito montato su breadboard e una rappresentazione del meccanismo interno dell'interruttore.">}}

### Led in serie e in parallelo
E se volessimo aggiungere un altro LED?
E' possibile aggiungere un secondo LED in _serie_ o in _parallelo_ al primo.
In generale due **componenti in serie** sono attraversati dalla stessa corrente (**I<sub>1</sub>=I<sub>2</sub>**), mentre ai capi di due **componenti in parallelo** si trova la stessa tensione (**V<sub>1</sub>=V<sub>2</sub>**).

{{< insertImg align="center" url="elementi-elettronica--led-serie-parallelo.png" caption="Due LED in serie sono attraversati dalla stessa corrente (I1=I2), mentre ai capi di due LED in parallelo è presente la stessa tensione (V1=V2).">}}

