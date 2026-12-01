+++
date = "2020-03-02T17:04:04+01:00"
draft = false
title = "Programmazione in C"
categories = [ "classi seconde" ]
tags = [ "informatica" ]
sidebar = false

+++

La maggior parte dei microcontrollori e dei dispositivi embedded sono programmati in __C__, un linguaggio di programmazione sviluppato nei Bell Labs da _Dennis Ritchie_ tra il 1972 e il 1973.

## Hello world
IL primo programma che possiamo scrivere è il classico _Hello world_
~~~~~
#include <stdio.h>

main(void) {
	printf("Hello world!")
}
~~~~~

## Variabili e tipi di dato
In generale un programma elabora delle informazioni ed è utile poter memorizzare questi informazioni in alcuni cassetti della memoria. Ciascun cassetto è come se avesse un'etichetta per poterlo riconoscere dagli altri e il contenuto del cassetto può variare nel tempo, da cui il nome __variabili__ per indicare i vari cassetti della memoria.
Nel linguaggio C il contenuto di un cassetto deve essere specificato all'inizio, per cui a ciascuna variabile deve essere associato il proprio __tipo di dato__: _int_, _long int_, _float_, _double_, _char_ etc.

Il codice seguente costruisce una tabella per convertire le velocità espresse in m/s in km/h.
~~~~
#include <stdio.h>

/* 
  il programma stampa a video
  una tabella di conversione delle velocità
  da m/s a km/h
*/
main() {
  int ms;
  float kmh;  
  int lower, upper, step;

  lower = 0;
  upper = 25;
  step = 1;

  ms = lower;
  while ( ms <= upper ) {
    kmh = ms * 3.6;
    printf("%d\t%.2f\n", ms, kmh);
    ms = ms + step;
  }

}
~~~~
Nell'esempio per costruire la tabella l'operazione che converte le velocità deve essere ripetuta più volte: per far questo possiamo utilizzare un _ciclo_, per esempio il costrutto **while** che ripete un blocco di istruzioni finché la condizione che viene testata all'inizio del ciclo è verificata.
