# tahamajs/bert-gqa-attention-sst2

## Resumen

`tahamajs/bert-gqa-attention-sst2` es un checkpoint de BERT-Base (110M parámetros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por un mecanismo de atención denominado `gqa_attention`, perteneciente a su librería NeuralOps. El modelo se ha afinado y destilado específicamente para la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento en inglés), alcanzando un 91,40 % de accuracy en el split de validación, apenas 0,23 puntos por debajo del profesor original `bert-base-uncased` (91,63 %).

La relevancia del checkpoint es doble. Por un lado, demuestra empíricamente que es posible reemplazar la atención cuadrática por una variante subcuadrática (complejidad efectiva O(N) u O(N log N)) manteniendo la calidad en una tarea de clasificación estándar. Por otro, introduce un formato de serialización modular: el repositorio solo contiene los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), mientras que los pesos base congelados se reconstruyen desde `bert-base-uncased` en tiempo de carga mediante código remoto.

El modelo está pensado para investigadores que evalúan mecanismos de atención alternativos y para desarrolladores que quieran experimentar con eficiencia subcuadrática sin reentrenar desde cero. Su licencia MIT y su tamaño reducido lo hacen adecuado para prototipado rápido en GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención `gqa_attention` subcuadrática (sustituye MHA en las 12 capas) |
| Parámetros totales | 110M (base BERT-Base congelado + pesos de atención destilados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-Base estándar: 512 tokens) |
| Tipos de cuantización | FP16 en los pesos de atención; el resto no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) + base BERT congelado |
| Tarea | Clasificación de secuencias (sentimiento binario) |
| Librería | `neuralops` (con soporte vía `transformers` con `trust_remote_code=True`) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluación | GLUE SST-2 |
| Tamaño del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza en las 12 capas la atención multi-cabeza estándar (O(N²)) por `gqa_attention`, un mecanismo de atención con complejidad efectiva subcuadrática (O(N) u O(N log N) según el autor). La arquitectura resultante mantiene el resto del encoder BERT intacto y congela los pesos base, entrenando únicamente los parámetros de atención y la cabeza de clasificación.

El entrenamiento emplea el protocolo "NeuralOps Cached Representation Distillation", con dos etapas: primero una alineación de subespacio oculto y después una combinación de KL sobre logits y entropía cruzada de la tarea. La destilación se ejecutó en una NVIDIA RTX 3090 (24 GB) con caché offline de representaciones del profesor, evitando asignar VRAM al modelo profesor durante el proceso. Los datos de entrenamiento corresponden a SST-2 (GLUE), con 206 pasos de optimización, 48,2 segundos de duración y un throughput de 35.013,4 tokens/s. El pico de VRAM fue de 23.021 MB. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, tarea SST-2.
- Inferencia con contexto de hasta 512 tokens (límite estándar de BERT-Base).
- Atención subcuadrática que reduce el coste computacional frente a MHA en secuencias largas.
- Carga modular: solo se descargan los pesos de atención (~55 MB) y se reconstruye el modelo completo con el base congelado.
- Compatible con `transformers` (`AutoModelForSequenceClassification`) usando `trust_remote_code=True`.
- Compatible con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto libre.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica textos cortos en inglés con un 91,40 % de accuracy en SST-2, adecuado para pipelines de moderación o análisis de opinión a escala.
- Investigación en mecanismos de atención eficientes: sirve como checkpoint de referencia para comparar `gqa_attention` frente a MHA en una tarea GLUE estándar con métricas reproducibles.
- Prototipado en GPU de consumo: con solo ~55 MB de pesos de atención y una base BERT de 110M, se puede cargar en tarjetas con 8 GB o menos para experimentación rápida.
- Destilación y fine-tuning con recursos limitados: el protocolo de destilación con caché offline permite reproducir el entrenamiento en una sola RTX 3090 en menos de un minuto.
- Benchmarking de serialización modular: útil para evaluar el enfoque de pesos "attention-only" frente a checkpoints completos en términos de tamaño, velocidad de carga y fidelidad.
- Educación y docencia: ejemplo práctico de sustitución de atención cuadrática por subcuadrática en un modelo conocido, con código de carga en una línea.

## Benchmarks y rendimiento

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| GLUE SST-2 accuracy | 91,63 % | 91,63 % | 91,40 % | -0,23 % |
| Validation cross-entropy | 0,2428 | No calibrado | 0,2868 | Convergido |

Telemetría de entrenamiento (RTX 3090, 24 GB):

| Métrica | Valor |
|---|---|
| Duración del entrenamiento | 48,2 s |
| Pasos de optimización | 206 |
| Throughput | 35.013,4 tokens/s |
| Pico de VRAM | 23.021 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 2 GB en FP16 para el modelo completo (110M parámetros), más el overhead de activaciones; el checkpoint de atención solo ocupa ~55 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor validó el entrenamiento en una RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida para inferencia en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible para inferencia; el throughput de entrenamiento reportado es de 35.013,4 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-gqa-attention-sst2` | 110M | 512 (estándar BERT) | 91,40 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 110M | 512 | 91,63 % (profesor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |
| `roberta-base` (fine-tuned SST-2) | 125M | 512 | ~94-95 % (referencia habitual) | MIT | Hugging Face |

Nota: los valores de DistilBERT y RoBERTa son referencias habituales de la literatura y no proceden de la información proporcionada; se incluyen solo como orientación comparativa. El dato verificable en esta ficha es el 91,40 % del modelo destilado y el 91,63 % del profesor.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha evaluado en otros idiomas.
- Tarea limitada a clasificación binaria de sentimiento (SST-2); no genera texto ni soporta instrucciones.
- Contexto máximo de 512 tokens, heredado de BERT-Base.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero puede producir etiquetas erróneas en dominios distintos de reseñas de cine.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del autor; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en producción.
- Dependencia de la librería `neuralops`, que puede no estar mantenida a largo plazo.
- El checkpoint solo contiene pesos de atención; si el base `bert-base-uncased` cambia o no está disponible, la carga falla.
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.
- Sin datos publicados sobre sesgos demográficos o de dominio; se recomienda evaluar antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-gqa-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
