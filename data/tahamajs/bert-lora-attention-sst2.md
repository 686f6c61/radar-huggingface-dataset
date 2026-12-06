# tahamajs/bert-lora-attention-sst2

## Resumen

`tahamajs/bert-lora-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés construido sobre `bert-base-uncased` (110 M de parámetros) en el que se han sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por un mecanismo denominado `lora_attention`, perteneciente a la librería NeuralOps del mismo autor (Taha Majlesi). El objetivo declarado es demostrar que una atención subcuadrática de complejidad efectiva O(N) u O(N log N) puede igualar o superar a la atención estándar O(N²) en una tarea de clasificación de secuencias, manteniendo la calidad tras un proceso de destilación de conocimiento.

El modelo se ha afinado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento), alcanzando un 92,78 % de accuracy en el split de validación (872 muestras) frente al 91,63 % del profesor `bert-base-uncased`, una mejora de +1,15 puntos. La destilación se realizó con el protocolo *Cached Representation Distillation* de NeuralOps, que evita mantener el profesor en VRAM durante el entrenamiento mediante alineamiento offline de representaciones.

Es relevante porque propone una vía de serialización modular: el repositorio solo publica los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), y el código remoto reconstruye el BERT base congelado desde `bert-base-uncased` en tiempo de carga. Es un experimento de investigación acotado (una sola tarea, un solo idioma, sin benchmarks de eficiencia publicados), no un modelo listo para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención `lora_attention` subcuadrática (sustituye MHA softmax en las 12 capas) |
| Parámetros totales | ~110 M (BERT-base); pesos publicados: solo atención + cabeza de clasificación (~55 MB en FP16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hereda la de `bert-base-uncased`, 512 tokens, no confirmado en la model card) |
| Tipos de cuantización | No disponible; pesos publicados en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza el mecanismo de atención multi-cabeza estándar por `lora_attention`, un módulo de la Attention Zoo de NeuralOps. La model card afirma complejidad operativa efectiva O(N) u O(N log N) frente a O(N²) de la MHA clásica, aunque no se aportan mediciones de latencia, memoria o throughput que lo respalden. El resto de la arquitectura (embeddings, feed-forward, normalización, 12 capas, 768 dimensiones ocultas) se mantiene congelado y se inicializa desde el checkpoint original de BERT.

El entrenamiento sigue el protocolo *NeuralOps Cached Representation Distillation* en dos etapas: primero alineamiento de subespacio oculto (*subspace hidden alignment*) y después destilación por KL sobre logits combinada con entropía cruzada de la tarea. Se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) durante 49,4 s, con 237 pasos de optimización, throughput de 39.339,6 tokens/s y un pico de VRAM de 7.873 MB. El dataset es la tarea SST-2 de GLUE; no se detalla el número exacto de tokens de entrenamiento ni la composición completa del corpus más allá de SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, con salida de logits de dos clases.
- Clasificación de secuencias cortas y medias de texto en inglés (heredado de BERT-base).
- Inferencia con `AutoModelForSequenceClassification` de Transformers mediante `trust_remote_code=True`.
- Carga modular a través de la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `load_surgeried_model`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es un modelo discriminativo de clasificación.
- Capacidad multilingüe: no, únicamente inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés con un 92,78 % de accuracy en SST-2, adecuado para pipelines de moderación o agregación de opiniones.
- Monitorización de reputación en redes sociales: clasificación por lotes de menciones y comentarios en inglés para detectar polaridad negativa y activar alertas.
- Filtrado previo en pipelines de atención al cliente: etiquetar tickets como positivos o negativos antes de derivarlos a un agente humano o a un modelo generativo mayor.
- Investigación sobre atención eficiente: servir como checkpoint de referencia para comparar `lora_attention` frente a atención softmax en tareas de clasificación y reproducir el protocolo de destilación de NeuralOps.
- Evaluación de destilación de conocimiento: usar el par profesor (`bert-base-uncased`) y estudiante (`lora_attention`) para medir el impacto del alineamiento de representaciones en tareas GLUE.
- Prototipado educativo de arquitecturas modulares: el formato de pesos de solo atención (~55 MB) facilita experimentar con la sustitución de mecanismos de atención sin descargar el modelo base completo.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`lora_attention`) | Modelo destilado |
|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,63 % | 92,78 % (+1,15 %) |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,2796 |

Telemetría de entrenamiento (RTX 3090, 24 GB): 49,4 s de duración, 237 pasos, 39.339,6 tokens/s, pico de VRAM 7.873 MB. No se han publicado benchmarks de eficiencia (latencia, memoria, throughput en inferencia) que confirmen la ventaja subcuadrática declarada, ni resultados en otras tareas GLUE distintas de SST-2.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa aproximadamente 220 MB (110 M parámetros × 2 bytes), más overhead de activaciones; en FP32, ~440 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre (GTX 1650, RTX 3060, RTX 4090, A100, H100); el entrenamiento reportado usó una RTX 3090.
- Cabe en GPU consumer: sí, en todas las GPU modernas con 2 GB o más.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requerido por el código remoto `modeling_neuralops_bert.py`), API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de clasificación BERT, la integración típica es vía Transformers o TorchServe.
- Latencia y throughput: no disponibles para inferencia; solo se reporta throughput de entrenamiento (39.339,6 tokens/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-lora-attention-sst2` | ~110 M (atención ~55 MB publicada) | no disponible (heredado ~512) | 92,78 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia pública) | Apache 2.0 | Hugging Face, estándar |
| `roberta-base` afinado en SST-2 | 125 M | 512 | ~94-95 % (referencia pública) | MIT | Hugging Face, estándar |

La comparación con DistilBERT y RoBERTa se basa en cifras públicas habituales de la tarea SST-2, no en mediciones reproducidas en este análisis; la model card solo aporta el dato del profesor BERT-base.

## Limitaciones y advertencias

- Entrenado únicamente en inglés y en una sola tarea (SST-2); no generaliza a otros idiomas ni a otras tareas de clasificación sin reentrenamiento.
- El resultado de 92,78 % corresponde al split de validación de SST-2 (872 muestras); no se reporta evaluación en el split de test ni en otros conjuntos, por lo que el riesgo de sobreajuste al benchmark es alto.
- No hay benchmarks de eficiencia publicados que verifiquen la complejidad subcuadrática declarada; la ventaja O(N) u O(N log N) es una afirmación de la model card sin medición independiente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en producción.
- Depende de la librería `neuralops`, poco extendida; la integración con el ecosistema estándar (vLLM, TGI, ONNX) no está documentada.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o fuera de dominio.
- Sesgos heredados de `bert-base-uncased` (corpus BookCorpus y Wikipedia en inglés) y del corpus SST-2 (reseñas de películas), que pueden no representar otros dominios.
- Licencia MIT permite uso comercial, pero al derivar de BERT-base conviene verificar las condiciones de Apache 2.0 del modelo base.
- Modelo con 97 descargas y 0 likes en el momento de la ficha: madurez y validación comunitaria muy limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-lora-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
