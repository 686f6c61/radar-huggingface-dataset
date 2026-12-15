# Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8

## Resumen

Este repositorio contiene los pesos cuantizados de Qwen2.5-14B-Instruct-1M preparados específicamente para aceleradores Tenstorrent Tensix (NPU Wormhole y Blackhole), empaquetados en el formato de tiles que espera el runtime `tensix-runner`. El autor, Xylolabs, aplica una cuantización de bloque en coma flotante (block-floating-point, BFP) sobre el modelo base de Alibaba Qwen, reduciendo el peso en disco de los 27,8 GB del repositorio a 17,161 GB en la variante BFP8 y a 13,764 GB en BFP4. La relevancia de esta publicación radica en que habilita la inferencia de un modelo de 14B con contexto de hasta 1 millón de tokens sobre hardware NPU no-GPU, un nicho hasta ahora muy poco cubierto por la comunidad open source.

El modelo hereda del base Qwen2.5-14B-Instruct-1M su arquitectura Transformer densa, su ventana de contexto extendida (1M tokens) y su licencia Apache 2.0, pero los pesos no son directamente cargables en Transformers: están empaquetados en tiles Tensix y requieren el runtime propietario `tensix-runner` o el proceso de desempaquetado de `tensix-bfp-gptq` para volver a un grid safetensors BF16. El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-14B-Instruct-1M) |
| Parametros totales | 14B (heredados del base; el recuento no está verificado en este repo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1.000.000 tokens (heredada del base 1M) |
| Tipos de cuantizacion | Block-floating-point: bfloat8_b (BFP8) y bfloat4_b + bfloat8_b mixto (BFP4); resto en bf16 |
| Idiomas soportados | en (etiquetado en el repo; el base soporta multilingüe, pero aquí solo se declara inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (BFP packed); conversión a safetensors BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

Los pesos derivan del Qwen2.5-14B-Instruct-1M, un Transformer denso de 14.000 millones de parámetros con atención completa y ventana de contexto de 1 millón de tokens, entrenado por el equipo Qwen con datos multilingües y ajuste por instrucciones. Sobre ese base, Xylolabs aplica una cuantización por bloques en formato block-floating-point orientada a las unidades Tensix: en la variante BFP8 se cuantizan a `bfloat8_b` las capas de atención y MLP, dejando el resto en bf16; en la variante BFP4 se cuantizan a `bfloat4_b` las proyecciones gate y up del MLP, a `bfloat8_b` la atención y la proyección down del MLP, y el resto permanece en bf16. Los pesos se empaquetan en tiles Tensix para Wormhole y Blackhole.

La calidad de la cuantización se evalúa con la divergencia KL media frente a BF16 sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,00197 para BFP8 y 0,07850 para BFP4. No se documentan en la información disponible datos sobre el proceso de entrenamiento original del base (número de tokens, composición del dataset, RLHF/DPO), más allá de lo que publique la model card de Qwen.

## Capacidades

- Generación de texto en inglés con contexto largo de hasta 1M tokens (heredado del base 1M).
- Razonamiento, matemáticas y generación de código (capacidades del base Qwen2.5-14B-Instruct-1M).
- Instrucciones y conversación multi-turno (modelo Instruct).
- Inferencia sobre NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner` (commit `e4361257` o posterior).
- Conversión a formato Transformers mediante el desempaquetado a grid BF16 safetensors con `tensix-bfp-gptq`.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito específicas de este empaquetado.

## Casos de uso

- Inferencia en NPU Tenstorrent: desplegar Qwen2.5-14B-Instruct-1M sobre tarjetas Wormhole o Blackhole sin GPU, usando `tensix-runner` con los pesos BFP8 o BFP4 empaquetados en tiles.
- Procesamiento de documentos largos: aprovechar la ventana de 1M tokens para resumir, extraer información o responder preguntas sobre libros, contratos o bases de código extensas en una sola pasada.
- Evaluación de cuantización BFP: comparar la degradación de calidad (KL media 0,00197 en BFP8 frente a 0,07850 en BFP4) para decidir el compromiso entre tamaño (17,161 GB vs 13,764 GB) y fidelidad.
- Investigación en hardware alternativo: estudiar el rendimiento de modelos de 14B en aceleradores Tensix como banco de pruebas para arquitecturas NPU no-GPU.
- Prototipado de asistentes de código y razonamiento: usar el modelo como backend de generación en pipelines de desarrollo, siempre que el entorno disponga de NPU Tenstorrent o se desempaquete a BF16 para Transformers.
- Despliegue en entornos con restricciones de memoria: la variante BFP4 reduce el peso a 13,764 GB, útil en nodos con presupuesto de memoria ajustado en NPU Wormhole/Blackhole.
- Conversión y reempaquetado: emplear `tensix-bfp-gptq` para desempaquetar a safetensors BF16 y reutilizar el modelo en frameworks estándar (Transformers, vLLM) fuera de Tenstorrent.

## Benchmarks y rendimiento

| Metrica | BFP8 packed | BFP4 packed |
|---|---:|---:|
| Tamano en disco (GB) | 17,161 | 13,764 |
| KL media frente a BF16 | 0,00197 | 0,07850 |
| Posiciones evaluadas | 16.184 (WikiText-2 test + Wikipedia coreano) | 16.184 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de calidad son las métricas KL frente a BF16 recogidas en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (unidades Tensix); no está pensado para GPU convencional en su formato empaquetado.
- VRAM/memoria estimada: no disponible de forma explícita; el peso en disco es 17,161 GB (BFP8) y 13,764 GB (BFP4), más overhead de activaciones y KV cache para contexto de hasta 1M tokens.
- GPU recomendadas: no aplica en formato Tensix; tras desempaquetar a BF16 safetensors, el modelo de 14B requeriría aproximadamente 28 GB en BF16 (estimación basada en el tamaño del repo, 27,8 GB), por lo que cabría en A100 40/80 GB, H100 o RTX 4090 con cuantización adicional.
- Cabe en consumer GPU: no en su formato Tensix; en BF16 tras desempaquetar, no cabe en GPUs de 24 GB sin cuantización adicional.
- Opciones de despliegue: `tensix-runner` (runtime oficial del repo) para NPU; Transformers tras desempaquetar con `tensix-bfp-gptq`; vLLM, llama.cpp, Ollama o TGI no están documentados para este empaquetado.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct-1M Tensix BFP8/BFP4 | 14B | 1M | Tiles Tensix BFP | Apache 2.0 | NPU Tenstorrent Wormhole/Blackhole |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14B | 1M | safetensors BF16 | Apache 2.0 | GPU/CPU |
| Qwen2.5-14B-Instruct (sin 1M) | 14B | 128K aprox. | safetensors BF16 | Apache 2.0 | GPU/CPU |

La diferencia clave frente al base es el formato y el hardware objetivo: este repo no es directamente comparable en rendimiento porque está empaquetado para Tensix y su calidad se mide por KL frente a BF16, no por benchmarks de tareas. No se dispone de datos de modelos equivalentes empaquetados para Tensix en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no son cargables directamente en Transformers: requieren `tensix-runner` o el desempaquetado previo con `tensix-bfp-gptq`.
- La variante BFP4 introduce una divergencia KL media de 0,07850 frente a BF16, sustancialmente mayor que la de BFP8 (0,00197); puede degradar tareas sensibles a precisión.
- El repo solo declara inglés como idioma, aunque el base es multilingüe; la evaluación KL incluye coreano, pero no se garantiza soporte oficial de otros idiomas en este empaquetado.
- Riesgo de alucinación inherente al modelo base de 14B; no se documentan mitigaciones específicas en este repo.
- El contexto de 1M tokens implica un coste elevado de KV cache; no se documentan requisitos de memoria para contextos extremos.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente de Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent.
- Dependencia de una versión concreta de `tensix-runner` (commit `e4361257` o posterior); versiones anteriores pueden no cargar los tiles.
- El recuento de parámetros no está verificado en este repo; el tamaño de 14B se hereda del base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Benchmarks del repo: ./BENCHMARKS.md (referenciado en la model card)
