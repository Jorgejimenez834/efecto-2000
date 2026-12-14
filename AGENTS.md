# Reglas del proyecto (Archivo colaborativo del Efecto 2000)

## Idioma y forma de trabajar
- Responde siempre en español y en lenguaje llano.
- Antes de crear, modificar archivos o ejecutar acciones en GitHub (Issue, Fork, push o Pull Request), presenta un PLAN breve de máximo 5 viñetas indicando qué vas a hacer y pide confirmación al usuario.
- No instales paquetes ni uses `npm`, `pip` ni gestores de dependencias. El proyecto funciona solo con HTML, CSS, JavaScript sin frameworks y Python 3 con la librería estándar.

## Reglas de colaboración (cero conflictos)
- Para añadir la aportación de un estudiante, crea **únicamente** un archivo nuevo: `anecdotas/<usuario-github>.json` (en minúsculas, sin espacios).
- **No modifiques ni borres** `index.html`, `style.css`, `app.js`, `construir.py`, `web/datos-iniciales.js`, `README.md` ni los archivos JSON de otras personas, salvo que el usuario lo pida de forma explícita.
- No incluyas `web/datos-locales.js` en commits ni Pull Requests (está excluido en `.gitignore`).
- El campo `categoria` solo puede ser uno de: `Fallo real`, `Pánico y sociedad`, `Trabajo técnico`, `Lección para hoy`.

## Verificación y seguridad
- Tras crear o modificar cualquier JSON en `anecdotas/`, ejecuta siempre `python3 construir.py` y muestra al usuario la salida completa.
- Nunca des por hecha una aportación sin recordar al usuario que abra `index.html` en Windows para comprobar visualmente su tarjeta y el filtro.
- Antes de publicar un Issue o un Pull Request en GitHub con `gh`, muestra al usuario el título y el texto exacto y espera su visto bueno.
- **Nunca pidas contraseñas ni tokens personales de GitHub en el chat.** La autenticación de `gh` se hace siempre fuera del agente con `gh auth login`.
- **Privacidad:** usa solo el nombre de usuario de GitHub (seudónimo) en el campo `autor`, en el Issue y en el Pull Request; no incluyas apellidos ni correos personales en archivos públicos ni en commits.
