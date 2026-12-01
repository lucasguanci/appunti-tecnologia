# Lezioni di Tecnologia – Appunti di tecnologia

Appunti e dispense per le lezioni di scienze e tecnologia, scritti soprattutto per la **scuola secondaria di primo grado** (scuola media) ma utilizzabili anche alle superiori o come note generali su temi di tecnologia e scienza.

Sito pubblicato: <https://www.idrovolante.org>

Il sito è generato con [Hugo](https://gohugo.io) e usa il tema [mainroad](https://github.com/vimux/mainroad) (copia locale modificata in `themes/mainroad`, basata sul commit upstream `f5fdd4e`).

## Comandi

```sh
hugo server              # anteprima locale su http://localhost:1313
hugo server -D           # anteprima includendo le bozze (draft = true)
hugo --cleanDestinationDir   # build del sito in public/ (senza bozze)
./html2pdf.py <slug>     # PDF di una lezione in public/pdf/ (richiede Prince)
```

## Pubblicazione

```sh
./deploy.sh              # build + prova: elenca i file che verrebbero caricati
./deploy.sh --go         # build + caricamento su www.idrovolante.org
./deploy.sh --delete     # prova: elenca anche i file sul server che verrebbero cancellati
```

`deploy.sh` usa [lftp](https://lftp.yar.ru) (`brew install lftp`) per sincronizzare `public/` con la cartella `/www.idrovolante.org` dell'hosting Aruba via FTP con TLS, caricando solo i file nuovi o modificati. Le credenziali FTP sono nel Portachiavi di macOS (servizio `idrovolante-ftp`) e non nel repository; per salvarle:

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
