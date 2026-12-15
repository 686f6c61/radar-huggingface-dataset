# Solenvo/yolo11n-rdd2022

## Resumen

Solenvo/yolo11n-rdd2022 es un detector de objetos YOLO11n ajustado por el usuario Solenvo para la deteccion de danos en carreteras sobre el conjunto de datos RDD2022. Detecta cuatro clases: grietas longitudinales (D00), grietas transversales (D10), grietas de piel de cocodrilo (D20) y baches (D40). El modelo se entrenó durante 24 épocas con una GPU A100, entradas de 640 × 640, batch de 64 y semilla 2707, e incluye recortes de superficies viales noruegas, fotogramas sin daños etiquetados, muestreo ponderado y aumento por mosaico.

La relevancia de esta ficha es limitada pero concreta: se trata de un checkpoint pequeño de detección visual especializada, publicado con código de entrenamiento reproducible, splits documentados y una evaluación comparable frente a otro detector del mismo autor (Sparrow). No es un modelo de lenguaje ni un modelo multimodal generativo, por lo que las secciones de arquitectura, capacidades y benchmarks se adaptan a su naturaleza de detector de objetos.

El repositorio ocupa 0.0 GB, no registra descargas ni likes en el momento de la consulta, y se distribuye bajo licencia AGPL-3.0. La información disponible no incluye datos sobre idiomas, cuantizaciones ni formatos de pesos alternativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics, familia YOLO11, rama nano) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; etiquetas de clase en inglés: D00, D10, D20, D40) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), checkpoint `yolo11n-rdd2022.pt` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura YOLO11n de Ultralytics, una red de detección de objetos de una sola etapa con pesos preentrenados en COCO (`yolo11n.pt`, versión v8.4.0). Sobre esa base, Solenvo realizó un ajuste fino supervisado sobre RDD2022 durante 24 épocas, con entradas de 640 × 640, batch de 64, precisión BF16, semilla 2707 y GPU A100. El checkpoint publicado es la media móvil exponencial (EMA) seleccionada por validación.

El protocolo de entrenamiento introdujo cambios respecto a un control de fotograma completo: recortes de superficies viales noruegas, inclusión de fotogramas sin daños etiquetados, muestreo ponderado y aumento por mosaico. Los dos entrenamientos (control y liberado) modificaron muestreo, recorte y mosaico de forma conjunta, por lo que no se puede aislar el efecto de cada componente. El código de entrenamiento (`train.py`) conserva la función de pérdida, el optimizador, el calendario de muestreo y la selección de checkpoint originales. El conjunto de datos se agrupó en 30 651 imágenes de entrenamiento, 3 899 de validación y 3 835 de test.

## Capacidades

- Detección de objetos en imágenes de carretera con cuatro clases: grietas longitudinales (D00), grietas transversales (D10), grietas de piel de cocodrilo (D20) y baches (D40).
- Inferencia sobre imágenes individuales mediante la librería Ultralytics (`YOLO(...).predict(...)`), con parámetros configurables de tamaño de entrada (`imgsz`), confianza (`conf`) e IoU (`iou`).
- Evaluación a 640 × 640 y, opcionalmente, con una segunda vista de 640 × 384 en carreteras noruegas para mejorar la detección de objetivos finos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.
- No incluye capacidades de visión generativa, audio ni descripción de imágenes: solo localización y clasificación de daños.

## Casos de uso

- Inspección automatizada de carreteras: el modelo se aplica sobre fotografías de superficie vial para localizar grietas y baches, lo que permite priorizar reparaciones en función del tipo y la densidad de daños detectados.
- Mantenimiento predictivo de infraestructura: integrado en un pipeline que procesa imágenes capturadas por vehículos equipados con cámaras, el detector genera alertas cuando la confianza supera un umbral configurable (por ejemplo, 0.25).
- Análisis de flotas de vehículos de inspección: al ser un modelo nano, puede ejecutarse en dispositivos con recursos limitados o en lotes sobre grandes volúmenes de imágenes, reduciendo el coste computacional frente a detectores de mayor tamaño.
- Evaluación comparativa de detectores: el repositorio incluye un cuaderno de Colab que permite validar este checkpoint frente a Sparrow sobre las mismas 3 899 imágenes de validación, útil para seleccionar el detector adecuado según el equilibrio precisión/coste.
- Investigación sobre daños viales: los splits documentados (30 651 / 3 899 / 3 835) y el código de entrenamiento permiten reproducir experimentos y comparar variantes de muestreo, recorte y mosaico.
- Detección de objetivos finos en carreteras noruegas: la variante con recorte de 640 × 384 eleva el recall de objetivos finos (lado corto menor de 8 píxeles a 640) de 16 a 41 coincidencias sobre 209 en el split de test, a costa de aumentar los falsos positivos de 148 a 175 sobre 1 483 fotogramas sin daños etiquetados a confianza 0.25.
- Filtrado previo en sistemas de cartografía: el detector puede actuar como primera etapa para marcar tramos con daños y descartar imágenes sin incidencias antes de un análisis más costoso.

## Benchmarks y rendimiento

Los resultados publicados corresponden a mAP50 sobre el split propio del estudio (no el test oficial de la competición):

| Detector e entrada | Validación | Test |
|---|---:|---:|
| Control de entrenamiento a fotograma completo, 640 | 51.11 | 52.96 |
| Checkpoint liberado, 640 | 53.31 | 55.72 |
| Checkpoint liberado, 640 más recorte de 640 × 384 en Noruega | 54.77 | 56.93 |

El autor advierte de que los resultados pueden variar ligeramente según la precisión, el decodificador y la serialización del checkpoint. No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP50-95 por clase) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo YOLO11n (rama nano) con entradas de 640 × 640, es esperable que quepa en GPU de consumo, aunque el dato exacto no figura en la información proporcionada.
- GPU recomendadas: el entrenamiento archivado se realizó en una A100 con precisión BF16; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no confirmado en la documentación, pero el tamaño nano de la arquitectura y el formato .pt apuntan a que sí; verificar experimentalmente.
- Opciones de despliegue: la librería Ultralytics (`ultralytics==8.4.51`) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento (mAP50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solenvo/yolo11n-rdd2022 | YOLO11n | no disponible | no aplica | 53.31 (val) / 55.72 (test) a 640 | AGPL-3.0 | Hugging Face |
| Solenvo/sparrow-rdd2022 | Sparrow (multiescala) | no disponible | no aplica | no disponible en la información | no disponible | Hugging Face |
| YOLO11n base (Ultralytics) | YOLO11n | no disponible | no aplica | no disponible en la información | AGPL-3.0 | Ultralytics / GitHub |

La comparativa se limita a estos tres elementos porque la información proporcionada no incluye resultados de otros detectores de daños viales. El propio autor publica una evaluación conjunta de YOLO11n y Sparrow sobre las mismas imágenes, pero los números de Sparrow no aparecen en esta ficha.

## Limitaciones y advertencias

- El conjunto de test utilizado pertenece al estudio del autor; la organización de la competición mantiene un test separado, por lo que los números no son directamente comparables con el ranking oficial.
- Los dos entrenamientos (control y liberado) cambiaron muestreo, recorte y mosaico simultáneamente, lo que impide atribuir la mejora a un componente concreto.
- La variante con recorte de 640 × 384 mejora el recall de objetivos finos pero incrementa los falsos positivos en fotogramas sin daños etiquetados (de 148 a 175 sobre 1 483 a confianza 0.25).
- Los objetivos finos (lado corto menor de 8 píxeles a 640) siguen teniendo recall bajo (41 de 209 en test con la variante de recorte).
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código derivado y puede ser restrictiva para uso comercial cerrado; revisar con asesoría legal antes de integrarlo en productos propietarios.
- El modelo está pensado para evaluación o adaptación posterior; el autor indica que el checkpoint liberado no debe usarse como base de entrenamiento sin sustituirlo por los pesos COCO originales para reproducir el protocolo.
- Riesgo de sesgo por la composición del dataset RDD2022 (incluye imágenes de varios países, con recortes específicos de carreteras noruegas); el rendimiento puede degradarse en dominios visuales distintos.
- No se dispone de información sobre cuantizaciones, latencias ni requisitos exactos de memoria, lo que dificulta planificar despliegues en producción sin pruebas previas.
- Los datos de fotos y anotaciones provienen de Arya et al., RDD2022 v1, bajo CC BY 4.0; el uso debe respetar la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solenvo/yolo11n-rdd2022
- Pesos del checkpoint: https://huggingface.co/Solenvo/yolo11n-rdd2022/resolve/main/yolo11n-rdd2022.pt
- Cuaderno de evaluación (Colab): https://colab.research.google.com/gist/AndreiBulzan/338ab66b173832e21ea19539672b0d20/RDD2022.ipynb
- Código fuente del cuaderno: https://huggingface.co/Solenvo/yolo11n-rdd2022/blob/main/RDD2022.ipynb
- Código de entrenamiento: https://huggingface.co/Solenvo/yolo11n-rdd2022/blob/main/train.py
- Licencia: https://huggingface.co/Solenvo/yolo11n-rdd2022/blob/main/LICENSE
- Modelo Sparrow del mismo autor: https://huggingface.co/Solenvo/sparrow-rdd2022
- Metodología y límites de evaluación: https://huggingface.co/Solenvo/sparrow-rdd2022/blob/main/METHODS.md
- Resultados por clase y controles: https://huggingface.co/Solenvo/sparrow-rdd2022/blob/main/YOLO11.md
- IDs de imagen de los splits: https://huggingface.co/Solenvo/sparrow-rdd2022/resolve/main/rdd2022_splits.csv
- Documentación de Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Repositorio Ultralytics (v8.4.51): https://github.com/ultralytics/ultralytics/tree/v8.4.51
- Dataset RDD2022 v1 (Figshare): https://doi.org/10.6084/m9.figshare.21431547.v1
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
