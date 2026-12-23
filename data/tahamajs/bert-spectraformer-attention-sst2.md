# tahamajs/bert-spectraformer-attention-sst2

## Resumen

`tahamajs/bert-spectraformer-attention-sst2` es un checkpoint de clasificación de secuencias derivado de `google-bert/bert-base-uncased` en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `spectraformer_attention` de la librería NeuralOps. El objetivo es validar experimentalmente si un mecanismo de atención subcuadrático (complejidad efectiva O(N) u O(N log N) frente a O(N²)) puede entrenarse y destilarse hasta alcanzar un rendimiento razonable en una tarea estándar de PLN como es la clasificación binaria de sentimiento de SST-2.

El modelo se ha entrenado con el protocolo de destilación por representaciones en caché de NeuralOps (alineamiento offline sin asignar VRAM al modelo profesor) sobre una NVIDIA GeForce RTX 3090 de 24 GB, en 201 pasos de optimización y 49,8 segundos. El resultado es una precisión del 76,26 % en el split de validación de SST-2, frente al 91,63 % del profesor `bert-base-uncased` y al 52,75 % del estudiante antes de la destilación (delta de +23,51 puntos).

Su relevancia es fundamentalmente metodológica: sirve como ejemplo reproducible de sustitución modular de atención, serialización de pesos solo de atención en FP16 (~55 MB) y flujo de destilación eficiente en memoria. No es un modelo pensado para producción en clasificación de sentimiento de alta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención `spectraformer_attention` (subcuadrática) en las 12 capas |
| Parametros totales | 110 M (base BERT); pesos específicos del repo: solo atención y cabeza de clasificación en FP16 (~55 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, típicamente 512 tokens, no confirmado en la información proporcionada) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) con código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros) y reemplaza la atención multi-cabeza softmax estándar por `spectraformer_attention`, un mecanismo de atención subcuadrático con complejidad efectiva O(N) u O(N log N). La serialización es modular: el repositorio almacena únicamente los pesos de atención entrenados y la cabeza de clasificación en FP16 (~55 MB), y el shim de código remoto inicializa los pesos congelados del BERT base desde `bert-base-uncased` y aplica los parámetros destilados en tiempo de carga.

El entrenamiento sigue el protocolo de destilación por representaciones en caché de NeuralOps, en dos etapas: alineamiento de subespacio oculto (Stage 1) y KL sobre logits más entropía cruzada de la tarea (Stage 2). Se ejecutó en una RTX 3090 de 24 GB con un pico de VRAM de 10.074 MB, 201 pasos de optimización, 33.096,7 tokens/s efectivos y 49,8 s de duración total. El dataset es GLUE SST-2 (clasificación binaria de sentimiento en inglés).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, tarea SST-2 de GLUE.
- Inferencia mediante `AutoModelForSequenceClassification` con `trust_remote_code=True` o mediante la API de carga modular de NeuralOps (`load_pretrained_bert` / `load_surgeried_model`).
- Carga modular de pesos solo de atención sobre el BERT base congelado, sin duplicar los ~450 MB del modelo base.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, capacidades de agente, visión, audio ni modo de pensamiento: es exclusivamente un clasificador de secuencias.

## Casos de uso

- Prototipado de investigación en atención subcuadrática: sirve como punto de partida reproducible para comparar `spectraformer_attention` frente a atención softmax estándar en tareas GLUE, con pesos y protocolo de destilación públicos.
- Análisis de sentimiento en inglés de baja latencia en entornos con VRAM limitada: al cargar solo ~55 MB de pesos de atención sobre el BERT base, el consumo de memoria adicional es mínimo y la inferencia es rápida en GPU consumer.
- Experimentos de destilación eficiente en memoria: el protocolo de representaciones en caché permite reproducir el flujo de destilación sin asignar VRAM al profesor, útil para validar metodologías de compresión.
- Benchmark de sustitución modular de atención: permite medir el impacto de cambiar el mecanismo de atención en un backbone conocido sin reentrenar desde cero.
- Integración en pipelines de evaluación GLUE: puede usarse como estudiante en comparativas de accuracy y cross-entropy frente al profesor `bert-base-uncased`.
- Docencia y formación en PLN: ejemplo didáctico de cómo se serializan y cargan pesos parciales con código remoto en Hugging Face Transformers.

## Benchmarks y rendimiento

Evaluación en el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 52,75 % | 76,26 % | +23,51 % |
| Cross-entropy de validación | 0,2428 | No calibrado | 0,5254 | Convergido |

Telemetría de entrenamiento (clúster HPC Sharif, RTX 3090 24 GB):

| Parametro | Valor |
|---|---|
| Duracion | 49,8 s |
| Pasos de optimizacion | 201 |
| Throughput efectivo | 33.096,7 tokens/s |
| Pico de VRAM | 10.074 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint añade ~55 MB en FP16 sobre el BERT base (~110 M de parámetros, ~440 MB en FP32 o ~220 MB en FP16); en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el entrenamiento se realizó en una RTX 3090 de 24 GB con pico de 10.074 MB.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4070, RTX 4090 y similares, así como en CPU para inferencia puntual.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras de inferencia; solo la telemetría de entrenamiento (33.096,7 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-spectraformer-attention-sst2` | 110 M (base) + ~55 MB atención | No disponible | 76,26 % | MIT | Hugging Face, código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 (típico) | 91,63 % (referencia del propio repo) | Apache 2.0 | Hugging Face |
| BERT-base ajustado en SST-2 (referencia estándar) | 110 M | 512 (típico) | No disponible en la información | Apache 2.0 | Hugging Face |

La comparativa se limita al profesor citado en la model card; no se dispone de datos de otros modelos de atención subcuadrática comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión muy inferior al profesor: 76,26 % frente a 91,63 % en SST-2, una brecha de ~15 puntos que lo hace inadecuado para producción en clasificación de sentimiento de alta exigencia.
- Solo inglés y solo clasificación binaria de sentimiento; no soporta otras tareas ni idiomas.
- Requiere `trust_remote_code=True` y la librería NeuralOps, lo que implica ejecutar código remoto y una dependencia externa no estándar.
- Los pesos son parciales (solo atención y cabeza); la carga depende de descargar `bert-base-uncased` desde Hugging Face, por lo que no es un artefacto autocontenido.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de predicciones mal calibradas: la cross-entropy de validación (0,5254) es más del doble que la del profesor (0,2428).
- No se documentan sesgos específicos, pero hereda los del corpus de entrenamiento de BERT base y de SST-2 (reseñas de películas en inglés).
- Licencia MIT permisiva para uso comercial, aunque el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.
- El repositorio tiene muy poca tracción (48 descargas, 0 likes) y no se ha validado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-spectraformer-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hoosh
