+++
date = "2019-10-14T17:52:05+02:00"
draft = false
title = "Segnali e segnali elettrici"
categories = [ "classi seconde", "classi terze" ]
tags = [ "elettro-magnetismo", "informatica", "elettronica" ]
sidebar = false

+++

## Segnali
In natura i _segnali_ possono essere delle azioni compiute da un organismo per avvisare o mettere in allerta altri organismi, per esempio possiamo avere il rilascio di sostanze chimiche da parte di piante per segnalare la presenza di un predatore, oppure possiamo pensare ai suoni emessi dagli animali per richiamare altri animali per segnalare la presenza di cibo o di un pericolo.
Anche all'interno degli organismi è presente un sistema di segnalazione a livello delle cellule.

{{< insertImg align="center" url="segnali--mychorrhizae.jpg" caption="Figura 1. Le micorrize formano una rete di segnalazione tra le piante.">}}

Un **segnale** può essere definito in generale come la _variazione nel tempo di una grandezza osservabile associata a un fenomeno fisico_.
I segnali possono essere meccanici, idraulici, pneumatici, ottici, di temperatura etc.

Nella teoria dei segnali un segnale in genere è una funzione a cui è associata un'_informazione_ su un fenomeno. 
Qualsiasi quantità che varia nel tempo o nello spazio può essere impiegata come un segnale per scambiare messaggi tra due o più osservatori.

In generale in ingegneria i segnali vengono forniti da un **sensore** e spesso la forma originale di un segnale viene convertita in un altro tipo di energia attraverso un **trasduttore**, per cui si parla di __segnali elettrici__. Per esempio un microfono converte un segnale acustico in una tensione variabile nel tempo e un altoparlante svolge la funzione inversa, convertendo una corrente elettrica alternata nella vibrazione di una membrana.

## Segnali analogici e digitali
Consideriamo adesso lo scorrere del tempo indicato da un **orologio meccanico** (sulla sinistra in Figura 2) in cui le lancette percorrono la circonferenza del quadrante dell'orologio. Il loro movimento è continuo e tocca tutti i punti della circonferenza: si stabilisce così un'_analogia_ diretta tra il movimento delle lancette e lo scorrere del tempo.

{{< insertImg align="center" url="segnali-display-orologio-meccanico-analogico.png" caption="Figura 1. Display di un orologio meccanico (sinistra) e display digitale (destra).">}}

Con riferimento alla Figura. 3 possiamo considerare la registrazione di un **sismogramma** effettuata da un _sismografo_, la traccia grafica del sismogramma corrisponde all'escursione nel tempo di un pennino che è solidale al terreno e che oscilla in _analogia_ allo spostamento del terreno, lasciando in ogni istante una traccia di ampiezza tanto maggiore quanto più grande è l'energia sismica che investe il sismografo.

{{< insertImg align="center" url="segnali-sismogramma.png" caption="Figura 3. Sismogramma.">}}

Se invece consideriamo per un attimo un'**elettrocalamita** alimentata da una batteria a 9V e disegniamo un diagramma in cui registriamo nel tempo la sua tensione, vediamo che l'andamento della tensione sarà alternativamente 9V o 0V in funzione del fatto che l'interruttore permetta o meno il passaggio della corrente: il segnale elettrico registrato ha una natura _discreta_ e non assume più un'infinità di valori ma solo due distinti valori di tensione.

Adesso consideriamo un orologio dotato di un **display elettronico** in cui lo scorrere del tempo viene rappresentato da un indicatore dei secondi che visualizza un numero che può assumere un insieme finito (_discreto_) di valori (i numeri interi da 0 a 59) e allo stesso modo l'indicatore dei minuti esprime un numero tra 0 e 59, mentre quello delle ore un numero compreso tra 0 e 23.
Lo scorrere del tempo non viene più rappresentato in maniera analogica ma **discreta**, ovvero sia non esiste più un'infinità di punti toccati dalle lancette corrispondente all'infinità di istanti che costituiscono lo scorrere del tempo, ma il passaggio da un istante a un altro avviene per salti: la rappresentazione del tempo che otteniamo con uno strumento di questo tipo è di tipo **digitale**.

## Segnali elettrici
In generale i __segnali elettrici__ rappresentano la misura di _tensione_ (differenza di potenziale) che si sviluppa ai capi di un sensore.
Un **sensore** è un dispositivo capace di prendere in ingresso (_input_) una grandezza fisica e restituire in uscita (_output_) una tensione elettrica.
In pratica un sensore elettrico reagisce alle variazioni di una grandezza fisica fornendo in uscita una tensione proporzionale alla grandezza fisica osservata.

Nel caso di un sensore di temperatura, ad esempio, la differenza di potenziale misurata ai capi del sensore (tensione variabile nel tempo) sarà proporzionale alla temperatura dell'ambiente in cui si trova, vedi Figura 4.

{{< insertImg align="center" url="segnali-temperatura.png" caption="Figura 4. Andamento della temperatura misurata nel tempo.">}}

In generale possiamo definire un **segnale elettrico digitale** come una _registrazione a intervalli prefissati nel tempo_ di un fenomeno in cui, per ogni istante, la grandezza misurata può assumere solo un _valore all'interno di un numero finito di valori_ (vedi Figura 5).

{{< insertImg align="center" url="segnali--segnale-digitale.png" caption="Figura 5. Segnale digitale, i valori di tensione sono localizzati attorno alle soglie superiore e inferiore.">}}

I circuiti elettronici digitali, per esempio l'elettronica di un computer oppure quella dei dischi ottici si basa su segnali elettrici digitali che utilizzano due soli valori (rappresentazione binaria delle informazioni) e prendono il nome di **segnali logici o binari**.

E' possibile ottenere una rappresentazione digitale di un fenomeno fisico (oppure _digitalizzare_ una registrazione analogica) attraverso un **campionamento** a intervalli prefissati del fenomeno in cui un insieme (_banda_) di valori verranno condensati in un unico valore registrato (digitalizzazione del segnale) che sarà costituito alla fine da una serie di valori corrispondenti al numero finito di valori che il segnale può assumere, vedi Figura 6.

{{< insertImg align="center" url="segnali--campionamento-segnale-analogico.png" caption="Figura 6. Un segnale digitale può essere ottenuto attraverso il campionamento di un segnale analogico.">}}


<!--  VECCHIA VERSIONE DEL POST -->
<!--

Se consideriamo il movimento delle lancette di un orologio, il loro scorrere stabilisce una relazione di analogia con il trascorrere del tempo.
In un orologio come quello in Figura XX-a, orologio _analogico_, le lancette si muovono nel quadrante dell'orologio e possono occupare un'infinità di valori corrispondenti agli infiniti punti della circonferenza.
In Figura XX-b viene mostrato il display _digitale_ di un orologio, in cui le cifre del display cambiano ogni secondo e i valori che possono assumere corrispondono a un insieme limitato (60 elementi per i secondi e per i minuti, 24 per le ore).




# Segnali e segnali elettrici
In generale un segnale è una funzione matematica che porta con sé informazioni su un fenomeno fisico.
Un __segnale elettrico__ in particolare rappresenta una qualsiasi grandezza fisica che varia nel tempo e fornisce informazioni sul comportamento di un fenomeno.


In Figura 1 è riportato un _sismogramma_, ovvero sia la trascrizione su carta di un segnale _meccanico_ associato a un terremoto (figura in alto), mentre in Figura 2 si può vedere l'andamento della temperatura nel tempo registrato da un sensore di temperatura è un segnale _elettrico_ (figura in basso).

In generale i __segnali elettrici__ rappresentano la misura di _tensione_ (differenza di potenziale) che si sviluppa ai capi di un sensore.
Un **sensore** è un dispositivo capace di prendere in ingresso (_input_) una grandezza fisica e restituire in uscita (_output_) una tensione elettrica.
In pratica un sensore elettrico reagisce alle variazioni di una grandezza fisica fornendo in uscita una tensione proporzionale alla grandezza fisica osservata.
Nel caso del sensore di temperatura, ad esempio, la differenza di potenziale misurata ai capi del sensore sarà proporzionale alla temperatura dell'ambiente in cui si trova.

# Segnali elettrici analogici e digitali.
Abbiamo visto che un segnale è la registrazione nel tempo della tensione corrispondente a un qualche fenomeno fisico che viene registrato da un sensore.
Se la registrazione avviene in maniera _continua_, ovvero sia senza interruzioni nel tempo, siamo in presenza di un __segnale analogico__ (linea continua grigia nel diagramma in basso), se invece la registrazione avviene a intervalli prefissati di tempo (_campionamento_) siamo in presenza di un __segnale digitale__ (linee verde nel diagramma in Figura 3).


## Segnali logici
In un __sistema digitale__ si utilizzano solo valori ben definiti (_discreti_) e in generale un segnale può assumere solo due valori: questo tipo di segnale è un __segnale logico__ (o segnale binario), vedi Figura 4.
Un segnale logico viene rappresentato da due livelli di tensione, in generale uno prossimo allo zero (riferimento di _terra_) e l'altro vicino alla tensione di alimentazione.

 -->