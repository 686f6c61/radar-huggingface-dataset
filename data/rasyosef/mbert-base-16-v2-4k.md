# rasyosef/mBERT-base-16-v2-4k

## Resumen

mBERT-base-16-v2-4k es un modelo de lenguaje de tipo encoder, especializado en la tarea de enmascaramiento de tokens (fill-mask), desarrollado por el usuario rasyosef y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base rasyosef/mBERT-base-16-v2, que a su vez parte de la arquitectura ModernBERT, según indican las etiquetas del repositorio. El modelo cuenta con aproximadamente 130,9 millones de parámetros y un tamaño de repositorio de 6,8 GB, lo que sugiere pesos en precisión completa o con múltiples artefactos de entrenamiento.

El modelo está pensado para tareas de comprensión del lenguaje basadas en representaciones contextuales bidireccionales, como la predicción de tokens enmascarados, y potencialmente para tareas derivadas como clasificación de texto o extracción de características mediante fine-tuning posterior. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de producción sin restricciones adicionales.

La relevancia de este modelo radica en su naturaleza de experimento de ajuste fino sobre una arquitectura ModernBERT adaptada al paradigma mBERT (multilingüe), aunque la información pública disponible es muy limitada: la model card está generada automáticamente y no especifica el conjunto de datos de entrenamiento, los idiomas soportados ni los resultados de evaluación más allá de la pérdida de validación. Por tanto, debe considerarse un modelo de investigación o experimental más que un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional, según tags del repositorio) |
| Parametros totales | 130.933.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo "4k" sugiere 4.096 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura ModernBERT, una evolución del transformer encoder clásico que incorpora mejoras como atención con rotación posicional (RoPE), capas de atención lineal para contextos largos y normalización RMSNorm, según la literatura pública de ModernBERT. El modelo base rasyosef/mBERT-base-16-v2 sugiere una adaptación multilingüe de dicha arquitectura, aunque no se detalla en la información disponible cómo se realizó esa adaptación ni qué vocabulario utiliza.

El ajuste fino se realizó con el Trainer de Hugging Face durante 3 épocas, con un learning rate de 0,00012, batch size de 16, optimizador AdamW fused (betas 0,9 y 0,999, epsilon 1e-08), scheduler lineal con 500 pasos de warmup y semilla 42. Se completaron 211.002 pasos de entrenamiento, lo que implica un conjunto de datos de aproximadamente 1,1 millones de ejemplos (211.002 pasos × 16 de batch × 3 épocas no cuadra exactamente, pero el número de pasos sugiere un dataset de gran tamaño). La pérdida de entrenamiento descendió de 1,3749 a 1,2608 y la de validación de 1,3851 a 1,2828, sin señales claras de sobreajuste. No se documenta el uso de RLHF, DPO ni técnicas de alineación, lo cual es coherente con un modelo encoder de fill-mask. El conjunto de datos de entrenamiento se declara como "unknown dataset" en la model card.

## Capacidades

- Predicción de tokens enmascarados (fill-mask): el modelo está entrenado para predecir tokens ocultos en una secuencia, lo que permite su uso en tareas de completado y evaluación de coherencia contextual.
- Extracción de representaciones contextuales: al ser un encoder, puede emplearse como extractor de embeddings para clasificación, NER, análisis de sentimiento o similitud semántica tras un fine-tuning específico.
- Procesamiento bidireccional del contexto: a diferencia de los modelos causales, atiende a la izquierda y a la derecha de cada token, lo que mejora tareas de comprensión.
- Capacidades multilingües: no confirmadas en la información disponible, aunque el nombre "mBERT" sugiere una vocación multilingüe que no se puede verificar.
- Soporte de tool calling / function calling: no disponible; no es una capacidad propia de un modelo fill-mask.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Completado de texto enmascarado para evaluación de modelos: el modelo puede utilizarse como referencia en benchmarks de fill-mask para comparar la calidad de representaciones contextuales frente a otros encoders de tamaño similar.
- Extracción de características para clasificación de textos: congelando el encoder y añadiendo una cabeza de clasificación, se puede emplear en tareas de categorización de documentos, siempre que se valide su rendimiento en el dominio objetivo.
- Reconocimiento de entidades nombradas (NER): tras un fine-tuning supervisado, el encoder bidireccional puede servir de base para sistemas de extracción de entidades en textos administrativos o científicos.
- Análisis de similitud semántica: generando embeddings de frases a partir de las representaciones del encoder, se puede usar en sistemas de búsqueda semántica o deduplicación de documentos.
- Filtrado de contenido y moderación: como componente de un pipeline que clasifique textos tóxicos o spam, aprovechando su naturaleza de encoder eficiente en inferencia.
- Investigación en adaptación multilingüe: el modelo puede servir como punto de partida para experimentos de fine-tuning en idiomas de bajos recursos, aunque requiere validación previa dado que no se documentan los idiomas de entrenamiento.
- Prototipado rápido en entornos con recursos limitados: con 130 millones de parámetros, cabe en GPUs de consumo y permite iterar rápidamente en tareas de NLP clásicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index del repositorio contiene una entrada vacía (`"results": []`) y la model card solo reporta la pérdida de validación final (1,2828) sin métricas de tareas estándar como MMLU, GLUE, XNLI o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp16 (130,9 M de parámetros × 2 bytes) y alrededor de 0,26 GB en int8. El tamaño del repositorio (6,8 GB) incluye artefactos de entrenamiento y no refleja el peso de inferencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una NVIDIA RTX 3060, RTX 4090, A100 o H100 funcionarán sin problema, aunque el modelo es tan pequeño que la GPU no será el cuello de botella.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (Pipeline de fill-mask), Text Embeddings Inference (TEI) para servir embeddings, ONNX Runtime para optimización, y potencialmente llama.cpp si se convierte a GGUF (no se proporcionan pesos GGUF oficiales).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia de milisegundos por lote en GPU moderna, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rasyosef/mBERT-base-16-v2-4k | 130,9 M | no disponible | fill-mask | Apache 2.0 | Hugging Face |
| bert-base-multilingual-cased | 178 M | 512 | fill-mask / encoder | Apache 2.0 | Hugging Face |
| distilbert-base-multilingual-cased | 135 M | 512 | fill-mask / encoder | Apache 2.0 | Hugging Face |
| ModernBERT-base | 149 M | 8.192 | encoder | Apache 2.0 | Hugging Face |

La comparación con bert-base-multilingual-cased y distilbert-base-multilingual-cased es pertinente por tamaño y tarea, aunque no se dispone de métricas comparativas del modelo evaluado. ModernBERT-base es el referente arquitectónico más cercano, con contexto documentado de 8.192 tokens, mientras que el sufijo "4k" del modelo evaluado sugiere un contexto menor no confirmado.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el conjunto de datos de entrenamiento, los idiomas soportados ni las limitaciones previstas por el autor.
- No se han publicado métricas de evaluación en tareas estándar, por lo que no es posible comparar su calidad con alternativas consolidadas.
- El modelo es un encoder de fill-mask, no un modelo generativo: no debe emplearse para generación de texto libre, razonamiento multi-paso ni agentes.
- Riesgo de alucinación: bajo en el sentido generativo, pero las predicciones de tokens enmascarados pueden ser incorrectas o sesgadas según el corpus de entrenamiento, que se desconoce.
- Sesgos conocidos: no documentados; al desconocerse los datos de entrenamiento, no se puede evaluar el sesgo de género, raza o idioma.
- Limitaciones de contexto e idioma: no confirmadas; el sufijo "4k" sugiere 4.096 tokens, pero no se verifica. El soporte multilingüe es una suposición por el nombre, no un hecho documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución, sin restricciones adicionales conocidas.
- Caveat para producción: al no existir benchmarks ni documentación de dominio, no se recomienda su despliegue en producción sin una evaluación previa en el caso de uso concreto.
- El tamaño del repositorio (6,8 GB) es desproporcionado para 130,9 M de parámetros, lo que sugiere la presencia de checkpoints intermedios u otros artefactos; conviene revisar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/mBERT-base-16-v2-4k
- Modelo base: https://huggingface.co/rasyosef/mBERT-base-16-v2
- Repositorio de ModernBERT (referencia arquitectónica): https://huggingface.co/answerdotai/ModernBERT-base
- Documentación de transformers para fill-mask: https://huggingface.co/docs/transformers/tasks/masked_language_modeling
