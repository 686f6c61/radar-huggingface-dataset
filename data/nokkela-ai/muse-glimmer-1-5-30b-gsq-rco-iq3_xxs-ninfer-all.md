# nokkela-ai/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all

## Resumen

Muse Glimmer 1.5 30B es un modelo denso de 30.000 millones de parámetros desarrollado por Meta que procesa texto, imágenes y vídeo. Esta ficha corresponde a una conversión de cuantización publicada por nokkela-ai para el runtime NInfer-all, derivada del GGUF GSQ-RCO IQ3_XXS de ISTA-DASLab, que a su vez parte del modelo base de Meta. La cuantización emplea precisión mixta con 13 formatos ggml elegidos matriz por matriz y un promedio de 3,00 bits por peso.

El artefacto empaqueta en un único archivo los pesos de texto cuantizados, la torre de visión de Meta y el drafter DFlash2 (decodificación especulativa). Con 15,13 GiB de pesos, el modelo cabe en una GPU de 16 GB en Linux, lo que lo hace relevante para despliegues de visión y lenguaje de contexto largo en hardware de consumo. El repositorio ocupa 16,2 GB y el pipeline declarado es image-text-to-text.

La licencia es Apache 2.0 y la región declarada es la Unión Europea. No se dispone de datos sobre idiomas soportados ni de resultados de benchmarks propios de esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y vídeo) con torre de visión y drafter DFlash2 |
| Parámetros totales | 30B (modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (según la comparativa de la model card) |
| Tipos de cuantización | IQ3_XXS con precisión mixta GSQ-RCO: 13 formatos ggml, 3,00 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v4 (.ninfer, 15,13 GiB); origen GGUF (IQ3_XXS) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros con capacidades multimodales: lee texto, imágenes y vídeo. La conversión de nokkela-ai no altera la arquitectura, sino que aplica una cuantización de precisión mixta (GSQ-RCO) sobre el GGUF IQ3_XXS de ISTA-DASLab, seleccionando formato por matriz entre 13 variantes ggml. El paquete integra además la torre de visión de Meta (procedente de su release NVFP4) y el drafter DFlash2 para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí menciona que ISTA-DASLab evaluó el GGUF de origen en llama.cpp con esfuerzo de razonamiento `xhigh`, y que el modelo base incluye un modo de razonamiento configurable.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo configurable (la evaluación de referencia usó `xhigh`).
- Comprensión de imágenes y vídeo (pipeline image-text-to-text).
- Razonamiento matemático y de código de alto nivel (ver benchmarks).
- Decodificación especulativa mediante el drafter DFlash2 incluido en el paquete.
- Contexto largo de hasta 131.072 tokens, con soporte de imágenes dentro de ese contexto.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en GPU de consumo: con 12,4 GiB de pesos en VRAM (más 2,5 GiB de memoria host para la tabla de tokens), el modelo cabe en una tarjeta de 16 GB y puede atender consultas sobre imágenes y texto en un equipo local.
- Análisis de documentos largos con imágenes: la ventana de 131.072 tokens permite procesar informes extensos con figuras o capturas incrustadas en una sola pasada.
- Razonamiento matemático y científico asistido: los resultados de AIME25 (98,96) y GPQA-Diamond (90,40) lo hacen adecuado para resolución de problemas complejos con verificación posterior.
- Generación y revisión de código: LiveCodeBench v6 de 91,62 sugiere buen rendimiento en tareas de programación competitiva y análisis de código.
- Procesamiento de vídeo para extracción de información: el pipeline image-text-to-text con soporte de vídeo permite describir o resumir clips en flujos locales.
- Despliegue en estaciones de trabajo con RTX 3090, 4090 o Tesla V100: la model card indica ventajas de velocidad de prompt del 34-37% frente al artefacto NVFP4 en estas tarjetas.
- Servicio con múltiples peticiones en 24 GB: en una tarjeta de 24 GB el artefacto deja margen para más contexto y peticiones en paralelo que la variante NVFP4.

## Benchmarks y rendimiento

Resultados del GGUF de origen medidos por ISTA-DASLab en llama.cpp con esfuerzo de razonamiento `xhigh`:

| Benchmark | Este GGUF (IQ3_XXS) | Base BF16 |
|---|---|---|
| AIME25 | 98,96 | 100,00 |
| GPQA-Diamond | 90,40 | 90,74 |
| LiveCodeBench v6 | 91,62 | no disponible |

Rendimiento de inferencia comparado con el artefacto NVFP4 de la misma familia (datos de la model card):

| Escenario | Este artefacto (IQ3_XXS) | NVFP4 |
|---|---|---|
| RTX 4090, prompt 4.096 tokens (primer token / decode / con drafts) | 1,3 s / 91,2 tok/s / 193,1 tok/s | 1,7 s / 68,1 tok/s / 173,4 tok/s |
| RTX 4090, prompt 64.000 tokens | 20,8 s / 85,7 tok/s / 172,3 tok/s | 28,6 s / 64,9 tok/s / 185,3 tok/s |
| RTX 5090, prompt 4.096 tokens | 0,95 s / 134,3 tok/s / 273,6 tok/s | 0,42 s / 117,2 tok/s / 280,7 tok/s |
| RTX 5090, prompt 64.000 tokens | 16,0 s / 123,2 tok/s / 241,9 tok/s | 8,1 s / 108,8 tok/s / 265,7 tok/s |
| NLL medio en 2.309 tokens de WikiText (menor es mejor) | 1,9545 | 1,7407 |

## Requisitos de hardware

- VRAM para pesos: 12,4 GiB (incluye torre de visión y drafter), más 2,5 GiB de memoria host para la tabla de tokens.
- Tarjeta mínima para 131.072 tokens con imágenes: 16 GB en Linux.
- GPU recomendadas por la model card: RTX 3090, RTX 4090, RTX 5090, Tesla V100, A100, RTX PRO 6000.
- Cabe en GPU de consumo: sí, desde 16 GB (RTX 4090, RTX 5090 y similares).
- Runtime: exclusivamente NInfer-all 2026-12-22.1 o posterior (Linux o Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Throughput medido: hasta 193,1 tok/s con drafts en RTX 4090 (prompt de 4.096 tokens) y 273,6 tok/s en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| Este artefacto (Muse Glimmer 1.5 30B IQ3_XXS NInfer-all) | 30B denso | 131.072 | 3,00 bits medios, 13 formatos ggml | Apache 2.0 | NInfer-all |
| Muse Glimmer 1.5 30B NVFP4 NInfer-all | 30B denso | 131.072 | NVFP4 (4 bits) | Apache 2.0 | NInfer-all |
| Muse Glimmer 1.5 30B GSQ-RCO GGUF (ISTA-DASLab) | 30B denso | no disponible | IQ3_XXS GGUF | Apache 2.0 | llama.cpp |
| Muse Glimmer 1.5 30B Uncensored NVFP4 NInfer-all | 30B denso | 131.072 | NVFP4 | Apache 2.0 | NInfer-all |

Frente al NVFP4, este artefacto ocupa menos VRAM (12,4 GiB frente a 17,8 GiB), permite 16 GB como tarjeta mínima y es más rápido en prompts en RTX 3090/4090 y V100, pero tiene peor NLL (1,9545 frente a 1,7407) y prompts más lentos en Blackwell.

## Limitaciones y advertencias

- Dependencia exclusiva del runtime NInfer-all: no funciona en llama.cpp, vLLM, Ollama ni TGI, lo que limita la portabilidad.
- Pérdida de calidad frente a BF16 y NVFP4: el NLL en WikiText es 1,9545 frente a 1,7407 del NVFP4 y los benchmarks caen ligeramente respecto al base BF16 (AIME25 98,96 frente a 100,00).
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el modelo base de Meta incluye rechazos por defecto (existe una variante "Uncensored").
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el runtime NInfer-all y el proyecto dependen de financiación externa según el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.
- El contexto de 131.072 tokens con imágenes requiere al menos 16 GB de VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all
- GGUF de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Pesos NInfer v4: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all/blob/main/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-ninferall-v4.ninfer
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-22.1
- Guía de configuración: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html#gsq-rco-iq3_xxs
- Artefacto NVFP4 comparable: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all
- Artefacto Uncensored: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all
- Contacto del autor: https://selit.ski/#contact
