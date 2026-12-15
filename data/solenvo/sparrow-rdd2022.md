# Solenvo/sparrow-rdd2022

## Resumen

Sparrow-rdd2022 es un detector de objetos de cuatro clases especializado en daños en la carretera, desarrollado por Solenvo como un fine-tune del modelo base Sparrow sobre el conjunto de datos RDD2022 (Road Damage Dataset 2022). Detecta grietas longitudinales (D00), grietas transversales (D10), grietas de piel de cocodrilo (D20) y baches (D40) en fotografías de carreteras, devolviendo cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.

El modelo se distribuye en formato PyTorch (`.pt`) y ONNX (`.onnx`), con un tamaño de repositorio de 0,1 GB, y se integra mediante la librería `sparrow-vision` (versión 1.0.2). Incluye un kit de inicio descargable con un script `detect.py` que funciona en CPU, así como un cuaderno de Colab para validación comparativa frente a YOLO11n sobre el conjunto de validación de RDD2022 (3.899 imágenes) y un subconjunto de test (3.835 imágenes).

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) para inspección automatizada de infraestructura viaria, con protocolos de evaluación reproducibles y una estrategia de inferencia multi-escala documentada que eleva el mAP50 de 57,99 (vista única a 640×640) hasta 65,01 mediante fusión de cajas y calibración de escena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tune de Solenvo/sparrow; detector de objetos) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (exportación ONNX con entrada fija 640×640; inferencia en FP32 y BF16 según dispositivo) |
| Idiomas soportados | No disponible (modelo de visión; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna del modelo base Sparrow ni sobre el número de parámetros. Se sabe que es un detector de objetos fine-tuneado sobre RDD2022, un conjunto de datos de daños en carreteras con anotaciones de cuatro clases (D00, D10, D20, D40). El modelo base es `Solenvo/sparrow`, y la librería de inferencia asociada es `sparrow-vision`.

El entrenamiento se realizó sobre un subconjunto de la release de entrenamiento etiquetada de RDD2022, con una partición de test propia de 3.835 imágenes cuyos identificadores se distribuyen junto con los pesos (`test_ids.txt`) y un CSV completo de particiones (`rdd2022_splits.csv`) que lista cada imagen por nombre, fuente, dimensiones y grupo. El autor advierte explícitamente que una nueva partición aleatoria podría contener imágenes usadas en entrenamiento, por lo que recomienda evaluar con los IDs suministrados.

La innovación técnica destacable es la estrategia de inferencia multi-escala: cada imagen recibe 12 pasadas del detector, combinando detecciones de cinco escalas mediante fusión ponderada de cajas (weighted box fusion) y, en el modo de máxima precisión, ajustando la confianza con dos codificadores de características adicionales del mismo entrenamiento. La exportación ONNX tiene entrada fija de 640×640 y solo se verificó para inferencia.

## Capacidades

- Detección de objetos en imágenes de carretera con cuatro clases: grietas longitudinales (D00), transversales (D10), piel de cocodrilo (D20) y baches (D40).
- Salida de cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- Inferencia en CPU y GPU (CUDA con PyTorch; ONNX Runtime para el export ONNX).
- Evaluación multi-escala con fusión de cajas y calibración de escena para maximizar precisión.
- Soporte de vistas adicionales en panorámicas noruegas (recorte de 1024×576 de la zona inferior izquierda).
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Inspección automatizada de carreteras: procesar fotografías tomadas desde vehículos para inventariar grietas y baches por clase, usando la inferencia a 640×640 como modo rápido o el modo multi-escala cuando se requiera máxima precisión.
- Mantenimiento predictivo de infraestructura viaria: integrar el detector en un pipeline que priorice tramos según la densidad y severidad de daños detectados, aprovechando las puntuaciones de confianza para filtrar candidatos.
- Despliegue en dispositivos sin GPU: el script de ejemplo funciona en CPU y el export ONNX permite integración en entornos con ONNX Runtime, adecuado para inspecciones puntuales o prototipos.
- Validación comparativa de modelos: el cuaderno de Colab permite comparar Sparrow frente a YOLO11n sobre las mismas 3.899 imágenes de validación, con AP por clase, coincidencias en objetivos finos y falsos positivos en fotogramas vacíos.
- Análisis de panorámicas de carretera: en imágenes panorámicas noruegas, añadir un recorte de 1024×576 de la zona inferior izquierda mejora el mAP50 de 57,99 a 59,22 al capturar daños en una segunda vista.
- Investigación reproducible en detección de daños: usar los IDs de test suministrados y el CSV de particiones para reproducir resultados sin fuga de datos, útil en estudios académicos comparativos.
- Auditoría de calidad de anotaciones: comparar las detecciones del modelo con las anotaciones originales (como en el ejemplo de Norway 000891, donde el modelo encuentra cuatro candidatos a confianza 0,25 y la anotación fuente contiene cinco cajas) para identificar posibles omisiones en los etiquetados.

## Benchmarks y rendimiento

Resultados de evaluación en PyTorch sobre el subconjunto de test propio de 3.835 imágenes (ejecución original en A100):

| Configuracion | mAP50 | mAP50–95 |
|---|---:|---:|
| Imagen completa, 640 × 640 | 57,99 | 28,96 |
| Imagen completa más recorte 1024 × 576 en panorámicas noruegas | 59,22 | 29,66 |
| Cinco escalas, un detector con fusión ponderada de cajas | 64,96 | 32,07 |
| Máxima precisión, fusión más calibración de escena | 65,01 | 32,06 |

Notas sobre la evaluación: las puntuaciones provienen de la ejecución original en A100 sobre el subconjunto de test propio, no sobre el conjunto de test oficial del desafío. La primera fila usa una sola vista; la segunda añade una vista extra de la zona inferior izquierda de la panorámica original. El Colab usa FP32 para las líneas base de 640 y BF16 en GPU NVIDIA compatibles para la inferencia multi-escala, con diferencias numéricas pequeñas esperables. El script de ejemplo muestra detecciones a confianza 0,25, mientras que la evaluación de investigación usó 0,001 para construir curvas precisión-recall.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB y el script de ejemplo funciona en CPU.
- GPU recomendadas: no se especifican modelos concretos; la evaluación original se realizó en A100 y el modo multi-escala usa BF16 en GPU NVIDIA compatibles.
- Cabe en GPU de consumo: sí, el modo de ejemplo corre en CPU; no se detallan requisitos de VRAM para GPU de consumo.
- Opciones de despliegue: PyTorch con `sparrow-vision==1.0.2` (CPU o CUDA) y ONNX Runtime con el export ONNX de entrada fija 640×640.
- Latencia y throughput estimados: no disponibles. Se indica que el modo de máxima precisión ejecuta 12 pasadas del detector por imagen y recomienda GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sparrow-rdd2022 | No disponible | No aplica | mAP50 57,99 (640) a 65,01 (máxima precisión) | Apache 2.0 | Hugging Face (PyTorch y ONNX) |
| YOLO11n-rdd2022 (Solenvo) | No disponible | No aplica | Comparativa disponible en el cuaderno de Colab y en YOLO11.md; cifras no incluidas en la información proporcionada | Licencia propia del repositorio | Hugging Face (repositorio separado) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado sobre RDD2022; no hay garantía de generalización a otras condiciones de iluminación, climas o países no representados en el dataset.
- Riesgo de falsos positivos y falsos negativos: en el ejemplo documentado, el modelo detecta cuatro candidatos a confianza 0,25 frente a cinco cajas en la anotación fuente.
- La partición de test propia es un subconjunto de la release de entrenamiento etiquetada de RDD2022, no el conjunto de test oficial del desafío; los resultados no son directamente comparables con los del benchmark oficial.
- Una nueva partición aleatoria puede contener imágenes usadas en entrenamiento; es obligatorio usar los IDs de test suministrados para evaluaciones fiables.
- El export ONNX tiene entrada fija de 640×640 y solo se verificó para inferencia; no soporta el modo multi-escala ni la calibración de escena.
- El modo de máxima precisión requiere 12 pasadas por imagen y GPU recomendada; el coste computacional es significativamente mayor que la vista única.
- No hay información sobre sesgos, idiomas (no aplica) ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El modelo base Sparrow y el checkpoint YOLO11n tienen repositorios y licencias propias; verificar sus términos antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solenvo/sparrow-rdd2022
- Modelo base Sparrow: https://huggingface.co/Solenvo/sparrow
- Cuaderno de validación en Colab: https://colab.research.google.com/gist/AndreiBulzan/338ab66b173832e21ea19539672b0d20/RDD2022.ipynb
- Kit de inicio (ZIP): https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/sparrow-rdd2022.zip?download=true
- Pesos PyTorch: https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/sparrow-rdd2022.pt
- Export ONNX: https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/sparrow-rdd2022.onnx
- Experimentos YOLO11n: https://huggingface.co/Solenvo/sparrow-rdd2022/blob/main/YOLO11.md
- Checkpoint YOLO11n-rdd2022: https://huggingface.co/Solenvo/yolo11n-rdd2022
- Metodología y limitaciones: https://huggingface.co/Solenvo/sparrow-rdd2022/blob/main/METHODS.md
- IDs de test: https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/test_ids.txt
- CSV de particiones: https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/rdd2022_splits.csv
- Dataset RDD2022 (DOI): https://doi.org/10.6084/m9.figshare.21431547.v1
- Imagen de ejemplo (predicciones): https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/Norway_000891-detections.jpg
- Imagen de ejemplo (original): https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/Norway_000891.jpg
