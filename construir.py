#!/usr/bin/env python3
"""Valida las anécdotas de anecdotas/*.json y genera los datos JS para index.html."""

import argparse
import json
import sys
from pathlib import Path

CAMPOS_OBLIGATORIOS = (
    "titulo",
    "fecha",
    "lugar",
    "categoria",
    "anecdota",
    "importancia",
    "fuente",
    "autor",
)

CATEGORIAS_VALIDAS = (
    "Fallo real",
    "Pánico y sociedad",
    "Trabajo técnico",
    "Lección para hoy",
)


def cargar_anecdotas(carpeta: Path) -> tuple[list[dict], list[str]]:
    """Lee y valida todos los JSON visibles de `carpeta`."""
    anecdotas: list[dict] = []
    errores: list[str] = []

    if not carpeta.exists() or not carpeta.is_dir():
        return [], [f"No existe la carpeta de anécdotas: {carpeta}"]

    rutas = sorted(
        p for p in carpeta.iterdir()
        if p.is_file() and p.suffix.lower() == ".json" and not p.name.startswith(".")
    )

    for ruta in rutas:
        try:
            contenido = ruta.read_text(encoding="utf-8-sig")
            dato = json.loads(contenido)
        except UnicodeDecodeError:
            errores.append(f"{ruta.name}: el archivo no está guardado en UTF-8 (revisa la codificación).")
            continue
        except json.JSONDecodeError as exc:
            errores.append(f"{ruta.name}: JSON mal formado (línea {exc.lineno}, columna {exc.colno}).")
            continue
        except OSError as exc:
            errores.append(f"{ruta.name}: no se pudo leer el archivo ({exc}).")
            continue

        if not isinstance(dato, dict):
            errores.append(f"{ruta.name}: el archivo debe contener un objeto JSON {{...}}.")
            continue

        errores_archivo: list[str] = []
        limpio: dict[str, str] = {}

        for campo in CAMPOS_OBLIGATORIOS:
            valor = dato.get(campo)
            if not isinstance(valor, str) or not valor.strip():
                errores_archivo.append(f"{ruta.name}: falta el campo obligatorio '{campo}' o está vacío.")
            else:
                limpio[campo] = valor.strip()

        categoria = limpio.get("categoria")
        if categoria and categoria not in CATEGORIAS_VALIDAS:
            permitidas = ", ".join(CATEGORIAS_VALIDAS)
            errores_archivo.append(
                f"{ruta.name}: categoría '{categoria}' no válida. Usa una de: {permitidas}."
            )

        if errores_archivo:
            errores.extend(errores_archivo)
            continue

        limpio["_archivo"] = ruta.name
        anecdotas.append(limpio)

    return anecdotas, errores


def generar_js(anecdotas: list[dict], nombre_global: str) -> str:
    """Serializa la lista de anécdotas a un archivo JS seguro para cargar por <script>."""
    cuerpo = json.dumps(anecdotas, ensure_ascii=False, indent=2)
    cuerpo = cuerpo.replace("</", "<\\/")
    return f"window.{nombre_global} = {cuerpo};\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Valida anecdotas/*.json y genera el archivo JS para abrir index.html."
    )
    parser.add_argument(
        "--inicial",
        action="store_true",
        help="Genera web/datos-iniciales.js en lugar de web/datos-locales.js.",
    )
    args = parser.parse_args(argv)

    raiz = Path(__file__).resolve().parent
    carpeta_anecdotas = raiz / "anecdotas"
    anecdotas, errores = cargar_anecdotas(carpeta_anecdotas)

    if errores:
        print("Se han encontrado errores al validar las anécdotas:", file=sys.stderr)
        for err in errores:
            print(f"  - {err}", file=sys.stderr)
        return 1

    carpeta_web = raiz / "web"
    carpeta_web.mkdir(parents=True, exist_ok=True)

    if args.inicial:
        destino = carpeta_web / "datos-iniciales.js"
        nombre_global = "ANECDOTAS_INICIALES"
    else:
        destino = carpeta_web / "datos-locales.js"
        nombre_global = "ANECDOTAS_LOCALES"

    destino.write_text(generar_js(anecdotas, nombre_global), encoding="utf-8")
    print(f"OK: {len(anecdotas)} anécdotas válidas cargadas en {destino.relative_to(raiz)}.")
    print("Abre index.html en tu navegador para ver la web actualizada.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
