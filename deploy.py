#!/usr/bin/env python3
"""Pubblica public/ su www.idrovolante.org (hosting Aruba) via FTP con TLS.

Uso:
  ./deploy.sh            build, riepilogo delle differenze, conferma, caricamento
  ./deploy.sh -n         solo build e riepilogo, non carica nulla
  ./deploy.sh -v         riepilogo completo (non abbrevia gli elenchi lunghi)
  ./deploy.sh --pulisci  elenca i file rimasti sul server nelle cartelle del sito
                         ma non più presenti in public/ e, dopo conferma, li cancella

Cosa c'è online è ricordato in .deploy-manifest.json (hash di ogni file all'ultima
pubblicazione), così il confronto è immediato e una pagina che Hugo ha rigenerato
identica non risulta modificata. Al primo avvio il manifest viene ricostruito
leggendo dal server solo le cartelle prodotte da Hugo.

Sul server ci sono anche altre cartelle (demo/, scuola8x5/, docs/, ...): lo script
lavora solo sulle voci presenti al primo livello di public/ e non tocca mai il resto.
La cartella pdf/ è protetta: i PDF sul server non vengono mai cancellati.

Credenziali: Portachiavi di macOS, servizio "idrovolante-ftp" (account = utente FTP).
  security add-generic-password -s idrovolante-ftp -a <utente-ftp> -w
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

# Il certificato TLS del server è intestato a ftplnx02.aruba.it (ftp.idrovolante.org
# punta qui): usando questo nome la verifica del certificato funziona.
HOST = "ftplnx02.aruba.it"
REMOTE_ROOT = "/www.idrovolante.org"
KEYCHAIN_SERVICE = "idrovolante-ftp"
PROTECTED = ("pdf/",)          # mai cancellati dal server
IGNORED_NAMES = {".DS_Store"}

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public"
# Per i test: DEPLOY_TARGET=file:///percorso/cartella usa una cartella locale come "server",
# DEPLOY_MANIFEST indica un manifest diverso da quello vero.
TARGET = os.environ.get("DEPLOY_TARGET")
MANIFEST = Path(os.environ.get("DEPLOY_MANIFEST", ROOT / ".deploy-manifest.json"))


# ---------------------------------------------------------------- utilità

def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(1)


def human(n):
    for unit in ("B", "kB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024


def lftp_quote(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def ask(question):
    try:
        return input(f"{question} [s/N] ").strip().lower() in ("s", "si", "sì", "y", "yes")
    except EOFError:
        return False


# ---------------------------------------------------------------- lftp

def credentials():
    out = subprocess.run(["security", "find-generic-password", "-s", KEYCHAIN_SERVICE],
                         capture_output=True, text=True)
    m = re.search(r'"acct"<blob>="(.*)"', out.stdout)
    if out.returncode != 0 or not m:
        die(f'Credenziali non trovate nel Portachiavi (servizio "{KEYCHAIN_SERVICE}").\n'
            f"Salvale con: security add-generic-password -s {KEYCHAIN_SERVICE} -a <utente-ftp> -w")
    pw = subprocess.run(["security", "find-generic-password", "-s", KEYCHAIN_SERVICE, "-w"],
                        capture_output=True, text=True, check=True).stdout.rstrip("\n")
    return m.group(1), pw


def run_lftp(commands, capture=False):
    """Esegue comandi lftp dopo essersi collegato ed entrato nella cartella del sito."""
    env = dict(os.environ)
    if TARGET:
        opening = [f"open {TARGET}", "cd ."]
    else:
        user, env["LFTP_PASSWORD"] = credentials()
        opening = [
            "set ftp:ssl-force true",
            "set ftp:ssl-protect-data true",
            "set net:max-retries 3",
            "set net:timeout 30",
            f"open --user {lftp_quote(user)} --env-password ftp://{HOST}",
            f"cd {lftp_quote(REMOTE_ROOT)}",
        ]
    script = "\n".join(["set cmd:fail-exit true", "set xfer:make-backup false"] + opening + commands) + "\n"
    proc = subprocess.run(["lftp", "-f", "/dev/stdin"], input=script, text=True, env=env,
                          capture_output=capture)
    if proc.returncode != 0:
        if capture:
            sys.stderr.write(proc.stderr)
        die("lftp ha restituito un errore: operazione interrotta.")
    return proc.stdout if capture else ""


def remote_listing(entries):
    """{percorso: dimensione} dei file sul server, limitato alle voci indicate."""
    dirs = [e for e in entries if (PUBLIC / e).is_dir()]
    files = [e for e in entries if not (PUBLIC / e).is_dir()]
    cmds = []
    if dirs:
        # "|| echo -n": una cartella che non esiste ancora sul server non è un errore
        cmds += [f"find -l {lftp_quote(d)} || echo -n" for d in dirs]
    if files:
        cmds.append("find -l -d 2 . || echo -n")
    out = run_lftp(["set cmd:fail-exit false"] + cmds, capture=True)
    remote = {}
    for line in out.splitlines():
        parts = line.split(None, 5)
        if len(parts) < 6 or not parts[0].startswith("-"):
            continue
        path = parts[5]
        path = path[2:] if path.startswith("./") else path
        top = path.split("/", 1)[0]
        if top in entries and Path(path).name not in IGNORED_NAMES:
            remote[path] = int(parts[2])
    return remote


# ---------------------------------------------------------------- confronto

def local_files():
    files = {}
    for p in sorted(PUBLIC.rglob("*")):
        if p.is_file() and p.name not in IGNORED_NAMES:
            rel = p.relative_to(PUBLIC).as_posix()
            files[rel] = {"md5": hashlib.md5(p.read_bytes()).hexdigest(), "size": p.stat().st_size}
    return files


def load_manifest(local):
    if MANIFEST.exists():
        return json.loads(MANIFEST.read_text())
    print("==> Primo avvio: leggo dal server le cartelle del sito per sapere cosa c'è già online…")
    entries = sorted({k.split("/", 1)[0] for k in local})
    remote = remote_listing(entries)
    # i file con la stessa dimensione si considerano già online; quelli presenti con
    # dimensione diversa risulteranno modificati (md5 sconosciuto)
    manifest = {}
    for k, v in local.items():
        if k in remote:
            manifest[k] = {"md5": v["md5"] if remote[k] == v["size"] else None, "size": remote[k]}
    same = sum(1 for v in manifest.values() if v["md5"])
    print(f"    {len(remote)} file nelle cartelle del sito sul server, "
          f"{same} già identici a quelli locali.")
    return manifest


def diff(local, manifest):
    new = [k for k in local if k not in manifest]
    changed = [k for k in local if k in manifest and manifest[k]["md5"] != local[k]["md5"]]
    removed = [k for k in manifest if k not in local and not k.startswith(PROTECTED)]
    return new, changed, removed


# ---------------------------------------------------------------- riepilogo

GROUPS = [
    ("Lezioni", lambda p: re.fullmatch(r"post/(?!page/)[^/]+/index\.html", p)),
    ("Pagine di elenco", lambda p: p.endswith((".html", ".xml"))),
    ("Immagini e video", lambda p: p.startswith("img/")),
    ("Audio", lambda p: p.startswith("audio/")),
    ("PDF", lambda p: p.startswith("pdf/")),
    ("CSS e JavaScript", lambda p: p.startswith(("css/", "js/"))),
    ("Altro", lambda p: True),
]


def group_of(path):
    return next(name for name, test in GROUPS if test(path))


def label(path, group):
    if group == "Lezioni":
        return path.split("/")[1]
    if group in ("Immagini e video", "Audio", "PDF"):
        return path.split("/", 1)[1]
    return path


def print_summary(local, new, changed, removed, manifest, verbose):
    rows = {}
    for sign, paths in (("+", new), ("~", changed), ("-", removed)):
        for p in paths:
            g = group_of(p)
            rows.setdefault(g, []).append((sign, p))

    print()
    print("Differenze rispetto al sito online   (+ nuovo   ~ modificato   - da rimuovere)")
    print("-" * 78)
    for g, _ in GROUPS:
        items = rows.get(g)
        if not items:
            continue
        counts = {s: sum(1 for x, _ in items if x == s) for s in "+~-"}
        size = sum(local[p]["size"] for s, p in items if s != "-")
        head = "  ".join(f"{s}{n}" for s, n in counts.items() if n)
        print(f"\n{g}: {head}" + (f"   ({human(size)})" if size else ""))
        if g == "Pagine di elenco" and not verbose:
            print("   home, feed, sitemap, elenchi di tag e categorie (-v per l'elenco)")
            # le rimozioni si mostrano sempre
            items = [(s, p) for s, p in items if s == "-"]
        limit = None if verbose else 12
        shown = items if limit is None else items[:limit]
        for s, p in shown:
            extra = f"  ({human(local[p]['size'])})" if s != "-" and g != "Lezioni" else ""
            print(f"   {s} {label(p, g)}{extra}")
        if limit is not None and len(items) > limit:
            print(f"   … e altri {len(items) - limit} (-v per l'elenco completo)")

    upload = new + changed
    print("\n" + "-" * 78)
    print(f"Totale: {len(upload)} file da caricare ({human(sum(local[p]['size'] for p in upload))})"
          f", {len(removed)} da rimuovere dal server.")


# ---------------------------------------------------------------- azioni

def upload_and_remove(upload, removed, parallel=4):
    cmds = [f"lcd {lftp_quote(str(PUBLIC))}"]
    if upload:
        # mput -d ricrea sul server le sottocartelle presenti nei percorsi
        for i in range(0, len(upload), 200):
            chunk = upload[i:i + 200]
            cmds.append(f"mput -d -P {parallel} " + " ".join(lftp_quote(p) for p in chunk))
    for p in removed:
        cmds.append(f"rm {lftp_quote(p)}")
    # cartelle dei file rimossi che non esistono più in public/: rmdir riesce solo se
    # sono rimaste vuote, altrimenti l'errore viene ignorato
    dirs = {str(parent) for p in removed for parent in Path(p).parents if str(parent) != "."}
    for d in sorted(dirs, key=lambda d: d.count("/"), reverse=True):
        if not (PUBLIC / d).is_dir():
            cmds.append(f"rmdir {lftp_quote(d)} || echo -n")
    run_lftp(cmds)


def remote_sizes(paths):
    """{percorso: dimensione} sul server per i file indicati (quelli assenti mancano)."""
    cmds = []
    for i in range(0, len(paths), 200):
        chunk = paths[i:i + 200]
        cmds.append("cls -s --block-size=1 -1 " + " ".join(lftp_quote(p) for p in chunk) + " || echo -n")
    out = run_lftp(["set cmd:fail-exit false"] + cmds, capture=True)
    sizes = {}
    for line in out.splitlines():
        parts = line.strip().split(None, 1)
        if len(parts) == 2 and parts[0].isdigit():
            sizes[parts[1]] = int(parts[0])
    return sizes


def upload_verified(upload, removed, local):
    """Carica, poi controlla sul server la dimensione di ogni file caricato.
    I file incompleti (trasferimento interrotto) vengono ricaricati uno alla volta.
    Restituisce l'elenco dei file che risultano ancora sbagliati."""
    upload_and_remove(upload, removed)
    if not upload:
        return []
    print("==> Controllo dei file caricati…")
    sizes = remote_sizes(upload)
    bad = [p for p in upload if sizes.get(p) != local[p]["size"]]
    if bad:
        print(f"    {len(bad)} file incompleti sul server, li ricarico uno alla volta:")
        for p in bad:
            print(f"      {p}  ({human(sizes.get(p, 0))} invece di {human(local[p]['size'])})")
        upload_and_remove(bad, [], parallel=1)
        sizes = remote_sizes(bad)
        bad = [p for p in bad if sizes.get(p) != local[p]["size"]]
    return bad


def save_manifest(manifest):
    MANIFEST.write_text(json.dumps(manifest, indent=0, sort_keys=True))


def build():
    print("==> Build del sito")
    proc = subprocess.run(["hugo", "--cleanDestinationDir", "--quiet"], cwd=ROOT)
    if proc.returncode != 0:
        die("Build di Hugo non riuscita: nessun file è stato caricato.")


def deploy(args):
    build()
    local = local_files()
    manifest = load_manifest(local)
    new, changed, removed = diff(local, manifest)
    if not (new or changed or removed):
        if not MANIFEST.exists():
            save_manifest(manifest)
        print("\nIl sito online è già aggiornato.")
        return
    print_summary(local, new, changed, removed, manifest, args.verbose)
    if args.dry_run:
        if not MANIFEST.exists():
            save_manifest(manifest)
        print("\n(-n: nessun file è stato caricato)")
        return
    if not ask("\nProcedere con la pubblicazione?"):
        print("Annullato: nessun file è stato caricato.")
        if not MANIFEST.exists():
            save_manifest(manifest)
        return
    print("==> Caricamento…")
    failed = upload_verified(new + changed, removed, local)
    # nel manifest vanno solo i file davvero completi sul server: quelli falliti
    # mantengono la voce precedente (o nessuna) e verranno riproposti la prossima volta
    updated = {k: v for k, v in local.items() if k not in failed}
    updated.update({k: manifest[k] for k in failed if k in manifest})
    save_manifest(updated)
    if failed:
        die(f"Attenzione: {len(failed)} file non sono stati caricati correttamente:\n"
            + "\n".join(f"   {p}" for p in failed)
            + "\nRiprova con ./deploy.sh")
    print("Fatto: il sito online è aggiornato (dimensioni dei file controllate).")


def cleanup(args):
    build()
    local = local_files()
    entries = sorted({k.split("/", 1)[0] for k in local})
    print("==> Leggo dal server le cartelle del sito…")
    remote = remote_listing(entries)
    extra = sorted(p for p in remote if p not in local)
    protected = [p for p in extra if p.startswith(PROTECTED)]
    to_delete = [p for p in extra if not p.startswith(PROTECTED)]

    if protected:
        print(f"\nProtetti, non verranno cancellati ({len(protected)}):")
        for p in protected:
            print(f"   {p}")
    if not to_delete:
        print("\nNessun file da cancellare: le cartelle del sito sul server sono pulite.")
        return

    by_folder = {}
    for p in to_delete:
        by_folder.setdefault(p.split("/", 1)[0] if "/" in p else "(cartella principale)", []).append(p)
    print(f"\nFile sul server che non fanno più parte del sito ({len(to_delete)}, "
          f"{human(sum(remote[p] for p in to_delete))}):")
    for folder, paths in by_folder.items():
        print(f"\n{folder}/  ({len(paths)} file, {human(sum(remote[p] for p in paths))})")
        shown = paths if args.verbose else paths[:15]
        for p in shown:
            print(f"   - {p}")
        if len(paths) > len(shown):
            print(f"   … e altri {len(paths) - len(shown)} (-v per l'elenco completo)")

    if args.dry_run or not ask("\nCancellare questi file dal server?"):
        print("Nessun file è stato cancellato.")
        return

    print("==> Cancellazione…")
    upload_and_remove([], to_delete)
    print(f"Fatto: {len(to_delete)} file cancellati (e le cartelle rimaste vuote).")


def main():
    parser = argparse.ArgumentParser(description="Pubblica il sito su www.idrovolante.org")
    parser.add_argument("-n", "--dry-run", action="store_true",
                        help="mostra solo il riepilogo, senza caricare o cancellare nulla")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="non abbreviare gli elenchi lunghi")
    parser.add_argument("--pulisci", action="store_true",
                        help="cancella dal server i file del sito non più presenti in public/")
    args = parser.parse_args()
    os.chdir(ROOT)
    cleanup(args) if args.pulisci else deploy(args)


if __name__ == "__main__":
    main()
