# RikkaBotan/NexteraBERTv2-JaEn-small

## Resumen

NexteraBERTv2-JaEn-small es un codificador bidireccional (encoder) bilingüe japonés-inglés de 85,8 millones de parámetros desarrollado por RikkaBotan. Está preentrenado con modelado de lenguaje enmascarado (MLM) sobre 145.500 millones de tokens y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones. Su pipeline declarado en Hugging Face es `fill-mask`.

El modelo forma parte de una familia de cuatro tamaños (extratiny, tiny, small y base) y se distingue por su arquitectura híbrida orientada a contexto largo: combina mezcladores lineales en coste (MultiheadLily y BGM2S de espacio de estados), atención de ventana deslizante de 256 tokens y atención global con SSSMax (Stable Scalable-Softmax) en solo tres de sus 18 bloques. Esta mezcla busca mantener la selectividad de la atención en entradas largas sin el coste cuadrático de la atención completa.

Es relevante porque ofrece una alternativa compacta y de licencia permisiva para tareas de comprensión y clasificación en japonés e inglés, con resultados publicados en JGLUE que lo sitúan en la media de 88,00 puntos en 11 tareas, comparable a codificadores japoneses de tamaño similar como ModernBERT-Ja o LINE DistilBERT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder híbrido bidireccional con bloques MultiheadLily (8), atención de ventana deslizante (5), atención global con SSSMax (3) y BGM2S (2); MLP con squared-ReLU; 4 conexiones skip MUDD |
| Parámetros totales | 85.823.504 (85,8 M, incluidas embeddings) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo se describe como de contexto largo; ventana de atención local de 256 tokens) |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones compatibles con transformers no especificadas) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (también PyTorch) |
| Cabezas de atención | 8 query, 4 key/value (GQA) |
| Bloques / anchura | 18 bloques / 512 |
| Tokens de preentrenamiento | 145.500 millones |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un encoder de 18 bloques con anchura 512 y MLP de squared-ReLU. Los mezcladores de tokens se distribuyen en cuatro tipos: ocho bloques MultiheadLily (mezclador líquido con gating dependiente de la entrada, derivado de redes de tiempo constante líquido, de coste lineal en la longitud de entrada), cinco bloques de atención de ventana deslizante de 256 tokens, tres bloques de atención global con SSSMax (que escala los logits de atención con el número de claves para mantener la selectividad en entradas largas) y dos bloques BGM2S (mezclador de espacio de estados con query agrupada bidireccional, también de coste lineal). Todos los bloques de atención y BGM2S usan cabezas GQA (8 query, 4 key/value), y cuatro conexiones skip MUDD conectan salidas de bloques tempranos con bloques posteriores.

El preentrenamiento se realizó con MLM sobre 145.500 millones de tokens procedentes de siete conjuntos de datos: hotchpotch/fineweb-2-edu-japanese, epfml/FineWeb2-HQ, HuggingFaceFW/finewiki, hpprc/llmjp-kaken, openbmb/Ultra-FineWeb-L1, HuggingFaceTB/dclm-edu y openbmb/UltraData-Code. No se informa de fases de RLHF, DPO ni ajuste por instrucciones, lo cual es coherente con un encoder de MLM. La innovación técnica principal es la combinación de mezcladores lineales y atención global selectiva para reducir el coste en secuencias largas manteniendo capacidad de recuperación global en un subconjunto de capas.

## Capacidades

- Relleno de máscaras (fill-mask) y modelado de lenguaje enmascarado bidireccional en japonés e inglés.
- Generación de representaciones contextuales para clasificación de secuencias, etiquetado de tokens y tareas de comprensión.
- Procesamiento de contexto largo gracias a la combinación de mezcladores lineales y atención global con SSSMax.
- Capacidades multilingües limitadas a japonés e inglés.
- Base para ajuste fino en tareas de inferencia de lenguaje natural, similitud semántica, análisis de sentimiento, toxicidad y recuperación de información (existen modelos ajustados publicados para JGLUE y MS MARCO en japonés).
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Clasificación de texto en japonés e inglés: ajustando una cabeza de clasificación sobre las representaciones del encoder se pueden resolver tareas como análisis de sentimiento (MARC-ja, WRIME) o detección de toxicidad, con puntuaciones publicadas de 96,20 y 91,01 respectivamente.
- Búsqueda semántica y recuperación de información: el modelo ajustado NexteraBERTv2-JaEn-small-msmarco-ja sirve como base para embeddings de frases en japonés, útil en motores de búsqueda y sistemas RAG.
- Inferencia de lenguaje natural y similitud semántica: tareas JNLI, JSNLI, JSICK y JSTS con resultados entre 87,36 y 93,09, aplicables a sistemas de preguntas y respuestas y deduplicación de contenidos.
- Filtrado de contenido en plataformas: la tarea de toxicidad y MARC-ja permiten construir clasificadores de moderación para foros y comentarios en japonés.
- Procesamiento de documentos largos: la arquitectura de contexto largo con mezcladores lineales permite codificar artículos, contratos o informes extensos para extracción de información y resumen extractivo.
- Etiquetado de secuencias y extracción de entidades: el encoder bidireccional es adecuado para NER y chunking en corpus bilingües japonés-inglés.
- Relleno de máscaras en herramientas de edición y autocompletado: el pipeline fill-mask permite sugerir tokens enmascarados en textos japoneses o ingleses, útil en correctores y asistentes de escritura.

## Benchmarks y rendimiento

Resultados publicados en JGLUE (conjuntos de test), media de cinco modelos por tarea (validación cruzada de 5 folds o 5 semillas):

| Tarea | Métrica | Puntuación |
|---|---|---:|
| JComQA | accuracy | 83,38 ± 1,25 |
| JCoLA | accuracy | 81,93 ± 1,20 |
| JNLI | accuracy | 90,69 ± 0,86 |
| JSICK | accuracy | 90,46 ± 0,41 |
| JSNLI | accuracy | 93,09 ± 0,35 |
| KU RTE | accuracy | 62,82 ± 3,49 |
| JSTS | Spearman | 87,36 ± 0,42 |
| Livedoor | accuracy | 98,32 ± 0,19 |
| Toxicity | accuracy | 91,01 ± 1,64 |
| MARC-ja | accuracy | 96,20 ± 0,20 |
| WRIME | accuracy | 92,69 ± 0,45 |
| Media (11 tareas) | | 88,00 ± 0,40 |

Comparativa con otros encoders japoneses (parámetros con embeddings incluidos):

| Modelo | Parámetros | Media JGLUE |
|---|---:|---:|
| NexteraBERTv2-JaEn-extratiny | 31 M | 85,15 ± 0,33 |
| ModernBERT-Ja-30M | 37 M | 85,98 |
| NexteraBERTv2-JaEn-tiny | 52 M | 85,98 ± 0,26 |
| LINE DistilBERT | 68 M | 85,60 |
| ModernBERT-Ja-70M | 70 M | No disponible en el extracto |
| NexteraBERTv2-JaEn-small | 85,8 M | 88,00 ± 0,40 |

La model card incluye además gráficas de JGLUE y JMTEB frente al cómputo estimado de preentrenamiento, sin valores numéricos adicionales en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 85,8 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,34 GB y en fp16/bf16 unos 0,17 GB; con overhead de activaciones y contexto largo, cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; para lotes grandes o secuencias muy largas se recomiendan A100 o H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada, con `custom_code`), endpoints compatibles según los tags del Hub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media JGLUE | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NexteraBERTv2-JaEn-small | 85,8 M | Contexto largo (longitud exacta no disponible) | 88,00 | MIT | Hugging Face |
| ModernBERT-Ja-70M | 70 M | No disponible | No disponible en el extracto | No disponible | Hugging Face |
| LINE DistilBERT | 68 M | No disponible | 85,60 | No disponible | Hugging Face |
| NexteraBERTv2-JaEn-tiny | 52 M | Contexto largo (longitud exacta no disponible) | 85,98 | MIT | Hugging Face |
| ModernBERT-Ja-30M | 37 M | No disponible | 85,98 | No disponible | Hugging Face |

El modelo small supera en media JGLUE a los codificadores japoneses de tamaño comparable listados, con una ventaja de aproximadamente 2 puntos sobre LINE DistilBERT y ModernBERT-Ja-30M, y de 2,02 puntos sobre su hermano tiny.

## Limitaciones y advertencias

- Es un encoder de MLM, no un modelo generativo de instrucciones: no debe esperarse diálogo abierto ni seguimiento de instrucciones sin ajuste fino.
- Cobertura lingüística limitada a japonés e inglés; el rendimiento en otros idiomas no está documentado.
- Los intervalos de confianza publicados reflejan la variación entre folds o semillas, no el error de muestreo del conjunto de test.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de predicciones erróneas en fill-mask y clasificación, especialmente en dominios fuera de los datos de preentrenamiento.
- La longitud máxima de contexto no está especificada en la información disponible; debe validarse empíricamente antes de usar secuencias muy largas.
- El repositorio requiere `custom_code` (código personalizado de transformers), lo que implica confiar en el código del autor y revisar su compatibilidad con la versión de la librería.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- El modelo tiene muy pocas descargas y likes en el Hub (6 descargas, 0 likes en el momento de la consulta), por lo que la validación comunitaria es escasa.
- No se documentan sesgos específicos ni evaluaciones de seguridad más allá de la tarea de toxicidad de JGLUE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Familia NexteraBERTv2-JaEn-extratiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Familia NexteraBERTv2-JaEn-tiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Familia NexteraBERTv2-JaEn-base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base
- Modelo de embeddings MS MARCO en japonés: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-msmarco-ja
- Ajustes JGLUE: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcola, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsick, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-kurte, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsts, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-livedoor, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-toxicity, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-marc_ja, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-wrime
- Modelo de referencia para el protocolo de evaluación: https://huggingface.co/sbintuitions/modernbert-ja-130m
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
