"""Descarga las fotos del mural listadas en el Excel a data/originales/.

Uso: python scripts/descargar_fotos.py
Se puede repetir: las fotos que ya estan descargadas no se vuelven a pedir.
Genera data/descargas.csv con el resultado de cada enlace.
"""
import csv
import html
import re
import time
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
EXCEL = RAIZ / "Observatorio de Nubes - Datos.xlsx"
DESTINO = RAIZ / "data" / "originales"
EXTENSIONES = {b"\xff\xd8\xff": ".jpg", b"\x89PNG": ".png", b"GIF8": ".gif", b"RIFF": ".webp"}


def leer_enlaces():
    """Devuelve los enlaces de la columna ImageUrl, en el orden del Excel."""
    with zipfile.ZipFile(EXCEL) as z:
        xml = z.read("xl/sharedStrings.xml").decode("utf-8")
    textos = [html.unescape("".join(re.findall(r"<t[^>]*>(.*?)</t>", si, re.S)))
              for si in re.findall(r"<si>(.*?)</si>", xml, re.S)]
    return [t for t in textos if t.startswith("https://")]


def descargar(item):
    numero, url = item
    nombre = f"nube_{numero:04d}"
    existente = next(DESTINO.glob(nombre + ".*"), None)
    if existente:
        return nombre, url, existente.name, "ok"
    error = ""
    for intento in range(3):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                datos = r.read()
            ext = next((e for firma, e in EXTENSIONES.items() if datos.startswith(firma)), None)
            if ext is None and datos[4:8] == b"ftyp":
                ext = ".heic"
            if ext is None:
                return nombre, url, "", "no es una imagen"
            (DESTINO / (nombre + ext)).write_bytes(datos)
            return nombre, url, nombre + ext, "ok"
        except Exception as exc:  # red o enlace caido: se reintenta
            error = str(exc)
            time.sleep(2 * (intento + 1))
    return nombre, url, "", error


def main():
    DESTINO.mkdir(parents=True, exist_ok=True)
    enlaces = leer_enlaces()
    print("Enlaces en el Excel:", len(enlaces), "| distintos:", len(set(enlaces)))
    with ThreadPoolExecutor(max_workers=6) as pool:
        resultados = list(pool.map(descargar, enumerate(enlaces, 1)))
    with open(RAIZ / "data" / "descargas.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "url", "archivo", "estado"])
        w.writerows(resultados)
    fallidas = [r for r in resultados if r[3] != "ok"]
    print("Descargadas:", len(resultados) - len(fallidas), "| fallidas:", len(fallidas))
    for r in fallidas:
        print("  ", r[0], r[3])


if __name__ == "__main__":
    main()
