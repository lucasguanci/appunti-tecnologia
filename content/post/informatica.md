+++
date = "2020-10-22T09:10:11+02:00"
draft = false
title = "Informatica"
categories = [ "classi prime", "classi seconde" ]
tags = [ "informatica" ]
sidebar = false
+++

## Partiamo dal computer
Che cosa è un computer? Un __computer__ è una _macchina programmabile capace di eseguire un insieme di operazioni aritmetiche e logiche in maniera automatica_.

Pensiamo adesso a una calcolatrice e domandiamoci se questa è un computer: la risposta è negativa, infatti la calcolatrice esegue in automatico una serie di compiti ma non può essere istruita a svolgerne di nuovi; non è questo il caso di uno smartphone per cui si possono creare nuove app e neppure quello di uno smartwatch o di un frigorifero intelligente (_AI-based_) che con un po' di abilità possono essere riprogrammati per svolgere nuovi compiti.

### Architettura di Von Neumann
Un computer in genere è costruito implementando quella che si chiama l'__architettura di Von Neumann__.

{{< insertImg align="center" url="mcu-von-neumann.png" >}}

L’architettura di Von Neumann, presentata dal matematico e fisico __John Von Neumann__ a Princeton nel 1945, descrive l’architettura di un computer elettronico digitale costituito da:
- un’__unità centrale di elaborazione__ (CPU, Central processing Unit) che contiene al suo interno un’unità aritmetico-logica (ALU), i registri del processore e un’unità di controllo;
- una __memoria__ per immagazzinare sia dati che istruzioni;
- un __percorso__ (bus) per spostare le informazioni dal processore alla memoria;
- un meccanismo per l’__ingresso/uscita__ delle informazioni.

### Hardware
Da un punto di vista della macchina, dell'_hardware_ il funzionamento di un computer ruota dunque attorno al __processore__, che svolge le operazioni, e alla __memoria__, che serve per immagazzinare i dati.

{{< insertImg align="center" url="coding-periferiche.png" >}}

Il processore, a sua volta costituito dalla CPU (Central processing Unit), ALU (Arithmetic Logic Unit) e registri interni, è connesso da una parte a dei dispositivi per l'archiviazione delle informazioni, quali memoria RAM/ROM e disco rigido, dall'altra a un insieme di periferiche esterne che servono per fornire informazioni al computer (_periferiche di input_) e per ottenere informazioni dal computer (_periferiche di output_). Tra le periferiche di input troviamo, mouse, tastiera e scanner, mentre tra quelle di output il monitor, una stampante, un proiettore.

{{< insertImg align="center" url="coding-a9.jpg" >}}

### Le prime macchine calcolatrici
Le prime macchine che possono essere considerate come gli “antenati” dei moderni calcolatori sono stati semplici dispositivi per il calcolo come l’abaco (ca. 2400 a.C.), macchine per eseguire calcoli astronomici oppure i regoli-calcolatori (introdotti nel 1600).
{{< insertImg align="center" url="coding-antikythera.jpg" >}}
Dopo la costruzione della _Macchina Differenziale_ nel 1837 __Charles Babbage__ iniziò a lavorare alla _Macchina Analitica_, una macchina che incorporava una ALU, un meccanismo per il controllo del flusso delle operazione, cicli e istruzioni condizionali. 

{{< insertImg align="center" url="coding-macchina-analitica.jpg" >}}

Il progetto non fu mai completato ma di fatto la Macchina Analitica è stato il primo computer che sia stato progettato e in parte sviluppato. Per questa macchina __Ada Lovelace__, collaboratrice di Babbage, sviluppò quello che è considerato il primo programma per un computer.
Durante la Seconda Guerra Mondiale si ebbe un notevole sviluppo dei computer: nel 1938 la Marina militare degli Stati Uniti d’America sviluppò un computer analogico elettro-meccanico da montare a bordo di sottomarini e _Colossus_ fu il primo computer digitale programmabile che utilizzava valvole termoioniche (tubi a vuoto), che furono poi sostituite dall’avvento dei _transistor_ a partire dalla loro invenzione nel 1955.


## Numeri binari e logica binaria
Normalmente siamo abituati a contare e a rappresentare i numeri utilizzando dieci cifre {0,1,2,3,4,5,6,7,8,9} e facciamo uso delle decine, delle centinaia, delle migliaia e così via, in pratica utilizziamo quasi senza accorgercene quella che si chiama una _notazione posizionale in base 10_.

Consideriamo per esempio il numero 37698, che possiamo sempre leggere come 3 decine di migliaia, 7 migliaia, 6 centinaia, 9 decine e 8 unità; se utilizziamo le potenze possiamo dunque scriverlo come:
{{< center >}}
37698 = 3x10<sup>4</sup>+7x10<sup>3</sup>+6x10<sup>2</sup>+9x10<sup>1</sup>+8x10<sup>0</sup>
{{< /center >}}


Fin qui tutto bene, è così che pensiamo normalmente i numeri, ma un computer, come pensa i numeri?
Un computer pensa e rappresenta i numeri utilizzando due sole cifre {0,1} e le potenze con base-2, per es. 10001 (uno-zero-zero-zero-uno) è un numero binario.

I numeri infatti possono essere scritti in una base oppure in un'altra e esiste un modo per passare da una base a un'altra.


### Conversione da base-2 a base-10
Per convertire un numero da base-2 a base-10 partiamo dalla cifra sulla destra, che corrisponde alla potenza 2^0 e poi proseguiamo verso sinistra, avevdo cura di moltiplicare la cifra per la corrispondente potenza di 2.
{{< center >}}
10001 = 1x2<sup>0</sup>+0x2<sup>1</sup>+0x2<sup>2</sup>+0x2<sup>3</sup>+1x2<sup>4</sup> = 17
{{< /center >}}

### Conversione da base-10 a base-2
E' anche possibile convertire un numero da base-10 a base-2.
La _ricetta_ da seguire è la seguente:
1. cercare la più grande potenza di 2 che è minore o uguale al numero assegnato
2. segnare un 1 nella _casella_ corrispondente alla potenza trovata
3. eseguire la differenza tra il numero di partenza e il numero trovato
4. ripartire da 1

Per esempio consideriamo il numero 57 e iniziamo cercando la potenza di 2 più vicina a 57, cioè 2^5=32,
{{< center >}}
57 = 2<sup>5</sup>+...
{{< /center >}}
calcoliamo adesso 57-32=25, quale è la potenza di 2 più vicina a 25? 2^4=16
{{< center >}}
57 = 2<sup>5</sup>+2<sup>4</sup>+...
{{< /center >}}
continuiamo così, 25-16=9, per cui
{{< center >}}
57 = 2<sup>5</sup>+2<sup>4</sup>+2<sup>3</sup>+...
{{< /center >}}
9-8=1, per cui la potenza più vicina è proprio 2^0=1
{{< center >}}
57 = 2<sup>5</sup>+2<sup>4</sup>+2<sup>3</sup>+2<sup>0</sup>
{{< /center >}}
a questo punto dobbiamo fare 1-1=0 e quindi abbiamo finito,
{{< center >}}
(57)<sub>10</sub>=(111001)<sub>2</sub>
{{< /center >}}

Con una mano è anche possibile contare in base-2, utilizzando le dita come fossero cifre binarie: un dito vale 1 se è alzato, 0 se è ritratto, per cui con cinque dita è possibile contare fino a 31, e con dieci dita?

{{< insertImg align="center" url="coding-binary-counting.gif" >}}

## A cosa servono i numeri binari?
I numeri binari sono utili per rappresentare tutti quei fenomeni che sono caratterizzati da due soli possibili stati.
Consideriamo per esempio il lancio di una moneta, può uscire testa oppure croce e posso rappresentare testa come 1 e croce come zero: se dopo cinque lanci ho avuto la sequenza testa-testa-croce-testa-croce potrei scriverla in binario come 11010. Allo stesso modo se tengo traccia nel tempo delle giornate in cui è piovuto potrei scrivere su un'agenda pioggia-sole-sole-pioggia-pioggia-pioggia e così via, gli stati possibili sono sempre solamente due –pioggia oppure sole–, per cui potrei rappresentare la sequenza come pioggia-1 e sole-0, ovvero sia 100111.

Se adesso considero un cavo elettrico, questo può essere percorso da corrente (1) oppure non-essere percorso da corrente (0). Vedremo tra poco che un computer digitale è fatto di  minuscoli circuiti che si comportano come interruttori che possono essere chiusi, fanno passare corrente, oppure aperti non-fanno passare corrente. La logica binaria è dunque la scelta naturale per rappresentare il comportamento di una macchina così fatta.

## Il computer digitale
Un __computer digitale__, come quelli che utilizziamo in genere oggi, si basa su un’elettronica digitale che implementa l’_[algebra di Boole]({{< ref "algebra-di-boole.md" >}})_ (algebra booleana) e utilizza una rappresentazione binaria delle informazioni.

### Informazioni
Cosa sono le informazioni? Le **informazioni** (_data_) per un computer sono tutto quello che è in grado di ricevere in input, elaborare al suo interno e restituire in output.

{{< insertImg align="center" url="coding-binary.png" >}}

Se premo dei tasti sulla tastiera, la sequenza di tasti premuti rappresenta delle informazioni, così lo spostamento del puntatore del mouse e la pressione del tasto destro o sinistro sono informazioni in ingresso nel computer, come pure il gesto fatto sul display di un monitor touch; informazioni sono anche i suoni che riceve un [microfono](https://idrovolante.org/post/microfono/) e che poi saranno convertiti in [segnali elettrici](https://idrovolante.org/post/segnali-elettrici/), oppure il segnale elettrico trasmesso agli altoparlanti perché lo convertano in onde sonore, le immagini che si formano sul display di un monitor e i caratteri che costituiscono un documento.

{{< insertImg align="center" url="coding-audio-adc-dac-2.png" >}}

Tutti questi dati (queste informazioni) vengono trasformati e elaborati dal computer come sequenze di zeri e uni, quindi **un computer vede e pensa le informazioni come numeri binari**.


### Operatori logici e porte logiche
Con i numeri binari, oltre alle operazioni aritmetiche classiche si possono fare anche **operazioni logiche**.
Gli operatori logici fondamentali sono **AND**, **OR** e **NOT**, descritti dalle relative tabelle di verità, a cui corrispondono le **porte logiche** che hanno il loro stesso nome logic-AND, logic-OR e logic-NOT.

{{< insertImg align="center" url="mcu-boolean-algebra.gif" >}}

Tutti i circuiti del processore di un computer sono costituiti da una combinazione di porte logiche, come se fosse fatto da miliardi di interruttori che possono essere accesi oppure spenti.

{{< insertImg align="center" url="coding-and-gates.jpg" >}}

Un computer vede e pensa le informazioni come numeri binari perché nella sua natura intima è esso stesso costituito da componenti elettronici che sono di fatto interruttori (i [**transistor**](https://idrovolante.org/post/drogaggio-silicio/)) che possono avere due soli stati: _interruttore chiuso/passa corrente_, **1**, oppure _interruttore aperto/non-passa corrente_, **0**. 
I transistor vengono poi combinati assieme per realizzare le porte logiche e permettere così alla macchina di eseguire tutte le operazioni logiche e aritmetiche in base-2 che gli permettono di ricevere, elaborare e restituire tutte le informazioni su cui lavora.

