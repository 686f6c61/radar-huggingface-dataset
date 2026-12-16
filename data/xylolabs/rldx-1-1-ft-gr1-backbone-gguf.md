# Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF

## Resumen

RLDX-1.1-FT-GR1-Backbone-GGUF es una exportación cuantizada en formato GGUF del backbone visión-lenguaje de RLWRLD/RLDX-1.1-FT-GR1, un modelo orientado a robótica construido sobre la arquitectura Qwen3-VL. El autor de esta exportación es Xylolabs, que distribuye únicamente el backbone (18 capas de decoder y la torre de visión de 27 bloques), omitiendo el módulo de movimiento, la compresión de tokens, los tokens de cognición, la cabeza de acción y el bucle de denoising del modelo original. El resultado son 4.732.314.112 parámetros en pesos completos, empaquetados en 10 cuantizaciones GGUF distintas más dos proyectores de visión y una matriz de importancia.

La relevancia de este repositorio no reside en la generación de texto ni en la descripción de imágenes, sino en la extracción de representaciones: los archivos están pensados para obtener embeddings o estados ocultos de la capa 17. La model card advierte explícitamente de que el `lm_head` almacenado no está adaptado a la capa 17, por lo que las respuestas de texto e imagen no son utilizables, y de que `llama.cpp` no puede ejecutar los módulos omitidos, de modo que el modelo no produce acciones de robot. Con 2814 descargas y una licencia propia (rlwrld-model-license-v2.0), es un artefacto técnico de nicho para pipelines de visión por computador y robótica que necesiten features del backbone en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (backbone visión-lenguaje: 18 capas de decoder y torre de visión de 27 bloques) |
| Parametros totales | 4.732.314.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS, Q2_K; proyectores de visión en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | rlwrld-model-license-v2.0 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp), con sidecar mmproj e imatrix |

## Arquitectura y entrenamiento

El modelo base es RLWRLD/RLDX-1.1-FT-GR1, un sistema de política robótica que parte de un backbone Qwen3-VL y le añade módulos específicos: un módulo de movimiento en la torre de visión, compresión de tokens, tokens de cognición, una cabeza de acción y un bucle de denoising. Esta exportación conserva únicamente el backbone (18 capas de decoder y 27 bloques de visión, sin cambios respecto al checkpoint original) y omite 183 tensores que suman 2.656.163.744 bytes de payload: 12 tensores del módulo de movimiento de visión (4.245.760 bytes), 1 tensor de tokens de cognición (524.288 bytes), 154 tensores de MSAT (2.489.253.536 bytes), 14 tensores de embodiment slabs (158.991.360 bytes) y 2 tensores de máscara y embedding de posición del modelo de acción (3.148.800 bytes). La compresión de tokens no tiene pesos asociados y el bucle de denoising pertenece al modelo de acción.

La cuantización se ha realizado con una matriz de importancia (imatrix) propia de Xylolabs, lo que según la model card introduce una diferencia de +224 bytes en Q4_K_M respecto al baseline estándar de `llama.cpp`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable de esta exportación es la calibración con imatrix y la publicación de métricas de fidelidad por cuantización (KL y top-1 sobre WikiText-2, chat y texto reservado, además de 12 sondas de embeddings de capa 17), medidas en una NVIDIA H200 con `llama.cpp` y `-ngl 99`.

## Capacidades

- Extracción de embeddings y estados ocultos de la capa 17 del backbone, que es el uso previsto según la model card.
- Carga multimodal con el proyector de visión (`--mmproj`) para verificar la carga y la ejecución forward, no para generar descripciones de imágenes.
- Procesamiento de texto e imagen a nivel de features, con pooling configurable (`--pooling mean`).
- No genera texto utilizable ni descripciones de imágenes: el `lm_head` almacenado no está adaptado a la capa 17.
- No produce acciones de robot: los módulos de acción, movimiento, compresión de tokens y denoising no están incluidos y `llama.cpp` no puede ejecutarlos.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponible en esta exportación (no es un modelo conversacional funcional).
- Modo thinking: no disponible.

## Casos de uso

- Extracción de features para clasificación downstream: usar `llama-server --embeddings --pooling mean` para obtener vectores de la capa 17 y entrenar clasificadores ligeros sobre ellos, aprovechando la fidelidad de coseno de 0.99997 en Q8_0 y Q6_K.
- Búsqueda semántica y recuperación de información: indexar embeddings de documentos o imágenes con la cuantización Q5_K_M (3.409 GB) para equilibrar tamaño y fidelidad (KL medio 0.01758).
- Pipeline de visión por computador en robótica: alimentar el backbone con imágenes y texto para obtener representaciones que sirvan de entrada a cabezas de acción entrenadas por separado, ya que el modelo original no se puede ejecutar en `llama.cpp`.
- Validación de cuantizaciones: comparar el impacto de Q8_0 frente a Q4_K_M o Q2_K en tareas de retrieval o clustering usando las métricas de KL y coseno publicadas como referencia.
- Despliegue en entornos con memoria limitada: usar IQ3_XXS (2.044 GB) o Q2_K (2.010 GB) cuando la VRAM sea escasa, aceptando una caída de fidelidad (KL medio 0.38 y 0.42 respectivamente).
- Investigación en representaciones multimodales: estudiar los estados ocultos de la capa 17 con el proyector de visión Q8_0 (0.752 GB) para analizar cómo se alinean texto e imagen en el backbone.
- Prototipado de sistemas de percepción robótica: usar el backbone como extractor de features congelado mientras se desarrolla la cabeza de acción y el bucle de denoising en otro framework.

## Benchmarks y rendimiento

Métricas de fidelidad de cuantización medidas en NVIDIA H200 con `llama.cpp` (`-ngl 99`) frente al backbone BF16 extraído:

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | KL medio | Coseno emb. capa 17 (nRMSE) | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 5.035 GB | 0.00817 / 93.59% | 0.00696 / 93.71% | 0.00853 / 93.35% | 0.00789 | 0.99997 (0.0081) | 0/33 (0/7) |
| Q6_K | 3.888 GB | 0.01085 / 92.91% | 0.00944 / 92.89% | 0.01161 / 93.12% | 0.01063 | 0.99997 (0.0078) | 0/33 (0/7) |
| Q5_K_M | 3.409 GB | 0.01848 / 91.17% | 0.01460 / 91.58% | 0.01965 / 90.90% | 0.01758 | 0.99993 (0.0115) | 0/33 (0/7) |
| Q4_K_M | 2.957 GB | 0.05241 / 84.57% | 0.03754 / 86.06% | 0.05364 / 84.25% | 0.04786 | 0.99976 (0.0212) | 0/33 (0/7) |
| IQ4_NL | 2.840 GB | 0.06659 / 82.80% | 0.04620 / 84.40% | 0.06624 / 82.64% | 0.05968 | 0.99967 (0.0245) | 0/33 (0/7) |
| IQ4_XS | 2.714 GB | 0.06818 / 82.74% | 0.04708 / 84.84% | 0.06851 / 82.41% | 0.06125 | 0.99968 (0.0243) | 0/33 (0/7) |
| Q3_K_M | 2.464 GB | 0.15683 / 74.42% | 0.11101 / 76.59% | 0.15626 / 73.98% | 0.14137 | 0.99924 (0.0373) | 0/33 (0/7) |
| IQ3_M | 2.349 GB | 0.22450 / 69.14% | 0.16075 / 72.04% | 0.21851 / 70.51% | 0.20126 | 0.99889 (0.0451) | 0/33 (0/7) |
| IQ3_XXS | 2.044 GB | 0.41096 / 60.06% | 0.31636 / 61.85% | 0.41438 / 58.48% | 0.38057 | 0.99785 (0.0631) | 0/33 (0/7) |
| Q2_K | 2.010 GB | 0.46331 / 60.02% | 0.33025 / 63.42% | 0.46724 / 58.74% | 0.42027 | 0.99728 (0.0718) | 0/33 (0/7) |

La columna "Respuestas" muestra 0/33 (0/7) en todas las cuantizaciones, lo que confirma que el modelo no produce respuestas de texto o imagen utilizables. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2.010 GB (Q2_K) y 5.035 GB (Q8_0) para los pesos, más overhead de contexto y del proyector de visión (0.752 GB en Q8_0 o 1.163 GB en BF16).
- GPU recomendadas: NVIDIA H200 para las mediciones publicadas; cualquier GPU con al menos 6-8 GB de VRAM puede ejecutar las cuantizaciones bajas.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070) usando Q4_K_M o inferiores; Q8_0 requiere unos 6 GB solo para pesos.
- Opciones de despliegue: `llama.cpp` con soporte `qwen3vl`, `llama-server --embeddings --pooling mean` para extracción, `llama-mtmd-cli` con `--mmproj` para comprobaciones multimodales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-1.1-FT-GR1-Backbone-GGUF (este) | 4.732.314.112 | no disponible | KL medio 0.00789 en Q8_0; embeddings cos 0.99997 | rlwrld-model-license-v2.0 | GGUF en Hugging Face |
| RLWRLD/RLDX-1.1-FT-GR1 (base) | no disponible | no disponible | no disponible | rlwrld-model-license-v2.0 | Hugging Face |
| Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El `lm_head` almacenado no está adaptado a la capa 17: las respuestas de texto e imagen no son utilizables (0/33 respuestas válidas en todas las cuantizaciones).
- No produce acciones de robot: los módulos de movimiento, compresión de tokens, tokens de cognición, cabeza de acción y bucle de denoising están omitidos y `llama.cpp` no puede ejecutarlos.
- Uso previsto restringido a extracción de embeddings o estados ocultos de la capa 17.
- Las cuantizaciones por debajo de 4.5 bpw (IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS, Q2_K) están pensadas para entornos con memoria limitada y sufren una caída notable de fidelidad (KL medio de 0.06125 a 0.42027).
- Licencia rlwrld-model-license-v2.0: es necesario revisar LICENSE.md para conocer las restricciones de uso comercial.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto o idioma: no disponible (el modelo no es conversacional en esta exportación).
- Requiere `llama.cpp` con soporte `qwen3vl`; versiones anteriores no cargarán el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-FT-GR1/tree/f239edbf3330573660af136295a5476c0db6df6c
- Política robótica completa: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Lista de tensores omitidos: OMITTED-TENSORS.tsv (en el repositorio de Hugging Face)
- Benchmarks completos: BENCHMARKS.md (en el repositorio de Hugging Face)
