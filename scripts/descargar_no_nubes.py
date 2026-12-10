"""Reune las imagenes de la clase "no nube" en data/no_nube/.

Uso: python scripts/descargar_no_nubes.py

Dos fuentes:
  - COCO test2017: fotos generales (personas, comida, objetos, calles...).
  - Wikimedia Commons: casos dificiles (cielo despejado, humo, niebla...).

La seleccion queda en listas/no_nube.csv con la fuente y la licencia de cada imagen.
Si ese archivo ya existe se descarga exactamente lo que dice, para reproducir el conjunto.
"""
import csv
import io
import json
import random
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DESTINO = RAIZ / "data" / "no_nube"
LISTA = RAIZ / "listas" / "no_nube.csv"
CAMPOS = ["id", "categoria", "fuente", "url", "pagina", "licencia"]
AGENTE = {"User-Agent": "mural-nubes-proyecto-estudiantil/1.0 (python urllib)"}
SEMILLA = 42

N_GENERALES = 260  # se piden de mas porque la revision visual descarta algunas
POR_CATEGORIA = 15
CASOS_DIFICILES = {
    "cielo_despejado": "clear blue sky",
    "cielo_nocturno": "night sky stars",
    "humo": "smoke plume",
    "niebla": "dense fog street",
    "nieve": "snow covered ground",
    "espuma": "sea foam",
    "algodon": "cotton wool",
    "pared_blanca": "white plaster wall texture",
    "dibujo_de_nube": "cloud drawing illustration",
    "agua": "water surface ripples",
}


def pedir(url):
    """Descarga con reintentos; espera mas si el servidor pide bajar el ritmo."""
    for intento in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=AGENTE), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 500, 502, 503) or intento == 4:
                raise
            time.sleep(10 * (intento + 1))


def elegir_generales():
    info = pedir("https://s3.amazonaws.com/images.cocodataset.org/annotations/image_info_test2017.zip")
    with zipfile.ZipFile(io.BytesIO(info)) as z:
        datos = json.loads(z.read("annotations/image_info_test2017.json"))
    licencias = {l["id"]: l["name"] for l in datos["licenses"]}
    imagenes = sorted(datos["images"], key=lambda i: i["id"])
    for img in random.Random(SEMILLA).sample(imagenes, N_GENERALES):
        url = "https://s3.amazonaws.com/images.cocodataset.org/test2017/" + img["file_name"]
        yield {"categoria": "general", "fuente": "COCO test2017", "url": url,
               "pagina": img.get("flickr_url", ""), "licencia": licencias.get(img["license"], "")}


def elegir_dificiles():
    for categoria, consulta in CASOS_DIFICILES.items():
        parametros = urllib.parse.urlencode({
            "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
            "gsrsearch": f"{consulta} filetype:bitmap", "gsrlimit": 40,
            "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 960,
        })
        paginas = json.loads(pedir("https://commons.wikimedia.org/w/api.php?" + parametros))["query"]["pages"]
        halladas = 0
        for pagina in sorted(paginas.values(), key=lambda p: p["index"]):
            info = pagina["imageinfo"][0]
            url = info.get("thumburl", "")
            if halladas == POR_CATEGORIA or not re.search(r"\.(jpe?g|png)(\?|$)", url, re.I):
                continue
            halladas += 1
            yield {"categoria": categoria, "fuente": "Wikimedia Commons", "url": url,
                   "pagina": info["descriptionurl"],
                   "licencia": info["extmetadata"].get("LicenseShortName", {}).get("value", "")}
        time.sleep(2)


def main():
    DESTINO.mkdir(parents=True, exist_ok=True)
    if LISTA.exists():
        with open(LISTA, encoding="utf-8") as f:
            filas = list(csv.DictReader(f))
    else:
        filas = list(elegir_generales()) + list(elegir_dificiles())
        for numero, fila in enumerate(filas, 1):
            fila["id"] = f"no_{numero:04d}"
        LISTA.parent.mkdir(exist_ok=True)
        with open(LISTA, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, CAMPOS)
            w.writeheader()
            w.writerows(filas)

    fallidas = []
    for fila in filas:
        archivo = DESTINO / (fila["id"] + ".jpg")  # la extension es nominal; PIL lee el contenido
        if archivo.exists():
            continue
        try:
            archivo.write_bytes(pedir(fila["url"]))
        except Exception as exc:
            fallidas.append((fila["id"], str(exc)))
        time.sleep(1 if fila["fuente"] == "Wikimedia Commons" else 0)
    print("En la lista:", len(filas), "| descargadas:", len(list(DESTINO.glob("*.jpg"))), "| fallidas:", len(fallidas))
    for f in fallidas:
        print("  ", *f)


if __name__ == "__main__":
    main()
