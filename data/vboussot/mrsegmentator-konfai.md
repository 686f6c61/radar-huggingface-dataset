# VBoussot/MRSegmentator-KonfAI

## Resumen

MRSegmentator-KonfAI es una adaptación acelerada con KonfAI del modelo MRSegmentator, una red de segmentación multi-órgano para resonancia magnética (y también válida para TC) que delimita 40 estructuras anatómicas. Lo publica el usuario VBoussot en Hugging Face, partiendo del trabajo original de hhaentze, y sustituye el motor de inferencia original de nnU-Net por el runtime KonfAI para reducir tiempos de ejecución y consumo de memoria.

El modelo emplea la arquitectura PlainConvUNet de nnU-Net con parches de [96, 128, 160] voxels reescalados a 1,5 mm, y funciona como un ensemble de 5 folds. La innovación principal no está en la arquitectura, sino en la ingeniería de inferencia: según las mediciones del autor, procesa un volumen de 512 × 512 × 325 píxeles con los 5 folds en 57 segundos y 12,3 GiB de VRAM, frente a 428 segundos y 15,9 GiB de VRAM del MRSegmentator original, con un pico de RAM de 2,6 GiB frente a 51,3 GiB.

Es relevante ahora porque la segmentación de órganos en RM es un paso previo habitual en pipelines de imagen médica (dosimetría, análisis volumétrico, planificación quirúrgica) y la versión original consume una RAM prohibitiva para entornos no dedicados. El repo pesa 3,2 GB, está bajo licencia Apache 2.0 y acumula 4816 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nnU-Net PlainConvUNet (CNN 3D con conexiones residuales por bloque, tipo U-Net) |
| Parámetros totales | no disponible (el repo pesa 3,2 GB, incluida la exportación ONNX) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantización | no disponible; exportación ONNX además de los pesos del runtime KonfAI |
| Idiomas soportados | no aplica (modelo de visión; no hay idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos KonfAI; exportación ONNX incluida en el repo |

Otros datos: modalidad MRI (el README indica que también es válido para TC), 40 etiquetas, ensemble de 5 folds, patch de [96, 128, 160] reescalado a 1,5 mm, pipeline `image-segmentation`, librería `konfai`.

## Arquitectura y entrenamiento

Es un segmentador de imágenes médicas 3D basado en la arquitectura PlainConvUNet de nnU-Net, no un modelo de lenguaje: no hay tokens, transformer ni contexto textual. Procesa volúmenes de RM (y TC) en parches 3D de tamaño [96, 128, 160] reescalados a una resolución común de 1,5 mm y devuelve una máscara volumétrica con 40 etiquetas anatómicas.

La inferencia se ejecuta como un ensemble de 5 folds (configurable: `-f 5` en KonfAI, `-f 2` por defecto, que es más rápido). La adaptación KonfAI reimplementa la parte de inferencia —incluida la agregación de probabilidades al tamaño original del volumen— en GPU, mientras que el MRSegmentator original realiza una parte importante de ese postproceso en CPU.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento (número de volúmenes, composición, aumento de datos) ni de si hubo entrenamiento adicional o reentrenamiento al adaptar el modelo. La imagen de ejemplo del README proviene de SynthRAD2025 (Zenodo, CC BY-NC 4.0).

## Capacidades

- Segmentación automática de 40 estructuras anatómicas en volúmenes de RM (y TC según el README).
- Inferencia 3D sobre parches con agregación a la resolución original del volumen.
- Ensemble configurable de folds (1 a 5), permitiendo intercambiar precisión por velocidad.
- Ejecución con exportación ONNX además de los pesos nativos de KonfAI.
- Interfaz de línea de comandos vía `pip install mrsegmentator-konfai`, con comando `mrsegmentator-konfai segment -i input_mr.nii.gz -o output/`.
- Ejecutable con el runner genérico de KonfAI (`konfai-apps infer VBoussot/MRSegmentator-KonfAI:MRSegmentator -i input_mr.nii.gz -o output/`, KonfAI 1.9.2 o posterior).
- Integración con SlicerKonfAI para uso interactivo en 3D Slicer, con diálogo avanzado para sobrescribir `--patch-size` y `--batch-size`.
- No es un modelo de texto: no soporta generación de lenguaje, tool calling, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Planificación de radioterapia: segmentar órganos en riesgo (OAR) en RM o TC antes de calcular dosis. El ensemble de 5 folds y el soporte de 40 etiquetas cubren la mayoría de estructuras que requiere un contorno de tratamiento, y la inferencia de ~1 minuto permite iterar dentro de un flujo clínico.
- Análisis volumétrico de órganos en estudios longitudinales: extraer volúmenes anatómicos en series temporales de RM de una misma cohorte; los 3,2 GB de modelo y 12,3 GiB de VRAM caben en una GPU de 24 GB, por lo que es viable procesar cientos de estudios en un nodo único.
- Pipelines de investigación con Slicer: usar SlicerKonfAI como módulo interactivo para revisar y corregir máscaras generadas por `MRSegmentator-KonfAI segment`, con control manual del tamaño de parche y del batch.
- Segmentación en entornos con RAM limitada: la versión original exige ~51 GiB de RAM por el postproceso en CPU; la versión KonfAI rebaja el pico a 2,6 GiB, lo que permite ejecutarla en estaciones con 16–32 GB y GPU consumer como RTX 4090 (24 GB).
- Generación de datasets sintéticos y benchmarking interno: al ser reproducible y rápida (57 s para un volumen de 512 × 512 × 325 con 5 folds), sirve como referencia para comparar otros segmentadores bajo Apache 2.0.
- Automatización batch en un servidor hospitalario: mediante el CLI (`mrsegmentator-konfai segment -i ... -o ...`) se puede encadenar en un cron o en un pipeline DICOM→NIfTI antes de pasar a etapas de anonimización o clasificación.
- Integración en investigación sobre RM musculoesquelética y abdominal: las 40 etiquetas cubren estructuras de abdomen y tórax típicas en estudios de composición corporal o biomecánica.

## Benchmarks y rendimiento

No se han publicado resultados de segmentación (Dice, IoU, etc.) en la información disponible. El autor sí publica una comparativa de rendimiento de inferencia en un volumen TC de 512 × 512 × 325 píxeles con los 5 folds, media de dos ejecuciones, en RTX PRO 5000 (24 GB):

| Herramienta | Tiempo | Pico de RAM | Pico de VRAM (adicional) |
|---|---|---|---|
| KonfAI | 57 s | 2,6 GiB | 12,3 GiB |
| Original (MRSegmentator 2.0.0 + nnU-Net 2.8.0) | 428 s | 51,3 GiB | 15,9 GiB |

El autor indica que ~330 segundos del tiempo de la versión original se deben a llevar las probabilidades de vuelta al tamaño del TC en CPU, y que ese coste varía con la resolución de entrada. El valor por defecto (`-f 2`) es más rápido que la tabla.

## Requisitos de hardware

- VRAM estimada: 12,3 GiB adicionales de VRAM para un volumen TC de 512 × 512 × 325 con 5 folds; con `-f 2` (por defecto) el consumo es menor pero no se da cifra exacta.
- RAM: pico de 2,6 GiB en la versión KonfAI frente a 51,3 GiB de la original, según medición del autor.
- GPU recomendadas: el autor mide en NVIDIA RTX PRO 5000 (24 GB). Cualquier GPU con ≥16 GiB de VRAM y soporte ONNX/PyTorch debería poder ejecutar el ensemble de 5 folds; con `-f 2` el margen de VRAM crece.
- GPU consumer: sí cabe en una RTX 4090 (24 GB) y, previsiblemente, en 3090 (24 GB) y 4080 (16 GB) usando el ensemble por defecto de 2 folds; no hay medición oficial en estas tarjetas.
- Despliegue: runtime KonfAI (vía `konfai-apps infer`), paquete PyPI `mrsegmentator-konfai`, exportación ONNX incluida en el repo y uso interactivo con SlicerKonfAI. El constructor sigue dependiendo de nnU-Net 2.8.0 en la versión original; la versión KonfAI no.
- Latencia y throughput: 57 s por volumen TC de 512 × 512 × 325 con 5 folds en RTX PRO 5000; el batch size se ajusta automáticamente según la memoria libre y puede forzarse con `--patch-size` / `--batch-size`.

## Comparativa con modelos similares

| Modelo | Modalidad | Etiquetas | Runtime | Tiempo (512×512×325, 5 folds) | RAM | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| MRSegmentator-KonfAI | RM (y TC) | 40 | KonfAI | 57 s (RTX PRO 5000) | 2,6 GiB | Apache 2.0 | KonfAI + ONNX |
| MRSegmentator original (hhaentze) | RM (y TC) | 40 | nnU-Net 2.8.0 | 428 s (RTX PRO 5000) | 51,3 GiB | Apache 2.0 (según el repo de origen; no verificado en la fuente) | Pesos nnU-Net |

No se han encontrado en la información proporcionada otros modelos comparables en número de etiquetas, modalidad y resize a 1,5 mm; los benchmarks cualitativos (Dice por estructura) tampoco están disponibles para ninguno de los dos.

## Limitaciones y advertencias

- Es un modelo de imagen médica, no de texto: no se le pueden hacer preguntas, no razona y no genera lenguaje. Cualquier caso de uso debe formularse como segmentación de volumen.
- No se han publicado métricas de precisión (Dice/IoU por estructura) en la ficha; en un entorno clínico conviene revalidar con datos locales antes de depender de las máscaras.
- El ensemble por defecto utiliza 2 folds, no los 5 medidos en la tabla de rendimiento; los tiempos publicados corresponden a `-f 5`.
- Las mediciones se han hecho en una RTX PRO 5000 (24 GB) con PyTorch 2.12.1, KonfAI 1.9.2 y MRSegmentator 2.0.0; en otras GPU o versiones los tiempos y el consumo de VRAM pueden diferir.
- El modelo está entrenado sobre datos de RM (y TC) en unidades Hounsfield/intensidades normalizadas por nnU-Net; volúmenes con preprocesado atípico, artefactos o resoluciones muy distintas a 1,5 mm pueden degradar la segmentación.
- Aunque la licencia del repo es Apache 2.0, la imagen de ejemplo procede de SynthRAD2025 (CC BY-NC 4.0) y ese material no hereda la licencia Apache; comprobar la procedencia de los datos e imágenes antes de redistribuir.
- Requiere instalar KonfAI 1.9.2 o superior; el runner genérico `konfai-apps` y el paquete `mrsegmentator-konfai` deben estar actualizados para reproducir las cifras del autor.
- Si se usa `--patch-size` o `--batch-size` distintos de los valores automáticos, el rendimiento puede cambiar de forma no lineal respecto a la tabla.

## Enlaces

- Hugging Face: https://huggingface.co/VBoussot/MRSegmentator-KonfAI
- Repositorio original de MRSegmentator: https://github.com/hhaentze/MRSegmentator
- Repositorio de KonfAI: https://github.com/vboussot/KonfAI
- Paquete PyPI `mrsegmentator-konfai`: https://pypi.org/project/mrsegmentator-konfai/
- SlicerKonfAI (extensión para 3D Slicer): https://github.com/vboussot/SlicerKonfAI
- Dataset SynthRAD2025 (Zenodo, CC BY-NC 4.0): https://zenodo.org/records/14918089
