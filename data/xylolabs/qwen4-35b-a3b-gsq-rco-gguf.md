# Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF es una cuantización GGUF de precisión mixta no uniforme del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer causal con encoder de visión, de arquitectura híbrida (atención lineal combinada con atención dispersa) y diseño MoE con 35B parámetros totales y 3B activos, más 20B de embeddings n-gram y 2B de cabeza MTP. Su contexto nativo alcanza 1.000.000 de tokens.

La relevancia de esta ficha reside en la cuantización: el repositorio ofrece variantes GSQ-RCO (mixed-precision con asignación por tensor) en rangos de 2,75 a 3,50 bits por peso (bpw), pensadas para entornos con memoria limitada, acompañadas de tablas n-gram cuantizadas compartidas y un proyector de visión en Q8_0. El repositorio ocupa 93,9 GB e incluye múltiples archivos GGUF, tablas n-gram y el proyector multimodal.

El modelo hereda la licencia Apache-2.0 del modelo base y está etiquetado como image-text-to-text, por lo que cubre tanto generación de texto como entrada de imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de visión; atención híbrida (lineal + dispersa); MoE; embeddings n-gram en capa 2; cabeza MTP |
| Parámetros totales | 35B (35.896.231.808 según metadatos del Hub), más 20B de embeddings n-gram y 2B de MTP |
| Parámetros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantización | GGUF GSQ-RCO en IQ3_S (3,50 bpw), IQ3_XXS (3,25 bpw), Q2_K_XL (3,00 bpw) e IQ2_S (2,75 bpw); proyector de visión Q8_0; tablas n-gram en Q8_0 e IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Dimensión oculta | 2048 |
| Token embedding | 248.320 (con padding) |
| N-gram embedding | 10.000.000 (bigramas/trigramas en capa 2) |
| Tamaño del repositorio | 93,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer causal con encoder de visión que combina atención lineal y atención dispersa, lo que reduce el coste de caché y acelera la inferencia en secuencias largas, hasta el contexto nativo de 1.000.000 de tokens. Es un MoE de 35B parámetros totales con 3B activos, al que se añaden 20B parámetros de embeddings n-gram (bigramas y trigramas en la capa 2) y 2B de cabeza MTP (multi-token prediction). La dimensión oculta es 2048 y el vocabulario de tokens es de 248.320 entradas con padding. Los embeddings n-gram mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador.

La cuantización GSQ-RCO de Xylolabs aplica precisión mixta no uniforme con asignación por tensor (los archivos de asignación están en `tensor-allocation/`). Según la model card, se midió la precisión en una NVIDIA H200 con llama.cpp (commit `59b7165`, `-ngl 99`) y la tabla n-gram Q8_0 frente a BF16 en WikiText-2, chat y texto reservado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Entrada de imagen: el pipeline es image-text-to-text y se incluye `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (0,61 GB) para `llama-mtmd-cli`.
- Contexto largo nativo de 1.000.000 de tokens con caché reducida gracias a la atención híbrida.
- Capacidades agénticas de largo horizonte, orientadas a flujos de trabajo de conocimiento.
- Codificación para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Uso eficiente de tokens: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Cuantización de precisión mixta con tablas n-gram cuantizadas compartidas para reducir memoria.
- No se documenta en la información disponible soporte explícito de tool calling ni function calling.

## Casos de uso

- Atención al cliente automatizada: el contexto de 1.000.000 de tokens permite mantener historiales extensos de conversación y documentación de producto sin truncar; la variante IQ3_XXS (15,5 GB de backbone) hace viable el despliegue en servidores con GPU de gama media.
- Asistente de desarrollo frontend: el modelo base se describe con mejoras en codificación para entregables visuales (frontend, 3D, juegos), por lo que puede generar componentes UI y código de escena en pipelines de desarrollo asistido.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text con el proyector Q8_0, sirve para extraer información de capturas, diagramas o documentos escaneados en flujos de revisión.
- Agentes de largo horizonte: las capacidades agénticas y el contexto de un millón de tokens permiten tareas multi-paso con estado persistente, como automatización de procesos de conocimiento.
- Despliegue local en memoria limitada: las variantes IQ2_S (13,4 GB) e IQ3_XXS (15,5 GB) están diseñadas explícitamente para equipos con poca memoria, con la tabla n-gram IQ4_NL (11,5 GB) como opción adicional.
- Investigación sobre cuantización: el repositorio incluye `BENCHMARKS.md`, `accuracy-by-size.csv` y asignaciones por tensor, útiles para estudiar el compromiso entre bpw y divergencia KL frente a BF16.
- Servidor de inferencia con llama.cpp: la integración se documenta con `llama-cli` y `-ngl 99`, lo que permite servir el modelo en infraestructura propia sin depender de la API de Qwen Cloud.

## Benchmarks y rendimiento

Resultados de precisión de la cuantización frente a BF16, medidos en NVIDIA H200 con llama.cpp (`59b7165`, `-ngl 99`) y la tabla n-gram Q8_0:

| Cuantización | Tamaño | bpw | Wiki KL | Chat KL | Held KL | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 16,613 GB | 3,50 | 0,159812 | 0,085610 | 0,193091 | 0,146171 | 6/7 |
| GSQ-RCO IQ3_XXS | 15,537 GB | 3,25 | 0,194260 | 0,101319 | 0,229897 | 0,175159 | 6/7 |
| GSQ-RCO Q2_K_XL | 14,462 GB | 3,00 | 0,238694 | 0,126770 | 0,278258 | 0,214574 | 6/7 |
| GSQ-RCO IQ2_S | 13,386 GB | 2,75 | 0,283127 | 0,151088 | 0,318827 | 0,251014 | 6/7 |

El tamaño indicado corresponde solo al backbone GGUF; debe añadirse la tabla n-gram (Q8_0: 21,76 GB; IQ4_NL: 11,52 GB) y, si hay imagen, el proyector Q8_0 (0,61 GB). No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base.

## Requisitos de hardware

- VRAM estimada para el backbone: 13,4 GB (IQ2_S), 14,5 GB (Q2_K_XL), 15,5 GB (IQ3_XXS) y 16,6 GB (IQ3_S); sumar la tabla n-gram (11,5 GB en IQ4_NL o 21,8 GB en Q8_0) y 0,61 GB del proyector de visión si se usa imagen.
- GPU recomendadas: la medición de precisión se realizó en NVIDIA H200; para el modelo base en BF16 se requiere hardware de centro de datos (A100/H100/H200). Las variantes cuantizadas de 13-17 GB son aptas para GPU de consumo de 24 GB (RTX 3090, RTX 4090) si se usa la tabla n-gram IQ4_NL.
- Cabe en GPU de consumo: sí, con las variantes IQ2_S, Q2_K_XL e IQ3_XXS más la tabla n-gram IQ4_NL en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), con `-ngl 99` y `--ple` para la tabla n-gram. El modelo base en formato Transformers es compatible con vLLM, SGLang y TokenSpeed, aunque esta cuantización GGUF está pensada para llama.cpp.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, 3B activos | 1.000.000 | Apache-2.0 | GGUF (2,75-3,50 bpw) | Cuantización mixta para llama.cpp; incluye n-gram y proyector de visión |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.000.000 | Apache-2.0 | Transformers (BF16) | Modelo original; compatible con vLLM, SGLang, TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship ultra-sparse de la serie Qwen4 para aplicaciones agénticas de largo horizonte |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (MoE multimodal de ~35B) para ampliar la comparativa.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw están destinadas a entornos con memoria limitada; la divergencia KL aumenta de forma monótona al bajar de 3,50 a 2,75 bpw (Mean KL de 0,146 a 0,251).
- La evaluación de precisión solo cubre WikiText-2, chat y texto reservado; no se han publicado resultados de benchmarks estándar ni evaluaciones de alucinación.
- Los idiomas soportados no están documentados en la información disponible.
- El tamaño del repositorio (93,9 GB) incluye múltiples variantes y tablas n-gram; es necesario descargar selectivamente los archivos con `--include`.
- La cuantización GGUF está orientada a llama.cpp; para vLLM, SGLang o TokenSpeed debe usarse el modelo base en formato Transformers.
- La licencia Apache-2.0 se hereda del modelo base; no se documentan restricciones adicionales del autor de la cuantización.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos de referencia dentro del repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `tensor-allocation/`, `LICENSE`
