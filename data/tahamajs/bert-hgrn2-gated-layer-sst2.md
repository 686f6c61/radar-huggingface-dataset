# tahamajs/bert-hgrn2-gated-layer-sst2

## Resumen

`tahamajs/bert-hgrn2-gated-layer-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 millones de parámetros) en el que los bloques de atención softmax cuadrática de las 12 capas del transformer han sido sustituidos por el mecanismo `hgrn2_gated_layer`, una capa recurrente con compuertas de la librería NeuralOps. El objetivo es reducir la complejidad operativa de O(N²) a O(N) o O(N log N) manteniendo la precisión de la tarea SST-2 del benchmark GLUE.

El modelo se ha destilado con el protocolo *Cached Representation Distillation* de NeuralOps, que alinea representaciones del profesor `bert-base-uncased` en modo offline (sin asignar VRAM al profesor durante el entrenamiento). El resultado reportado es un 91,28 % de accuracy en la partición de validación de SST-2 (872 muestras), frente al 91,63 % del profesor original, con una entropía cruzada de validación de 0,2281.

Su relevancia práctica es doble: por un lado, sirve como prueba de concepto reproducible de sustitución modular de atención en BERT con licencia MIT; por otro, el repositorio almacena únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), lo que reduce drásticamente el coste de distribución frente a un checkpoint completo de BERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención sustituida por `hgrn2_gated_layer` (recurrente con compuertas, complejidad subcuadrática O(N) / O(N log N)) |
| Parametros totales | 110 M (arquitectura base BERT-base); el repositorio solo serializa los pesos de atención y la cabeza de clasificación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_weights.safetensors`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors en FP16, solo atención y cabeza (~55 MB); requiere código remoto (`trust_remote_code=True`) y los pesos congelados de `bert-base-uncased` |
| Libreria | `neuralops` (con compatibilidad declarada con `transformers` vía `AutoModelForSequenceClassification`) |
| Pipeline | `text-classification` |
| Tamano del repo | 0,6 GB |
| Modelo base | `google-bert/bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza en las 12 capas el bloque de multi-head attention cuadrática por `hgrn2_gated_layer`, un mecanismo de tipo *gated linear recurrence* (familia HGRN2) que modela dependencias secuenciales con coste lineal o cuasi-lineal en la longitud de secuencia. El resto del esqueleto BERT (embeddings, feed-forward, normalizaciones) se mantiene congelado y se inicializa automáticamente desde el checkpoint original mediante el shim `modeling_neuralops_bert.py`.

El entrenamiento emplea el protocolo *NeuralOps Cached Representation Distillation* en dos etapas: primero una alineación de subespacio de estados ocultos y después una combinación de KL sobre logits y entropía cruzada de la tarea. La destilación se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB, con 12 pasos de optimización, una duración total de 74,9 s y un throughput efectivo de 1312,6 tokens/s, alcanzando un pico de VRAM de 12 628 MB. El dataset de evaluación y ajuste es SST-2 dentro de GLUE. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del corpus ni si hubo fases adicionales de RLHF o DPO (no aplicables a una tarea de clasificación, pero no se indica explícitamente).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Inferencia sobre secuencias de texto cortas y medias propias de reseñas y frases de opinión.
- Ejecución mediante `transformers` (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y mediante la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert` o `load_surgeried_model`.
- Carga modular: reconstruye la base BERT congelada y aplica los pesos destilados de atención y la cabeza de clasificación.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Soporte multilingüe limitado al inglés, heredado del tokenizador y del vocabulario de `bert-base-uncased`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica en positivo/negativo reseñas en inglés con una precisión reportada del 91,28 % en SST-2, suficiente para agregar opiniones por producto o categoría en pipelines de analítica.
- Monitorización de redes sociales y menciones de marca: al ser un clasificador ligero (~55 MB de pesos de atención más la base congelada), puede desplegarse en CPU o en GPU de gama media para puntuar flujos continuos de textos cortos en inglés.
- Filtrado previo en pipelines de atención al cliente: clasificar tickets o mensajes entrantes como queja o comentario positivo antes de enrutarlos a un sistema de agentes o a un modelo generativo de mayor coste.
- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para comparar `hgrn2_gated_layer` frente a atención softmax estándar en una tarea GLUE concreta, con métricas de accuracy y entropía cruzada publicadas.
- Destilación y ajuste eficiente en hardware de consumo: el protocolo de destilación con representaciones cacheadas permite reproducir el entrenamiento en una RTX 3090 con 12,6 GB de pico de VRAM, útil como plantilla para experimentos de sustitución de atención en otros modelos BERT.
- Clasificación por lotes en entornos con restricciones de almacenamiento: al publicar solo los pesos de atención en FP16, el repositorio es adecuado para distribución en clústeres donde la base BERT ya está cacheada y solo se necesita el delta destilado.
- Evaluación comparativa de mecanismos de atención: integrado en la *Attention Zoo* de NeuralOps, permite lanzar benchmarks sistemáticos de distintas capas de atención sobre el mismo esqueleto BERT y el mismo protocolo de destilación.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`hgrn2_gated_layer`) | Modelo destilado |
|---|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 91,06 % | 91,28 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2281 |
| Delta de accuracy | — | — | +0,23 % frente al estudiante pre-KD |

Telemetría de entrenamiento reportada:

| Metrica | Valor |
|---|---|
| Hardware | NVIDIA GeForce RTX 3090 24 GB (Ampere, Tensor Cores) |
| Duracion del entrenamiento | 74,9 s |
| Pasos de optimizacion | 12 (etapa 1: alineacion de subespacio; etapa 2: KL sobre logits + CE de tarea) |
| Throughput efectivo | 1312,6 tokens/s |
| Pico de VRAM | 12 628 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ronda los 440 MB de pesos (110 M de parámetros); en FP16, aproximadamente 220 MB. A ello se suman activaciones y el tokenizador, por lo que la inferencia en FP16 cabe holgadamente en menos de 1 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en FP16; el entrenamiento de destilación reportado se ejecutó en una RTX 3090 de 24 GB con un pico de 12 628 MB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 o incluso GPUs integradas con soporte CUDA; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no se publican cifras de inferencia; el único dato de throughput es de entrenamiento (1312,6 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-hgrn2-gated-layer-sst2` | 110 M (base BERT) | No disponible (heredado de BERT-base, ~512) | 91,28 % (validacion) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor, ajustado a SST-2) | 110 M | 512 | 91,63 % (validacion) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92,7 % (referencia pública de la comunidad) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91,3 % (referencia pública de la comunidad) | Apache 2.0 | Hugging Face, `transformers` estándar |

Nota: las cifras de los modelos de la comunidad son referencias ampliamente publicadas y pueden variar según la partición de evaluación; la del modelo de este análisis procede de la model card. La ventaja diferencial de `bert-hgrn2-gated-layer-sst2` no es la precisión bruta, sino la atención subcuadrática y el formato modular de pesos (~55 MB de delta sobre la base congelada).

## Limitaciones y advertencias

- Solo cubre clasificación binaria de sentimiento en inglés; no es un modelo generativo ni multilingüe.
- La precisión reportada (91,28 %) es inferior a la del profesor `bert-base-uncased` ajustado a SST-2 (91,63 %) y a referencias públicas de la comunidad en la misma tarea; la ganancia está en eficiencia computacional, no en exactitud.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código del autor del repositorio; conviene revisar `modeling_neuralops_bert.py` antes de desplegarlo en producción.
- El repositorio no contiene los pesos completos de BERT: la carga depende de descargar `bert-base-uncased` desde Hugging Face, por lo que no es autocontenido en entornos sin acceso a la red o con espejos restringidos.
- El entrenamiento se realizó en solo 12 pasos de optimización; no se documentan estudios de estabilidad, robustez frente a entradas adversariales ni evaluación fuera de SST-2.
- No se han publicado análisis de sesgos, tasas de alucinación (no aplica a clasificación, pero sí posibles errores de etiquetado) ni comportamiento en dominios distintos de reseñas.
- La licencia MIT permite uso comercial, pero la base `bert-base-uncased` mantiene su propia licencia Apache 2.0, que debe respetarse al redistribuir el modelo completo.
- No se documenta soporte para cuantización (GGUF, int8, int4) ni para motores de inferencia de alto rendimiento como vLLM o TGI; el despliegue en producción exigiría trabajo adicional de integración.
- El tamaño del repo (0,6 GB) y las fechas de creación/actualización (noviembre y diciembre de 2026) sugieren un proyecto de investigación reciente con poca validación externa; el número de descargas (52) y likes (0) indica adopción muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-hgrn2-gated-layer-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com
- Repositorio relacionado citado en la model card: https://huggingface.co/Hooshaai/bert-hgrn2-gated-layer-sst2
