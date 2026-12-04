# Del ZIP a tu primera entrega

EspabilaTech publica y comprueba el material. Tú administras tu repositorio, construyes tu CI con IA y gestionas ramas, PR y merge. CORE registra entrega, evidencias, evaluación y progreso. La revisión docente de tu PR es voluntaria. No necesitas instalar una GitHub App, webhooks ni conceder permisos de administración o escritura a EspabilaTech.

## Entorno

Este recorrido usa terminal Bash en Linux o Ubuntu en WSL. Si todavía no tienes WSL, sigue [la instalación oficial](https://learn.microsoft.com/windows/wsl/install), reinicia cuando se indique y abre Ubuntu. Necesitas una cuenta personal en GitHub, editor y navegador. En Ubuntu puedes instalar Git, Python y unzip con `sudo apt update` y `sudo apt install git python3 unzip`. Comprueba `git --version` (2.28 o superior) y `python3 --version` (3.12 para este material). Si la distribución no ofrece esa versión, pide ayuda antes de cambiar el Python del sistema.

Solo Angular necesita Node 26.12.1 y npm. Si ya tienes nvm, ejecuta `nvm install 26.12.1` y `nvm use 26.12.1`. Si falta, sigue [la instalación de nvm](https://github.com/nvm-sh/nvm#installing-and-updating); abre otra terminal y repite esos comandos. Tras extraer el ZIP, `.nvmrc` permite usar `nvm install` y `nvm use`. Comprueba `node --version` y `npm --version` en la misma terminal. Necesitarás acceso al registro público npm para `npm ci`; no requiere un token de la academia.

Usa un asistente de programación al que ya tengas acceso; el ejercicio no requiere Ollama ni contratar un proveedor concreto. Copia solo el ticket y los archivos públicos necesarios. No pegues secretos ni información personal. El README contiene prompts guiados y explica cómo revisar sus propuestas.

## Descargar e importar

Descarga el ZIP individual y su `.zip.sha256` desde la carpeta de la práctica en el repositorio oficial (botón de descarga del archivo, no «Code > Download ZIP» del repositorio completo). Pon ambos en una carpeta de descargas. Desde esa carpeta ejecuta `sha256sum -c practica-v6.zip.sha256` para Fundamentos o `sha256sum -c practica-v4.zip.sha256` para Angular. Debe decir OK. Si falla, detente y vuelve a descargar; no mezcles versiones.

Crea una carpeta nueva y vacía fuera de otros repositorios: `mkdir -p ~/espabilatech/mi-primera-practica` y `cd ~/espabilatech/mi-primera-practica`. Usa un nombre distinto para la otra práctica. Extrae el ZIP aquí con tu gestor de archivos, incluidos los archivos ocultos, o con `unzip /ruta/real/a/practica-v6.zip` (v4 para Angular). Sustituye la ruta por la de tu descarga; no escribas el ejemplo literalmente. `ls -a` debe mostrar README.md, .gitignore y ACADEMY-PRACTICE.json en esta carpeta; no hay subcarpeta alumno/. Conserva el ZIP y su suma fuera del repositorio.

Lee README.md para conocer ticket, criterios, teoría y pruebas. En Fundamentos arranca el servidor indicado. En Angular ejecuta `npm ci` y `npm start`. Comprueba el título del starter en el navegador; Ctrl+C detiene el servidor. El starter está incompleto: que arranque o compile no significa que pase los tests.

## Tu repositorio y la rama

En GitHub entra con tu cuenta, elige New repository, selecciona tu cuenta como Owner y un nombre propio, por ejemplo `mi-fundamentos-2027`. Para este primer piloto usa un repositorio público con datos sintéticos, de modo que puedas entregar enlaces accesibles. Créalo vacío, sin README, licencia ni .gitignore automáticos. Si prefieres privacidad, acuerda una entrega de archivos/evidencias accesible con EspabilaTech; no cambies permisos para una integración automática.

Desde la carpeta extraída comprueba `git rev-parse --show-toplevel`: el error «not a git repository» es el resultado esperado antes de iniciar. Si devuelve una ruta, elige otra carpeta fuera de ese repositorio. Ejecuta:

```bash
git init -b main
git config user.name "Tu alias de aula"
git config user.email "tu-alias@example.invalid"
git status --short
git add .
git commit -m "Guardar starter público"
```

La identidad de commit es local; puedes usar la dirección noreply que muestra tu configuración de GitHub. Copia la URL HTTPS de TU repositorio y sustituye USUARIO y REPOSITORIO antes de ejecutar:

```bash
git remote add origin https://github.com/USUARIO/REPOSITORIO.git
git remote -v
git push -u origin main
git switch -c feat/primera-practica
```

El remoto debe ser tu cuenta personal. Si Git pide autenticación, usa [la autenticación HTTPS documentada por GitHub](https://docs.github.com/en/get-started/git-basics/about-remote-repositories); la contraseña normal de la cuenta no sirve para Git. No guardes tokens en URLs, archivos o capturas. Si el primer push rechaza un historial existente, no fuerces: comprueba que creaste el repositorio vacío y solicita ayuda para conservar lo que haya.

Mantén el baseline incompleto en main y desarrolla en la rama. No clones el repositorio oficial como destino de tus entregas. Sigue la investigación del defecto y la implementación con IA del README. Ejecuta los tests antes y después; guarda el comando, código de salida, criterio afectado y explicación del error. Una prueba verde aislada no demuestra que la suite completa pase. Los tests públicos tampoco sustituyen las comprobaciones manuales de accesibilidad y comprensión.

## Construir CI, abrir PR y revisar

Sigue [CONSTRUIR-CI-CON-IA.md](CONSTRUIR-CI-CON-IA.md). Para este recorrido una práctica ocupa la raíz del repositorio: los comandos se ejecutan allí. Si organizas un portfolio con carpetas, dile a la IA la ruta y revisa `working-directory`; `.github/workflows/ci.yml` siempre irá en la raíz del repositorio. Puedes usar `bash ci.sh` como comprobación local; debes diseñar tú su integración en Actions.

Antes de guardar cambios usa `git status --short`, `git diff` y `git diff --check`. Añade solo los archivos revisados con `git add RUTA` (sustituye RUTA por el archivo), mira `git diff --cached` y ejecuta `git commit -m "Implementar y comprobar la primera práctica"`. Comprueba que no añades node_modules, .aula, dist ni credenciales. Envía con `git push -u origin feat/primera-practica`.

En TU repositorio abre Pull requests > New pull request. Elige base `main` y compare `feat/primera-practica` dentro del mismo repositorio. Pon un título y describe ticket, supuestos, cambios, IA, pruebas y despliegue. Crea la PR. En Files changed revisa todo el diff y deja tu autoevaluación en la descripción o en un comentario: qué aceptaste, qué rechazaste y por qué. Si recibes revisión voluntaria, responde e incorpora las correcciones que justifiques.

En Checks o Actions abre el run de ese commit. Revisa cada step y sus logs; guarda URL y SHA. Si no hay run, revisa ubicación del YAML, evento, rama y disponibilidad de Actions en tu cuenta. «Sin ejecución» no significa aprobado. Usa el fallo controlado descrito en la actividad y corrígelo antes de fusionar. Nunca cambies un test para ocultar el defecto.

Cuando tus tests, CI y comprobaciones manuales estén correctos, revisa el último diff y usa Merge pull request > Confirm merge en tu PR. Tú controlas el merge; no esperas una revisión docente obligatoria. Si GitHub impide fusionar, lee el motivo (conflicto, permisos o reglas del repositorio) y resuélvelo sin forzar ni borrar historial. Después:

```bash
git switch main
git pull --ff-only origin main
git log -1 --oneline
git status --short
```

La fusión local o las instrucciones no prueban una PR ni Actions remotos. Conserva el SHA completo evaluado con `git rev-parse HEAD` antes de fusionar y distingue ese commit del commit de merge. Si haces nuevos cambios, vuelve a probar y actualiza las evidencias del commit.

## Despliegue

Sigue el despliegue local y la reversión del README con `aula.py`. La URL 127.0.0.1 solo funciona en tu equipo: entrega la salida de verify, commit, hash y captura, no la presentes como una web pública accesible. No es obligatorio contratar hosting. PREVIEW-REMOTA.md es una ampliación con entorno previamente autorizado; no es necesaria para entregar. Al volver a V1 con activate cambia el sitio servido, no se revierte tu historial Git. Guarda los identificadores V1/V2 y qué viste tras restaurar.

## Entrega a EspabilaTech

Crea `ENTREGA.md` en tu rama con este dossier antes del último commit (puedes completar enlaces de PR y CI en su descripción después). No necesitas copiar datos personales ni tokens:

- Identidad de ACADEMY-PRACTICE.json: artifactId, versión, distributionRevision y sourceManifestSha256; añade SHA-256 del ZIP descargado.
- URL de tu repositorio y de la PR a tu propio main.
- SHA completo del commit evaluado, obtenido con `git rev-parse HEAD`; anótalo en la PR o formulario después del commit para evitar autorreferencia.
- Comandos y resultados de tests, fallo explicado y corrección; URL del run de Actions ligado a ese SHA y evidencia de fallo/recuperación.
- Despliegue local: URL, versión, hash, captura, comprobaciones funcionales/teclado y reversión. URL pública solo si procede y existe.
- Breve explicación de qué pediste a IA, qué revisaste o rechazaste, decisiones propias y qué aprendiste. Añade autoevaluación según la rúbrica; revisión ajena si la hubo.

Presenta a EspabilaTech el enlace de tu PR que contiene el dossier (o el enlace permanente al dossier en ese commit) y el enlace del repositorio, a través del canal de entrega que te indique el aula. Si aún no tienes canal, consúltalo: este paquete no inventa un portal de CORE. El dossier y los logs deben poder abrirse por el evaluador. CORE puede registrar esta entrega por enlace sin administrar tu repositorio; la evaluación y el progreso se registran después, por separado del merge. Una evidencia aportada por ti no se presenta como verificación independiente de GitHub.

Referencias: [crear repositorio](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository), [crear PR](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request) y [conceptos de Actions](https://docs.github.com/en/actions/get-started/quickstart).
