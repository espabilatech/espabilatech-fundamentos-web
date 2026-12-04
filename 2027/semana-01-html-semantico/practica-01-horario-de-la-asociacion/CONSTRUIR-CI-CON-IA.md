# Construye y comprende tu CI/CD con IA

Trabaja en una rama de tu repositorio y abre una PR contra tu main. Revisa el diff, explica decisiones, incorpora feedback si lo recibes y decide cuándo fusionar. Puedes autoevaluarte; la revisión docente es voluntaria y la revisión entre compañeros opcional. Entrega el enlace y las evidencias sin instalar Apps ni webhooks.

1. Identifica qué tests y build puedes ejecutar localmente y qué merece automatizarse. Usa los comandos documentados de la práctica.
2. Pide a la IA: «Con este árbol, comandos y versiones, propón una CI para PR hacia mi main. Explica triggers, jobs, runners y steps. Usa permisos mínimos y ningún secreto. Antes de generar YAML, justifica el diseño».
3. Solicita el YAML, revísalo línea a línea y crea tú `.github/workflows/ci.yml` en la raíz del repositorio. Un archivo bajo la carpeta de la práctica no basta. Ejecuta primero los comandos localmente.
4. Comprueba trigger, directorio de trabajo, versiones, instalación reproducible, tests y build. Pregunta a la IA qué riesgos tienen las dependencias, permisos y acciones utilizadas. No uses credenciales productivas ni `pull_request_target` para ejecutar código de PR.
5. Haz commit y abre tu PR. Consulta los logs de Actions. Introduce un fallo controlado en tu rama, interpreta el mensaje, pide a la IA una corrección razonada, revisa el diff y verifica una ejecución corregida.
6. Cuando corresponda al nivel y exista entorno autorizado, diseña despliegue de pruebas, verificación HTTP/funcional y rollback. No uses un servidor externo sin permiso.

Fragmento de análisis incompleto (no es un workflow ejecutable):

```text
on: <elige y explica el evento>
jobs:
  verificar:
    runs-on: <elige runner>
    steps: <checkout, herramientas, instalación, tests, build: diseñar con IA>
```

Entrega: necesidad de automatización, prompt y evolución, YAML explicado, diff revisado, código aceptado y motivos, error detectado, log fallido y corregido, comandos y resultados, decisiones de seguridad y mantenimiento. Explica cómo entregarías y desplegarías el trabajo. En nivel guiado puedes hacerlo con ayuda; después justifica las decisiones con autonomía; en nivel de despliegue añade URL/versión y reversión. Un resultado verde no demuestra por sí solo comprensión.
