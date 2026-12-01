+++
date = "2019-04-08T09:41:18+02:00"
draft = false
title = "Movimento e Forze"
categories = [ "classi seconde", "classi terze" ]
tags = [ "fisica" ]
sidebar = false

+++

# Movimento e posizione
Per determinare la __posizione__ di un corpo dobbiamo introdurre un _sistema di riferimento_. consideriamo per esempio il vagone di un treno che si muove lungo un binario dritto, come possiamo descrivere la sua posizione? 
Per prima cosa dobbiamo fissare un punto rispetto a cui misurarla, l'_origine del sistema di riferimento_, quindi misurare la distanza del vagone da questo punto.
In generale per determianre la posizione di un corpo dobbiamo tracciare la retta che congiunge l'origine del sistema di riferimento con il corpo e poi misurare la distanza del corpo dall'origine.
{{< insertImg align="center" url="moto-vettore.-posizione.png" >}}

Lo __spostamento__ invece è la variazione della posizione tra due istanti di tempo: se indichiamo con x<sub>0</sub> la posizione iniziale e con x<sub>f</sub> la posizione iniziale, lo spostamento si indica con 
{{< center >}}
&Delta;x = x<sub>f</sub> - x<sub>0</sub>. 
{{< /center >}}
{{< insertImg align="center" url="moto-metropolitana.jpg" >}}

Se vogliamo tener traccia di come varia la posizione nel tempo conviene introdurre un diagramma in cui sull'asse delle ascisse misuriamo il tempo e su quello delle ordinate la posizione corrispondente a quel determinato istante di tempo.
{{< insertImg align="center" url="moto-diagramma-spazio-tempo.png" >}}

# Velocità
Pensiamo adesso a due biciclette che percorrono una pista ciclabile e misuriamo la loro posizione in un determinato istante di tempo e misuriamo poi la loro posizione dopo 10s: nell'intervallo di tempo considerato la prima ha compiuto 40m, la seconda 80m, quale delle due si è spostata più rapidamente?
La grandezza fisica che descrive la rapidità di spostamento è la __velocità__,  definita come la variazione della posizione di un oggetto nell'intervallo di tempo considerato, oppure equivalentemente come il rapporto tra la variazione della posizione e l'intervallo di tempo in cui questa variazione avviene, in formula:
{{< center >}}
v =  &Delta;x / &Delta; t = <br />
&nbsp;&nbsp; = x<sub>f</sub> - x<sub>0</sub> / t<sub>f</sub> - t<sub>0</sub>. 
{{< /center >}}
La velocità si esprime in m/s.
A questo punto possiamo calcolare la velocità delle due biciclette dell'esempio precedente, 

v<sub>bici 1</sub>  = 45/10 = 4.0m/s
v<sub>bici 2</sub>  = 80/10 = 8.0m/s

Come la posizione La velocità è una grandezza vettoriale, ovvero sia è caratterizzata da una _direzione_, un'_intensità_ e un _verso_.

Nell'universo esiste una velocità massima, è quella che percorre la luce nel vuoto, pari a 299792458 m/s.

# Accelerazione
Consideriamo adesso una biciletta che si muove a velocità costante pari a 20km/h;  a un certo punto il ciclista inizia a pedalare più velocemente fino a raggiungere una velocità di 28km/h, possiamo essere interessati alla variazione di velocità in questo intervallo di tempo: questa grandezza è l'__accelerazione__:
{{< center >}}
a =  &Delta;v / &Delta; t = <br />
&nbsp;&nbsp;  = v<sub>f</sub> - v<sub>0</sub> / t<sub>f</sub> - t<sub>0</sub>. <br />
{{< /center >}}
L'accelerazione si misura in m/s<sup>2</sup>. 
Se un corridore parte da fermo con velocità nulla e dopo 20s corre alla velocità di 4m/s, quale è la sua accelerazione?
a  = 4 - 0 / 20 - 0 = 0.2m/s<sup>2</sup>. 

# Principio di inerzia, forze e lavoro

## Principio di inerzia
Seguendo l'intuizione di Galileo nel 1686 Isaac Newton introduce il **principio di inerzia** (prima legge di Newton) che afferma che un corpo permane nel suo stato di quiete o di moto rettilineo uniforme a meno che non intervenga una forza esterna a modificare lo stato.
Quindi se non ci sono forze risultanti che derivano da azioni non bilanciate su un oggetto, la velocità dell'oggetto rimane costante (&Delta;v=0); altrimenti la velocità varia secondo la *seconda legge di Newton*.

## Seconda legge di Newton
La **seconda legge di Newton** stabilisce che la variazione di velocità di un corpo dipende dalla risultante delle azioni –*forze*– che agiscono su quel corpo.

## Che cosa è una forza in fisica?
Con la seconda legge di Newton una **forza** viene definita come  un'azione che, se non trova opposizione, è in grado di cambiare il moto di un corpo.
Possiamo scrivere in formule la seconda legge di Newton come:
{{< center >}}
m &middot; &Delta;v / &Delta;t = R<sup>ext</sup><br />
{{< /center >}}
dove _m_ è la massa del corpo, _&Delta;v/&Delta;t_ la variazione di velocità nell'intervallo di tempo considerato (_accelerazione_ del corpo) e _R<sup>ext</sup>_ la risultante delle azioni che agiscono sul corpo.

Pensiamo infatti un attimo a cosa succede quando applichiamo una forza ___F___ a un corpo dotato di massa _m_:
- il cambiamento di velocità _&Delta;v_ del corpo aumenta all'aumentare dell'intervallo di tempo _&Delta;t_ in cui la forza viene esercitata;
- più grande è la forza, maggiore la variazione di velocità;
- più grande è il corpo, maggiore la forza necessaria per modificare la sua velocità (per accelerarlo).

Si può scrivere la proporzionalità tra la forza e la variazione di velocità come 

{{< center >}}
F &middot; &Delta;t = m &middot; &Delta;v
{{< /center >}}

La formula esprime il fatto che una **forza** è un'azione in grado di modificare la velocità di un corpo dotato di massa (seconda legge di Newton), ovvero sia di variare la sua _accelerazione_, secondo la legge
{{< center >}}
<b>a</b>  = <b>F</b> / m
{{< /center >}}
In maniera intuitiva possiamo pensare una forza come l'azione di spingere o tirare un oggetto. Anche una forza, come già la posizione e la velocità è una grandezza vettoriale: è cioè dotata di intensità, direzione e verso.

{{< insertImg align="center" url="moto-push-pull.png" >}}
{{< insertImg align="center" url="moto-diagramma-forze.jpg" >}}

## Lavoro
Il **lavoro** è il prodotto di una forza per uno spostamento e si misura in Joule [J], in formule:

{{< center >}}
L = F &middot; s
{{< /center >}}

dove _F_ è la forza che agisce sul corpo e _s_ lo spostamento del corpo.

Se per esempio consideriamo il caso di un signore che trascina un carretto, il lavoro è pari alla forza che l'uomo esercita per spostare il carretto moltiplicata per la lunghezza dello spostamento che viene effettuato.
&Egrave; importante osservare che il lavoro corrisponde all'energia che l'uomo trasferisce al carretto per permetterne lo spostamento (vedi [Energia](https://idrovolante.org/post/energia)).
