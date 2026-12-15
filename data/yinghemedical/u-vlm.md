# yinghemedical/U-VLM

## Resumen

U-VLM es un modelo de visión-lenguaje jerárquico para la generación automática de informes radiológicos a partir de tomografías computarizadas (TC) en 3D. Lo desarrolla el usuario `yinghemedical` y se publica bajo licencia CC-BY-NC-4.0. El modelo combina un codificador residual U-Net de 90,3 M de parámetros, preentrenado mediante segmentación y clasificación, con un decodificador de lenguaje de aproximadamente 0,1 B de parámetros (96,6 M) entrenado desde cero y con inyección de características del codificador en múltiples capas del decodificador.

El modelo se distribuye en dos checkpoints principales: uno para informes narrativos sobre CT-RATE (TC de tórax) y otro para informes estructurados sobre AbdomenAtlas 3.0 (TC abdominal). El total de parámetros ronda los 191 M, con un checkpoint de aproximadamente 765 MB en FP32. Emplea el tokenizador de Qwen3-4B, aunque no utiliza los pesos del modelo de lenguaje de Qwen3-4B.

Su relevancia actual radica en que aborda una tarea clínica de alto valor —la redacción de informes radiológicos 3D— con un modelo compacto (~191 M de parámetros), entrenado de forma progresiva con supervisión densa por vóxel, etiquetas de clasificación e pares imagen-informe. Además, publica métricas de validación sobre conjuntos completos (3.039 casos de CT-RATE y 926 de AbdomenAtlas) y los checkpoints intermedios de segmentación y clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador residual U-Net 3D + decodificador transformer (512 dim, 8 cabezas) con inyección de características en 6 capas |
| Parametros totales | ~191 M (codificador 90,3 M; embeddings + LM head 77,7 M; decodificador 18,9 M; proyección visual 4,3 M; normas 9,4 K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (informes en inglés según los datasets) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | PyTorch `.pth` (nnU-Net v2), checkpoint ~765 MB en FP32 |

## Arquitectura y entrenamiento

U-VLM entrena de forma progresiva un codificador residual U-Net compartido en tres fases: (1) preentrenamiento de segmentación con supervisión densa por vóxel (48 clases en TC de tórax, 15 clases en TC abdominal); (2) preentrenamiento de clasificación (18 clases en tórax, 3 clases en abdomen); y (3) generación de informes a partir de pares imagen-informe. Para la generación, las características del codificador procedentes de seis etapas se enrutan a seis capas del decodificador.

El decodificador tiene 512 dimensiones ocultas, 8 cabezas de atención y se entrena desde cero. El modelo utiliza el tokenizador de Qwen3-4B, pero no sus pesos de lenguaje. Los checkpoints publicados son modelos de la última época reentrenados tras el paper, por lo que sus métricas difieren de las de la tabla del artículo. El entrenamiento se realizó sobre CT-RATE y AbdomenAtlas 3.0 Mini; no se detalla el número de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de informes radiológicos 3D a partir de TC de tórax (CT-RATE) y TC abdominal (AbdomenAtlas 3.0).
- Dos modos de salida: informe narrativo (checkpoint CT-RATE) e informe estructurado (`report_structured`, checkpoint AbdomenAtlas).
- Segmentación de estructuras en TC de tórax (48 clases) y abdominal (15 clases) mediante los checkpoints de la etapa 1.
- Clasificación de TC de tórax (18 clases) y abdominal (3 clases) mediante los checkpoints de la etapa 2.
- Procesamiento de volúmenes 3D con resolución de entrenamiento 192×256×256.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de informes narrativos de TC de tórax: el checkpoint CT-RATE produce descripciones en lenguaje natural de hallazgos torácicos, útil como borrador para el radiólogo con revisión posterior.
- Informes estructurados de TC abdominal: el checkpoint AbdomenAtlas genera informes con campos estructurados, adecuado para integración en sistemas de historia clínica que requieren salida tabular o por secciones.
- Pretratamiento de pipelines de imagen médica: los checkpoints de segmentación (48 y 15 clases) permiten obtener máscaras por vóxel antes de tareas posteriores como volumetría o planificación.
- Triaje y clasificación automática: los checkpoints de clasificación (18 y 3 clases) sirven para priorizar estudios o filtrar casos en flujos de trabajo de radiología.
- Investigación en visión-lenguaje médica: el modelo compacto (~191 M) y los checkpoints intermedios permiten reproducir y extender el entrenamiento progresivo en entornos con recursos limitados.
- Evaluación comparativa de generación de informes: los CSV de predicciones y métricas publicados (RadBERT macro F1, BLEU-mean con `pycocoevalcap`) permiten reproducir la evaluación sobre CT-RATE y AbdomenAtlas.

## Benchmarks y rendimiento

| Dataset | F1 | BLEU-mean | Notas |
|---|---:|---:|---|
| CT-RATE (validación, 3.039 casos) | 0,4506 | 0,3404 | F1 macro RadBERT; modelo narrativo |
| AbdomenAtlas 3.0 (test, 926 casos) | 0,5791 | 0,4337 | F1 con extracción de etiquetas DeepSeek; modelo estructurado |

Comparación con la tabla del paper (checkpoints reentrenados):

| Dataset | F1 paper | F1 publicado | BLEU-mean paper | BLEU-mean publicado |
|---|---:|---:|---:|---:|
| CT-RATE | 0,414 | 0,4506 | 0,349 | 0,3404 |
| AbdomenAtlas 3.0 | 0,624 | 0,5791 | 0,437 | 0,4337 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint es de ~765 MB en FP32 y el modelo tiene ~191 M de parámetros, pero el procesamiento de volúmenes 3D de 192×256×256 añade memoria no cuantificada en la información disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio de código indica Python 3.10, PyTorch, nnU-Net v2, `blosc2` y `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Los únicos puntos de referencia son las métricas del propio paper frente a los checkpoints reentrenados, recogidas en la sección de benchmarks.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; cualquier despliegue en producción con ánimo de lucro requiere autorización expresa.
- Modelo entrenado exclusivamente para TC de tórax y abdominal; no se documenta generalización a otras modalidades (RM, rayos X, ecografía) ni a otras regiones anatómicas.
- El checkpoint CT-RATE está especializado en informes narrativos y el de AbdomenAtlas en informes estructurados; no son intercambiables sin reentrenamiento.
- Riesgo de alucinación en la generación de hallazgos clínicos: no se documentan mecanismos de verificación ni de abstención.
- No se incluyen imágenes ni identificadores de pacientes en el repositorio, pero el uso clínico exige validación regulatoria y supervisión profesional.
- El modelo utiliza el tokenizador de Qwen3-4B sin sus pesos de lenguaje; no debe asumirse un comportamiento multilingüe ni capacidades de instrucción generales.
- Los idiomas soportados no están documentados; los datasets de entrenamiento (CT-RATE, AbdomenAtlas) están en inglés.
- No se detallan sesgos conocidos ni análisis de subgrupos demográficos.
- Las métricas publicadas corresponden a checkpoints reentrenados tras el paper y difieren de la tabla del artículo; deben citarse con esa salvedad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yinghemedical/U-VLM
- Paper: https://arxiv.org/abs/2603.00479
- Código: https://github.com/yinghemedical/U-VLM
- Checkpoints de etapas: https://huggingface.co/yinghemedical/U-VLM/tree/main/stages
- README de etapas: https://huggingface.co/yinghemedical/U-VLM/blob/main/stages/README.md
- Dataset CT-RATE: https://huggingface.co/datasets/ibrahimhamamci/CT-RATE
- Dataset AbdomenAtlas 3.0 Mini: https://huggingface.co/datasets/AbdomenAtlas/AbdomenAtlas3.0Mini
