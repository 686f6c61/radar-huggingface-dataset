# RikkaBotan/NexteraBERTv2-JaEn-base

## Resumen

NexteraBERTv2-JaEn-base es un codificador bidireccional (encoder) bilingüe japonés-inglés desarrollado por RikkaBotan. Con 164,5 millones de parámetros y 20 bloques, está preentrenado con modelado de lenguaje enmascarado (MLM) sobre 145,5 mil millones de tokens, según la model card del autor. Su propuesta principal es combinar mezcladores de tokens de coste lineal con atención de ventana deslizante y atención global, de modo que el coste de procesar secuencias largas crezca de forma lineal en la mayor parte de la red.

El modelo está diseñado para tareas de comprensión de lenguaje natural (clasificación, inferencia, similitud semántica) y como base para ajuste fino en benchmarks como JGLUE. La familia incluye variantes más pequeñas (extratiny, tiny, small) y modelos ajustados para tareas JGLUE y para recuperación de información (MS MARCO en japonés), lo que facilita elegir el compromiso entre tamaño y rendimiento.

Su relevancia radica en la arquitectura híbrida: 9 bloques con MultiheadLily (mezclador de tipo liquid con coste lineal), 6 bloques de atención de ventana deslizante de 256 tokens, 3 bloques de atención global con SSSMax y 2 bloques BGM2S (state-space con cabezas agrupadas). Todo ello con licencia MIT, lo que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder híbrido de 20 bloques: MultiheadLily (9), atención de ventana deslizante (6), atención global con SSSMax (3), BGM2S state-space (2); MLP con squared-ReLU; 4 conexiones de salto MUDD; cabezas GQA (12 query, 6 key/value) |
| Parámetros totales | 164.483.792 (164,5 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | "long-context" según la model card; el valor máximo no está especificado. Ventana deslizante local de 256 tokens en 6 bloques |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), con código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional con 20 bloques y anchura 768. Cada bloque combina un mezclador de tokens con un MLP de activación squared-ReLU. Los mezcladores se reparten en cuatro tipos: MultiheadLily (9 bloques), un mezclador líquido con gating dependiente de la entrada derivado de redes de tiempo constante líquido, con coste lineal en la longitud de la entrada; atención de ventana deslizante (6 bloques) con ventana de 256 tokens; atención global (3 bloques) con SSSMax (Stable Scalable-Softmax), que escala los logits de atención según el número de claves para mantener la selectividad en entradas largas; y BGM2S (2 bloques), un mezclador state-space bidireccional con cabezas agrupadas y coste lineal. Los bloques de atención y BGM2S usan cabezas GQA (12 query, 6 key/value), y cuatro conexiones de salto MUDD conectan bloques tempranos con bloques posteriores.

El preentrenamiento se realizó con modelado de lenguaje enmascarado (MLM) sobre 145,5 mil millones de tokens. Los conjuntos de datos declarados en la model card son hotchpotch/fineweb-2-edu-japanese, epfml/FineWeb2-HQ, HuggingFaceFW/finewiki, hpprc/llmjp-kaken, openbmb/Ultra-FineWeb-L1, HuggingFaceTB/dclm-edu y openbmb/UltraData-Code. No se detalla en la información disponible si hubo fases de ajuste adicionales como RLHF o DPO, ni la composición exacta por idioma o por fuente.

## Capacidades

- Relleno de máscaras (fill-mask) y modelado de lenguaje enmascarado bidireccional.
- Codificación de texto bilingüe japonés-inglés para representaciones contextuales.
- Procesamiento de secuencias largas gracias a la combinación de mezcladores de coste lineal y atención global.
- Base para ajuste fino en clasificación de texto, inferencia de lenguaje natural, similitud semántica, análisis de sentimiento, detección de toxicidad y reconocimiento de emociones (según los modelos JGLUE publicados).
- Base para modelos de embeddings de frases y recuperación de información (variante ajustada con MS MARCO en japonés).
- No soporta generación autoregresiva, tool calling, agentes ni visión: es un encoder, no un modelo generativo.

## Casos de uso

- Clasificación de textos en japonés en producción: ajustando el encoder con una cabeza de clasificación se puede usar para moderación de contenido, categorización de noticias o enrutamiento de tickets; los modelos JGLUE publicados (toxicidad, Livedoor, MARC-ja) sirven como punto de partida.
- Búsqueda semántica y recuperación de información en japonés: la variante NexteraBERTv2-JaEn-base-msmarco-ja está entrenada para embeddings de frases, adecuada para motores de búsqueda interna o sistemas RAG sobre documentación japonesa.
- Procesamiento de documentos largos: la combinación de mezcladores lineales y atención global permite codificar contratos, informes o artículos extensos con menor coste computacional que un transformer de atención completa.
- Análisis de sentimiento y emociones en reseñas: los modelos ajustados para WRIME y MARC-ja permiten clasificar opiniones de usuarios en japonés con etiquetas de emoción o polaridad.
- Inferencia de lenguaje natural (NLI) para validación de respuestas: útil en pipelines de control de calidad donde se comprueba si una afirmación se deduce de un contexto, con modelos ajustados en JNLI y JSNLI.
- Detección de similitud semántica para deduplicación: el ajuste en JSTS y JSICK proporciona una base para agrupar documentos o preguntas duplicadas en corpus japoneses.
- Extracción de características para modelos downstream: al ser un encoder MIT de 164 M de parámetros, puede servir como backbone congelado o ajustado en tareas específicas de dominio sin restricciones de licencia.

## Benchmarks y rendimiento

La model card publica resultados en JGLUE (conjuntos de test), media de cinco modelos con validación cruzada de 5 pliegues (5 semillas en JSICK y WRIME), con intervalos de confianza del 95 %:

| Tarea | Métrica | Puntuación |
|---|---|---:|
| JComQA | accuracy | 88,33 ± 0,71 |
| JCoLA | accuracy | 84,77 ± 1,13 |
| JNLI | accuracy | 92,03 ± 0,43 |
| JSICK | accuracy | 91,24 ± 0,31 |
| JSNLI | accuracy | 94,15 ± 0,27 |
| KU RTE | accuracy | 66,53 ± 2,27 |
| JSTS | Spearman | 89,11 ± 0,06 |
| Livedoor | accuracy | 98,48 ± 0,35 |
| Toxicity | accuracy | 91,35 ± 1,17 |
| MARC-ja | accuracy | 96,18 ± 0,14 |
| WRIME | accuracy | 93,95 ± 0,21 |
| **Media (11 tareas)** | | **89,65 ± 0,27** |

La model card también incluye gráficas de JGLUE y JMTEB frente al cómputo estimado de preentrenamiento, pero los valores numéricos de esas gráficas no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un encoder de 164,5 M de parámetros en FP32 ocupa aproximadamente 0,66 GB de pesos; en FP16/BF16, unos 0,33 GB, a lo que hay que sumar activaciones y memoria del contexto.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) para inferencia en FP16, y en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, por el tamaño de parámetros; el coste real dependerá de la longitud de secuencia y del batch.
- Opciones de despliegue: la model card indica `transformers` con `custom_code`, por lo que requiere `trust_remote_code=True` o cargar el código personalizado del repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un encoder con bloques personalizados, estas herramientas podrían no soportarlo sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card incluye una comparativa parcial con otros encoders japoneses ordenada por número de parámetros. Los datos disponibles son:

| Modelo | Parámetros | JComQA | JCoLA | JNLI | JSICK | JSNLI | KU RTE | JSTS | Livedoor | Toxicity | MARC-ja | WRIME | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NexteraBERTv2-JaEn-extratiny | 31 M | 75,07 | 79,57 | 87,16 | 88,73 | 91,53 | 60,24 | 84,06 | 97,77 | 86,97 | 95,54 | 90,01 | 85,15 |
| ModernBERT-Ja-30M | 37 M | 80,95 | 78,85 | 88,69 | 84,39 | 91,79 | 61,13 | 85,94 | 97,20 | 89,33 | 95,87 | 91,61 | 85,98 |
| NexteraBERTv2-JaEn-tiny | 52 M | 79,02 | 80,61 | 88,87 | 89,49 | 92,26 | 60,00 | 85,63 | 98,07 | 84,83 | 96,00 | 90,98 | 85,98 |
| LINE DistilBERT | 68 M | 76,39 | 81,04 | 87,49 | 83,66 | 91,42 | 60,24 | 84,57 | 97,26 | 91,46 | 95,91 | 92,16 | 85,60 |
| ModernBERT-Ja-70M | 70 M | 85,65 | 80,26 | 90,33 | 85,01 | 92,73 | 60,08 | 87,59 | 96,34 | 91,01 | — | — | — |
| **NexteraBERTv2-JaEn-base** | **164,5 M** | **88,33** | **84,77** | **92,03** | **91,24** | **94,15** | **66,53** | **89,11** | **98,48** | **91,35** | **96,18** | **93,95** | **89,65** |

La tabla de la model card se corta en la fila de ModernBERT-Ja-70M, por lo que no están disponibles los valores completos de ese modelo ni de otros encoders de tamaño comparable. La media de NexteraBERTv2-JaEn-base (89,65) supera a las variantes más pequeñas de la familia y a los modelos de 30-70 M listados, aunque la comparación no es estrictamente de igual tamaño.

## Limitaciones y advertencias

- Es un encoder MLM, no un modelo generativo: no puede usarse para chat, generación de texto libre ni tool calling.
- Solo cubre japonés e inglés; no hay soporte declarado para otros idiomas.
- La longitud máxima de contexto no está especificada en la información disponible; la etiqueta "long-context" no concreta el límite.
- Requiere código personalizado (`custom_code`) y `trust_remote_code`, lo que implica revisar el código del repositorio antes de ejecutarlo en producción.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las predicciones de fill-mask y las clasificaciones pueden ser erróneas en dominios fuera de la distribución de entrenamiento.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; los corpus de entrenamiento (web, código, datos educativos) pueden introducir sesgos de dominio y de idioma.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar las licencias de los datasets de entrenamiento si se redistribuye el modelo.
- El modelo tiene muy pocas descargas y likes en el Hub (8 descargas, 0 likes en el momento de la consulta), por lo que la validación comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base
- Variante extratiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Variante tiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Variante small: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Modelos ajustados JGLUE: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jcomqa, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jcola, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsick, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-kurte, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsts, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-livedoor, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-toxicity, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-marc_ja, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-wrime
- Modelo de embeddings MS MARCO en japonés: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-msmarco-ja
- Modelo de referencia citado en la model card: https://huggingface.co/sbintuitions/modernbert-ja-130m
- No se han encontrado papers, blogs ni repositorios adicionales en la información proporcionada.
