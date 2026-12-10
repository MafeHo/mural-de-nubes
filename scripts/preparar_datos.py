"""Iguala el formato de todas las imagenes y las separa en entrenamiento, validacion y prueba.

Uso: python scripts/preparar_datos.py   (despues de los dos scripts de descarga)

- Recorta la franja inferior (marca de agua del celular), deja un cuadrado central,
  reduce a 256 x 256 y guarda como JPEG. El mismo tratamiento para las dos clases.
- Separa 70/15/15 por clase y categoria. Las fotos casi iguales (misma rafaga o
  misma escena) forman un grupo que nunca se reparte entre particiones.

Salidas: data/preparadas/<particion>/<clase>/*.jpg y listas/particiones.csv
"""
import csv
import random
import shutil
from collections import Counter, defaultdict
from pathlib import Path

from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
LISTAS = RAIZ / "listas"
SALIDA = DATA / "preparadas"
SEMILLA = 42
FRANJA_INFERIOR = 0.09  # fraccion de la altura que ocupa la marca de agua
LADO = 256
FRACCIONES = {"entrenamiento": 0.70, "validacion": 0.15, "prueba": 0.15}

# Fotos sin nubes de la carpeta de nubes: son "no nube" tomadas con celular
DE_NUBE_A_NO_NUBE = ["nube_0089", "nube_0234", "nube_0295"]

# Grupos de fotos casi iguales, identificados en la revision visual
GRUPOS_NUBE = [
    "0050 0051", "0054 0055", "0065 0066 0067 0068 0070", "0090 0091", "0097 0098",
    "0102 0103", "0116 0117", "0121 0122", "0123 0124 0125", "0149 0150 0153",
    "0157 0158", "0175 0176 0177", "0183 0184", "0196 0197 0198", "0209 0210 0211",
    "0217 0218", "0223 0224", "0236 0237", "0285 0286", "0289 0290", "0296 0297",
    "0307 0308",
]
GRUPOS_NO_NUBE = [
    "0262 0263 0264", "0293 0295", "0297 0298", "0348 0349 0350", "0353 0354 0355",
    "0372 0373", "0379 0380", "0388 0389 0390 0391",
]


def leer_csv(ruta):
    with open(ruta, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def reunir():
    """Lista de imagenes utiles con su clase, categoria y grupo."""
    fuera = {f["id"] for f in leer_csv(LISTAS / "excluidas.csv")}
    categorias = {f["id"]: f["categoria"] for f in leer_csv(LISTAS / "no_nube.csv")}
    grupo_de = {}
    for prefijo, grupos in (("nube_", GRUPOS_NUBE), ("no_", GRUPOS_NO_NUBE)):
        for grupo in grupos:
            miembros = [prefijo + n for n in grupo.split()]
            grupo_de.update({m: miembros[0] for m in miembros})

    imagenes = []
    for carpeta in ("originales", "no_nube"):
        for archivo in sorted((DATA / carpeta).glob("*.jpg")):
            ident = archivo.stem
            if ident in DE_NUBE_A_NO_NUBE:
                clase, categoria = "no_nube", "celular"
            elif ident in fuera:
                continue
            elif carpeta == "originales":
                clase, categoria = "nube", "mural"
            else:
                clase, categoria = "no_nube", categorias[ident]
            imagenes.append({"id": ident, "clase": clase, "categoria": categoria,
                             "grupo": grupo_de.get(ident, ident), "origen": archivo})
    return imagenes


def separar(imagenes):
    """Asigna particion por grupos, manteniendo la proporcion dentro de cada categoria."""
    estratos = defaultdict(lambda: defaultdict(list))
    for img in imagenes:
        estratos[(img["clase"], img["categoria"])][img["grupo"]].append(img)
    azar = random.Random(SEMILLA)
    for clave in sorted(estratos):
        grupos = [estratos[clave][g] for g in sorted(estratos[clave])]
        azar.shuffle(grupos)
        grupos.sort(key=len, reverse=True)  # primero los grandes, para cuadrar mejor
        total = sum(len(g) for g in grupos)
        actual = Counter()
        for grupo in grupos:
            # va a la particion a la que mas le falta para llegar a su cuota
            destino = max(FRACCIONES, key=lambda p: FRACCIONES[p] * total - actual[p])
            actual[destino] += len(grupo)
            for img in grupo:
                img["particion"] = destino


def preparar(origen, destino):
    imagen = ImageOps.exif_transpose(Image.open(origen)).convert("RGB")
    ancho, alto = imagen.size
    imagen = imagen.crop((0, 0, ancho, round(alto * (1 - FRANJA_INFERIOR))))
    ImageOps.fit(imagen, (LADO, LADO), Image.LANCZOS).save(destino, "JPEG", quality=90)


def main():
    imagenes = reunir()
    separar(imagenes)
    shutil.rmtree(SALIDA, ignore_errors=True)  # se regenera completa
    for img in imagenes:
        carpeta = SALIDA / img["particion"] / img["clase"]
        carpeta.mkdir(parents=True, exist_ok=True)
        preparar(img["origen"], carpeta / (img["id"] + ".jpg"))

    campos = ["id", "clase", "categoria", "grupo", "particion"]
    with open(LISTAS / "particiones.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, campos, extrasaction="ignore")
        w.writeheader()
        w.writerows(imagenes)

    conteo = Counter((i["particion"], i["clase"]) for i in imagenes)
    print("Total:", len(imagenes))
    for particion in FRACCIONES:
        print(f"  {particion:<14} nube={conteo[particion, 'nube']:>3}  no_nube={conteo[particion, 'no_nube']:>3}")


if __name__ == "__main__":
    main()
