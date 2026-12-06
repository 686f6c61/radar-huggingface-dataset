# Sekhmetbenjamin/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una versión "abliterated" (sin censura en las capas de rechazo) del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario Sekhmetbenjamin (SC117). Se trata de una arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, a la que se le añade un módulo de n-gram PLE por capa de 20.480 millones de parámetros adicionales, visión y decodificación especulativa multi-token (MTP). El modelo base es multimodal (pipeline image-text-to-text) y está orientado a contexto largo y razonamiento.

La modificación principal consiste en un "tensor-transplant" in-place sobre el formato nativo `strata_v1.2`: se abliteran únicamente los 52 escritores densos y 6.656 bloques `down_proj` de expertos enrutados en las capas L8–L33, manteniendo el resto de tensores byte-idénticos al original. El objetivo es eliminar los mecanismos de rechazo para tareas de red-teaming y generación sin restricciones, preservando el rendimiento del modelo oficial.

Es relevante ahora porque combina tres tendencias recientes: modelos MoE de gran contexto, cuantización nativa de nueva generación (bloques FWHT-128 S8_K a S1.5) y variantes "uncensored" para investigación en seguridad. La licencia es Apache 2.0 y el repo ocupa 96,9 GB. El modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con n-gram PLE por capa, visión y MTP (mixture of experts) |
| Parámetros totales | 35.000 millones (MoE) + 20.480 millones en PLE por capa; dato real de safetensors: 20.480.395.008 |
| Parámetros activos | ~3.000 millones (3B activos según nombre y model card) |
| Longitud de contexto | Hasta 1M tokens (según referencias a "1M" en los packs GGUF companion) |
| Tipos de cuantización | Nativa `strata_v1.2` con bloques FWHT-128: S8_K, S6_K, S5_K, S4_K, S2_E8P, S1.5; packs Ultra, Balanced, Compact; tiers GGUF UD-IQ2_XS a UD-Q8_K_XL |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` nativo (strata_v1.2); GGUF en repos companion (UD-GGUF, GSQ-RCO-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y ~3B activos, al que se incorpora un módulo de n-gram PLE (probablemente "per-layer embedding" o componente de n-gramas por capa) de 20.480 millones de parámetros, visión (image-text-to-text), decodificación especulativa multi-token (MTP) y un mecanismo "Loop". La variante Strata aplica un tensor-transplant in-place sobre el formato nativo `strata_v1.2`, re-codificando los tensores abliterados en bloques FWHT-128 (S8_K / S6_K / S5_K / S4_K / S2_E8P / S1.5) con escalas de suavizado WSP por experto preservadas byte a byte.

El proceso de abliteración se limita a los 52 escritores densos y 6.656 bloques `down_proj` de expertos enrutados en las capas L8–L33, bajo la receta bloqueada `P3`. El resto —842 de 894 tensores del tronco, 3.584 expertos no objetivo y todos los ficheros companion— permanece byte-idéntico al oficial. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso (modo reasoning).
- Procesamiento multimodal image-text-to-text (visión integrada).
- Contexto largo de hasta 1M tokens.
- Decodificación especulativa multi-token (MTP) para acelerar la inferencia.
- Soporte de tool calling / function calling (heredado del modelo base Qwen4, si bien no se detalla en la model card).
- Capacidades multilingües limitadas a inglés y chino.
- Generación sin restricciones de rechazo (abliterated) orientada a red-teaming.
- Cuantización nativa con múltiples tiers para distintos presupuestos de VRAM.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo abliterado permite generar respuestas que el modelo base rechazaría, útil para probar filtros y clasificadores de seguridad en pipelines de moderación.
- Investigación en alineación: comparar el comportamiento del modelo abliterado frente al original para estudiar qué capas concentran los mecanismos de rechazo (L8–L33, escritores densos y down_proj de expertos).
- Procesamiento de documentos largos con visión: análisis de PDFs escaneados o imágenes con texto gracias al pipeline image-text-to-text y contexto de 1M tokens.
- Generación de código en producción: los repos companion GSQ-RCO-GGUF ofrecen tiers IQ3_XXS e IQ2_S para 12–16 GB de VRAM, adecuados para asistentes de código en GPUs de consumo.
- Atención al cliente multi-turno: la ventana de 1M tokens permite mantener historiales extensos sin truncamiento, aunque los idiomas soportados se limitan a inglés y chino.
- Despliegue en llama.cpp / Strata GGUF: los packs UD-GGUF (8 tiers, UD-IQ2_XS a UD-Q8_K_XL) permiten ejecución nativa en llama.cpp y en modo GGUF de Strata con velocidad completa.
- Experimentación con cuantización nativa: los bloques FWHT-128 y las escalas WSP por experto permiten estudiar el impacto de la cuantización en modelos MoE con PLE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los tiers GSQ-RCO-GGUF IQ3_XXS e IQ2_S caben en 12–16 GB de VRAM; los tiers UD-GGUF van de UD-IQ2_XS (el más pequeño) a UD-Q8_K_XL (el mayor, presumiblemente >35 GB).
- GPU recomendadas: no disponible de forma explícita; por tamaño, los tiers pequeños caben en RTX 4090 (24 GB) y GPUs de 12–16 GB; los tiers grandes requieren A100/H100 o múltiples GPUs.
- Cabe en GPU de consumo: sí, en los tiers IQ2_S / IQ3_XXS (12–16 GB) y presumiblemente en tiers UD pequeños.
- Opciones de despliegue: llama.cpp, Strata GGUF mode, y el motor nativo `.strata` (con la advertencia de prefill más lento en algunas plataformas).
- Latencia y throughput: no disponible; la model card advierte que el formato `.strata` nativo tiene prefill notablemente más lento que GGUF en algunas plataformas y releases.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata | 35B MoE (3B activos) + 20,5B PLE | 1M | Apache 2.0 | HF (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | 1M (presumible) | Apache 2.0 | HF oficial |
| strata-engine/Qwen4-35B-A3B-Strata | 35B MoE + PLE | 1M | Apache 2.0 | HF |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B MoE | 1M | Apache 2.0 | HF companion |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: elimina los mecanismos de rechazo, por lo que puede generar contenido dañino, sesgado o ilegal; no apto para producción sin moderación externa.
- Idiomas limitados a inglés y chino; el castellano no está soportado oficialmente.
- El formato `.strata` nativo presenta prefill más lento y limitaciones de features en algunas plataformas; se recomienda usar los GGUF companion para velocidad completa.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Repo de 96,9 GB; requiere almacenamiento considerable.
- 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de censura puede incumplir políticas de plataformas o normativas locales.
- No se detallan sesgos conocidos ni composición del dataset de entrenamiento en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Sekhmetbenjamin/Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Strata oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Companion UD-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Companion GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/README.zh-CN.md
