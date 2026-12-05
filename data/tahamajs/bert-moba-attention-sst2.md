# tahamajs/bert-moba-attention-sst2

## Resumen

`tahamajs/bert-moba-attention-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased` en el que las doce capas del transformer han sido modificadas para sustituir la atención softmax cuadrática estándar por el mecanismo `moba_attention` de la librería NeuralOps. El objetivo es demostrar que es posible mantener la precisión de un BERT-Base completo (110 M de parámetros) en la tarea GLUE SST-2 con una complejidad operativa subcuadrática, O(N) u O(N log N), en lugar de O(N²).

El modelo lo publica Taha Majlesi dentro del proyecto NeuralOps (attention zoo), un esfuerzo por ofrecer variantes de atención eficiente preentrenadas y destiladas sobre arquitecturas BERT clásicas. La relevancia práctica está en el formato de serialización: el repositorio solo contiene los pesos de atención y la cabeza de clasificación en FP16 (unos 55 MB), mientras que los pesos congelados del BERT base se reconstruyen en tiempo de carga desde `bert-base-uncased`. Esto reduce drásticamente el coste de almacenamiento y distribución.

La evaluación se ha realizado sobre la partición de validación de SST-2 (872 ejemplos binarios), obteniendo un 91,97 % de accuracy tras un proceso de destilación de conocimiento en dos etapas ejecutado en una única RTX 3090. Es un modelo de nicho, orientado a investigación sobre atención eficiente y a pipelines de clasificación de texto en inglés, no un modelo generativo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención `moba_attention` (subcuadrática) en las 12 capas |
| Parámetros totales | 110 M (BERT-Base); pesos específicos del repo: atención + cabeza de clasificación en FP16 (~55 MB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-Base estándar: 512 tokens; no confirmado en la model card) |
| Tipos de cuantización | FP16 en los pesos de atención publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16); requiere `trust_remote_code=True` y la librería `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 768 de dimensión oculta, 110 M de parámetros) y reemplaza el bloque de multi-head attention clásico por `moba_attention`, un mecanismo de atención subcuadrática que reduce la complejidad efectiva de O(N²) a O(N) u O(N log N). Los pesos del encoder base permanecen congelados; solo se entrenan y serializan los parámetros de atención y la cabeza de clasificación.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, con dos etapas: primero una alineación de representaciones ocultas en subespacio y después una combinación de KL sobre logits del profesor más entropía cruzada sobre la tarea. El profesor es el propio `bert-base-uncased` afinado, y sus representaciones se cachean offline, de modo que no ocupa VRAM durante la destilación. La ejecución completa se realizó en una NVIDIA RTX 3090 de 24 GB, con 150 pasos de optimización, 48,8 segundos de entrenamiento y un throughput efectivo de 25 176,1 tokens/s, alcanzando un pico de 23 021 MB de VRAM.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, entrenada específicamente en SST-2.
- Inferencia con la API estándar de Hugging Face (`AutoModelForSequenceClassification`) usando `trust_remote_code=True`.
- Carga modular mediante la API de NeuralOps (`load_pretrained_bert` o `load_surgeried_model`), que reconstruye el BERT base y aplica solo los pesos de atención destilados.
- Atención subcuadrática: el mecanismo `moba_attention` está pensado para secuencias largas, aunque el modelo no ha sido evaluado en longitudes superiores a las de SST-2.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No es un modelo generativo: no produce texto libre, solo logits de clasificación.
- Capacidad multilingüe limitada al inglés; no se documenta transferencia a otros idiomas.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica polaridad positiva/negativa en inglés con un 91,97 % de accuracy en SST-2, suficiente para monitorización de opiniones a escala en catálogos de e-commerce.
- Moderación de comentarios en foros y redes: como clasificador binario ligero, puede filtrar tono negativo en tiempo real con un coste de inferencia bajo gracias a los ~55 MB de pesos específicos.
- Investigación en atención eficiente: sirve como checkpoint de referencia para comparar `moba_attention` frente a atención softmax estándar en tareas de comprensión (GLUE) bajo idéntico backbone.
- Destilación de conocimiento sobre BERT: el repositorio documenta el protocolo de destilación con representaciones cacheadas, reutilizable como plantilla para destilar otras variantes de atención sobre el mismo profesor.
- Pipelines de clasificación en entornos con almacenamiento limitado: al no duplicar los 450 MB del BERT base, es adecuado para despliegues donde el tamaño del artefacto importa (edge, contenedores pequeños, CI).
- Benchmarking de serialización modular: útil para validar flujos de carga que combinan pesos congelados de un modelo base con adaptadores de atención entrenados por separado.
- Clasificación por lotes en GPUs de consumo: con 110 M de parámetros y FP16, cabe holgadamente en tarjetas de 8 GB o menos para inferencia por lotes.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 ejemplos binarios):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,63 % | 91,97 % | +0,34 % |
| Cross-entropy de validación | 0,2428 | sin calibrar | 0,2893 | — |

Telemetría de entrenamiento (RTX 3090 24 GB):

| Métrica | Valor |
|---|---|
| Duración del entrenamiento | 48,8 s |
| Pasos de optimización | 150 |
| Throughput efectivo | 25 176,1 tokens/s |
| VRAM pico | 23 021 MB |

No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo completo en FP16 requiere aproximadamente 0,25 GB (110 M de parámetros × 2 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas. El entrenamiento documentado usó una RTX 3090.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna desde una GTX 1650 en adelante, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere la librería `neuralops`), API de NeuralOps Hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es generativo y usa código remoto personalizado.
- Latencia y throughput: no se publican cifras de inferencia; el throughput de 25 176,1 tokens/s corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-moba-attention-sst2` | 110 M | no disponible | 91,97 % | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (afinado SST-2) | 110 M | 512 | ~91,6 % (profesor del repo) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91,1 % (referencia pública) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `roberta-base` (afinado SST-2) | 125 M | 514 | ~94-95 % (referencia pública) | MIT | Hugging Face, `transformers` estándar |

La comparativa con DistilBERT y RoBERTa se basa en cifras de referencia ampliamente publicadas; no forman parte de la información proporcionada en la model card y deben tomarse como orientativas.

## Limitaciones y advertencias

- Entrenado exclusivamente en SST-2 (inglés): no es un clasificador de sentimiento generalizable sin reentrenamiento o validación adicional.
- Solo clasificación binaria; no genera texto ni soporta tareas de razonamiento, código o matemáticas.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código de terceros y añade una dependencia no estándar frente a `transformers` puro.
- El formato de pesos es modular (solo atención y cabeza); cargarlo fuera del ecosistema NeuralOps exige reconstruir el BERT base manualmente.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en dominios alejados de reseñas de cine (SST-2 procede de críticas cinematográficas).
- No se documentan análisis de sesgos; al heredar el backbone de `bert-base-uncased`, puede arrastrar sesgos presentes en los datos de preentrenamiento.
- Licencia MIT permite uso comercial, pero la licencia del modelo base (`bert-base-uncased`, Apache 2.0) también debe respetarse.
- Sin métricas publicadas de latencia, throughput de inferencia ni comportamiento con secuencias largas, a pesar de que la motivación del mecanismo es la eficiencia en contextos extensos.
- Repositorio con 140 descargas y 0 likes: ecosistema muy pequeño, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-moba-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
