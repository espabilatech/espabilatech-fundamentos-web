# Preview remoto opcional · entorno privado de aula

El recorrido local con `aula.py` sigue siendo el obligatorio. Esta ruta reutiliza `ci.sh` y `aula.py` en un Linux de pruebas al que el aula ya tenga acceso por SSH. Pide al instructor el alias SSH, la clave de host verificada, una carpeta de trabajo dedicada y el puerto asignado. El ejemplo usa `aula-preview` en el directorio personal remoto y el puerto 18765. Usa los valores autorizados si son otros. El navegador abre `http://127.0.0.1:18765/` en tu equipo y el túnel lo conecta con el host remoto. Cada revisor necesita su propia autorización SSH y su propio túnel para abrir esa URL.

## Preparar el commit y transferir el build

Desde tu rama de trabajo, confirma con `git status --short` que guardaste tus cambios. En tu equipo usa Bash y ejecuta estos comandos, sustituyendo el alias del aula. Conserva esta terminal para las verificaciones. El comando CI se ejecuta en una copia del commit, por lo que el build excluye tus cambios sin guardar. Si ya hay CI alojada en el repositorio de aula, anota también la URL del job correspondiente a ese commit o a la PR.

```bash
AULA_SSH=alias-autorizado
BUILD=site
COMMIT=$(git rev-parse HEAD)
BRANCH=$(git branch --show-current)
LAB=$(mktemp -d)

(
  set -e -o pipefail
  test -n "$BRANCH"
  test -z "$(git status --porcelain)"
  mkdir -p "$LAB/workspace" "$LAB/entrega/site"
  git archive "$COMMIT" | tar -xf - -C "$LAB/workspace"
  (cd "$LAB/workspace" && bash ci.sh)
  cp -a "$LAB/workspace/$BUILD/." "$LAB/entrega/site/"
  cp "$LAB/workspace/aula.py" "$LAB/entrega/"
  python3 -c 'import json,sys; print(json.dumps({"branch":sys.argv[1],"commit":sys.argv[2]}))' \
    "$BRANCH" "$COMMIT" > "$LAB/entrega/site/preview.json"
  (cd "$LAB/entrega/site" && find . -type f -print0 | sort -z | xargs -0 sha256sum) \
    > "$LAB/assets.sha256"
  tar -czf "$LAB/$COMMIT.tar.gz" -C "$LAB/entrega" .
  scp "$LAB/$COMMIT.tar.gz" "$AULA_SSH:aula-preview/"
)
printf 'Rama %s · commit %s\n' "$BRANCH" "$COMMIT"
```

Si falla la preparación o la copia, corrige el error antes de entrar al host. En otra terminal, inicia la sesión con el alias real. Usa un puerto local libre si 18765 ya está en uso y adapta la URL y los comandos de verificación.

```bash
ssh -o ExitOnForwardFailure=yes -L 127.0.0.1:18765:127.0.0.1:18765 alias-autorizado
```

Ya en el host, sustituye el valor de `COMMIT` por el hash completo que imprimiste localmente. Ejecuta las órdenes en la carpeta asignada. La primera revisión arranca el servidor. Si ya está abierto y preparas otra revisión, usa una segunda sesión SSH para ejecutar el bloque hasta `stage`. Comparte la misma carpeta de entregas.

```bash
COMMIT=hash-completo-del-commit
cd ~/aula-preview
mkdir "$COMMIT" &&
tar -xzf "$COMMIT.tar.gz" -C "$COMMIT" &&
python3 "$COMMIT/aula.py" --root releases-aula stage "$COMMIT/site" "$COMMIT"
```

Cuando `stage` termine correctamente, arranca el servidor remoto en esa sesión si aún no estaba en ejecución:

```bash
python3 "$COMMIT/aula.py" --root releases-aula serve --port 18765
```

## Verificar la URL y el contenido

Desde la primera terminal de tu equipo, verifica el índice y compara los bytes que realmente sirve el túnel con los que empaquetaste. Los comandos presuponen los nombres de archivos simples que produce esta práctica.

```bash
PREVIEW=http://127.0.0.1:18765
python3 aula.py verify "$COMMIT" --port 18765
(
  set -e -o pipefail
  curl -fsS "$PREVIEW/preview.json" | cmp "$LAB/entrega/site/preview.json" -
  while read -r hash path; do
    curl -fsS "$PREVIEW/${path#./}" | sha256sum | grep -Fx "$hash  -"
  done < "$LAB/assets.sha256"
)
```

Abre la URL en el navegador. Comprueba siete días, 320 px sin desborde y el enlace de contacto con Tab y Enter. Apunta en la PR o en las notas de revisión la URL, la rama y el commit completo, la referencia a CI, el HTTP 200 y el resultado funcional.

## Volver a una entrega ya verificada

Antes de sustituir la primera revisión, conserva su commit y su fichero `assets.sha256`. Para revertir, abre otra sesión en el host mientras el servidor sigue activo. Desde `~/aula-preview`, sustituye el marcador por el primer commit.

```bash
ANTERIOR=hash-completo-anterior
python3 "$ANTERIOR/aula.py" --root releases-aula activate "$ANTERIOR"
```

Desde tu equipo ejecuta `python3 aula.py verify "$ANTERIOR" --port 18765` con el valor anterior y comprueba su `preview.json`, sus hashes y su comportamiento en el navegador. Cuando acabe la revisión, detén `serve` con Ctrl+C y cierra las sesiones del túnel. Las revisiones quedan disponibles en la carpeta del aula según la política del instructor.
