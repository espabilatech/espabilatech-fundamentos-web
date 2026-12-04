# Semana 1 · El horario de la asociación

## Recorrido de la semana

- **Recorrido guiado obligatorio.** Lee el ticket, prepara el starter y la rama, reproduce el fallo y dirige dos iteraciones con IA. Revisa el diff, pasa la suite y CI, verifica el despliegue local y revierte una revisión. Cierra con una autoevaluación documentada del diff y una PR contra tu propio main. La revisión de otra persona es voluntaria.
- **Competencias que debes comprender.** Comprende qué relaciona un par `dt`/`dd`, cómo funciona un enlace de fragmento y por qué verificas por separado la estructura, el ancho y el teclado.
- **Actividades con ayuda.** Usa los ejemplos de prompts, test enfocado y reversión de esta guía; pide ayuda si la necesitas. Toma tú la decisión de aceptar el diff y explica la causa del fallo.
- **Reto opcional.** Intercambia dos días en una copia de trabajo, predice el fallo, ejecuta la suite y restaura el orden. Si quieres, añade un caso de prueba para otra regresión. El [preview remoto](PREVIEW-REMOTA.md) también es opcional, con un entorno de aula autorizado.
- **Evidencias mínimas para aprobar.** Ticket con un supuesto, dos prompts con una decisión sobre el diff, prueba del defecto antes y después, rama y commit, autoevaluación del diff (o revisión voluntaria con respuesta), resultado de CI, URL funcional y reversión local, y una justificación breve. Se admite acompañamiento durante el recorrido. Explica tú la causa del fallo y una decisión propia. La revisión de la rúbrica debe constatar cada evidencia.

## Ticket empresarial
Coordinación publica el horario en varios mensajes. Una persona que llega desde el móvil necesita saber si habrá actividad el domingo y dónde consultar un cambio. La asociación quiere una sola página, fácil de mantener editando el archivo. Antes de abrir el editor, anota quién actualiza la página, qué significa «cerrado» y qué información falta. Deja esos supuestos en la descripción de tu PR. Los datos del encargo son sintéticos.

## Requisitos y aceptación
- **WEB-1 · Horario.** Se ven siete pares día/actividad en orden, de lunes a domingo. Usa lunes y jueves 10:00–13:00 Arte, martes 16:00–19:00 Danza, miércoles 18:00–21:00 Reunión, viernes 16:00–20:00 Cine, sábado 09:00–14:00 Mercado y domingo Cerrado. Conserva el orden cuando edites una franja.
- **WEB-2 · Semántica.** Página en español con un encabezado principal, un `main` y una lista de descripción. El vínculo de consultas lleva a una sección identificada por `contacto` que dice «Consulta el tablón de la sede». Omite datos de contacto reales.
- **WEB-3 · Móvil y teclado.** A 320 px se lee el horario sin desplazamiento horizontal. Tab muestra un foco claro y Enter abre la sección de contacto. Usa solo archivos HTML y CSS locales, sin JavaScript y sin dependencias externas.
- **WEB-4 · Entrega.** Ejecuta los tests del workspace, entrega el diff revisado y verifica la URL del entorno de pruebas. Guarda evidencia de una reversión.

## Teoría paso a paso
HTML describe la función de cada parte del documento. Abre `site/index.html` y localiza tres niveles: `html lang="es"` declara el idioma, `head` contiene metadatos y `body` contiene lo visible. `title` nombra la pestaña y `h1` encabeza el contenido. `main` delimita el contenido principal. Una `section` con un `h2` identificado puede tomar ese encabezado como nombre mediante `aria-labelledby`.

Una lista de descripción `dl` conserva la relación entre el término `dt` y su descripción `dd`. En este ejercicio son día y actividad. `td` representa una celda dentro de una fila de tabla. Un navegador puede mostrar su texto o reorganizar el marcado si la celda está fuera de lugar. El aspecto visual por sí solo no garantiza que Domingo tenga el papel esperado. En un enlace `href="#contacto"`, el fragmento identifica un elemento de esta misma página.

CSS define la presentación. El meta viewport permite que el ancho de diseño coincida con el dispositivo. `max-width` limita la columna en pantallas grandes. Las unidades `rem` dependen del tamaño base del texto. Una regla como `padding: clamp(1rem, 4vw, 2rem)` adapta el espacio entre dos límites. Evita anchos fijos mayores que la ventana. Usa `:focus-visible` para que el teclado tenga una indicación perceptible. Al revisar colores, contrasta el texto y su fondo, y conserva la identificación de los enlaces.

## Preparación
Empieza por [preparar tu repositorio y entregar](PRIMEROS-PASOS-Y-ENTREGA.md). El ZIP se extrae directamente: no contiene una carpeta `alumno/`.

Trabaja en Linux o WSL desde esta carpeta. Necesitas un editor de texto, Git 2.28 o superior, Python 3.12 y un navegador con herramientas de desarrollo. Comprueba `git --version` y `python3 --version`. Usa un asistente de programación ya autorizado por el aula. Puede ser un chat local con interfaz de código, o Ollama si ya está instalado y tiene un modelo de código disponible: `ollama list` y `ollama run <modelo-ya-disponible>`. En una interfaz de chat pega solo los fragmentos de este workspace y el ticket. Omite credenciales, contactos reales y archivos fuera del ejercicio. Si tu asistente edita archivos, revisa el diff antes de aceptar cambios y ejecuta los comandos de prueba tú mismo. Los ejemplos de `casos/` permiten practicar la revisión aunque el asistente proponga otra solución. Abre el starter con `python3 -m http.server 8000 --bind 127.0.0.1 --directory site`, visita `http://127.0.0.1:8000/` y comprueba el título. Ctrl+C detiene el servidor.

## Git y colaboración
Sigue [el recorrido personal](PRIMEROS-PASOS-Y-ENTREGA.md): importa el ZIP como baseline en tu propio `main`, sube ese baseline y crea `feat/horario`. La PR irá de esa rama a tu propio `main`. Revisa `git diff` antes de cada commit y la pestaña Files changed antes del merge. Tú decides cuándo fusionar tras comprobar tests y CI. La revisión docente o entre compañeros es voluntaria; puedes documentar tu autoevaluación.

## Investigación del error
Antes de generar tu versión, prueba el borrador defectuoso contra la misma suite. Parte de la rama limpia y ejecuta:

```bash
cp casos/domingo-defectuoso.html site/index.html
python3 -m unittest discover -s tests -k calendar -v
git diff -- site/index.html
```

Debe fallar el test de los pares del calendario. Cuenta los términos encontrados y señala el elemento que causa el fallo. Pide a la IA una explicación y un cambio mínimo. Aplica en el archivo de trabajo el cambio que puedas justificar, vuelve a ejecutar ese test y guarda en tus notas el antes, el después y la explicación. El caso contiene solo el horario para aislar el fallo. Vuelve al starter con `git restore -- site/index.html` antes de implementar el ticket completo.

## Implementación con IA
**Prompt inicial.** «Actúa como asistente de una primera práctica HTML/CSS. Lee el ticket y WEB-1 a WEB-4. Antes de editar, devuelve tres preguntas de negocio y dime qué supuestos usarás con datos sintéticos. Después propón un diff limitado a site/index.html y site/styles.css. Usa dl, dt y dd, un enlace al tablón con fragmento, ancho flexible y foco visible. Conserva los nombres de archivos y justifica tus cambios. Detente antes de ejecutar comandos».

**Primera revisión.** Si la respuesta dice «Domingo puede ser una celda excepcional», compara el HTML con la salida real. Una etiqueta visualmente convincente puede provocar que el test encuentre seis términos. Localiza además el nombre accesible de horario y destino, y rechaza pseudodatos que parezcan un contacto real.

**Prompt mejorado.** «El test informa de seis términos porque Domingo está en td dentro de dl. Explica por qué el navegador puede mostrarlo y aun así fallar WEB-1. Propón solo el cambio de la etiqueta, conserva el cierre, su dd y los seis pares anteriores. No cambies tests ni añadas scripts. Indica qué resultado debo esperar de la prueba enfocada». Tras esa corrección usa el prompt inicial para el resto del trabajo y ajusta instrucciones con tus supuestos. Presenta el diff, los dos prompts y tu decisión de aceptar o rechazar líneas concretas.

## Tests y revisión del código
Ejecuta `python3 -m unittest discover -s tests -v`. Los tests leen `site/index.html`, tu trabajo actual. El starter falla en lo que todavía falta. La suite revisa los pares del calendario y el ancla, y comprueba estructura y recursos locales. Las comprobaciones de contraste, foco, navegación y 320 px requieren abrir el navegador. Si una prueba falla, anota el requisito afectado, revisa el cambio que propuso la IA y vuelve a correr la suite antes de guardar el commit.

## Integración continua
Ejecuta `bash ci.sh` desde la carpeta de la práctica. Es un script local de validación, no una pipeline de GitHub. Este paquete no incluye YAML resuelto: debes construirlo con IA siguiendo [la actividad](CONSTRUIR-CI-CON-IA.md). Describe a la IA Python 3.12 y las pruebas de `tests/`, la ruta de trabajo y el evento PR contra tu main. Revisa y explica el workflow antes de guardarlo en la raíz de tu repositorio. La salida local no demuestra que Actions se haya ejecutado: guarda también el enlace del run remoto y su commit cuando exista.

## Despliegue de pruebas y reversión
Tras pasar CI y guardar un commit, prepara la carpeta `site` como entrega en loopback:

```bash
python3 aula.py stage site "$(git rev-parse --short HEAD)"
python3 aula.py serve
```

En otra terminal, desde la raíz, ejecuta `python3 aula.py verify "$(git rev-parse --short HEAD)"`. Comprueba HTTP 200 y el SHA-256 del HTML. Abre `http://127.0.0.1:8765/`; en DevTools elige 320 px. Recorre los siete días, pulsa Tab hasta el enlace y Enter para ir a la sección. Apunta la URL, el commit y qué viste.

Guarda ese identificador como V1. Ajusta un detalle válido, por ejemplo el tamaño de un espacio sin alterar los datos exigidos por WEB-1. Ejecuta CI, guarda V2 y ejecuta `stage` y `verify` sobre V2. Mantén el servidor abierto y vuelve a V1 con `python3 aula.py activate <commit-V1>` seguido de `python3 aula.py verify <commit-V1>`, sustituyendo el marcador. Refresca la URL y confirma que ves la versión anterior. Los dos despliegues quedan disponibles localmente. Para detener el servidor usa Ctrl+C.

### Preview remoto opcional
Repite la entrega con el mismo commit en un host de pruebas del aula, siguiendo [la guía de preview remoto](PREVIEW-REMOTA.md). Usa tu CI si está habilitada y registra la URL de túnel, la rama y el commit.

## Justificación y entrega
Entrega a EspabilaTech el [dossier por enlace](PRIMEROS-PASOS-Y-ENTREGA.md#entrega-a-espabilatech): ticket comentado, trazas del caso defectuoso, prompts con un fragmento de respuesta, diff, referencia de commits, salida de tests, verificación de URL y resultado de reversión. Defiende en un párrafo por qué una lista de descripción y una página estática sirven para este ticket. Como ampliación, piensa qué cambiaría si coordinación necesitara actualizar el horario sin editar HTML.

## Rúbrica
Cada fila vale 0 a 2: 0 sin evidencia, 1 completa con ayuda o evidencia parcial, 2 autónoma con explicación y evidencia reproducible. Una fila sin evidencia requiere revisión. El revisor comprueba el recorrido, no solo la página.

| Competencia | Evidencia para 2 puntos |
| --- | --- |
| Negocio y requisitos | Explica usuario y supuestos; vincula los cuatro criterios a pruebas o revisión. |
| Diseño y teoría | Justifica `dl`, el foco y el diseño flexible mostrando dónde actúan. |
| IA y revisión de código | Presenta prompts iterados, una decisión de aceptación o rechazo y un diff acotado. |
| Depuración y testing | Reproduce Domingo en rojo, explica la causa, muestra el verde y explica qué verifica la suite. |
| Git, colaboración y CI | Rama y commits, autoevaluación del diff o revisión voluntaria, y salida de CI ligada al commit. |
| Entrega y decisiones | Comprueba URL y reversión, y defiende el alcance estático. |
