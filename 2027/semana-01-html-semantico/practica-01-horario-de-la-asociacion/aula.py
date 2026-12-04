"""Despliega una compilación en un entorno de pruebas local, por revisión."""
import argparse
import hashlib
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import shutil
import tempfile
from urllib.request import build_opener, ProxyHandler


def revision(value):
    if not re.fullmatch(r"[a-f0-9]{7,40}", value):
        raise argparse.ArgumentTypeError("Usa el identificador de un commit Git (7–40 caracteres hexadecimales).")
    return value


def activate(root, commit):
    target = root / "releases" / commit
    if not (target / "revision.json").is_file():
        raise ValueError(f"No existe la entrega {commit}")
    with tempfile.TemporaryDirectory(dir=root) as temp:
        link = Path(temp) / "current"
        link.symlink_to(target, target_is_directory=True)
        link.replace(root / "current")
    print(f"Entrega activa: {commit}")


def stage(root, source, commit):
    index = source / "index.html"
    if not index.is_file():
        raise ValueError("La carpeta de entrega debe contener index.html")
    releases = root / "releases"
    releases.mkdir(parents=True, exist_ok=True)
    target = releases / commit
    if target.exists():
        raise ValueError(f"{commit} ya existe. Versiona el cambio en otro commit o usa activate.")
    with tempfile.TemporaryDirectory(dir=releases) as temp:
        files = Path(temp) / "files"
        shutil.copytree(source, files)
        contents = {"commit": commit, "indexSha256": hashlib.sha256(index.read_bytes()).hexdigest()}
        (files / "revision.json").write_text(json.dumps(contents) + "\n", encoding="utf-8")
        files.rename(target)
    activate(root, commit)


def verify(url, commit):
    opener = build_opener(ProxyHandler({}))
    with opener.open(url + "/revision.json", timeout=5) as response:
        metadata = json.load(response)
    with opener.open(url + "/index.html", timeout=5) as response:
        actual = hashlib.sha256(response.read()).hexdigest()
    if metadata != {"commit": commit, "indexSha256": actual}:
        raise ValueError("La revisión o el hash servido no coincide")
    print(f"HTTP 200 · {commit} · {actual}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(".aula"))
    commands = parser.add_subparsers(dest="command", required=True)
    deploy = commands.add_parser("stage")
    deploy.add_argument("source", type=Path)
    deploy.add_argument("commit", type=revision)
    commands.add_parser("activate").add_argument("commit", type=revision)
    for name in ("serve", "verify"):
        command = commands.add_parser(name)
        command.add_argument("--port", type=int, default=8765)
        if name == "verify":
            command.add_argument("commit", type=revision)
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        if args.command == "stage":
            stage(root, args.source, args.commit)
        elif args.command == "activate":
            activate(root, args.commit)
        elif args.command == "verify":
            verify(f"http://127.0.0.1:{args.port}", args.commit)
        else:
            if not (root / "current" / "index.html").is_file():
                raise ValueError("Prepara una entrega con stage")
            handler = partial(SimpleHTTPRequestHandler, directory=root / "current")
            with ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
                print(f"http://127.0.0.1:{args.port}/", flush=True)
                server.serve_forever()
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
