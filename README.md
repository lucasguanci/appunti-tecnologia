# Lezioni di Tecnologia – Appunti di tecnologia

Appunti e dispense per le lezioni di scienze e tecnologia, scritti soprattutto per la **scuola secondaria di primo grado** (scuola media) ma utilizzabili anche alle superiori o come note generali su temi di tecnologia e scienza.

Sito pubblicato: <https://www.idrovolante.org>

Il sito è generato con [Hugo](https://gohugo.io) e usa il tema [mainroad](https://github.com/vimux/mainroad) (copia locale modificata in `themes/mainroad`, basata sul commit upstream `f5fdd4e`).

## Stato dei lavori (dicembre 2026)

**Fatto**
- Riordino del repository: post obsoleti, 94 immagini non usate e il tema PaperMod spostati in `_archive/`; front matter uniformato (TOML); `baseURL` in https.
- File audio (`static/audio/`) e PDF delle lezioni (`static/pdf/`) ora nel repository: prima esistevano solo sul server o in `public/`.
- Contenuti Replit non più disponibili (in `programmazione` e `pi`) sostituiti con il codice scritto nella pagina.
- Nuova lezione *Testi, immagini e suoni in binario* (classi seconde).
- Repository su GitHub: [lucasguanci/appunti-tecnologia](https://github.com/lucasguanci/appunti-tecnologia), ramo `main`.
- Pubblicazione con `./deploy.sh`: riepilogo delle differenze e conferma prima di caricare (vedi sotto).
- Pulizia del server fatta con `./deploy.sh --pulisci`: tolti dalle cartelle del sito i file rimasti da versioni precedenti (`.html.bak`, pagine di prova e bozze vecchie, immagini non usate, CSS/JS del vecchio tema, la copia di un vecchio sito dentro `audio/`).

**Nuova grafica: in lavorazione, ramo `redesign`**
- Sul ramo `redesign` c'è una prima versione: tema minimale (`themes/idrovolante`), una colonna di testo, tema chiaro/scuro automatico, lezioni raggruppate per classe in home page, ricerca con filtri (Classe, Argomento, Versione) fatta con [Pagefind](https://pagefind.app), senza pagine di categorie e tag.
- Non è pubblicata: si stanno valutando altre idee. Per provarla: `git checkout redesign`, poi `hugo --cleanDestinationDir && npx -y pagefind@1.5.2 --site public --serve` e aprire <http://localhost:1414>.
- Su `main` la grafica nuova è stata annullata con il commit `c18a175`: per unirla a `main` in futuro bisogna prima annullare quel commit (`git revert c18a175`), altrimenti git la considera già scartata.
- Manca ancora il logo dell'idrovolante (file SVG o PNG grande con sfondo trasparente).
- `./deploy.sh` va eseguito da `main`, finché non si decide di pubblicare la nuova grafica.

**Da fare**
- Ricaricare il PDF della lezione *Testi, immagini e suoni in binario*: il primo caricamento si è interrotto e online ce n'è una copia incompleta (1,9 MB invece di 2,6 MB). Basta `./deploy.sh`, che ora controlla le dimensioni dei file caricati.
- Sul server, in `pdf/`, ci sono 22 PDF più vecchi di altre lezioni che non sono nel repository (lo script non li cancella mai): decidere se rigenerarli con `html2pdf.py` o lasciarli.
- Sul server ci sono anche cartelle che non fanno parte di questo sito (`demo/`, `scuola8x5/`, `sites/`, `docs/`, `download/`, `epub/`, `archive/`): lo script non le tocca; valutare se servono ancora.
- Bozze non pubblicate: `RSU--A1A2`, `fotografia--A1A2`, `materiali-carta--A1A2`, `corrente-elettrica`, `disegno-entita-geometriche`, `robotica`, `sostenibilita`.

## Comandi

```sh
hugo server              # anteprima locale su http://localhost:1313
hugo server -D           # anteprima includendo le bozze (draft = true)
hugo --cleanDestinationDir   # build del sito in public/ (senza bozze)
./html2pdf.py <slug>     # PDF di una lezione in static/pdf/ (richiede Prince)
```

## Pubblicazione

```sh
./deploy.sh              # build, riepilogo delle differenze con il sito online, conferma, caricamento
./deploy.sh -n           # solo riepilogo, non carica nulla
./deploy.sh -v           # riepilogo senza elenchi abbreviati
./deploy.sh --pulisci    # elenca e (dopo conferma) cancella i file rimasti sul server che non fanno più parte del sito
```

`deploy.sh` (che esegue `deploy.py`) pubblica `public/` nella cartella `/www.idrovolante.org` dell'hosting Aruba via FTP con TLS, usando [lftp](https://lftp.yar.ru) (`brew install lftp`).

- Il riepilogo raggruppa le differenze per tipo (lezioni, pagine di elenco, immagini, audio, PDF, CSS/JS): `+` nuovo, `~` modificato, `-` da rimuovere.
- Dopo il caricamento lo script controlla sul server la dimensione di ogni file caricato: i file incompleti (trasferimento interrotto) vengono ricaricati uno alla volta e, se restano sbagliati, segnalati e riproposti alla pubblicazione successiva.
- Cosa c'è online è ricordato in `.deploy-manifest.json` (hash di ogni file all'ultima pubblicazione, non versionato): il confronto è immediato e le pagine che Hugo rigenera identiche non risultano modificate. Se il file manca, viene ricostruito leggendo dal server le cartelle del sito.
- Lo script lavora solo sulle cartelle e sui file prodotti da Hugo: le altre cartelle presenti sul server (`demo/`, `scuola8x5/`, `docs/`, …) non vengono mai lette né modificate. I PDF in `pdf/` sul server non vengono mai cancellati.

Le credenziali FTP sono nel Portachiavi di macOS (servizio `idrovolante-ftp`) e non nel repository; per salvarle:

```sh
security add-generic-password -s idrovolante-ftp -a <utente-ftp> -w
```

## PDF

`html2pdf.py` serve `public/` su un server HTTP temporaneo e lo passa a [Prince](https://www.princexml.com) con il foglio di stile `static/css/print.css`. Va eseguito dopo una build: ad esempio `./html2pdf.py rsu` crea `static/pdf/appunti-tecnologia-rsu.pdf` (versionato, pubblicato a ogni build) e lo copia anche in `public/pdf/`.

## Struttura

| Percorso | Contenuto |
|---|---|
| `content/post/` | una lezione per file (`<argomento>.md`) |
| `static/img/` | immagini e video delle lezioni, con nome `<argomento>-<descrizione>.<ext>` |
| `static/audio/` | file audio delle lezioni (`.mp3`) |
| `static/pdf/` | PDF delle lezioni generati con `html2pdf.py` |
| `static/css/` | `custom.css` (regole `@media print` del sito) e `print.css` (per Prince) |
| `layouts/shortcodes/` | shortcode personalizzati (vedi sotto) |
| `layouts/partials/` | override di partial del tema (analytics, metadati dei post) |
| `archetypes/default.md` | modello per `hugo new post/<slug>.md` |
| `_archive/` | post, immagini e tema non più usati, conservati ma esclusi dalla build |
| `tmp/` | materiali in lavorazione |

`public/` è l'output della build e non è sotto controllo di versione.

## Convenzioni per le lezioni

- Front matter in TOML (`+++`), con `date`, `draft`, `title`, `categories`, `tags`, `sidebar = false`.
- Categorie: `classi prime`, `classi seconde`, `classi terze`, `testo semplificato`.
- Le versioni semplificate (livello A1–A2) hanno il suffisso `--A1A2` nel nome del file (es. `RSU--A1A2.md`) e la categoria `testo semplificato`.

### Shortcode

| Shortcode | Uso |
|---|---|
| `{{< insertImg url="file.jpg" align="center" caption="…" ref="…" refUrl="…" >}}` | immagine da `static/img/` con didascalia e credito |
| `{{< insertVideo filename="nome" >}}` | video da `static/img/nome.webm` / `nome.mp4` (senza estensione) |
| `{{< insertVideoFromYouTube url="…" >}}` | video YouTube |
| `{{< insertCode src="https://…" >}}` | codice incorporato in un iframe (es. editor online) |
| `{{< center >}}…{{< /center >}}` | paragrafo centrato |
| `{{< align align="right" >}}…{{< /align >}}` | paragrafo con allineamento a scelta |
| `{{< esempio titolo="…" >}}…{{< /esempio >}}` | box di esempio |
| `{{< notes text="1" >}}` | richiamo di nota in apice |
