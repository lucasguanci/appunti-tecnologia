+++
date = "2022-03-30T09:39:46+02:00"
draft = false
title = "Onde Sonore"
categories = [ "classi terze" ]
tags = [ "elettro-magnetismo", "fisica", "onde", "musica" ]
sidebar = false

+++

## Perturbazioni e onde
Le **onde sonore** sono una _perturbazione delle molecole che compongono l'aria_ che si propaga come vibrazione da una sorgente a un ricevitore.
La _sorgente_ è un oggetto capace di vibrare, per esempio uno **strumento musicale**, e il _ricevitore_ può essere la membrana del timpano del nostro orecchio, che viene messa in vibrazione dalle onde sonore che la colpiscono.

{{< insertImg align="center" url="onde-sonore-propagazione-densita.png" caption="Figura 1. Vibrazione delle molecole d'aria investite da un'onda sonora" >}}

Se in Figura 1 osserviamo le molecole d'aria soggette a una vibrazione possiamo vedere come, fissato un punto nello spazio, le molecole nel tempo subiscano una _compressione_ che si alterna a una _rarefazione_, che risulta in una __variazione di densità__ del mezzo.
In pratica, se fossimo in grado di osservare un gruppo di molecole vicine, le vedremmo oscillare in maniera alternata in avanti e indietro lungo la direzione di propagazione della perturbazione.

Se rappresentiamo lo spostamento in funzione del tempo di un gruppo di molecole attorno alla loro posizione di riposo otteniamo una __sinusoide__ (_onda sinusoidale_) caratterizzata da un _pattern_ che si ripete a intervalli regolari nel tempo – _periodicità_ dell'oscillazione, vedi Figura 2.

## Onde sinusoidali
{{< insertImg align="center" url="onde-sonore-sinusoide.png" caption="Figura 2. Onde sinusoidali.">}}

Un'__onda sinusoidale__ come quella rappresentata in Figura 2 è caratterizzata da un _pattern_ (ciclo completo o _periodo_ della sinusoide) che si ripete un preciso numero di volte ogni secondo – _frequenza_ dell'onda, misurata in Hertz \[Hz\].
Un'onda di questo tipo, che può essere caratterizzata dalla sua frequenza di vibrazione è un __tono puro__, come quello prodotto dalla vibrazione di un _diapason_ (440Hz).

[Generatore di toni puri con Pure Data](https://pdwebparty.herokuapp.com/?url=https://raw.githubusercontent.com/lucasguanci/puredatapatches/main/pdwp-harmonic-oscillator-gui.pd)


## Oscillazioni composte

### Strumento musicale
{{< insertImg align="center" url="onde-sonore-oboe.png" caption="Figura 3. Registrazione della vibrazione generata da un oboe: (a) andamento dell'oscillazione nel tempo; (b) frequenze caratteristiche dell'oscillazione.">}}

Se registriamo l'oscillazione d'aria prodotta dalla vibrazione di aria generata da uno strumento musicale, per esempio un _oboe_ come in Figura 3-a, possiamo vedere che l'andamento nel tempo dell'oscillazione ha una sua periodicità – _timbro_ dello strumento – ma non è più rappresentato da una vibrazione semplice di tipo sinusoidale.
In realtà è possibile ricostruire questa vibrazione sovrapponendo più toni puri di con diverse frequenze caratteristiche, vedi Figura 3-b, con una tecnica del tipo _Fast Fourier Transform_.

[Generatore polifonico con Pure Data](https://pdwebparty.herokuapp.com/?url=https://raw.githubusercontent.com/lucasguanci/puredatapatches/main/pdwp-poly-harmonic-oscillator--wo-vco.pd)

### Voce 
Se adesso consideriamo la voce umana, in Figura 4 possiamo vedere la registrazione di un campione di voce con l'ampiezza registrata in funzione del tempo e con il contenuto di frequenze (_spettro_ del segnale).

{{< insertImg align="center" url="onde-sonore-voce.png" caption="Figura 3. Registrazione di un campione di voce umana: (a) andamento dell'oscillazione nel tempo; (b) frequenze caratteristiche dell'oscillazione.">}}

Possiamo osservare che non esiste un pattern che si ripete invariato nel tempo, il segnale infatti non è di tipo sinusoidale: è comunque possibile calcolarne il contenuto di frequenze e vedere come siano presenti un continuo di frequenze, la maggior parte delle quali è contenuta nell'intervallo 200-5000Hz.
