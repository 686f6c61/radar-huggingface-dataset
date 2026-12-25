# tahamajs/bert-adasplash-attention-sst2

## Resumen

`tahamajs/bert-adasplash-attention-sst2` es un checkpoint de clasificación de sentimiento derivado de `bert-base-uncased` en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `adasplash_attention`, una atención subcuadrática con complejidad efectiva O(N) u O(N log N) frente a O(N²) de la MHA estándar. Lo publica el autor tahamajs (Mohammad Taha Majlesi, vinculado a Hoosha AI) dentro del proyecto NeuralOps Attention Zoo, una biblioteca que recopila variantes de atención eficiente aplicadas sobre arquitecturas BERT preentrenadas.

El modelo se ha ajustado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento en inglés) mediante el protocolo NeuralOps Cached Representation Distillation, que alinea representaciones del profesor `bert-base-uncased` de forma offline para no reservar VRAM del profesor durante el entrenamiento. El resultado es una exactitud de 91,17 % en la partición de validación de SST-2, con una caída de solo 0,46 puntos porcentuales respecto al profesor (91,63 %).

Su relevancia práctica no está en el rendimiento bruto —es un clasificador de sentimiento de 110 M de parámetros— sino en la serialización modular: el repositorio almacena únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB, fichero `attention_weights.safetensors`), y reconstruye los pesos congelados del BERT base en tiempo de carga mediante código remoto. Esto lo convierte en una referencia útil para investigar atención subcuadrática y destilación eficiente en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT-base con atención `adasplash_attention` subcuadrática en las 12 capas |
| Parametros totales | ~110 M (BERT-base; el repo solo serializa los parámetros de atención y la cabeza de clasificación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de `bert-base-uncased`; no se declara ampliación) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP16; no se documentan recetas GGUF/INT8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) con código remoto `modeling_neuralops_bert.py`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 768 dimensiones ocultas, 12 cabezas, ~110 M de parámetros) y reemplaza en todas las capas el bloque de multi-head attention cuadrática por `adasplash_attention`, que el autor describe con escalado subcuadrático O(N) u O(N log N). La cabeza de clasificación es la estándar de `AutoModelForSequenceClassification` para dos clases (negativo/positivo). Los pesos base de BERT permanecen congelados: solo se entrenan y publican los parámetros de atención y la cabeza de tarea, que el shim de código remoto aplica sobre el modelo base descargado de `bert-base-uncased` en el momento de la carga.

El entrenamiento se realizó con el NeuralOps Cached Representation Distillation Protocol, en dos etapas: alineamiento de subespacios ocultos (stage 1) y ajuste con divergencia KL sobre logits del profesor más entropía cruzada de la tarea (stage 2). La telemetría publicada en el clúster Sharif HPC indica 202 pasos de optimización, 47,4 s de duración total, 34.901 tokens/s efectivos y un pico de 8.487 MB de VRAM en una NVIDIA GeForce RTX 3090 de 24 GB, sin asignación de VRAM para el profesor gracias al caché offline de representaciones. No se documentan volcados de hiperparámetros, tamaño del dataset de destilación ni detalles de regularización.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos cortos y medios, hasta 512 tokens.
- Salida de logits de dos clases compatible con el pipeline `text-classification` de Transformers.
- Modelo de investigación sobre atención subcuadrática: permite comparar `adasplash_attention` frente a MHA estándar en una tarea GLUE concreta.
- Carga modular mediante la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y reconstrucción automática de los pesos base congelados.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido: es exclusivamente un encoder discriminativo.
- Capacidad multilingüe limitada al inglés, heredada del tokenizador de `bert-base-uncased`.

## Casos de uso

- Análisis de sentimiento de reseñas de producto o comentarios de clientes en inglés: el modelo devuelve probabilidad positiva/negativa por documento de hasta 512 tokens, suficiente para reseñas y tickets breves.
- Monitorización de opinión en redes sociales y foros: clasificación por lotes con coste de cómputo bajo (atención subcuadrática y pesos de ~55 MB aparte del BERT congelado).
- Filtrado previo en pipelines de moderación: como primera etapa barata que descarta contenido claramente positivo o negativo antes de modelos más grandes.
- Enrutado en atención al cliente: clasificar el tono del mensaje entrante para priorizar escalados o asignar colas, con latencia de milisegundos en GPU consumer.
- Benchmarking de atención eficiente: base reproducible para medir exactitud y coste de `adasplash_attention` frente a atención cuadrática en SST-2, útil en trabajos de investigación sobre mecanismos subcuadráticos.
- Destilación y ajuste eficiente en memoria: ejemplo funcional de entrenamiento con profesor cacheado offline que cabe en una RTX 3090 (pico documentado de 8.487 MB), replicable en entornos académicos con GPU única.
- Evaluación comparativa de checkpoints GLUE: sirve como referencia de 91,17 % de exactitud en SST-2 al comparar variantes de atención del zoo de NeuralOps.

## Benchmarks y rendimiento

Evaluación publicada en la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado |
|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 91,63 % | 91,17 % |
| Delta frente al profesor | — | — | -0,46 pp |
| Entropía cruzada de validación | 0,2428 | Sin calibrar | 0,3175 |

Telemetría de entrenamiento publicada: 47,4 s, 202 pasos, 34.901 tokens/s, pico de 8.487 MB de VRAM en RTX 3090.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: dominada por el BERT base congelado (~110 M de parámetros) más los ~55 MB de pesos de atención en FP16. En FP32 el modelo completo ocupa del orden de 0,4–0,5 GB de pesos; en FP16, aproximadamente 0,22 GB, más activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM para inferencia en FP16. El autor documenta entrenamiento en una NVIDIA GeForce RTX 3090 (24 GB) con pico de 8.487 MB.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere descargar `bert-base-uncased` para reconstruir los pesos base) y la API de NeuralOps (`neuralops.hub`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia. Como referencia de entrenamiento, el autor reporta 34.901 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Notas |
|---|---|---|---|---|---|
| `tahamajs/bert-adasplash-attention-sst2` | ~110 M (BERT-base) | 512 | 91,17 % | MIT | Atención subcuadrática `adasplash_attention`; pesos modulares de ~55 MB |
| `google-bert/bert-base-uncased` (profesor) | ~110 M | 512 | 91,63 % | Apache 2.0 | Atención cuadrática estándar; pesos completos |
| `textattack/bert-base-uncased-SST-2` | ~110 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Checkpoint de clasificación SST-2 ampliamente usado |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Alternativa destilada de menor tamaño |

La comparativa se limita a modelos de la misma familia y tarea; no se dispone de datos verificados de benchmarks para las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio distinto al de SST-2 (reseñas de películas).
- Sesgos heredados de `bert-base-uncased` y de la distribución de SST-2: vocabulario y registro de reseñas cinematográficas en inglés; el rendimiento puede degradarse en otros dominios o variantes del inglés.
- Solo inglés; no hay soporte multilingüe.
- Ventana de contexto de 512 tokens: textos más largos requieren truncado o troceado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor (`modeling_neuralops_bert.py`) y descargar `bert-base-uncased` además del repo; el tamaño de 0,5 GB del repositorio no refleja solo los 55 MB de pesos de atención.
- La licencia MIT cubre este repositorio, pero los pesos base de `bert-base-uncased` mantienen su licencia Apache 2.0; conviene verificar el cumplimiento de ambas en uso comercial.
- Repositorio con 36 descargas y 0 likes en el momento de la consulta: ecosistema reducido, sin validación comunitaria independiente de los resultados publicados.
- La exactitud de 91,17 % procede de la model card del autor; no se ha verificado de forma independiente.
- No se documentan recetas de cuantización; el despliegue en entornos sin GPU requiere conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-adasplash-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación de Hoosha AI: enlace incompleto en la model card (`hooshaai.substa...`), no disponible
