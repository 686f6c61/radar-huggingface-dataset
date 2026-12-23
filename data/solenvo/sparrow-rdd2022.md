# Solenvo/sparrow-rdd2022

## Resumen

Solenvo/sparrow-rdd2022 es un detector de objetos de cuatro clases especializado en danos en la carretera: grietas longitudinales (D00), grietas transversales (D10), grietas de tipo piel de cocodrilo (D20) y baches (D40). Se trata de un fine-tuning del modelo base Sparrow (Solenvo/sparrow) sobre el conjunto de datos RDD2022, y devuelve cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.

El modelo se distribuye en dos formatos: pesos de PyTorch y una exportacion ONNX con entrada fija de 640 x 640. El repositorio ocupa 0,3 GB e incluye un kit de inicio (sparrow-rdd2022.zip) con un script `detect.py` que permite ejecutar inferencia sobre una imagen en CPU o GPU. La libreria asociada es `sparrow-vision` (version 1.2.1 en los ejemplos de la model card).

Su relevancia practica radica en que aborda una tarea de inspeccion de infraestructura con un modelo compacto y desplegable, e incluye una metodologia de evaluacion reproducible con particiones de validacion y test publicadas (3.899 imagenes de validacion y 3.835 de test), ademas de comparativas frente a YOLO11n en el mismo conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos basado en el modelo base Sparrow; se mencionan "feature encoders" adicionales para calibracion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 640 x 640 en ONNX) |
| Tipos de cuantizacion | no disponible (se menciona una variante cuantizada del modelo base en los tags, no del fine-tune) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del detector. Se indica que es un fine-tuning de Sparrow (Solenvo/sparrow) sobre RDD2022, un conjunto de datos de danos en carreteras con anotaciones de cuatro clases. El modelo base aparece etiquetado con una variante cuantizada en los tags del repositorio.

El entrenamiento se realizo sobre una particion propia del release de entrenamiento etiquetado de RDD2022, con un subconjunto de test de 3.835 imagenes cuyos identificadores se publican en `test_ids.txt`. La evaluacion de referencia se ejecuto en una A100. Para la inferencia multi-escala se emplean BF16 en GPU NVIDIA compatibles y FP32 en el resto. La model card advierte que una nueva particion aleatoria podria contener imagenes usadas en entrenamiento, por lo que recomienda usar los identificadores de test suministrados.

Una innovacion destacable es el modo "Maximum accuracy": combina detecciones de cinco escalas mediante weighted box fusion y anade dos codificadores de caracteristicas adicionales del mismo entrenamiento para calibrar la confianza. Cada imagen recibe 12 pasadas del detector en ese modo. El ONNX exportado tiene entrada fija de 640 x 640 y solo se verifico para inferencia.

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases: D00 (grieta longitudinal), D10 (grieta transversal), D20 (grieta de piel de cocodrilo) y D40 (bache).
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- Inferencia en CPU y GPU (PyTorch con soporte CUDA, y ONNX Runtime).
- Inferencia multi-escala con fusion de cajas (weighted box fusion) para mejorar la precision.
- Calibracion de escena en el modo "Maximum accuracy" para ajustar la confianza de las detecciones.
- Vista adicional de panoramas noruegos: combinacion de imagen completa con un recorte de 1024 x 576 de la zona inferior izquierda.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje.

## Casos de uso

- Inspeccion automatizada de carreteras: el modelo procesa fotografias de calzada y devuelve cajas con clase y confianza, lo que permite generar inventarios de danos (grietas y baches) a partir de imagenes capturadas por vehiculos de inspeccion.
- Mantenimiento predictivo de infraestructura: integrado en un pipeline que recorre lotes de imagenes, permite priorizar tramos con mayor densidad de baches (D40) o grietas de piel de cocodrilo (D20) para reparacion.
- Analisis de panoramas con vista adicional: en imagenes panoramicas noruegas, la combinacion de vista completa y recorte de 1024 x 576 mejora la deteccion de objetivos finos como grietas longitudinales.
- Despliegue en dispositivos sin GPU: la exportacion ONNX con entrada fija de 640 x 640 y el script `detect.py` permiten ejecutar inferencia en CPU sobre imagenes individuales, adecuado para estaciones de campo.
- Validacion comparativa de modelos: el cuaderno de Colab permite comparar Sparrow y YOLO11n sobre las mismas 3.899 imagenes de validacion, util para elegir detector antes de un despliegue.
- Auditoria de calidad de anotaciones: el cuaderno muestra coincidencias de objetivos finos y falsos positivos en imagenes vacias, lo que sirve para revisar la calidad de las etiquetas de un conjunto de datos propio.
- Investigacion reproducible: las particiones publicadas (`rdd2022_splits.csv`, `test_ids.txt`) permiten reproducir la evaluacion y comparar nuevos modelos con la misma base de test.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el subconjunto de test propio de 3.835 imagenes (evaluacion PyTorch):

| Configuracion | mAP50 | mAP50-95 |
|---|---:|---:|
| Imagen completa, 640 x 640 | 57,99 | 28,96 |
| Imagen completa mas recorte 1024 x 576 en panoramas noruegos | 59,22 | 29,66 |
| Cinco escalas, un detector con weighted box fusion | 64,96 | 32,07 |
| Maximum accuracy, fusion mas calibracion de escena | 65,01 | 32,06 |

Notas: la primera fila usa una sola vista; la segunda anade una vista extra de la zona inferior izquierda del panorama original. Los resultados provienen de una ejecucion en A100 sobre el subconjunto de test del release de entrenamiento etiquetado de RDD2022; el conjunto de test oficial del reto es distinto. El script de ejemplo muestra detecciones con confianza 0,25, mientras que la evaluacion de investigacion uso 0,001 para construir las curvas precision-recall. Existe una comparativa con YOLO11n en el repositorio (`YOLO11.md`), pero los valores concretos no estan incluidos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB, por lo que el modelo es compatible con GPU de gama media y con CPU.
- GPU recomendadas: la evaluacion de referencia se ejecuto en A100; para el modo "Maximum accuracy" (12 pasadas por imagen) se recomienda GPU. Se menciona BF16 en GPU NVIDIA compatibles.
- Compatibilidad con GPU de consumo: el ejemplo de un solo paso funciona en CPU; con `--device cuda` requiere una instalacion de PyTorch con CUDA. No se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: PyTorch (`sparrow-vision==1.2.1`) y ONNX Runtime (`onnx` + `onnxruntime`), con el script `detect.py` del kit de inicio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles. Se indica que el modo multi-escala ejecuta 12 pasadas del detector por imagen, lo que incrementa el coste frente al modo de vista unica.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solenvo/sparrow-rdd2022 | Detector de objetos (4 clases de dano) | no disponible | no aplica | mAP50 57,99 (640) a 65,01 (max accuracy) | Apache 2.0 | Hugging Face (PyTorch + ONNX) |
| Solenvo/sparrow (base) | Modelo base de vision | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face |
| Solenvo/yolo11n-rdd2022 | Detector YOLO11n fine-tuneado en RDD2022 | no disponible | no aplica | comparativa publicada en `YOLO11.md`, valores no disponibles | licencia propia del repositorio | Hugging Face |

La model card indica que el cuaderno de comparacion evalua Sparrow y YOLO11n sobre las mismas 3.899 imagenes de validacion, con AP por clase, coincidencias de objetivos finos y falsos positivos en imagenes vacias. Los valores numericos de esa comparativa no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en cuatro clases de dano en carretera; no es un detector generalista ni un modelo de lenguaje.
- Riesgo de falsos positivos y negativos en objetivos finos: la propia model card muestra un ejemplo en el que el modelo encontro cuatro candidatos a confianza 0,25 frente a cinco cajas en la anotacion original.
- La evaluacion se realizo sobre un subconjunto de test propio del release de entrenamiento de RDD2022, no sobre el conjunto de test oficial del reto; los resultados no son directamente comparables con los de la competicion.
- Advertencia explicita del autor: una nueva particion aleatoria puede contener imagenes usadas en entrenamiento; debe usarse `test_ids.txt` para evaluar correctamente.
- El ONNX tiene entrada fija de 640 x 640 y solo se verifico para inferencia; no soporta el modo multi-escala ni la vista adicional de panoramas.
- El modo "Maximum accuracy" requiere 12 pasadas por imagen y dos codificadores de caracteristicas adicionales del mismo entrenamiento, lo que aumenta el coste computacional.
- La calibracion de escena y la vista adicional se describen especificamente para panoramas noruegos; su comportamiento en otras fuentes geograficas de RDD2022 no esta documentado.
- Diferencias numericas esperadas entre FP32 y BF16 en inferencia multi-escala.
- Licencia Apache 2.0: permite uso comercial con atribucion; el modelo base y el checkpoint YOLO11n tienen sus propias licencias y deben revisarse por separado.
- No se documentan sesgos demograficos ni linguisticos por tratarse de un modelo de vision sin componente de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solenvo/sparrow-rdd2022
- Modelo base Sparrow: https://huggingface.co/Solenvo/sparrow
- Conjunto de datos RDD2022: https://doi.org/10.6084/m9.figshare.21431547.v1
- Cuaderno de comparacion en Colab: https://colab.research.google.com/gist/AndreiBulzan/338ab66b173832e21ea19539672b0d20/RDD2022.ipynb
- Kit de inicio (ZIP): https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/sparrow-rdd2022.zip?download=true
- Pesos PyTorch: https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/sparrow-rdd2022.pt
- Exportacion ONNX: https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/sparrow-rdd2022.onnx
- Documentacion de metodos y limitaciones: https://huggingface.co/Solenvo/sparrow-rdd2022/blob/main/METHODS.md
- Comparativa con YOLO11n: https://huggingface.co/Solenvo/sparrow-rdd2022/blob/main/YOLO11.md
- Repositorio YOLO11n en RDD2022: https://huggingface.co/Solenvo/yolo11n-rdd2022
- Identificadores de test: https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/test_ids.txt
- Particiones completas: https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/rdd2022_splits.csv
- Imagen de ejemplo: https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/Norway_000891-detections.jpg
