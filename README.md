# Archivo colaborativo del Efecto 2000 (Y2K)

Web colaborativa de **1.º de Bachillerato (Ciencias de la Computación)** sobre el **Efecto 2000 (Y2K)**: anécdotas reales de aquel momento y por qué sigue siendo importante para la informática actual.

## Ver la web en tu ordenador

No necesitas instalar nada ni arrancar ningún servidor:

1. Abre la carpeta del proyecto en el Explorador de archivos de Windows.
2. Haz doble clic en `index.html` para abrirlo en Firefox o en tu navegador habitual.

Si has añadido o modificado una anécdota en `anecdotas/`, ejecuta antes desde la terminal de tu máquina virtual:

```bash
python3 construir.py
```

Ese comando valida todos los archivos de `anecdotas/` y genera `web/datos-locales.js` (que está en `.gitignore` para evitar conflictos en los Pull Requests). Después recarga `index.html`.

## Cómo colaborar con tu anécdota

Cada persona añade **un único archivo nuevo** dentro de la carpeta `anecdotas/` llamado `anecdotas/<tu-usuario-github>.json` (en minúsculas y sin espacios). No modifiques `index.html`, `style.css`, `app.js`, `construir.py` ni los archivos de otros compañeros.

### Formato obligatorio del archivo JSON

```json
{
  "titulo": "Titular breve de la anécdota",
  "fecha": "Momento aproximado (p. ej. 1 de enero de 2000)",
  "lugar": "País, ciudad o ámbito",
  "categoria": "Fallo real",
  "anecdota": "Relato claro en 2 a 4 frases de qué ocurrió.",
  "importancia": "En 1 o 2 frases, qué demuestra sobre el software y por qué importa.",
  "fuente": "Medio, artículo o libro donde lo has comprobado",
  "autor": "tu-usuario-github"
}
```

El campo `categoria` debe ser exactamente uno de estos cuatro valores:

- `Fallo real`
- `Pánico y sociedad`
- `Trabajo técnico`
- `Lección para hoy`

### Comprobación antes de abrir tu Pull Request

1. Ejecuta `python3 construir.py` y comprueba que responde `OK:` sin errores.
2. Abre `index.html` en tu navegador y comprueba que aparece tu tarjeta y que el filtro de tu categoría funciona.
3. Comprueba que en tu Pull Request solo se añade tu archivo `anecdotas/<tu-usuario-github>.json` y enlaza tu Issue con `Closes #<numero>`.
