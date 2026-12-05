# tahamajs/bert-factorised-matrix-state-sst2

## Resumen

`tahamajs/bert-factorised-matrix-state-sst2` es un checkpoint de clasificación de sentimiento construido sobre `bert-base-uncased` en el que las doce capas de atención softmax cuadrática del transformer original han sido sustituidas por el mecanismo `factorised_matrix_state` de la librería NeuralOps. El autor, Taha Majlesi, publica este modelo como parte de un "Attention Zoo" que compara mecanismos de atención subcuadráticos sobre la suite GLUE, en este caso la tarea SST-2 (análisis de sentimiento binario en inglés). La propuesta no es un modelo fundacional nuevo, sino una demostración empírica de que es posible destilar atención subcuadrática sobre una base BERT congelada manteniendo una precisión razonable.

El interés técnico reside en el protocolo de destilación: se parte de un estudiante con atención `factorised_matrix_state` sin calibrar (52,87 % de accuracy), se alinea su representación oculta con la del profesor `bert-base-uncased` (91,63 %) y se ajusta con KL sobre logits más entropía cruzada de la tarea, alcanzando un 79,82 % en el split de validación de SST-2. Todo el proceso se ejecutó en una única RTX 3090 en 49 segundos y 118 pasos de optimización.

El repositorio pesa solo 0,5 GB porque únicamente serializa los pesos de atención y la cabeza de clasificación en FP16 (~55 MB); los pesos base congelados de BERT se reconstruyen en tiempo de carga desde `bert-base-uncased` mediante código remoto. Es, por tanto, un artefacto de investigación útil para estudiar atención eficiente y destilación, no un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `factorised_matrix_state` (subcuadrática) en las 12 capas |
| Parametros totales | ~110 M (base BERT) + pesos de atención destilados |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | pesos de atención en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) + código remoto (`modeling_neuralops_bert.py`) |
| Complejidad de atención | O(N) u O(N log N) según la model card, frente a O(N²) de MHA estándar |
| Librería | `neuralops` (con soporte vía `transformers` con `trust_remote_code=True`) |
| Tarea | Clasificación de texto (sentimiento binario, SST-2) |
| Modelo base | `google-bert/bert-base-uncased` |

## Arquitectura y entrenamiento

La arquitectura parte de `bert-base-uncased` (12 capas, 110 M de parámetros, encoder bidireccional). La modificación consiste en reemplazar el bloque de self-attention multi-cabeza estándar por el mecanismo `factorised_matrix_state`, que según la model card reduce la complejidad operativa efectiva de O(N²) a O(N) u O(N log N). El resto de la red (embeddings, feed-forward, normalizaciones) permanece congelado y se carga desde el checkpoint original de BERT en el momento de la inferencia.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": primero se alinea el subespacio oculto del estudiante con el del profesor mediante caché offline de representaciones (sin asignar VRAM al profesor durante el paso de optimización), y después se ajusta con una combinación de divergencia KL sobre logits y entropía cruzada sobre las etiquetas de SST-2. El proceso completo consta de 118 pasos, se ejecutó en una RTX 3090 (24 GB) con un pico de 13.512 MB de VRAM, una duración de 49 segundos y un throughput de 19.739,7 tokens/s. No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos de tipo reseña.
- Inferencia con atención subcuadrática, lo que en teoría permite secuencias más largas con coste menor que MHA, aunque la longitud de contexto efectiva no se especifica.
- Carga modular: los pesos de atención se aplican sobre `bert-base-uncased` reconstruido en tiempo de ejecución.
- Integración con `transformers` mediante `AutoModelForSequenceClassification` y `trust_remote_code=True`.
- API de alto nivel vía `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Investigación en atención eficiente: sirve como punto de comparación reproducible entre atención softmax cuadrática y `factorised_matrix_state` sobre una tarea estándar (SST-2), con métricas y telemetría de entrenamiento publicadas.
- Reproducción de experimentos de destilación: el protocolo de caché offline de representaciones permite replicar el pipeline en una sola GPU de consumo (RTX 3090), útil para docencia o validación de métodos de KD.
- Análisis de sentimiento en prototipos: para clasificar reseñas cortas en inglés en entornos de experimentación donde un 79,82 % de accuracy sea aceptable y no se requiera robustez de producción.
- Benchmark de latencia y memoria: al reducir el coste de atención, puede emplearse para medir el impacto real de la atención subcuadrática en throughput y VRAM frente a BERT-base en la misma GPU.
- Base para fine-tuning posterior: al ser un checkpoint modular, se puede partir de él para adaptar la cabeza de clasificación a otras tareas de GLUE (aunque solo SST-2 está validado).
- Estudio de degradación por destilación: la diferencia de 11,81 puntos frente al profesor (91,63 % vs 79,82 %) es un caso concreto para analizar qué se pierde al sustituir atención y destilar con pocos pasos.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias), según la model card:

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado |
|---|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 52,87 % | 79,82 % |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,4853 |
| Delta de accuracy | — | — | +26,95 % |

Telemetría de entrenamiento (RTX 3090, clúster Sharif HPC): 49,0 s de duración, 118 pasos, 19.739,7 tokens/s, pico de 13.512 MB de VRAM. No se publican resultados en MMLU, HumanEval, GSM8K ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint descargable ocupa ~55 MB en FP16, pero al cargarse se reconstruye BERT-base completo (~110 M de parámetros), por lo que el consumo real ronda los 400-500 MB en FP16 más overhead de activaciones; no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en FP16; el entrenamiento documentado usó una RTX 3090 (24 GB) con pico de 13,5 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 3090 o superiores; también en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de `neuralops`, y potencialmente `vLLM`, `TGI` o `llama.cpp` si se exporta a los formatos correspondientes (no documentado). Requiere instalar la librería NeuralOps y el código remoto del repo.
- Latencia y throughput: el throughput de entrenamiento fue de 19.739,7 tokens/s en RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-factorised-matrix-state-sst2` | ~110 M | no disponible | 79,82 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 110 M | 512 | ~91-93 % (referencia típica) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia típica) | Apache 2.0 | Hugging Face |
| `roberta-base` fine-tuned SST-2 | 125 M | 512 | ~94-95 % (referencia típica) | MIT | Hugging Face |

La comparativa muestra que el modelo destilado queda por debajo de los clasificadores SST-2 estándar en accuracy, a cambio de una atención de complejidad subcuadrática y un footprint de pesos muy reducido. Los valores de referencia de los otros modelos son aproximados y no provienen de la model card; conviene verificarlos en sus respectivas fichas.

## Limitaciones y advertencias

- Accuracy de 79,82 % en SST-2, muy por debajo del profesor (91,63 %); no apto para producción sin validación adicional.
- Solo validado en una tarea (SST-2) y un idioma (inglés); no hay evidencia de generalización a otras tareas de GLUE ni a otros dominios.
- Requiere `trust_remote_code=True` y la librería NeuralOps; el código remoto se ejecuta en local, lo que implica un riesgo de seguridad si no se audita.
- La longitud de contexto efectiva no está documentada; aunque la atención sea subcuadrática, el límite práctico puede seguir siendo el de BERT-base.
- Riesgo de alucinación y sesgos: al ser un clasificador binario, no genera texto libre, pero hereda los sesgos del corpus SST-2 (reseñas de películas) y de `bert-base-uncased`.
- Licencia MIT permite uso comercial, pero la procedencia de los datos de entrenamiento (GLUE/SST-2) y del modelo base debe revisarse por separado.
- El checkpoint no incluye los pesos base completos; depende de la disponibilidad de `bert-base-uncased` en el Hub para funcionar.
- No hay resultados en benchmarks más allá de SST-2; la afirmación de complejidad O(N) u O(N log N) no se acompaña de mediciones de escalado publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-factorised-matrix-state-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Dataset SST-2: https://huggingface.co/datasets/sst2
