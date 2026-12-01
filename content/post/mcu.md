+++
date = "2018-06-01T05:53:18+02:00"
draft = false
title = "Microcontrollori (MCU)"
categories = [ "classi prime", "classi seconde", "classi terze" ]
tags = [ "informatica", "microcontrollori" ]
sidebar = false

+++

## Microcontrollori – MCU MicroController Unit
Un **micro-controllore** (MCU MicroController Unit) è un *piccolo* computer che risiede in un singolo circuito integrato.
{{< insertImg align="center" url="mcu-ic.png" >}}
Un microcontrollore può essere inserito all'interno di un dispositivo oppure essere integrato in una *scheda di prototipazione* insieme a altri componenti e a delle periferiche di input/output programmabili: questo è il caso della piattaforma **Arduino**.

{{< insertImg align="center" url="mcu-arduino.jpg" >}}

## Analogie e differenze tra microcontrollori e computer
Che vuol dire che un microcontrollore è un _piccolo_ computer?
E' piccolo perché ha dimensioni ridotte e perché, rispetto a un computer, ha una minore capacità di calcolo.
Un computer è un dispositivo che permette di utilizzare contemporaneamente diverse applicazioni e può essere programmato per svolgere funzioni diverse; un microcontrollore di solito viene utilizzato per realizzare un dispositivo hardware programmato per svolgere un compito specifico, per esempio:
- dispositivi di segnalazione stradale (semafori)
- impianti di domotica (_smart home_)
- autoveicoli e treni
- dispositivi elettronici di uso generale (_usb key_, lettori _smart card_)


## Codice per Microcontrollori
Quando scriviamo un programma per un microcontrollore, spesso vogliamo che questo codice permetta al MCU di interagire con l'ambiente circostante e di compiere delle azioni.
L'azione più semplice che un MCU può compiere è quella di far lampeggiare un LED.

### I/O o input/output
Per far lampeggiare un LED, il LED deve essere collegato al MCU.
Infatti i MCU hanno dei piedi (__pin__) che permettono al MCU stesso di comunicare con l'ambiente circostante: alcuni piedi (_input pin_) ricevono informazioni dall'esterno, altri trasmettono informazioni verso l'ambiente esterno oppure attivano dei dispositivi (_output pin_).
{{< insertImg align="center" url="mcu-io.png" >}}
Questi piedini prendono il nome di __GPIO pins__, _Generic purpose Input Output pins_.
Per esempio per la scheda **Adafruit Feather Huzzah** il _pinout_ della scheda è quello mostrato in figura:

{{< insertImg align="center" url="mcu-feather-huzzah-pinout.jpg" >}}

### Da Wiring alla IDE Arduino
Uno degli ambienti di sviluppo maggiormente utilizzati per scrivere codice per MCU è la __Arduino IDE__ (Integrated Development Environment), che è stata derivata da __Wiring__, una piattaforma di prototipazione elettronica _open-source_, sviluppata a partire dal 2003 da Hernardo Berragan all'Interaction Design Institute di Ivrea.

Il diagramma di flusso di un programma (_sketch_) in Arduino è il seguente:

{{< insertImg align="center" url="mcu-arduino-control-flow-2.png" >}}

Ci sono due funzioni principali, _setup()_ che viene eseguita per prima una volta soltanto, e _loop()_, che viene eseguita dopo setup e ripetuta un numero infinito di volte.

{{< insertImg align="center" url="mcu-arduino-control-flow.png" >}}

### Arduino: LED blinking!
Torniamo al LED e vediamo in dettaglio come fare per farlo lampeggiare utilizzando un _Arduino Uno_ e la IDE di Arduino.
Per prima cosa vanno effettuati i collegamenti fisici (*wiring*)

{{< insertImg align="center" url="mcu-arduino-led-pin-13.jpg" >}}

A questo punto possiamo passare a scrivere il codice.
Per prima cosa disegniamo il __diagramma a blocchi__ del codice per far lampeggiare un LED
{{< insertImg align="center" url="mcu-arduino-led-blinking-1.png" >}}
Vediamo adesso come possiamo scrivere il codice in uno _linguaggio simil-macchina_, chiamato __pseudo-codice__
```
setup() {
  set pin 13 as output
}

loop() {
  turn LED on
  wait 500ms
  turn LED off
  wait 500ms
}
```
Infine passiamo al codice vero e proprio, che scritto con la sintassi di Arduino (C/C++) diventa:
```C
void setup() {
  // initialize pin 13 as output
  pinMode(13, OUTPUT);
}

void loop() {
  // turn LED on
  digitalWrite(13, HIGH);
  // wait 500ms
  delay(500);
  // turn LED off
  digitalWrite(13, LOW);
  // wait 500ms
  delay(500);
}
```
A questo punto non rimane che _caricare_ lo sketch sul MCU e.. il LED inizierà a lampeggiare.

## Adafruit ESP8266 Feather Huzzah
La scheda Adafruit ESP8266 Feather Huzzah è basata sul microcontrollore **ESP8266** della _Espressif_ che ha una scheda Wi-Fi integrata, per una panoramica della scheda e delle applicazioni specifiche si veda la pagina dedicata, [Adafruit ESP8266 Feather Huzzah](https://idrovolante.org/post/esp8266)
