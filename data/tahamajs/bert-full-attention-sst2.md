# tahamajs/bert-full-attention-sst2

## Resumen

`tahamajs/bert-full-attention-sst2` es un checkpoint de clasificación de sentimiento binario (tarea SST-2 de GLUE) derivado de `bert-base-uncased`, en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `full_attention` de la librería NeuralOps, con complejidad efectiva subcuadrática (O(N) u O(N log N) según el autor). Lo publica Taha Majlesi (Hoosha AI) dentro del proyecto "Subquadratic Attention Zoo", y se distribuye con licencia MIT y código remoto propio (`trust_remote_code=True`).

El modelo no se publica como un BERT completo, sino como pesos modulares "attention-only" en FP16 (`attention_weights.safetensors`, unos 55 MB) más la cabeza de clasificación; el código remoto reconstruye las capas congeladas de `bert-base-uncased` al cargar. Se destila con el protocolo "Cached Representation Distillation" de NeuralOps, sin asignar VRAM al profesor durante el entrenamiento, y se evaluó sobre la partición de validación de SST-2.

Es relevante como referencia práctica de sustitución de atención cuadrática por alternativas lineales en un modelo estándar de 110 millones de parámetros, con una ganancia reportada de +0,23 puntos de accuracy frente al profesor (91,86 % frente a 91,63 %). Su alcance es experimental y limitado a una única tarea de clasificación en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `full_attention` (subcuadrática) en las 12 capas |
| Parametros totales | ~110 M (base `bert-base-uncased`); se distribuyen solo los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) con código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros) y reemplaza en todas las capas la atención multi-cabeza softmax cuadrática O(N²) por el mecanismo `full_attention` de NeuralOps, de complejidad efectiva O(N) u O(N log N). Las capas base permanecen congeladas y se cargan desde el repositorio original de BERT; únicamente se entrenan y serializan los parámetros de atención y el adaptador de clasificación.

El entrenamiento emplea el "NeuralOps Cached Representation Distillation Protocol": las representaciones del profesor (`bert-base-uncased`) se cachean offline, de modo que la destilación no consume VRAM del profesor en tiempo de entrenamiento. El proceso consta de dos etapas: alineación de subespacio oculto (etapa 1) y KL sobre logits más entropía cruzada de la tarea (etapa 2). Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC de Sharif), durante 47,2 s y 257 pasos de optimización, con un throughput efectivo de 44 578,5 tokens/s y un pico de VRAM de 13 512 MB. El conjunto de evaluación es la partición de validación de SST-2 (872 muestras binarias).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, salida de 2 clases vía `AutoModelForSequenceClassification`.
- Inferencia con atención subcuadrática, pensada para reducir el coste computacional frente a la atención cuadrática estándar en secuencias largas.
- Carga modular: descarga solo los pesos de atención (~55 MB) y reconstruye el resto desde `bert-base-uncased`.
- Integración con `transformers` mediante `trust_remote_code=True` y con la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert` / `load_surgeried_model`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido; es exclusivamente un clasificador de secuencias.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia y puede procesar lotes con el pipeline `text-classification` de `transformers`.
- Moderación de tono en foros y redes: clasificación rápida de mensajes como positivos o negativos para priorizar revisiones humanas, con un coste de descarga de solo ~55 MB más los pesos base congelados.
- Monitorización de opinión en encuestas abiertas: agregación de respuestas de texto libre en inglés en métricas de polaridad, aprovechando la cabeza de clasificación ya ajustada a SST-2.
- Filtrado previo en pipelines de datos: descarte o etiquetado de documentos antes de pasarlos a un modelo mayor, usando la atención subcuadrática para reducir el coste en secuencias largas.
- Investigación en atención eficiente: banco de pruebas para comparar `full_attention` frente a atención cuadrática en una tarea GLUE estándar con métricas reproducibles (accuracy y cross-entropy de validación).
- Destilación y ajuste fino de bajo coste: punto de partida para experimentos de destilación con representaciones cacheadas, dado que el protocolo no requiere VRAM del profesor.
- Integración en servicios de clasificación ligeros: despliegue en una sola GPU consumer para endpoints de sentimiento en inglés con latencia baja, aunque no se han publicado cifras de latencia.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias), según la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`full_attention`) | Modelo destilado |
|---|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 91,63 % | 91,86 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,3184 |

Delta de accuracy del modelo destilado frente al profesor: +0,23 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento y la destilación usaron un pico de 13 512 MB en una RTX 3090 de 24 GB. Para inferencia de un BERT-base de 110 M en FP16 se espera un consumo muy inferior, pero no hay cifra publicada.
- GPU recomendadas: el autor reporta ejecución en NVIDIA GeForce RTX 3090 (24 GB, Ampere, Tensor Cores). No se indican otras GPU.
- Cabe en GPU consumer: sí, según la telemetría de entrenamiento en RTX 3090; no se confirma el comportamiento en GPU con menos VRAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert`, `neuralops.hub.load_surgeried_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: throughput de entrenamiento de 44 578,5 tokens/s en RTX 3090; no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-full-attention-sst2` | ~110 M (base) + atención modular | No disponible | 91,86 % (validación) | MIT | Hugging Face, código remoto |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (validación, según la model card) | Apache 2.0 | Hugging Face |
| Alternativas de clasificación SST-2 de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de otros modelos comparables en la información proporcionada; la única comparación documentada es frente a su propio profesor `bert-base-uncased`.

## Limitaciones y advertencias

- Alcance muy restringido: solo clasificación binaria de sentimiento en inglés (SST-2); no sirve para generación, preguntas y respuestas ni otras tareas sin reentrenamiento.
- Requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`) al cargar; conviene auditar ese código antes de usarlo en producción.
- Los pesos publicados son solo de atención y cabeza de clasificación (~55 MB); la carga depende de descargar `bert-base-uncased` y de que el shim remoto lo inicialice correctamente.
- La entropía cruzada de validación del modelo destilado (0,3184) es peor que la del profesor (0,2428) pese a la mejora en accuracy, lo que sugiere una calibración de probabilidades menos fiable.
- No hay datos publicados sobre sesgos, tasas de alucinación (poco aplicable a clasificación), robustez fuera de dominio ni comportamiento con entradas largas.
- La ganancia de accuracy (+0,23 %) es pequeña y medida sobre una única partición de validación de 872 muestras; no hay intervalos de confianza ni evaluación en test.
- El modelo tiene muy poca tracción (52 descargas, 0 likes) y procede de un proyecto de investigación reciente; no hay evidencia de mantenimiento ni de uso en producción.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia (Apache 2.0) que debe respetarse al reconstruir los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-full-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
