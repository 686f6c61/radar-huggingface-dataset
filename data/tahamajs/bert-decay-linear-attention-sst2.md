# tahamajs/bert-decay-linear-attention-sst2

## Resumen

`tahamajs/bert-decay-linear-attention-sst2` es un checkpoint experimental de clasificación de sentimiento binario derivado de `google-bert/bert-base-uncased` (110M parámetros) en el que se han sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `decay_linear_attention` de la librería NeuralOps. El autor es Taha Majlesi (Hoosha AI) y el modelo se publica bajo licencia MIT.

El objetivo del proyecto es demostrar que es posible reemplazar la atención cuadrática O(N²) por una variante subcuadrática O(N) o O(N log N) y recuperar parte del rendimiento perdido mediante destilación de representaciones en caché (protocolo propio del autor). El modelo final alcanza un 68,58 % de precisión en la partición de validación de SST-2, frente al 91,63 % del profesor `bert-base-uncased` original, lo que supone una recuperación de +15,60 puntos respecto al estudiante previo a la destilación (52,98 %).

Su relevancia es fundamentalmente metodológica: muestra el coste de sustituir la atención estándar en BERT y el efecto de la destilación como técnica de recuperación. No obstante, la brecha de más de 23 puntos frente al original lo aleja de un uso competitivo en producción sin entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atención `decay_linear_attention` |
| Parametros totales | 110M (base BERT); el repo pesa 0,5 GB y solo almacena ~55 MB de pesos de atención en FP16 |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no se declara; base BERT soporta hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) más pesos base de `bert-base-uncased` cargados al vuelo |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110M parámetros) y reemplaza en todas las capas la atención multi-cabeza estándar por `decay_linear_attention`, un mecanismo que reduce la complejidad efectiva a O(N) u O(N log N). El repositorio serializa solo los pesos de atención y la cabeza de clasificación (formato `attention_only_fp16`, ~55 MB), y el código remoto (`modeling_neuralops_bert.py`, cargado con `trust_remote_code=True`) inicializa los pesos base congelados desde `bert-base-uncased` y aplica los pesos destilados sobre la marcha.

El entrenamiento usó el protocolo *NeuralOps Cached Representation Distillation*, que cachea offline las representaciones del profesor para evitar su residencia en VRAM. Se ejecutó en una RTX 3090 (24 GB) durante 48,2 s y 90 pasos de optimización, en dos fases: alineación de subespacios ocultos y luego KL sobre logits más entropía cruzada de la tarea. Datos de entrenamiento: la tarea SST-2 del benchmark GLUE, con un pico de VRAM de 13.512 MB y throughput de 15.287,6 tokens/s.

## Capacidades

- Clasificación de sentimiento binario (positivo/negativo) en inglés sobre pares texto-etiqueta de tipo SST-2.
- Inferencia con `AutoModelForSequenceClassification` de Hugging Face (con `trust_remote_code=True`) o mediante la API `load_pretrained_bert` de NeuralOps.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni comportamiento de agente.
- Un solo idioma declarado (inglés); sin capacidades multilingües.
- Capacidad especial: su único propósito es servir de banco de pruebas para atención subcuadrática y destilación.

## Casos de uso

- Evaluación de mecanismos de atención subcuadrática: usar el checkpoint para comparar el coste y la precisión de `decay_linear_attention` frente a la atención softmax estándar en BERT-Base sobre SST-2.
- Investigación en destilación de representaciones: estudiar cómo la destilación en dos fases (alineación de subespacios + KL/CE) recupera 15,6 puntos de precisión sobre un estudiante mal inicializado.
- Análisis de análisis de sentimiento en inglés para conjuntos de texto congelados: el modelo clasifica frases cortas de reseñas como positivas o negativas con una precisión de 68,58 % en validación SST-2.
- Prototipado en entornos con poca memoria: al pesarse solo ~55 MB en FP16, puede cargarse sobre una GPU consumer pequeña siempre que se disponga de los pesos base `bert-base-uncased`.
- Benchmark de eficiencia de atención: medir latencia y consumo de memoria frente a `bert-base-uncased` en secuencias de distinta longitud para estudiar el escalado O(N) frente a O(N²).
- Prueba de integración con la librería NeuralOps: validar el flujo `load_pretrained_bert(attention_type="decay_linear_attention", ...)` en pipelines propios antes de entrenar variantes adicionales.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo post-KD |
|---|---:|---:|---:|
| Precision GLUE SST-2 | 91,63 % | 52,98 % | 68,58 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,6326 |
| Delta de precision | — | — | +15,60 pp |

Deltas de destilación reportados: +15,60 % de precisión al pasar del estudiante pre-KD al post-KD. No se reportan otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada en inferencia: ~13,5 GB pico durante el entrenamiento en RTX 3090 (24 GB); la inferencia del modelo base BERT (110M en FP16) ocupa del orden de 0,5-1 GB incluyendo activaciones.
- GPUs recomendadas: cualquier GPU con soporte FP16 y suficiente VRAM; el autor reportó RTX 3090, y por tamaño del checkpoint cabría en GPUs consumer de 4-8 GB.
- Opciones de despliegue: Hugging Face `transformers` (con `trust_remote_code=True`) y la API de `neuralops.hub`; no se documentan exportaciones a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: 15.287,6 tokens/s y 48,2 s de entrenamiento reportados en RTX 3090; no hay datos de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 acc | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-decay-linear-attention-sst2` | 110M (base) | no disponible | 68,58 % (val) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` | 110M | 512 tokens | 91,63 % (val, profesor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 tokens | ~91-92 % | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110M | 512 tokens | ~92-93 % | Apache 2.0 | Hugging Face |

Datos de los modelos comparables tomados de referencias públicas habituales; los valores exactos no estaban presentes en la información proporcionada, salvo el del profesor (91,63 %) y el del modelo (68,58 %), que sí proceden de la model card.

## Limitaciones y advertencias

- Rendimiento muy inferior (68,58 % vs. 91,63 % de SST-2) que lo hace poco útil en un escenario de clasificación de sentimiento real.
- Riesgo de alucinación no aplica como tal, pero sí de predicciones erróneas por el desajuste introducido por la atención subcuadrática.
- Solo entrenado en inglés y sobre una tarea binaria concreta (SST-2); no hay garantías de generalización a otros dominios o idiomas.
- Capacidad de contexto no documentada explícitamente (se hereda del base BERT de 512 tokens).
- Requiere `trust_remote_code=True` y descarga de los pesos base de `bert-base-uncased`, además de las dependencias de NeuralOps.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del mecanismo de atención subcuadrática en producción.
- El repositorio solo contiene pesos parciales (~55 MB); sin el código remoto y el base de BERT no es autocontenido.
- Estado del proyecto: 40 descargas, 0 me gusta y una evaluación muy limitada; conviene considerarlo una prueba de concepto antes que un modelo listo para desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-decay-linear-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT en GitHub: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
