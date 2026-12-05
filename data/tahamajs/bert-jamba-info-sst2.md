# tahamajs/bert-jamba-info-sst2

## Resumen

`tahamajs/bert-jamba-info-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased` en el que las doce capas de atención softmax cuadrática originales se han sustituido por el mecanismo `jamba_info` de la librería NeuralOps, de complejidad subcuadrática (O(N) u O(N log N)). Lo publica Taha Majlesi (usuario `tahamajs`) como parte de su "Subquadratic Attention Zoo", un conjunto de variantes de BERT con mecanismos de atención alternativos evaluados sobre GLUE. El modelo se destila desde el BERT base original mediante el protocolo Cached Representation Distillation de NeuralOps y se evalúa en la tarea SST-2 (análisis de sentimiento binario).

El interés del checkpoint es fundamentalmente experimental: sirve para medir cuánto rendimiento se pierde al reemplazar la atención cuadrática por una alternativa lineal en un transformer pequeño y bien conocido. No es un modelo generativo ni un modelo de propósito general; es un clasificador de secuencias de 110 M de parámetros (hereda el tamaño de BERT-base) con una ventana de contexto de 512 tokens, entrenado y evaluado únicamente en inglés.

La relevancia práctica es limitada fuera de la investigación sobre eficiencia de atención: el propio autor reporta una accuracy de 76,83 % en SST-2 frente al 91,63 % del profesor BERT-base, es decir, una brecha de casi 15 puntos que refleja lo agresivo de la sustitución del mecanismo de atención. El repositorio ocupa 0,1 GB porque solo contiene los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención `jamba_info` subcuadrática (O(N) u O(N log N)) en las 12 capas |
| Parametros totales | 110 M (heredados de bert-base-uncased); el repo solo almacena ~55 MB de pesos de atención y cabeza de clasificación |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT-base; no confirmado explícitamente en la model card) |
| Tipos de cuantizacion | FP16 en los pesos publicados (`attention_weights.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, solo atención y cabeza de clasificación); requiere `trust_remote_code=True` y descarga los pesos base de `bert-base-uncased` en tiempo de carga |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`: un transformer encoder de 12 capas, 768 dimensiones ocultas y 110 M de parámetros. La modificación consiste en reemplazar el bloque de multi-head attention softmax por el mecanismo `jamba_info` implementado en NeuralOps, que promete complejidad operativa subcuadrática. El resto de la topología (embeddings, feed-forward, normalización, tokenizer WordPiece) se mantiene congelado y se inicializa desde el checkpoint original de Google al cargar el modelo mediante el shim `modeling_neuralops_bert.py`.

El entrenamiento usa el protocolo Cached Representation Distillation de NeuralOps en dos etapas: primero una alineación de subespacio oculto y después una combinación de KL sobre logits más entropía cruzada de la tarea. El profesor es el BERT-base original, y el autor reporta cero VRAM adicional para el profesor gracias al cacheado offline de representaciones. La ejecución física se realizó en una NVIDIA GeForce RTX 3090 de 24 GB, con 130 pasos de optimización, 51,9 segundos de duración y un throughput efectivo de 20.511 tokens/s, alcanzando un pico de 14.796 MB de VRAM. El dataset de evaluación es el split de validación de SST-2 (872 ejemplos binarios) dentro de GLUE.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, con una única etiqueta de salida.
- Clasificación de secuencias cortas dentro del benchmark GLUE SST-2; no se documenta soporte para otras tareas GLUE.
- Inferencia estándar vía `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`.
- Carga modular mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- No soporta generación de texto, tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No tiene capacidades multimodales (visión, audio) ni multilingües más allá del inglés.
- No se documenta soporte de agentes ni de razonamiento encadenado.

## Casos de uso

- Investigación sobre eficiencia de atención: permite comparar empíricamente el coste en accuracy de sustituir atención cuadrática por `jamba_info` en un encoder estándar, sirviendo como punto de referencia reproducible en experimentos de atención subcuadrática.
- Análisis de sentimiento en textos cortos en inglés: clasificación de reseñas, tuits o comentarios de hasta 512 tokens, aunque con una accuracy de 76,83 % que limita su uso en producción frente a BERT-base.
- Destilación y experimentos de knowledge distillation: el checkpoint y el protocolo Cached Representation Distillation sirven como ejemplo de referencia para reproducir experimentos de destilación con presupuesto de VRAM reducido (14,8 GB pico en una RTX 3090).
- Benchmarking de mecanismos de atención alternativos: útil como baseline dentro del "Subquadratic Attention Zoo" para comparar `jamba_info` con otros mecanismos del mismo repositorio.
- Pruebas de integración de la librería NeuralOps: sirve para validar el flujo de carga modular (`load_pretrained_bert`, `load_surgeried_model`) y el shim de código remoto en pipelines propios.
- Docencia y prototipado: ejemplo compacto (~55 MB de pesos descargables) para ilustrar cómo se parchea un BERT con atención alternativa sin re-subir los 450 MB del modelo base.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 ejemplos binarios), según la model card:

| Metrica | Profesor (bert-base-uncased) | Estudiante pre-KD (jamba_info) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 51,38 % | 76,83 % | +25,46 % (respecto al pre-KD) |
| Cross-entropy de validación | 0,2428 | no calibrada | 0,5337 | — |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo completo en FP16 ronda los 220 MB, y en FP32 unos 440 MB, más el overhead de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor usó una RTX 3090 (24 GB) para el entrenamiento, pero la inferencia cabe holgadamente en GPUs de 4-8 GB.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: Transformers con `trust_remote_code=True`; la API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un clasificador con código remoto, esos motores no son aplicables directamente.
- Latencia y throughput: no se publican cifras de inferencia; el autor reporta 20.511 tokens/s y 51,9 s de entrenamiento en una RTX 3090, datos de entrenamiento, no de serving.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-jamba-info-sst2` | 110 M | 512 | 76,83 % | MIT | Hugging Face (repo 0,1 GB) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| BERT-base fine-tuneado en SST-2 (referencia GLUE) | 110 M | 512 | ~93 % (referencia habitual en GLUE) | Apache 2.0 | Hugging Face |
| DistilBERT-base fine-tuneado en SST-2 | 66 M | 512 | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |

Las cifras de referencia de BERT-base y DistilBERT en SST-2 son aproximadas y provienen de resultados públicos habituales de GLUE, no de la model card; se incluyen solo como orientación. La comparativa relevante es con el profesor: el checkpoint destilado pierde unos 15 puntos de accuracy en SST-2.

## Limitaciones y advertencias

- Brecha de accuracy considerable: 76,83 % frente al 91,63 % del BERT-base original; no es adecuado para producción sin una evaluación adicional en el dominio objetivo.
- Ámbito muy restringido: solo se ha entrenado y evaluado en SST-2 (clasificación binaria de sentimiento en inglés); no hay evidencia de generalización a otras tareas o dominios.
- Solo inglés: no soporta castellano ni otros idiomas.
- Requiere `trust_remote_code=True`: la carga ejecuta código remoto (`modeling_neuralops_bert.py`), lo que implica un riesgo de seguridad y de reproducibilidad que conviene auditar antes de usar en producción.
- Dependencia de la librería NeuralOps: la API de carga modular requiere instalar `neuralops`, y el repositorio solo contiene los pesos de atención (~55 MB), no el modelo completo; sin acceso a `bert-base-uncased` la carga falla.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de calibración: la cross-entropy de validación (0,5337) es más del doble que la del profesor (0,2428), lo que sugiere probabilidades mal calibradas.
- Sesgos: no se documenta ningún análisis de sesgos; al heredar el tokenizer y los embeddings de `bert-base-uncased`, arrastra los sesgos del corpus original (inglés, principalmente web).
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0 y la librería NeuralOps tiene su propia licencia (MIT según el badge); conviene verificar la compatibilidad en despliegues comerciales.
- Madurez: el repositorio tiene 146 descargas y 2 likes; es un artefacto de investigación, no un modelo mantenido para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-jamba-info-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
