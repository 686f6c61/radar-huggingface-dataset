# NexaNLP/ministral3-3b-crossre-news-politics-without-instructions-classification-head-seed2026

## Resumen

`NexaNLP/ministral3-3b-crossre-news-politics-without-instructions-classification-head-seed2026` es un checkpoint publicado por NexaNLP que consiste en una cabeza de clasificación (classification head) entrenada sobre el modelo base Ministral 3B de 3,4 mil millones de parámetros. El nombre del repositorio indica que la cabeza se ha ajustado para una tarea de clasificación de noticias de temática política en el marco de un experimento de evaluación "cross-RE" (cross-lingual relation extraction o cross-reasoning, según la convención del autor) y sin instrucciones explícitas en el prompt, con semilla 2026.

El interés del checkpoint es acotado y experimental: no es un modelo conversacional ni un asistente general, sino un artefacto de investigación para reproducir un experimento concreto de clasificación. El repositorio ocupa 6,9 GB en formato safetensors y acumula 23 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado fuera del grupo que lo publicó.

La información pública disponible es mínima: el Hub no expone pipeline, licencia ni idiomas, y no se han encontrado papers, blogs ni demos asociados. Esta ficha documenta lo que se puede verificar y marca explícitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Ministral 3B) con cabeza de clasificación superpuesta; detalles internos no disponibles |
| Parametros totales | 3.429.021.696 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp16/bf16 por el tamaño del repo) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint se construye sobre Ministral 3B, un modelo de lenguaje de tipo transformer decoder-only de aproximadamente 3,4 mil millones de parámetros. Al tratarse de un fine-tuning con cabeza de clasificación, la arquitectura efectiva es el backbone de Ministral 3B más una capa lineal de proyección a un número de clases que no se especifica en la información disponible. El tamaño del repositorio (6,9 GB) es consistente con pesos en precisión de 16 bits del backbone completo más la cabeza.

El nombre del repositorio indica que el ajuste se realizó sobre un conjunto de datos de noticias políticas en un escenario "cross-RE" y "without instructions", es decir, sin instrucciones en el prompt, y con semilla 2026 para control de reproducibilidad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el número de clases, la función de pérdida ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco consta si el backbone se congeló durante el ajuste o si se hizo fine-tuning completo.

## Capacidades

- Clasificación de textos de noticias de temática política, presumiblemente en un esquema de etiquetas múltiples o de relación, según el sufijo "cross-RE".
- Funcionamiento sin instrucciones en el prompt ("without instructions"), lo que implica que la tarea está codificada en la cabeza y no en el texto de entrada.
- No consta soporte de generación de texto libre, razonamiento, código, matemáticas ni visión.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el sufijo "cross" sugiere evaluación entre idiomas, pero no se especifica cuáles.
- No consta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de clasificación de noticias políticas: el checkpoint permite replicar exactamente la configuración del estudio original (semilla 2026, sin instrucciones) para validar resultados publicados o comparar variantes.
- Línea base en evaluación de clasificadores: sirve como referencia frente a modelos ajustados con instrucciones o con arquitecturas de clasificación distintas en tareas de noticias políticas.
- Análisis comparativo de cabezas de clasificación sobre el mismo backbone: al compartir Ministral 3B como base, permite aislar el efecto de la cabeza y de la estrategia de entrenamiento.
- Estudio de sensibilidad a la semilla: al estar etiquetado con seed 2026, puede compararse con checkpoints hermanos de otras semillas para medir varianza en el rendimiento de clasificación.
- Prototipado interno de pipelines de etiquetado de noticias políticas: en un entorno controlado, puede usarse para preetiquetar corpus antes de revisión humana, siempre que se valide el esquema de clases.
- Investigación sobre clasificación sin instrucciones: útil para estudiar cómo se comporta un modelo cuando la tarea no se describe en el prompt, un escenario relevante para evaluar robustez y dependencia de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7 GB solo para pesos, más overhead de activaciones y del clasificador; en la práctica, entre 8 y 10 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5 a 4 GB de pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: alrededor de 2 a 2,5 GB de pesos, más overhead.
- GPU recomendadas para producción: A100 40 GB, H100, L40S o A10G para lotes grandes; RTX 4090 o RTX 3090 para inferencia de un solo ejemplo o lotes pequeños.
- Compatibilidad con GPU de consumo: sí, cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantización de 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: vLLM y TGI para servir el backbone con la cabeza añadida; llama.cpp u Ollama solo si se convierte el checkpoint a GGUF y se reimplementa la cabeza, lo cual no está documentado. Para clasificación por lotes, un script de PyTorch con `transformers` es la vía más directa.
- Latencia y throughput estimados: no disponibles; dependen del número de clases, la longitud de entrada y el hardware, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/ministral3-3b-crossre-news-politics-without-instructions-classification-head-seed2026 | 3,43 B | No disponible | Clasificación de noticias políticas | No disponible | Hugging Face, 23 descargas |
| Ministral 3B (base) | ~3 B | No disponible en esta ficha | Modelo de lenguaje general | No disponible | Hugging Face (Mistral AI) |
| Modelos de clasificación de noticias basados en BERT/RoBERTa | 110 M – 355 M | 512 tokens típicamente | Clasificación de texto | Variables (MIT, Apache 2.0) | Amplia disponibilidad |

La comparación con modelos de clasificación tipo BERT es pertinente por tamaño: un clasificador basado en RoBERTa-large (355 M) requiere una fracción de la VRAM y suele igualar o superar a modelos de 3 B en tareas de clasificación con datos suficientes. La ventaja potencial de este checkpoint es el contexto más largo y la representación multilingüe del backbone, pero no hay datos publicados que lo confirmen. No se dispone de comparativas con otros checkpoints de la misma serie NexaNLP.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre noticias políticas, es esperable que herede sesgos del corpus y del backbone, pero no se documenta.
- Riesgo de alucinación: bajo en sentido estricto, porque la salida es una etiqueta de clasificación y no texto libre; sin embargo, la cabeza puede asignar etiquetas con alta confianza a entradas fuera de dominio.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de entrada ni los idiomas cubiertos; el sufijo "cross" sugiere evaluación multilingüe, pero no se detalla.
- Restricciones de licencia: la licencia no está declarada en el Hub, lo que impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso en producción.
- Caveat para producción: es un artefacto de investigación con 23 descargas y 0 likes, sin pipeline declarado ni documentación de evaluación; no debe desplegarse sin validación propia sobre el dominio objetivo.
- El nombre del repositorio sugiere que la cabeza está entrenada para un esquema de clases concreto que no se documenta; usar el checkpoint fuera de ese esquema producirá salidas sin significado.
- No consta que el checkpoint incluya el tokenizador ni la configuración de la cabeza; es posible que solo se hayan subido los pesos y sea necesario reconstruir la arquitectura de clasificación a partir del código del autor.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/ministral3-3b-crossre-news-politics-without-instructions-classification-head-seed2026
