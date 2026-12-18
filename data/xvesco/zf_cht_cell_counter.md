# xvesco/zf_cht_cell_counter

## Resumen

El modelo `zf_cht_cell_counter` es un conjunto de modelos U-Net preentrenados para contar células madre y progenitoras hematopoyéticas (HSPC) marcadas con fluorescencia en el tejido hematopoyético caudal (CHT) de embriones de pez cebra. Lo desarrolla el usuario `xvesco` en el contexto del paquete de Python [Zebrafish CHT Cell Counter](https://github.com/blaserlab/zf_cht_cell_counter), asociado al laboratorio Blaser (OSUblaserlab). El pipeline localiza primero la región CHT, segmenta después las HSPC dentro de esa región y devuelve un recuento por embrión, exportando además las máscaras predichas para inspección visual.

El repositorio incluye checkpoints, metadatos de entrenamiento y configuraciones geométricas, con un tamaño total de 0,7 GB. Se distribuyen tres familias de modelos según las condiciones de adquisición: `keyence` (microscopio Keyence BZ-X710), `chem_screen` (sistema PerkinElmer Opera Phenix Plus de cribado de alto contenido) y `combined` (modelo HSPC entrenado con ambos conjuntos y modelos de segmentación de CHT seleccionados por tamaño de imagen). La licencia es MIT y el pipeline de ejemplo funciona en CPU con Python 3.10 o superior.

Es relevante porque aborda una tarea de biología cuantitativa que tradicionalmente requiere conteo manual: automatizar la cuantificación de HSPC en embriones de pez cebra permite escalar estudios de cribado químico y genético con recuentos reproducibles por embrión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (segmentación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; entrada de imagen) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoints descargados por el paquete `zf_cht_cell_counter`; el repositorio ocupa 0,7 GB) |

## Arquitectura y entrenamiento

La arquitectura es U-Net, una red convolucional encoder-decoder con conexiones skip, empleada aquí para dos tareas de segmentación: localización de la región CHT y segmentación de HSPC fluorescentes dentro de esa región. El pipeline encadena ambos modelos y produce un recuento por embrión junto con las máscaras predichas.

El entrenamiento se realizó sobre dos conjuntos de imágenes de fluorescencia de embriones de pez cebra: imágenes centradas en CHT adquiridas con un microscopio Keyence BZ-X710 (familia `keyence`) e imágenes de embriones completos de cribado químico adquiridas con un PerkinElmer Opera Phenix Plus (familia `chem_screen`). La familia `combined` entrena el modelo de HSPC con ambos conjuntos y selecciona los modelos de segmentación de CHT según el tamaño de imagen. No se dispone de datos sobre número de tokens, composición exacta del dataset, ni sobre uso de RLHF/DPO (no aplica en un modelo de segmentación). Tampoco se documentan innovaciones técnicas específicas más allá del propio pipeline de dos etapas.

## Capacidades

- Segmentación de imágenes de microscopía de fluorescencia.
- Localización automática de la región CHT en embriones de pez cebra.
- Segmentación de HSPC fluorescentes dentro de la región CHT.
- Recuento por embrión exportado a CSV (`combined_cellcounts_<date>.csv`).
- Exportación de máscaras predichas para inspección visual.
- Soporte de tres familias de modelos según condiciones de adquisición (`keyence`, `chem_screen`, `combined`).
- Ejecución en CPU con Python 3.10 o superior.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- Cribado químico de alto contenido: la familia `chem_screen` está entrenada con imágenes de embriones completos del sistema Opera Phenix Plus, por lo que puede integrarse en pipelines de cribado para cuantificar HSPC en cientos de embriones por placa sin conteo manual.
- Estudios de hematopoyesis en pez cebra: la familia `keyence` permite cuantificar HSPC en imágenes centradas en CHT adquiridas con el microscopio Keyence BZ-X710, facilitando comparaciones entre condiciones experimentales.
- Análisis retrospectivo de datasets mixtos: la familia `combined` combina ambos conjuntos y selecciona el modelo de segmentación de CHT según el tamaño de imagen, lo que permite procesar imágenes procedentes de ambos sistemas en un mismo flujo.
- Control de calidad en laboratorio: la exportación de máscaras predichas permite revisar visualmente la segmentación de CHT y HSPC antes de aceptar los recuentos en un experimento.
- Reproducibilidad de publicaciones: el paquete incluye un ejemplo de seis imágenes con resultados de referencia en Zenodo, útil para validar la instalación y comparar recuentos propios con los publicados.
- Docencia y formación: al ejecutarse en CPU con Python 3.10 o superior, el pipeline puede usarse en entornos sin GPU para demostrar segmentación y conteo automatizado en imágenes de fluorescencia.
- Integración en flujos de análisis biológico: los CSV de recuento por imagen pueden alimentarse en scripts de análisis estadístico (el repositorio cita scripts en R para reproducir figuras y tablas del manuscrito).

## Benchmarks y rendimiento

La model card declara la métrica `f1` en los metadatos, pero no se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El ejemplo de seis imágenes está documentado para ejecutarse en CPU.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: paquete de Python `zf_cht_cell_counter` (instalación con `pip install ./zf_cht_cell_counter-1.0.4.tar.gz`), comando `run_count` con parámetros como `--img_type combined --mode full --cht_preprocessing_backend cv2_roi_local --batch_size 1`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio de modelos ocupa 0,7 GB; los pesos se descargan y cachean en el primer uso.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia de categoría, existen pipelines de segmentación celular como Cellpose o StarDist, pero no se dispone de datos de comparación en la información proporcionada.

## Limitaciones y advertencias

- Los modelos se desarrollaron específicamente para microscopía de fluorescencia de pez cebra; no están validados para otras especies, tejidos ni modalidades de imagen.
- El rendimiento puede variar con la resolución de imagen, la intensidad de fluorescencia, las condiciones de adquisición y diferencias biológicas entre embriones.
- Antes de usar el contador en un dataset nuevo, la model card recomienda inspeccionar las máscaras predichas de CHT y HSPC y comparar los recuentos por embrión con anotaciones manuales en imágenes representativas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos o falsos negativos en la segmentación cuando las condiciones de imagen se alejan de las de entrenamiento.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no se documentan restricciones adicionales.
- Caveat de producción: la primera ejecución descarga los pesos desde Hugging Face y requiere conexión; el ejemplo está pensado para CPU y `batch_size 1`, sin datos de throughput para volúmenes grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xvesco/zf_cht_cell_counter
- Repositorio del paquete Python: https://github.com/blaserlab/zf_cht_cell_counter
- Revisión exacta usada por v1.0.4: https://huggingface.co/OSUblaserlab/zf_cht_cell_counter/tree/7342210a59633f2942931a05416d2b1f4f2272c1
- Registro de software y ejemplos en Zenodo: https://doi.org/10.5281/zenodo.24786595
- Código y datos procesados del manuscrito: https://doi.org/10.5281/zenodo.24786496
