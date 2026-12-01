# Lezioni di Tecnologia – Appunti di tecnologia

Appunti e dispense per le lezioni di scienze e tecnologia, scritti soprattutto per la **scuola secondaria di primo grado** (scuola media) ma utilizzabili anche alle superiori o come note generali su temi di tecnologia e scienza.

Sito pubblicato: <https://www.idrovolante.org>

Il sito è generato con [Hugo](https://gohugo.io) e usa un tema proprio, minimale, in `themes/idrovolante`: una colonna di testo, tema chiaro/scuro automatico, nessuna barra laterale. La ricerca con filtri è fatta con [Pagefind](https://pagefind.app), che crea un indice statico dopo la build (non serve nulla sul server).

Le categorie e i tag del front matter non generano più pagine (`disableKinds` in `config.toml`): servono come filtri della ricerca (**Classe** dalle categorie `classi prime/seconde/terze`, **Argomento** dai tag, **Versione** per i testi semplificati) e per raggruppare le lezioni per classe nella home page. Il logo va indicato in `config.toml` (`[Params.logo] image`).

## Comandi

```sh
hugo server              # anteprima locale su http://localhost:1313 (senza ricerca)
hugo server -D           # anteprima includendo le bozze (draft = true)
hugo --cleanDestinationDir   # build del sito in public/ (senza bozze)
npx -y pagefind@1.5.2 --site public --serve   # dopo la build: anteprima con la ricerca su http://localhost:1414
./html2pdf.py <slug>     # PDF di una lezione in static/pdf/ (richiede Prince)
```

## Pubblicazione

```sh
./deploy.sh              # build, riepilogo delle differenze con il sito online, conferma, caricamento
./deploy.sh -n           # solo riepilogo, non carica nulla
./deploy.sh -v           # riepilogo senza elenchi abbreviati
./deploy.sh --pulisci    # elenca e (dopo conferma) cancella i file rimasti sul server che non fanno più parte del sito
```

`deploy.sh` (che esegue `deploy.py`) fa la build, crea l’indice di ricerca con Pagefind e pubblica `public/` nella cartella `/www.idrovolante.org` dell'hosting Aruba via FTP con TLS, usando [lftp](https://lftp.yar.ru) (`brew install lftp`).

- Il riepilogo raggruppa le differenze per tipo (lezioni, pagine di elenco, immagini, audio, PDF, CSS/JS): `+` nuovo, `~` modificato, `-` da rimuovere.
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
| `static/css/` | `print.css`, foglio di stile aggiuntivo per i PDF fatti con Prince (la stampa dal browser è nel CSS del tema) |
| `layouts/shortcodes/` | shortcode personalizzati (vedi sotto) |
| `layouts/partials/` | Google Analytics |
| `themes/idrovolante/` | tema del sito (template e CSS) |
| `archetypes/default.md` | modello per `hugo new post/<slug>.md` |
| `_archive/` | post, immagini e tema non più usati, conservati ma esclusi dalla build |
| `tmp/` | materiali in lavorazione |

`public/` è l'output della build e non è sotto controllo di versione.

## Convenzioni per le lezioni

- Front matter in TOML (`+++`), con `date`, `draft`, `title`, `categories`, `tags`, `sidebar = false`.
- Categorie: `classi prime`, `classi seconde`, `classi terze`, `testo semplificato` (diventano il filtro **Classe** e il raggruppamento in home page).
- Tag: argomenti della lezione (diventano il filtro **Argomento** della ricerca).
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
