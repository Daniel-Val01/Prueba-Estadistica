# Enfermedad renal crónica — Estadística Computacional

Evaluación Formativa 1 · Universidad Andrés Bello · Fase 1

## Problemática
Los indicadores clínicos múltiples y los registros incompletos dificultan identificar patrones asociados a la enfermedad renal crónica (ERC).

**Pregunta:** ¿Qué variables clínicas, bioquímicas y antecedentes médicos presentan mayor asociación con la presencia de ERC?

**Objetivo:** caracterizar las variables, evaluar faltantes y explorar asociaciones con la clase registrada, como base de una futura regresión logística.

## Fuente y preguntas de la actividad
- [UCI Chronic Kidney Disease](https://archive.ics.uci.edu/dataset/336/chronic+kidney+disease), Rubini et al. (2015), DOI: [10.24432/C5G020](https://doi.org/10.24432/C5G020), CC BY 4.0.
- 400 registros y 24 predictoras (11 numéricas y 13 categóricas), más `class`, según documentación.
- Hay faltantes naturales: no se deben generar faltantes MCAR artificiales.
- La documentación es suficiente para iniciar el análisis, pero no garantiza representatividad ni describe completamente el etiquetado.
- [Ficha descriptiva PDF](docs/Ficha_descriptiva.pdf) y [diccionario](docs/diccionario_variables.md).

## Ejecución en macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/cargar_datos.py
jupyter lab
```
Abrir `notebooks/01_analisis_exploratorio.ipynb` y ejecutar todas las celdas. La descarga requiere Internet. Los datos originales no se incluyen en el ZIP; el script los obtiene desde UCI. Si falla, descargar desde la fuente y revisar la conexión.

## Alcance
Las asociaciones propuestas (creatinina, urea, albúmina, hemoglobina, hipertensión y diabetes) son hipótesis, no resultados verificados. No se infiere causalidad ni se ofrece diagnóstico clínico. Los datos y resultados locales se excluyen de Git. Revisar la licencia y privacidad antes de compartir datos individuales.

## Referencias
- Rubini, L., Soundarapandian, P., & Eswaran, P. (2015). Chronic Kidney Disease [Dataset]. UCI. https://doi.org/10.24432/C5G020
- KDIGO (2024). Clinical practice guideline for the evaluation and management of chronic kidney disease. https://kdigo.org/guidelines/ckd-evaluation-and-management/
- Maidana, J. P. (2026). Bases de datos disponibles para el proyecto del curso [Apunte]. Universidad Andrés Bello.
