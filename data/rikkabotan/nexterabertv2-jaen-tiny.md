# RikkaBotan/NexteraBERTv2-JaEn-tiny

## Resumen

NexteraBERTv2-JaEn-tiny es un encoder bidireccional bilingüe japones-inglés de 52,1 millones de parámetros desarrollado por RikkaBotan. Forma parte de la familia NexteraBERT v2, una serie de encoders de contexto largo diseñados para ser rápidos en inferencia manteniendo calidad competitiva en tareas de comprensión del lenguaje. El modelo se ha preentrenado con modelado de lenguaje enmascarado (MLM) sobre 145,5 mil millones de tokens.

Su relevancia radica en la combinación de arquitecturas híbridas: mezcla capas de atención completa, atención de ventana deslizante, mezcladores líquidos (MultiheadLily) y un mezclador de espacio de estados (BGM2S), lo que le permite escalar a contextos largos con coste lineal en algunas capas. Incluye además mejoras como SSSMax para estabilizar la atención en secuencias largas y conexiones de salto MUDD entre bloques.

El modelo está pensado como base para ajuste fino en tareas de clasificación, extracción de características, similitud semántica y recuperación de información en japonés e inglés. Su licencia MIT y su reducido tamaño lo hacen adecuado para despliegues con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer híbrido (MultiheadLily, atención de ventana deslizante, atención completa con SSSMax, BGM2S) |
| Parametros totales | 52.057.102 (52,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (etiquetado como long-context; ventana de atención deslizante de 256 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo consta de 13 bloques, cada uno con un token mixer y un MLP con activación squared-ReLU. Los token mixers se distribuyen así: 6 bloques MultiheadLily (mezclador líquido con gating dependiente de la entrada, derivado de redes de constante de tiempo líquida, con coste lineal en la longitud de entrada), 4 bloques de atención de ventana deslizante de 256 tokens, 2 bloques de atención completa con SSSMax (Stable Scalable-Softmax, que escala los logits de atención según el número de claves para mantener la selectividad en entradas largas) y 1 bloque BGM2S (mezclador de espacio de estados bidireccional con grouped-query). Todos los bloques de atención y BGM2S usan grouped-query heads con 6 cabezas de consulta y 3 de clave/valor. Cuatro conexiones de salto MUDD conectan salidas de bloques tempranos con bloques posteriores.

El preentrenamiento se realizó con MLM sobre 145,5 mil millones de tokens procedentes de conjuntos de datos como hotchpotch/fineweb-2-edu-japanese, epfml/FineWeb2-HQ, HuggingFaceFW/finewiki, hpprc/llmjp-kaken, openbmb/Ultra-FineWeb-L1, HuggingFaceTB/dclm-edu y openbmb/UltraData-Code. No se indica en la información disponible si hubo fases de RLHF o DPO, algo poco habitual en encoders de este tipo.

## Capacidades

- Relleno de máscaras (fill-mask) en japonés e inglés.
- Extracción de representaciones contextuales para clasificación, NER, similitud semántica y recuperación.
- Comprensión de contexto largo gracias a la combinación de atención completa con SSSMax y mezcladores lineales.
- Ajuste fino para tareas de JGLUE (JComQA, JCoLA, JNLI, JSICK, JSNLI, KU RTE, JSTS, Livedoor, Toxicity, MARC-ja, WRIME).
- Ajuste fino para embeddings de frases (existe una versión entrenada con MS MARCO traducido: NexteraBERTv2-JaEn-tiny-msmarco-ja).
- Soporte bilingüe japonés-inglés.
- No dispone de generación de texto, tool calling, capacidades de agente ni visión.

## Casos de uso

- Clasificación de texto en japonés: ajuste fino sobre el encoder para tareas como análisis de sentimiento (MARC-ja, WRIME) o detección de toxicidad, aprovechando su tamaño reducido para entrenamiento rápido en una sola GPU.
- Búsqueda semántica y recuperación de información: uso de la variante msmarco-ja o ajuste propio para generar embeddings de documentos y consultas en japonés e inglés, con coste de inferencia bajo.
- Procesamiento de documentos largos: clasificación o extracción de información en artículos y contratos extensos gracias a las capas de atención completa con SSSMax y los mezcladores de coste lineal.
- Filtrado y moderación de contenido: detección de toxicidad y clasificación de comentarios en plataformas japonesas, con el modelo ajustado para la tarea correspondiente.
- Extracción de entidades y relaciones: ajuste como modelo de etiquetado de tokens para pipelines de procesamiento de lenguaje natural en japonés.
- Reranking en motores de búsqueda: uso como cross-encoder para reordenar resultados de búsqueda combinando consulta y documento en una sola pasada.
- Análisis de similitud textual: detección de duplicados o paráfrasis (JSTS, JSICK) en corpus bilingües.

## Benchmarks y rendimiento

Resultados en JGLUE (conjuntos de test), media de cinco modelos (validación cruzada de 5 pliegues o 5 semillas):

| Tarea | Metrica | Puntuacion |
|---|---|---:|
| JComQA | accuracy | 79,02 ± 0,36 |
| JCoLA | accuracy | 80,61 ± 0,62 |
| JNLI | accuracy | 88,87 ± 0,51 |
| JSICK | accuracy | 89,49 ± 0,42 |
| JSNLI | accuracy | 92,26 ± 0,18 |
| KU RTE | accuracy | 60,00 ± 1,98 |
| JSTS | Spearman | 85,63 ± 0,30 |
| Livedoor | accuracy | 98,07 ± 0,30 |
| Toxicity | accuracy | 84,83 ± 1,64 |
| MARC-ja | accuracy | 96,00 ± 0,30 |
| WRIME | accuracy | 90,98 ± 0,26 |
| **Media (11 tareas)** | | **85,98 ± 0,26** |

Comparativa con otros encoders (ordenados por parámetros, embeddings incluidos):

| Modelo | Parametros | Media JGLUE |
|---|---:|---:|
| NexteraBERTv2-JaEn-extratiny | 31 M | 85,15 ± 0,33 |
| ModernBERT-Ja-30M | 37 M | 85,98 |
| **NexteraBERTv2-JaEn-tiny** | **52 M** | **85,98 ± 0,26** |
| LINE DistilBERT | 68 M | 85,60 |
| ModernBERT-Ja-70M | 70 M | datos parciales en la informacion disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,2 GB en fp32 (52 M de parámetros), menos de 0,1 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona en CPU sin problemas.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en CPU.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` por el código personalizado), exportación a ONNX; no se indica soporte nativo en vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la inferencia en CPU es viable para lotes pequeños.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JGLUE medio | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NexteraBERTv2-JaEn-tiny | 52 M | long-context (no especificado) | 85,98 | MIT | Hugging Face |
| ModernBERT-Ja-30M | 37 M | no disponible | 85,98 | no disponible | Hugging Face |
| LINE DistilBERT | 68 M | no disponible | 85,60 | no disponible | Hugging Face |
| NexteraBERTv2-JaEn-extratiny | 31 M | long-context (no especificado) | 85,15 | MIT | Hugging Face |

## Limitaciones y advertencias

- Solo soporta japonés e inglés; no hay cobertura de otros idiomas.
- Es un encoder MLM, no un modelo generativo: no puede usarse para chat, generación libre ni razonamiento multi-paso.
- Requiere `trust_remote_code=True` por el código personalizado de la arquitectura, lo que implica revisar el código antes de ejecutarlo en producción.
- Los intervalos de confianza de los benchmarks cubren la variación entre pliegues o semillas, no el error de muestreo del conjunto de test.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas en dominios fuera de la distribución de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero conviene verificar las licencias de los conjuntos de datos de preentrenamiento si se redistribuye el modelo.
- La longitud máxima de contexto no está documentada explícitamente; la atención de ventana deslizante limita la interacción local a 256 tokens en 4 de los 13 bloques.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Variante extratiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Variante small: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Variante base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base
- Modelo de embeddings msmarco-ja: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-msmarco-ja
- Modelos ajustados a JGLUE: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcomqa, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-kurte, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-livedoor, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-toxicity, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-marc_ja, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-wrime
- Modelo de referencia del protocolo de evaluación: https://huggingface.co/sbintuitions/modernbert-ja-130m
