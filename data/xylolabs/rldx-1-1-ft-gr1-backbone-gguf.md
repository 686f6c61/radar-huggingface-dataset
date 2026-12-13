# Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF

## Resumen

RLDX-1.1-FT-GR1-Backbone-GGUF es una exportación cuantizada en formato GGUF del backbone visión-lenguaje del modelo RLWRLD/RLDX-1.1-FT-GR1, publicada por Xylolabs. No se trata de un modelo conversacional ni de un policy de robótica completo: contiene únicamente el tronco Qwen3-VL (18 capas de decoder y la torre de visión de 27 bloques), sin el módulo de movimiento, la compresión de tokens, los tokens de cognición, la cabeza de acción ni el bucle de denoising del modelo original.

El propósito de esta exportación es la extracción de embeddings y estados ocultos de la capa 17, no la generación de texto ni el captioning. El `lm_head` almacenado no está adaptado a la capa 17, por lo que las respuestas de texto e imagen no son utilizables; de hecho, el propio backbone BF16 sin cuantizar obtiene 0/33 en la comprobación de chat de 33 ítems.

Es relevante para desarrolladores que necesiten ejecutar la parte visual y de representación del modelo en `llama.cpp` con requisitos de memoria reducidos (desde 2,0 GB en Q2_K hasta 5,0 GB en Q8_0), por ejemplo para pipelines de feature extraction multimodal o para validar el proceso de cuantización antes de desplegar el policy completo en otras plataformas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje Qwen3-VL (18 capas de decoder, torre de visión de 27 bloques), backbone-only |
| Parámetros totales | 4.732.314.112 (según safetensors del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS, Q2_K; proyector de visión en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | rlwrld-model-license-v2.0 (other) |
| Formato de pesos | GGUF (llama.cpp); sidecar mmproj e imatrix |

## Arquitectura y entrenamiento

El modelo base RLDX-1.1-FT-GR1 parte de Qwen3-VL-8B-Instruct y lo trunca a 18 capas de decoder para alimentar su cabeza de acción MSAT. Esta exportación conserva ese tronco truncado y la torre de visión de 27 bloques sin modificaciones respecto al checkpoint original (revisión `f239edbf3330573660af136295a5476c0db6df6c`). Se omiten 183 tensores que suman 2.656.163.744 bytes de payload: módulo de movimiento de visión (12 tensores), tokens de cognición (1), MSAT (154), slabs de embodiment (14) y el token de máscara y embedding de posición del modelo de acción (2). La compresión de tokens no tiene pesos asociados y el bucle de denoising pertenece al modelo de acción.

La cuantización se realizó con el pipeline Tensix BFP-GPTQ de Xylolabs, empleando una importance matrix (`RLDX-1.1-FT-GR1-Backbone.imatrix.gguf`) para guiar la asignación de bits. En Q4_K_M, las clases por tensor son: atención Q4_K/Q6_K, MLP Q4_K/Q6_K, embeddings de tokens Q4_K, LM head Q6_K y RMSNorm en F32. La fidelidad se mide mediante divergencia KL y acuerdo top-1 frente al backbone BF16 extraído, junto con similitud coseno y RMSE normalizado de los embeddings de la capa 17 sobre 12 sondas de robótica, multilingüe y código.

## Capacidades

- Extracción de embeddings y estados ocultos de la capa 17 del backbone Qwen3-VL truncado, mediante `llama-server --embeddings --pooling mean`.
- Procesamiento de entrada multimodal (texto e imagen) a nivel de forward pass con el proyector de visión cargado vía `--mmproj`; sirve para verificar la carga y ejecución, no para generar descripciones de imagen.
- Feature extraction para pipelines de visión-lenguaje que necesiten representaciones intermedias del backbone.
- No soporta generación de texto utilizable: el `lm_head` no está adaptado a la capa 17 y el modelo BF16 sin cuantizar obtiene 0/33 en la comprobación de chat.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking utilizable.
- No produce acciones de robot: el módulo de movimiento, la cabeza de acción y el bucle de denoising están omitidos y `llama.cpp` no puede ejecutarlos.
- Capacidades multilingües: no disponibles como funcionalidad verificable en esta exportación.

## Casos de uso

- Extracción de embeddings para búsqueda y recuperación multimodal: usar `llama-server --embeddings --pooling mean` con Q4_K_M (2,957 GB) para generar representaciones de la capa 17 de textos e imágenes y alimentar un índice vectorial, aprovechando la alta similitud coseno (0,99976) frente al backbone BF16.
- Validación de pipelines de cuantización: comparar la divergencia KL y el acuerdo top-1 de cada rung (Q8_0 a Q4_K_M) frente al BF16 de referencia para decidir qué nivel de compresión es aceptable antes de desplegar el policy completo en otra plataforma.
- Investigación en robótica con recursos limitados: ejecutar el backbone visión-lenguaje en una GPU de consumo para estudiar las representaciones internas del modelo RLDX sin necesidad de cargar los 2,65 GB de tensores del módulo de acción.
- Prototipado de sistemas de percepción visual: cargar el modelo con `--mmproj` en BF16 o Q8_0 para verificar la integración del proyector de visión en `llama.cpp` y medir latencia de forward pass en el hardware objetivo.
- Distilación y adaptación downstream: congelar el backbone cuantizado como extractor de características y entrenar cabezas ligeras específicas (clasificación, regresión) sobre los estados ocultos de la capa 17.
- Despliegue en entornos con memoria restringida: emplear IQ3_XXS (2,044 GB) o Q2_K (2,010 GB) en dispositivos con poca VRAM para tareas de feature extraction donde la pérdida de fidelidad (no publicada para estos rungs) sea tolerable.
- Benchmarking de tooling GGUF: evaluar el soporte `qwen3vl` de `llama.cpp` y el rendimiento de `llama-mtmd-cli` con el sidecar de visión en distintas configuraciones de cuantización.

## Benchmarks y rendimiento

| Quant | Tamaño | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | KL media | Emb. capa 17 cos (nRMSE) | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 5,035 GB | 0,00817 / 93,59% | 0,00696 / 93,71% | 0,00853 / 93,35% | 0,00789 | 0,99997 (0,0081) | 0/33 (0/7) |
| Xylolabs Q6_K | 3,888 GB | 0,01085 / 92,91% | 0,00944 / 92,89% | 0,01161 / 93,12% | 0,01063 | 0,99997 (0,0078) | 0/33 (0/7) |
| Xylolabs Q5_K_M | 3,409 GB | 0,01848 / 91,17% | 0,01460 / 91,58% | 0,01965 / 90,90% | 0,01758 | 0,99993 (0,0115) | 0/33 (0/7) |
| Xylolabs Q4_K_M | 2,957 GB | 0,05241 / 84,57% | 0,03754 / 86,06% | 0,05364 / 84,25% | 0,04786 | 0,99976 (0,0212) | 0/33 (0/7) |

El control de auto-KL en BF16 es 0,000000 con 99,99% de top-1. El backbone BF16 sin cuantizar obtiene 0/33 en la comprobación de chat (0/7 en la de 7 ítems), por lo que la fidelidad de cuantización se mide directamente sobre la KL de logits y los embeddings de la capa 17. Los rungs por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS, Q2_K) no tienen métricas de fidelidad publicadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 2,0 GB (Q2_K) hasta 5,0 GB (Q8_0); Q4_K_M requiere 2,957 GB y Q5_K_M 3,409 GB. El proyector de visión añade 1,163 GB (BF16) o 0,752 GB (Q8_0) si se carga con `--mmproj`.
- GPU recomendadas: cualquier GPU con al menos 3-6 GB de VRAM para los rungs pequeños; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter (A100, H100) son suficientes para todos los tamaños. El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones publicadas, incluidas tarjetas de 4 GB con los rungs IQ3_XXS y Q2_K.
- Opciones de despliegue: `llama.cpp` con soporte `qwen3vl` (requisito explícito). `llama-server` con `--embeddings --pooling mean` para extracción de embeddings y `llama-mtmd-cli` con `--mmproj` para verificación multimodal. No se indica compatibilidad con vLLM, TGI, Ollama u otros motores.
- Latencia y throughput estimados: no disponibles. Las comprobaciones de carga del proyector devolvieron HTTP 200 con 32 tokens tanto en BF16 como en Q8_0, sin datos de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RLDX-1.1-FT-GR1-Backbone-GGUF (este) | 4,73 B | no disponible | rlwrld-model-license-v2.0 | GGUF | Backbone-only, sin generación ni acciones |
| RLWRLD/RLDX-1.1-FT-GR1 | no disponible | no disponible | rlwrld-model-license-v2.0 | safetensors | Policy de robótica completo con MSAT, módulo de movimiento y cabeza de acción |
| Qwen3-VL-8B-Instruct | ~8 B | no disponible | no disponible | safetensors | Modelo original completo; el RLDX lo trunca a 18 capas sin readaptar el `lm_head` |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada. La comparación con otros backbones GGUF de la misma categoría no está disponible.

## Limitaciones y advertencias

- No es un modelo conversacional: el `lm_head` no está adaptado a la capa 17 y las respuestas de texto e imagen no son utilizables. El propio BF16 obtiene 0/33 en la comprobación de chat.
- No produce acciones de robot: el módulo de movimiento, la compresión de tokens, los tokens de cognición, la cabeza de acción y el bucle de denoising están omitidos y `llama.cpp` no puede ejecutarlos.
- Licencia rlwrld-model-license-v2.0 (other): es necesario revisar `LICENSE.md` antes de cualquier uso comercial; las restricciones concretas no están detalladas en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe en producción.
- Longitud de contexto no documentada.
- Los rungs por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS, Q2_K) no tienen métricas de fidelidad publicadas; su degradación respecto a BF16 es desconocida.
- Riesgo de sesgos y alucinaciones del modelo base no evaluado en esta exportación; al no generar texto, el riesgo se traslada a los sistemas downstream que consuman los embeddings.
- Requiere una versión de `llama.cpp` con soporte `qwen3vl`; versiones anteriores no cargarán el modelo.
- El repositorio ocupa 31,6 GB, aunque cada archivo individual es mucho menor; conviene descargar solo el rung necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-FT-GR1/tree/f239edbf3330573660af136295a5476c0db6df6c
- Policy completo en Tenstorrent Tensix: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix
- Repositorio Tensix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Listado de tensores omitidos: OMITTED-TENSORS.tsv (incluido en el repositorio)
- Licencia: LICENSE.md (incluido en el repositorio)
