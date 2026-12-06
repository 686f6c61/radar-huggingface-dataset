# tahamajs/bert-comp-zerokv-neo-compressor-sst2

## Resumen

`bert-comp-zerokv-neo-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente procesado con el motor de compresión `ZeroKVNeoCompressor` de la librería NeuralOps, desarrollada por tahamajs. El modelo se presenta como un ejemplo del "Compressed & LoRA-Healed Model Zoo" de NeuralOps, una iniciativa que empaqueta variantes comprimidas de modelos estándar con telemetría de compresión reproducible.

La propuesta técnica es interesante como demostración de infraestructura: el compresor ZeroKV-Neo aplica poda de pesos por norma L2 preservando "attention sinks" y "heavy hitters" del KV cache, y el pipeline evalúa varios rangos (`k=256, 128, 64, 32`) con un mecanismo opcional de "LoRA healing" (adaptadores de rango 8, 50 pasos, lr=2e-4) cuando la compresión degrada la precisión más de 2 puntos. Sin embargo, en este checkpoint concreto el ratio de compresión físico es 1.00x (0 % de reducción de parámetros) y la precisión en SST-2 cae al 49,08 % frente al 91,63 % del profesor, lo que sitúa al modelo en el nivel del azar para una tarea binaria.

El modelo es relevante no por su calidad predictiva, sino como artefacto de referencia para estudiar pipelines de compresión, telemetría de evaluación multi-rango y el formato de empaquetado de NeuralOps. No es un modelo recomendable para uso en producción de clasificación de sentimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), 12 capas, dimensión oculta 768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredado de bert-base-uncased; no se explicita en la model card) |
| Tipos de cuantizacion | no disponible (solo se distribuye `pytorch_model.bin` en fp32) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstrucción con NeuralOps |
| Compresor | `zerokv_neo_compressor` (`ZeroKVNeoCompressor`, familia `kv_cache`) |
| Rango de compresión (`k`) | 32 (checkpoint serializado) |
| Ratio de compresión físico | 1.00x (0,0 % de parámetros eliminados) |
| LoRA healing aplicado | False |
| Tamaño del repo | 0,5 GB |
| Pesos serializados | 451,9 MB |
| Tarea | Clasificación de texto (SST-2, 2 etiquetas) |
| Librería | `neuralops` |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base uncased: un transformer encoder de 12 capas, 768 dimensiones ocultas y 109,48 M de parámetros, preentrenado por Google y afinado aquí sobre GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese checkpoint, NeuralOps aplica el compresor `ZeroKVNeoCompressor`, que según la model card realiza poda de pesos guiada por norma L2 preservando attention sinks y heavy hitters del KV cache. En este checkpoint concreto, sin embargo, el resultado físico es 1.00x de compresión (0 % de reducción), por lo que el artefacto empaquetado tiene el mismo número de parámetros que el modelo base.

El pipeline de NeuralOps evalúa cuatro rangos (`k=256, 128, 64, 32`) sobre el split de validación de SST-2 (872 muestras) en una RTX 3090 de 24 GB. Cuando la compresión zero-shot degrada la precisión más de 2 puntos con una reducción superior a 1.10x, se activa un "LoRA healing" con adaptadores de rango 8, 50 pasos y lr=2e-4 en un presupuesto de 45 segundos. En este modelo, `LoRA Recovery Applied: False` y los cuatro rangos arrojan idéntico resultado (49,08 %), lo que sugiere que la compresión no está alterando efectivamente la topología del modelo o que el checkpoint serializado no refleja una poda real. No se detallan en la información disponible los datos de preentrenamiento, el número de tokens de afinamiento ni si hubo RLHF/DPO.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, específicamente en el dominio de reseñas de películas de SST-2.
- Inferencia estándar de BERT-Base para secuencias de hasta 512 tokens (heredado del modelo base).
- Reconstrucción programática mediante la API de NeuralOps (`compress_model` + `load_state_dict`) o mediante `load_surgeried_model` del Hub de NeuralOps.
- Telemetría de compresión consultable vía `compression_summary.json` (ratios, precisión por rango, estado de LoRA healing).
- No soporta tool calling, function calling, agentes, multi-step reasoning, visión, audio ni modo thinking.
- Capacidades multilingües: no, solo inglés (vocabulario `bert-base-uncased`).
- No es un modelo generativo: no produce texto libre, solo logits de clasificación.

## Casos de uso

- Estudio de pipelines de compresión: sirve como artefacto de referencia para reproducir el flujo de `ZeroKVNeoCompressor` y comparar la telemetría multi-rango (`k=256/128/64/32`) con otros checkpoints del zoo de NeuralOps.
- Docencia e investigación sobre model compression: útil para ilustrar cómo una compresión mal calibrada (ratio 1.00x) puede degradar la precisión hasta el nivel del azar, y para discutir cuándo el "LoRA healing" debería activarse.
- Pruebas de integración de la librería NeuralOps: el checkpoint permite validar la API `load_surgeried_model`, la reconstrucción de topología y la carga de state dicts con `strict=False` en entornos de CI.
- Referencia negativa en evaluaciones: como baseline de "modelo comprimido que no funciona", útil para calibrar métricas de paridad frente al profesor (91,63 %) en benchmarks internos.
- Reproducción de experimentos: el `compression_summary.json` permite auditar la metodología del autor y contrastarla con implementaciones propias del compresor.
- No se recomienda su uso para clasificación de sentimiento real en producción, atención al cliente, moderación de contenido ni análisis de opiniones, dado el 49,08 % de accuracy (nivel de azar en una tarea binaria).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados, `verified: false`):

| Benchmark | Metrica | Resultado |
|---|---|---|
| GLUE SST-2 (validation, 872 muestras) | Accuracy | 49,08 % |
| GLUE SST-2 (teacher baseline, bert-base-uncased) | Accuracy | 91,63 % |
| Paridad frente al profesor | Delta | -42,55 % |

Evaluación multi-rango declarada por el autor:

| Rank (`k`) | Ratio fisico | Parametros comprimidos | Zero-shot Acc | Healed Acc | Paridad vs teacher |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1.00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |
| 128 | 1.00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |
| 64 | 1.00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |
| 32 (checkpoint) | 1.00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no es generativo y esas métricas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,45 GB en fp32 (451,9 MB de pesos) más activaciones y overhead de PyTorch; en la práctica cabe en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor reporta evaluación en NVIDIA GeForce RTX 3090 (24 GB), aunque es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.
- Despliegue: la carga requiere la librería `neuralops` para reconstruir la topología comprimida antes de aplicar el state dict; no es compatible directamente con `transformers`, vLLM, llama.cpp, Ollama ni TGI sin ese paso previo.
- Latencia y throughput: no disponibles en la información proporcionada. Para un BERT-Base de 109 M de parámetros en fp32 se espera un throughput de cientos a miles de secuencias por segundo en GPU moderna, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-zerokv-neo-compressor-sst2` | 109,48 M | 512 | 49,08 % | MIT | Hugging Face + `neuralops` |
| `google-bert/bert-base-uncased` (teacher, afinado SST-2) | 109,48 M | 512 | 91,63 % (declarado) | Apache 2.0 | Hugging Face + `transformers` |
| `textattack/bert-base-uncased-SST-2` (referencia comunitaria) | 109,48 M | 512 | ~92 % (no verificado en esta ficha) | Apache 2.0 | Hugging Face + `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 | ~91 % (no verificado en esta ficha) | Apache 2.0 | Hugging Face + `transformers` |

La comparativa deja claro que el checkpoint comprimido no es competitivo en precisión frente a cualquier BERT afinado estándar: pierde más de 42 puntos de accuracy respecto al profesor y no ofrece ninguna ventaja de tamaño (ratio 1.00x). Su interés es exclusivamente metodológico.

## Limitaciones y advertencias

- Precisión al nivel del azar (49,08 % en una tarea binaria), lo que invalida su uso práctico para clasificación de sentimiento.
- El checkpoint declara compresión 1.00x (0 % de reducción de parámetros), por lo que no aporta ningún ahorro de memoria ni de cómputo frente al modelo base.
- Requiere la librería `neuralops` para reconstruir la topología antes de cargar el state dict; no es plug-and-play con `transformers` estándar.
- Solo inglés; el tokenizador es `bert-base-uncased` y no cubre otros idiomas.
- Riesgo de alucinación no aplica (no es generativo), pero sí de predicciones erróneas sistemáticas dado el bajo accuracy.
- Sesgos heredados de BERT-Base uncased y del corpus SST-2 (reseñas de películas en inglés, dominio estrecho).
- Licencia MIT para el artefacto, pero el modelo base `google-bert/bert-base-uncased` está bajo Apache 2.0; conviene revisar la compatibilidad en uso comercial.
- No se han publicado resultados verificados (`verified: false` en el model-index); los números provienen únicamente del autor.
- El repositorio tiene 94 descargas y 0 likes, lo que sugiere escasa validación por parte de la comunidad.
- No usar como sustituto de un clasificador afinado en producción; si se necesita SST-2, usar directamente `bert-base-uncased` afinado o `distilbert-base-uncased-finetuned-sst-2-english`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-zerokv-neo-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/zerokv_neo_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
