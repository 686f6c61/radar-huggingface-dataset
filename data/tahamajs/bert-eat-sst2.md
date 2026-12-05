# tahamajs/bert-eat-sst2

## Resumen

`tahamajs/bert-eat-sst2` es un checkpoint de clasificación de sentimiento en inglés construido sobre `google-bert/bert-base-uncased` (110 M de parámetros) en el que las 12 capas de atención softmax cuadrática se han sustituido por el mecanismo `eat` de la librería NeuralOps, de complejidad subcuadrática (O(N) u O(N log N) según el autor). Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps, un "attention zoo" que recopila variantes de atención eficiente preentrenadas y destiladas sobre tareas de GLUE.

El modelo resuelve una tarea concreta: clasificación binaria de sentimiento sobre SST-2, con una precisión del 91,40 % en el split de validación (872 muestras), solo 0,23 puntos por debajo del profesor `bert-base-uncased` (91,63 %). La relevancia está en el método de serialización y destilación: el repositorio solo publica los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), y reconstruye el resto del BERT base congelado en tiempo de carga mediante código remoto, lo que reduce el peso de descarga frente a los ~450 MB del modelo completo.

Es un artefacto de investigación, no un modelo generativo: no tiene decodificación de texto, tool calling ni capacidades de agente. Su interés práctico es servir como banco de pruebas reproducible de atención subcuadrática sobre una arquitectura transformer estándar, con telemetría de entrenamiento documentada (48 s en una RTX 3090, 208 pasos, 35 525 tokens/s).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención `eat` subcuadrática en las 12 capas |
| Parámetros totales | 110 M (base BERT); pesos publicados: solo atención y cabeza de clasificación (~55 MB en FP16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, típicamente 512 tokens; no confirmado en la información) |
| Tipos de cuantización | FP16 (formato de publicación); no se documentan otras |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16), serialización `attention_only_fp16`; requiere `trust_remote_code=True` |
| Modelo base | `google-bert/bert-base-uncased` |
| Librería | `neuralops` (con shim de código remoto `modeling_neuralops_bert.py`) |
| Tarea | `text-classification` (SST-2, binaria) |
| Tamaño del repo | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un BERT-base estándar (12 capas, 110 M de parámetros, tokenizador WordPiece de `bert-base-uncased`) en el que cada bloque de multi-head attention softmax se reemplaza por el mecanismo `eat` de NeuralOps. El autor declara complejidad operativa efectiva O(N) u O(N log N) frente a la O(N²) de la MHA convencional, aunque no se detalla en la información disponible la formulación matemática exacta de `eat` ni el número de cabezas o dimensión interna resultante.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": destilación en dos etapas (alineamiento de subespacio oculto y luego KL sobre logits más entropía cruzada de la tarea) con caché offline de representaciones del profesor, de modo que este no ocupa VRAM durante el ajuste. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB durante 48 s, en 208 pasos de optimización, con un throughput efectivo de 35 525,4 tokens/s y un pico de VRAM de 13 512 MB. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset más allá de GLUE/SST-2, ni si hubo RLHF o DPO (no aplica a una tarea de clasificación).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre textos tipo SST-2.
- Inferencia sobre la arquitectura BERT-base con atención subcuadrática, lo que en teoría reduce el coste computacional en secuencias largas.
- Carga modular: reconstruye el BERT base congelado desde `bert-base-uncased` y aplica encima los pesos de atención destilados.
- Compatible con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- API de alto nivel vía `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking.
- Multilingüismo: no; solo inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo está ajustado específicamente sobre SST-2 y ofrece una precisión del 91,40 %, adecuada para clasificación binaria a escala con bajo coste de descarga (~55 MB).
- Filtrado previo en pipelines de moderación de contenido: al ser un clasificador ligero, puede actuar como primera etapa para descartar o priorizar textos antes de un modelo mayor.
- Investigación sobre atención eficiente: sirve como punto de comparación reproducible entre atención softmax cuadrática y `eat` bajo el mismo protocolo de destilación y la misma GPU (RTX 3090).
- Experimentos de destilación con caché offline de representaciones: el protocolo documentado permite replicar el ajuste sin mantener el profesor en memoria, útil en entornos con VRAM limitada.
- Benchmark de despliegue modular: el esquema de pesos "attention-only" permite estudiar el equilibrio entre tamaño de descarga y tiempo de reconstrucción en el arranque en frío.
- Docencia y prototipado de clasificación de texto: la API de una línea de NeuralOps y la integración con Transformers facilitan demostraciones rápidas de clasificación binaria.
- Evaluación de robustez de BERT-base en una tarea concreta: permite medir la degradación (0,23 puntos) al sustituir la atención sin reentrenar el resto del modelo.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias), según la model card:

| Métrica | Profesor (`bert-base-uncased`) | Estudiante `eat` pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Precisión SST-2 | 91,63 % | 91,63 % | 91,40 % | -0,23 % |
| Entropía cruzada de validación | 0,2428 | no calibrado | 0,3091 | no disponible |

Telemetría de entrenamiento (RTX 3090, 24 GB): 48,0 s, 208 pasos, 35 525,4 tokens/s, pico de VRAM 13 512 MB. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: reducida; el modelo completo en FP32 ronda los 440 MB de pesos, y en FP16 unos 220 MB, más activaciones. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 3090 (la usada en el entrenamiento), RTX 4090, A100 o H100 para lotes grandes; cualquier GPU consumer moderna es suficiente para inferencia individual.
- Cabe en GPU consumer: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se publican cifras de inferencia; solo la telemetría de entrenamiento (35 525,4 tokens/s en RTX 3090 durante la destilación).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-eat-sst2` | 110 M (atención publicada ~55 MB) | no disponible | 91,40 % | MIT | Hugging Face, requiere código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face, estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en esta información | Apache 2.0 | Hugging Face, estándar |

La comparación con otros clasificadores SST-2 (RoBERTa-base, DeBERTa-v3) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo clasificación binaria de sentimiento en inglés; no genera texto ni sirve para otras tareas sin reajuste.
- Precisión ligeramente inferior al profesor (-0,23 puntos) y entropía cruzada peor calibrada (0,3091 frente a 0,2428), lo que puede afectar a la confianza de las probabilidades.
- Requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`) al cargar; conviene auditar ese código antes de usarlo en producción.
- Depende de la librería `neuralops`, poco extendida; la integración estándar con Transformers puede romperse con actualizaciones.
- El repositorio solo contiene pesos de atención y cabeza; la reconstrucción depende de descargar `bert-base-uncased` por separado, lo que añade latencia en el arranque en frío.
- Sesgos: no documentados en la información disponible; al heredar el preentrenamiento de BERT-base, arrastra los sesgos de su corpus.
- Riesgo de alucinación: no aplica a clasificación, pero sí puede producir etiquetas erróneas en dominios alejados de SST-2 (por ejemplo, sarcasmo o textos técnicos).
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` mantiene su propia licencia Apache 2.0, que debe respetarse.
- Modelo de investigación con 121 descargas y 0 likes; sin validación externa ni mantenimiento garantizado.
- Contexto máximo no confirmado en la información disponible; asumir 512 tokens por herencia de BERT-base es una suposición, no un dato publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-eat-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE/SST-2: https://huggingface.co/datasets/glue
