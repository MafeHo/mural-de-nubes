# Clasificador de nubes para el Mural de Nubes

Proyecto final de Sistemas Inteligentes II, Universidad de Caldas (2026-II).

Modelo de aprendizaje por transferencia que reconoce si una foto enviada al Mural de Nubes es una nube o no.

**Pregunta experimental:** ¿el descongelamiento parcial de un modelo preentrenado mejora el reconocimiento de nubes, frente a mantener sus capas congeladas?

## Autores

- Maria Fernanda Hernandez
- Santiago Escobar Alzate

## Contenido

| Archivo | Descripción |
|---|---|
| `Proyecto_final_2026-II.pdf` / `.md` | Enunciado del proyecto |
| `Trabajo final Sistemas Inteligentes II.docx` | Informe (en construcción) |
| `Observatorio de Nubes - Datos.xlsx` | Enlaces a las fotografías del mural |
| `scripts/` | Descarga de las imágenes de las dos clases |
| `listas/no_nube.csv` | Fuente y licencia de cada imagen "no nube" |
| `listas/excluidas.csv` | Imágenes descartadas en la revisión y su motivo |
| `listas/particiones.csv` | Partición de cada imagen (entrenamiento, validación, prueba) |
| `nubes_transferencia.ipynb` | Experimento: entrenamiento, evaluación y resultados |
| `resultados/` | Métricas y figuras generadas por el notebook |

## Imágenes

Las originales ya vienen en `data/originales/` y `data/no_nube/`. Antes de ejecutar el notebook basta con `python scripts/preparar_datos.py`. Para volver a descargarlas desde la fuente:

```
python scripts/descargar_fotos.py
python scripts/descargar_no_nubes.py
python scripts/preparar_datos.py
```

Las imágenes preparadas (`data/preparadas/`) no se suben porque se regeneran. Las fotos del mural y las de terceros se comparten solo para el proyecto; la licencia de cada imagen "no nube" está en `listas/no_nube.csv`.

## Criterio de la clase "nube"

Se ve cielo en buena parte de la imagen y las nubes son el motivo principal. La baja calidad no es motivo de rechazo.

## Cómo ejecutar el experimento

Con Python 3.14 y una tarjeta NVIDIA:

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cu126
jupyter notebook nubes_transferencia.ipynb
```
