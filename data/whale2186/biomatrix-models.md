# whale2186/BioMatrix-models

## Resumen

BioMatrix-models es un repositorio de artefactos entrenados (cabezales de clasificación visual y sonora, metadatos de descubrimiento, planes de campo sintéticos y un adaptador LoRA opcional) que forma parte del proyecto BioMatrix, desarrollado por el equipo TekRex y publicado en Hugging Face por el usuario whale2186. No es un modelo único: es un paquete de pesos y ficheros auxiliares (formato joblib, safetensors y checkpoints PyTorch) diseñado para ser consumido junto con el código de la aplicación alojada en el repositorio GitHub de BioMatrix.

El problema que aborda es el análisis de biodiversidad: clasificación de especies a partir de imágenes (cámaras trampa, fotografías de campo), clasificación de cantos de aves y detección de llamadas en audio. Combina modelos de visión como BioCLIP-2 (sobre TreeOfLife-200M), DINOv2, ResNet18 y MegaDetector con modelos de audio como BirdNET 3.0, Perch v2 y, opcionalmente, AnimalCLAP. El componente lingüístico es un adaptador LoRA sobre Qwen/Qwen3.5-2B, de 2.000 millones de parámetros, con licencia Apache 2.0.

La relevancia es práctica para equipos de biología computacional y conservación que quieran un pipeline reutilizable con pesos publicados, aunque el repo tiene 0 descargas y 0 likes en el momento de la consulta, el tamaño total es de 0,1 GB y requiere descargar por separado los modelos preentrenados upstream desde sus proveedores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multi-modelo: cabezales de clasificación (joblib) + modelo de visión-idioma con adaptador LoRA sobre un transformer Qwen3.5-2B + modelos de audio (BirdNET/Perch) |
| Parametros totales | No disponible para el conjunto; el adaptador LoRA se basa en Qwen3.5-2B (2B parámetros en el modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; depende del modelo base Qwen3.5-2B |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en la metadata del repo |
| Licencia | `mit-and-mixed-upstream` (etiqueta `other` en Hugging Face); el adaptador se apoya en Qwen3.5-2B bajo Apache 2.0, y los modelos upstream tienen términos propios |
| Formato de pesos | safetensors (LoRA), joblib (cabezales visuales), PyTorch `.pt` (audio), JSON (metadatos) |

## Arquitectura y entrenamiento

El repositorio agrupa varios componentes heterogéneos. En el plano visual, `bioclip2.joblib`, `dino.joblib` y `vision.joblib` son cabezales de clasificación entrenados sobre representaciones de BioCLIP-2 (MIT, entrenado sobre TreeOfLife-200M), DINOv2 (Apache 2.0), TorchVision ResNet18 y MegaDetector para detección. La carpeta `bioclip2_v2/` contiene clasificador visual, calibración, referencias y arrays de evaluación, y `bioclip2_zero_shot/` junto con `pretrained_global/` almacenan embeddings de texto de atlas y manifiestos.

En el plano sonoro, `birdnet_transfer.joblib`, `audio.pt` y `call_detector.pt` implementan un cabezal de transferencia sobre BirdNET 3.0 (Apache 2.0 con términos de uso aceptable publicados), Perch v2 con su conversión ONNX y, opcionalmente, AnimalCLAP y su dataset. El componente de lenguaje es `adaption_lora_v2/`, un adaptador LoRA entrenado sobre Qwen3.5-2B en la revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`; la model card indica que Adaption Labs aportó Adaptive Data, inferencia alojada y entrenamiento para un adaptador anterior, y que la LoRA v2 se entrenó por separado. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO.

Como innovación destacable, la card menciona `ghost_population/`, con predicciones de muestreo sintéticas y planes de campo generados por el equipo HackHere, que actúan como banco de pruebas para evaluar detección de novedad y cobertura de muestreo en estudios de biodiversidad.

## Capacidades

- Clasificación de imágenes de fauna y flora mediante cabezales sobre BioCLIP-2, DINOv2 y ResNet18.
- Clasificación de cantos y vocalizaciones de aves con BirdNET 3.0 y Perch v2.
- Detección de llamadas de fauna en audio (`call_detector.pt`).
- Detección de objetos de fauna en imágenes de cámaras trampa vía MegaDetector.
- Puntuación de descubrimiento y de confianza por especie (`discovery.json`, `species_confidence.json`).
- Generación de planes de campo y predicciones de encuestas sintéticas (`ghost_population/`).
- Capacidad lingüística de apoyo mediante el adaptador LoRA sobre Qwen3.5-2B para tareas de texto asociadas al dominio (no se detallan funciones concretas de tool calling, agentes o multi-turno).
- Etiquetas think: la model card no menciona ninguna.
- No se documenta soporte multimodales de audio a lenguaje ni capacidades de razonamiento multilingüe.

## Casos de uso

- Monitorización de cámaras trampa: usar MegaDetector y `vision.joblib` para filtrar imágenes con fauna antes de pasar los recortes al clasificador BioCLIP-2, reduciendo el coste de revisión manual en miles de imágenes por campaña.
- Inventarios aviares por bioacústica: procesar grabaciones de estaciones de audio con BirdNET 3.0 y el cabezal `birdnet_transfer.joblib` para obtener listas de especies y abundancias relativas por punto de escucha.
- Detección de llamadas raras: aplicar `call_detector.pt` sobre audio continuo para marcar segmentos candidatos y revisar únicamente los fragmentos con alta puntuación de llamada.
- Clasificación zero-shot con vocabulario abierto: emplear `bioclip2_zero_shot/` y los embeddings de atlas para reconocer especies no presentes en el conjunto etiquetado, útil en muestreos en áreas poco documentadas.
- Evaluación de novedad y sesgo de muestreo: cargar `ghost_population/` y los ficheros de puntuación de descubrimiento para simular poblaciones y estimar si el esfuerzo de muestreo cubre el rango esperado de especies.
- Asistente de análisis con texto: montar el adaptador LoRA sobre Qwen3.5-2B para resumir predicciones, generar informes de campo o redactar descripciones de hallazgos, siempre con validación humana.
- Integración en pipelines de conservación: llamar a `scripts/download_models.py` desde un repositorio de proyecto para descargar y versionar los artefactos junto con el código, manteniendo trazabilidad de qué versión del cabezal se usó en cada informe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de arrays de evaluación dentro de `bioclip2_v2/`, pero no reporta métricas numéricas (accuracy, F1, mAP, mAP@0.5, etc.) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador LoRA sobre Qwen3.5-2B: del orden de 5-6 GB en fp16 (estimación orientativa; no publicada en la información disponible).
- VRAM para los cabezales visuales (BioCLIP-2, DINOv2, ResNet18): no disponible; depende de la carga de los modelos base upstream, que se descargan aparte.
- VRAM para BirdNET 3.0 y Perch v2: no disponible.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo base (2B), cabría en GPUs de consumo tipo RTX 3090/4090, pero es una inferencia no documentada por el autor.
- Opciones de despliegue: librería PEFT (según la metadata), ejecución vía el espacio de trabajo de BioMatrix con su propio script `scripts/download_models.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioMatrix-models | Conjunto multi-modelo; LoRA sobre Qwen3.5-2B (2B) | No disponible | Sin métricas publicadas | `mit-and-mixed-upstream` (etiqueta `other`) | Hugging Face, 0 descargas, 0 likes; requiere modelos upstream aparte |
| BioCLIP-2 (imageomics/bioclip-2) | No disponible en la información | No disponible | No disponible | MIT | Hugging Face, upstream del cabezal visual |
| Qwen/Qwen3.5-2B | 2B | No disponible | No disponible | Apache 2.0 | Hugging Face, modelo base del adaptador |
| BirdNET 3.0 | No disponible | No disponible | No disponible | Apache 2.0 con términos de uso aceptable | Zenodo, upstream del cabezal de audio |

La comparación es parcial porque el repositorio no publica métricas que permitan situarlo frente a BioCLIP-2, DINOv2 o BirdNET 3.0 aislados; su valor está en empaquetar cabezales y artefactos de dominio, no en superar individualmente a los modelos base.

## Limitaciones y advertencias

- Advertencia explícita del autor: "Predictions and novelty scores require field validation". Las predicciones y puntuaciones de novedad no están validadas en campo.
- Licencia mixta: la etiqueta `other` (mit-and-mixed-upstream) no concede permisos sobre los materiales upstream; hay que revisar los términos de BioCLIP-2, DINOv2, MegaDetector, BirdNET 3.0, Perch v2, AnimalCLAP y sus datasets antes de usar o redistribuir.
- La visión v2 se entrenó con fotografías de investigación sin licencias registradas; la model card lo señala expresamente como caveat para redistribución.
- Los artefactos requieren modelos preentrenados obtenidos por separado y el código de la aplicación BioMatrix; no son autocontenidos para inferencia directa.
- Repositorio sin tracción (0 descargas, 0 likes) y sin métricas de evaluación publicadas, lo que limita la confianza en producción.
- No se documenta la longitud de contexto real ni el comportamiento en idiomas distintos del inglés en el adaptador LoRA.
- Riesgo de alucinación y de falsos positivos en clasificación de especies, especialmente en especies raras o fuera de la distribución de entrenamiento.
- El adaptador LoRA se entrenó de forma separada y la model card no detalla el dataset de adaptación ni el procedimiento de ajuste; el adaptador anterior se entrenó con Adaption Labs, lo que añade opacidad sobre la procedencia de los datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/whale2186/BioMatrix-models
- Repositorio GitHub de BioMatrix: https://github.com/JebasJ/BioMatrix
- Créditos del proyecto: https://github.com/JebasJ/BioMatrix/blob/main/docs/credits.md
- Inventario de datos: https://github.com/JebasJ/BioMatrix/blob/main/data/README.md
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- BioCLIP-2: https://huggingface.co/imageomics/bioclip-2
- DINOv2: https://github.com/facebookresearch/dinov2
- MegaDetector v1000.0: https://github.com/agentmorris/MegaDetector/releases/tag/v1000.0
- BirdNET 3.0: https://zenodo.org/records/24362980
- Perch v2: https://www.kaggle.com/models/google/bird-vocalization-classifier/tensorFlow2/perch_v2/2
- Perch v2 ONNX: https://huggingface.co/Calotriton/perch-v2-onnx
- AnimalCLAP: https://huggingface.co/risashinoda/animalclap
- Dataset AnimalCLAP: https://huggingface.co/datasets/risashinoda/animalclap-dataset
