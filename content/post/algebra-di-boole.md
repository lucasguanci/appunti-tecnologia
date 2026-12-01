+++
date = "2017-10-30T06:49:53+01:00"
draft = false
title = "Algebra di Boole"
categories = [ "classi seconde" ]
tags = [ "informatica" ]
sidebar = false

+++

# Insiemi
Un **insieme** è una collezione (non ordinata) di oggetti, chiamati *elementi* dell'insieme.
{{< center >}}
X = { cane, patata, 3, mario }<br>
X = { 2, 9, 7, 5, 11, ... }
{{< /center >}}

A volte un insieme è determinato da una *proprietà*, nel senso che gli elementi che appartengono all'insieme hanno (godono) della proprietà *P*.
{{< center >}}
X = { x t.c. x ha la proprietà P }
{{< /center >}}
per es. l'insieme dei numeri pari

{{< center >}}
X = { x t.c. x è pari } = { 2,4,6,8,... }
{{< /center >}}
Una volta definita una proprietà *P* per un insieme X, è possibile dire se un elemento appartiene o meno all'insieme X.

E' utile introdurre due insiemi particolari, l'*insieme universale U*, ovvero sia l'insieme costituito da tutti gli elementi, e l'*insieme nullo* &empty; (o vuoto), un insieme che non contiene alcun elemento.

Un altro insieme importante è l'*insieme complementare* (o complemento) di X, definito come l'insieme di tutti gli elementi dell'insieme universale che non sono elementi di X,
{{< center >}}
X<sup>c</sup> = { x &isin; U t.c x &notin; X}
{{< /center >}}

## Combinazioni di insiemi
Gli insiemi possono essere combinati insiemi secondo alcune regole, in particolare, dati due qualsiasi insiemi X e Y si possono definire le seguenti operazioni:

- l'*unione* degli insiemi X e Y è definita come l'insieme degli elementi che sono in X, Y o in entrambi, si indica come *X+Y*;

- l'*intersezione* di X e Y è l'insieme degli elementi che sono contemporaneamente in X e Y, e si indica come *X &sdot; Y*

## Diagrammi di Venn
Una rappresentazione utile per gli insiemi e le operazioni tra insiemi è quella dei *diagrammi di Venn*.
In un diagramma di Venn l'insieme dei punti racchiusi in un rettangolo è l'insieme universale. Un insieme viene rappresentato come l'insieme dei punti racchiusi da un cerchio.
Con i diagrammi di Venn è semplice visualizzare le operazioni di unione e intersezione tra insiemi e l'insieme complementare

{{< insertImg align="center" url="coding-venn-diagrams.png" >}}

# Algebra delle proposizioni
Nell'algebra delle proposizioni si assumono come concetti primitivi quelli di *proposizione*, *vero* e *falso*.
Da una proposizione possiamo dedurre il significato di una frase che sia non ambigua e che abbia la proprietà di essere vera o falsa, ma non entrambe.
{{< esempio  titolo="alcune proposizioni" >}}
<em>una patata è un tubero</em><br/>
<em>3 non è un numero dispari</em><br/>
<em>su Giove ci sono delle creature viventi</em>
{{< /esempio >}}
{{< esempio  titolo="una frase che non può essere considerata una proposizione" >}}
<em>la frase che state leggendo è falsa</em>
{{< /esempio>}}

Da una qualsiasi proposizione *p* si possono formare altre proposizioni, per esempio possiamo introdurre la *negazione* di p, *p'*, definita come *"è falso che p"*.
{{< esempio  titolo="negazione di p" >}}
p  = <em>pippo è un cane</em><br/>
p' = <em>non è vero che pippo è un cane = pippo non è un cane</em></br>
{{< /esempio >}}

Due proposizioni qualsiasi p e q si possono combinare in modi diversi per ottenere una nuova proposizione.

Possiamo per esempio usare il connettivo *and* (*congiunzione*). In particolare la congiunzione di *p* e *q* è definita come la proposizione *"sia p che q"*, si indica con *p &sdot; q* e risulta essere vera solo nei casi in cui sia p che q sono vere, mentre è falsa se una delle due o entrambe sono false.
{{< esempio  titolo="congiunzione di p e q" >}}
p = <em>Pippo è un cane</em><br/>
q = <em>Topolino un gatto</em><br/>
p &sdot; q = <em>Pippo è un cane e Topolino un gatto</em><br/>
che risulta essere falsa (Topolino infatti non è un gatto)
{{< /esempio >}}

La *disgiunzione* di *p* e *q*, rappresentata dal connettivo *or* è definita come la proposizione *"p oppure q"*, indicata come *p+q*, e risulta vera se almeno una delle due proposizioni è vera, mentre è falsa se entrambe sono false.
{{< esempio  titolo="disgiunzione di p e q" >}}
p = <em>Pippo è un cane</em><br/>
q = <em>Topolino un gatto</em><br/>
p + q = <em>Pippo è un cane oppure Topolino un gatto</em><br/>
che risulta essere vera, infatti Pippo è un cane (anche se Topolino non è un gatto).
{{< /esempio >}}

Per completare l'algebra delle proposizioni introduciamo altre due proposizioni, rappresentate da *0* e *1*. Definiamo *0* come la proposizione che è sempre falsa e *1* come quella che è sempre vera.

E' possibile costruire delle *tabelle di verità* per le operazioni di congiunzione (*and* &and;), disgiunzione (*or* &or;)

|   p   |   q   | p &and; q | p &or; q |
| :---: | :---: |  :---:  | :---: |
0 | 0 | 0 | 0
1 | 0 | 0 | 1
0 | 1 | 0 | 1
1 | 1 | 1 | 1

 e negazione (*not* &not;)

|   p   | &not; p |
| :---: | :-----: |
0 | 1 |
1 | 0 |

# Algebra di Boole
L'algebra degli insiemi e l'algebra delle proposizioni sono due casi particolare di *Algebra di Boole* (*Boolean algebra*), che fu introdotta da George Boole nel 1847.
Prima di poter definire che cosa è un'algebra di Boole dobbiamo definire cosa è un'operazione binaria e alcune importanti proprietà.

Un'*operazione binaria* &#8728; su un insieme M è una regola che assegna a una coppia ordinata (a,b) di elementi di M un unico elemento c = a &#8728; b appartenente a M.

{{< esempio titolo="operazioni binarie" >}}
la sottrazione è un'operazione binaria sui numeri interi ma non sui numeri naturali<br/>
es. 2 pagina 26
{{< /esempio >}}

Un'operazione binaria &#8728; su un insieme M è *associativa* se e solo se per ogni a, b e c in M,
{{< center >}}
a &#8728; ( b &#8728; c ) = ( a &#8728; b ) &#8728; c
{{< /center >}}

Un'operazione binaria &#8728; su un insieme M è *commutativa* se e solo se per ogni a e b in M,
{{< center >}}
a &#8728; b = b &#8728; a
{{< /center >}}

Se &#8728; e &#8727; sono due operazioni binarie sullo stesso insieme M, &#8728; è *distributiva* rispetto a &#8728; se e solo se per ogni a, b, e c in M
{{< center >}}
a &#8728; ( b &#8727; c ) = ( a &#8728; b ) &#8727; ( a &#8727; c)
{{< /center >}}

Inoltre un elemento e in una classe M è un'*identità* per l'operazione binaria &#8727; se e solo se, per ogni a in M,
{{< center >}}
a &#8727; e = e &#8727; a = a  
{{< /center >}}

{{< esempio titolo="operazioni binarie" >}}
il numero 1 è un'identità per la moltiplicazione nell'insieme degli interi, e lo zero lo è per l'addizione
{{< /esempio >}}

## Definizione di algebra di Boole
Una classe di elementi B e due operazioni binarie (+) e (&#8729;) sono un' *algebra di Boole* se e solo se valgono i seguenti postulati:
1. Le operazioni (+) e (&#8729;) sono commutative
2. In B esistono due elementi identità distinti per le operazioni (+) e (&#8729;)
3. ciascuna (+) e (&#8729;) è distributiva rispetto all'altra
4. per ogni a in B esiste un elemento a' in B tale che
{{< center >}}
a + a' = 1,  a (&#8729;) a' = 0
{{< /center >}}

Le due operazioni binarie possono essere indicate in qualsiasi modo, al posto di (+) e (&#8729;) potremmo usarealtri simboli, per esempio &#8727; e &#8728;, oppure &cup; e &cap;.

L'algebra degli insiemi e l'algebra delle proposizioni soddisfano le proprietà 1-4 e sono dunque esempi di algebre di Boole

Un caso molto importante di algebra di Boole è quella che opera su una classe con soli due elementi, 0 e 1.

# Algebra dei circuiti
Consideriamo adesso i circuiti elettrici che siano composti da dispositivi che abbiano due soli stati logici, per esempio *acceso*, *spento*, oppure  *chiuso*, *aperto*.
{{< esempio titolo="dispositivi con due stati logici" >}}
interruttore, può essere <em>chiuso</em> o <em>aperto</em><br/>
lampadina, può essere <em>accesa</em> o <em>spenta</em><br/>
relé, può avere il contatto <em>magnetizzato</em> o <em>non-magnetizzato</em><br/>
porta logica, stato <em>alto</em> o <em>basso</em>
{{< /esempio >}}

All'inizio del XX secolo alcuni ingegneri elettronici osservarono che il comportamento di alcuni componenti elettronici era analogo a quello descritto da un'algebra di Boole costituita da solo due elementi, 0 e 1.

Questo significa che il comportamento di questi circuiti è identico a quello già descritto per l'algebra delle preposizioni.

Il contributo teorico fondamentale per l'algebra dei circuiti fu formulato nel 1937 nella sua tesi di laurea da *Claude Shannon*, padre della *teoria dell'informazione*.

{{< insertImg align="center" url="coding-switching-algebra.png" >}}

# Circuiti per il calcolo aritmetico
## Sistema di numerazione binario
Un numero N è un simbolo costituito da una sequenza di k+1 cifre,
{{< center >}}
N = a<sub>k</sub>R<sup>k</sup> + ...+ a<sub>2</sub>R<sup>2</sup> + a<sub>1</sub>R<sup>1</sup> + a<sub>0</sub>R<sup>0</sup>
{{< /center >}}
dove R è la *radice* del sistema di numerazione e può essere un qualsiasi numero intero, e dove i *coefficienti*
{{< center >}}
a<sub>k</sub> , ... , a<sub>2</sub> , a<sub>1</sub> , a<sub>0</sub>
{{< /center >}}
sono delle cifre minori del valore della radice scelta.
{{< esempio titolo="sistema decimale" >}}
R = 10 e a<sub>9</sub> , ... , a<sub>1</sub> , a<sub>0</sub> = {0 , 1 , 2 , ... , 9}<br/>
3814 = 3x10<sup>3</sup> + 8x10<sup>2</sup> + 1x10<sup>1</sup> + 4x10<sup>0</sup>
{{< /esempio >}}

Se consideriamo R=2 allora abbiamo solo due cifre per rappresentare i coefficienti, 0 e 1. Un numero così fatto può essere rappresentato da una sequenza di interruttori, luci, relé etc, ciascuno dei quali abbia due soli stati corrispondenti a 0 e 1.
Questo sistema si chiama *sistema dei numeri binari*.
