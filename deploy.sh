#!/bin/bash
# Pubblica il sito su www.idrovolante.org (hosting Aruba) via FTP con TLS.
# Carica solo i file nuovi o modificati rispetto al server.
#
# Uso:
#   ./deploy.sh                 build + prova: mostra cosa verrebbe caricato, senza caricare nulla
#   ./deploy.sh --go            build + caricamento reale
#   ./deploy.sh --delete        prova: mostra anche i file sul server che verrebbero cancellati
#   ./deploy.sh --go --delete   caricamento + cancellazione dal server dei file che non sono in public/
#
# Credenziali: nel Portachiavi di macOS (servizio "idrovolante-ftp"), mai nel repository.
# Per salvarle, nel Terminale:
#   security add-generic-password -s idrovolante-ftp -a <utente-ftp> -w

set -euo pipefail

# Server FTP Aruba di idrovolante.org (ftp.idrovolante.org punta qui): si usa questo nome
# perché il certificato TLS del server è intestato a ftplnx02.aruba.it, così la verifica
# del certificato funziona senza disattivarla.
HOST="ftplnx02.aruba.it"
REMOTE_DIR="/www.idrovolante.org"
SERVICE="idrovolante-ftp"

cd "$(dirname "$0")"

GO=false
DELETE=""
for arg in "$@"; do
  case "$arg" in
    --go) GO=true ;;
    --delete) DELETE="--delete" ;;
    *) echo "Opzione sconosciuta: $arg" >&2; exit 1 ;;
  esac
done

FTP_USER=$(security find-generic-password -s "$SERVICE" 2>/dev/null \
  | sed -n 's/^ *"acct"<blob>="\(.*\)"$/\1/p' || true)
if [ -z "$FTP_USER" ]; then
  echo "Credenziali non trovate nel Portachiavi (servizio \"$SERVICE\")." >&2
  echo "Salvale con: security add-generic-password -s $SERVICE -a <utente-ftp> -w" >&2
  exit 1
fi
LFTP_PASSWORD=$(security find-generic-password -s "$SERVICE" -w)
export LFTP_PASSWORD

echo "==> Build del sito"
hugo --cleanDestinationDir

DRY_RUN="--dry-run"
if $GO; then
  DRY_RUN=""
  echo "==> Caricamento su $HOST$REMOTE_DIR"
else
  echo "==> PROVA (nessun file viene caricato). Per caricare davvero: ./deploy.sh --go"
fi

lftp -c "
set ftp:ssl-force true
set ftp:ssl-protect-data true
set net:max-retries 3
set net:timeout 30
open --user '$FTP_USER' --env-password ftp://$HOST
mirror --reverse --only-newer --parallel=4 --verbose $DELETE $DRY_RUN \
  --exclude-glob .DS_Store \
  public/ $REMOTE_DIR/
"
