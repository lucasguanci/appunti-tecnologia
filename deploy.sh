#!/bin/bash
# Pubblica il sito su www.idrovolante.org: vedi deploy.py (./deploy.sh -h per l'aiuto).
exec python3 "$(dirname "$0")/deploy.py" "$@"
