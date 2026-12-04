# rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4

## Resumen

Qwen4-35B-A3B-Radiance-IQ4R-v4 es una cuantización de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario rkcth bajo el ecosistema Radiance. No se trata de un modelo entrenado desde cero, sino de una conversión directa desde el checkpoint BF16 original mediante la receta IQR-V4 de Radiance, que combina un trellis MAD de 4 bits para los expertos enrutados y un trunk INT8 rotado (W8A8) para las capas lineales compartidas. El objetivo es reducir la huella de VRAM de un MoE de 35B parámetros totales hasta unos 21,5 GiB, permitiendo su ejecución en una única GPU de 24 o 32 GiB.

El modelo base es un MoE híbrido de 40 capas que combina Gated DeltaNet y QSA, con 256 expertos enrutados y top-8 por token, además de una tabla n-gram PLE, contexto nativo de 1M tokens y una cabeza MTP de borrador especulativo. La cuantización conserva esa arquitectura y añade decodificación especulativa nativa con 3 tokens de borrador en RDNA4.

La relevancia de esta ficha radica en que el contenedor `.rad` es multiplataforma: funciona tanto en AMD RDNA4 (gfx1201) como en NVIDIA Blackwell (sm_120), algo poco habitual en cuantizaciones de este tamaño. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas Gated DeltaNet + QSA (3:1), 256 expertos enrutados top-8, HyperConn hc_count=4, tabla PLE n-gram, cabeza MTP nativa |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | no disponible (top-8 de 256 expertos enrutados; el dato exacto de activos no se especifica) |
| Longitud de contexto | 1M tokens nativo (configurado a 131072 en los ejemplos de la model card) |
| Tipos de cuantizacion | IQ4R-v4: expertos enrutados en trellis MAD 4 bits (u4, tcq=16, fwht128); trunk y expertos compartidos en INT8 rotado W8A8; HyperConn en BF16; lm_head en INT8; tabla PLE en FP8 E4M3; cabeza MTP en u2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor nativo `.rad` (Radiance), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida de 40 capas que intercala mecanismos Gated DeltaNet y QSA en proporción 3:1. Cuenta con 256 expertos enrutados con activación top-8 por token, mixers HyperConn (hc_count=4), una tabla PLE de n-gramas para modelado de secuencias largas y una cabeza MTP (multi-token prediction) nativa que actúa como borrador especulativo. El contexto nativo es de 1M tokens.

Esta versión concreta no ha sido reentrenada: es una cuantización directa desde el checkpoint BF16 de Qwen/Qwen4-35B-A3B. La receta IQR-V4 aplica un trellis MAD de 4 bits sobre los expertos enrutados (capas 0 a 39 más la capa MTP 40), con `tcq_rows=128` en gate_up para compatibilidad con TP1/2/4 y `tcq_rows=256` en down, transformada FWHT de 128 puntos y ganancia tcq de 1,12. Las capas lineales del trunk y los expertos compartidos usan INT8 rotado con grupo 128 y escala BF16. Los mixers HyperConn se mantienen en BF16 (~0,68 GiB) para garantizar compatibilidad entre RDNA4 y Blackwell. La tabla PLE ocupa 19,07 GiB en FP8 E4M3 con escala exacta 5,126953125e-3 y se mapea por defecto en RAM del host para liberar VRAM para la caché KV. La cabeza MTP se cuantiza a u2 con grupo 128 y escala f16.

## Capacidades

- Generación de texto y razonamiento en modo greedy y modo no-thinking (verificado en la model card: razonamiento con respuesta 129 y respuesta directa "Paris").
- Generación de código Python (verificado en la verificación en vivo).
- Tool calling / function calling nativo (verificado: `get_weather({"city":"Tokyo"})`).
- Decodificación especulativa mediante cabeza MTP nativa con 3 tokens de borrador en RDNA4.
- Contexto largo de hasta 1M tokens nativo (configuración de ejemplo a 131072 tokens).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: la model card menciona razonamiento greedy y modo no-thinking, pero no detalla etiquetas think explícitas.

## Casos de uso

- Asistente de código en producción: el modelo soporta tool calling y generación de Python verificado; puede integrarse en pipelines de CI/CD o en editores para autocompletado y refactorización con contexto de repositorio largo gracias a la ventana de hasta 1M tokens.
- Atención al cliente multi-turno: la ventana de contexto larga y el soporte de function calling permiten gestionar conversaciones extensas con llamadas a APIs internas (consultas de pedidos, estado de cuenta) sin perder el hilo.
- Agentes autónomos multi-paso: la combinación de tool calling, razonamiento y MTP especulativo permite construir agentes que planifican y ejecutan tareas encadenadas con latencia reducida.
- Análisis de documentos extensos: con 1M tokens de contexto nativo, el modelo puede procesar contratos, informes o bases de código completas en una sola pasada.
- Despliegue en hardware de consumo profesional: al caber en una GPU de 24-32 GiB (RTX PRO 6000 Blackwell verificado con 22 GiB de VRAM), es viable para prototipado y despliegue en estaciones de trabajo con una sola tarjeta.
- Inferencia en clústeres AMD: el soporte nativo de RDNA4 (gfx1201) con TP1/TP2/TP4 permite desplegarlo en configuraciones multi-GPU AMD Radeon AI PRO R9700, útil para entornos que no quieren depender de NVIDIA.
- Razonamiento con decodificación especulativa: la cabeza MTP nativa acelera la generación en RDNA4, adecuada para aplicaciones interactivas donde la latencia importa.

## Benchmarks y rendimiento

La model card incluye una tabla de calidad de cuantización (KL divergence frente a BF16) pero los valores están marcados como "Measuring (updating shortly)" para todas las variantes, incluida esta. No se han publicado resultados de benchmarks en la información disponible.

| Quant | Repo | GPU Weights | Total File | Mean KL vs BF16 | Top-1 Agreement | PPL |
|---|---|---:|---:|---:|---:|---:|
| IQ8R | rkcth/Qwen4-35B-A3B-Radiance-IQ8R | ~36,6 GiB | 54,88 GiB | pendiente | pendiente | pendiente |
| IQ4R-v4 (este repo) | rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4 | ~21,5 GiB | 40,50 GiB | pendiente | pendiente | pendiente |
| IQ3R-v4 | rkcth/Qwen4-35B-A3B-Radiance-IQ3R-v4 | ~17,5 GiB | ~36,5 GiB | pendiente | pendiente | pendiente |

## Requisitos de hardware

- VRAM estimada: ~21,5 GiB de pesos en GPU en TP1; ~10,8 GiB por tarjeta en TP2. Verificado en vivo con 22,0 GiB (22.519 MiB) en una NVIDIA RTX PRO 6000 Blackwell con KV cache i8.
- La tabla PLE (19,07 GiB) se mapea por defecto en RAM del host, por lo que se necesita RAM del sistema suficiente además de la VRAM.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (sm_120) verificada; AMD Radeon AI PRO R9700 (32 GB, gfx1201) soportada en TP1 y TP2; cualquier GPU de 24 o 32 GiB compatible con Radiance.
- Cabe en GPU de consumo profesional de 24 GiB y 32 GiB; no se especifica soporte para GPUs de consumo de 16 GiB o menos.
- Opciones de despliegue: exclusivamente mediante el runtime Radiance (contenedor `.rad`, librerías `libr4d` para RDNA4 y `libbw` para Blackwell). No hay soporte indicado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card indica un tiempo de arranque de 10 s y decodificación especulativa con 3 tokens de borrador en RDNA4, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ4R-v4 (este) | 35B totales, MoE top-8/256 | 1M nativo | `.rad` (Radiance) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-Radiance-IQ8R | 35B totales, MoE top-8/256 | 1M nativo | `.rad` (Radiance) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Radiance-IQ3R-v4 | 35B totales, MoE top-8/256 | 1M nativo | `.rad` (Radiance) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales, MoE top-8/256 | 1M nativo | safetensors (BF16) | Apache 2.0 | Hugging Face |

Las tres variantes Radiance comparten arquitectura y difieren únicamente en el nivel de cuantización: IQ8R (~36,6 GiB de pesos), IQ4R-v4 (~21,5 GiB) e IQ3R-v4 (~17,5 GiB). No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Los valores de calidad de cuantización (KL divergence, top-1 agreement, PPL) están pendientes de publicación; no hay evidencia numérica del impacto de la cuantización de 4 bits frente a BF16.
- El modelo solo es ejecutable con el runtime Radiance; no hay conversión a GGUF ni soporte para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La tabla PLE de 19,07 GiB se mapea en RAM del host por defecto; sin suficiente RAM del sistema, el despliegue puede fallar o degradarse.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-04), por lo que no hay validación comunitaria independiente.
- Los idiomas soportados no están documentados en la información disponible.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta cuantización; se heredan los del modelo base Qwen4-35B-A3B, no detallados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y del runtime Radiance por separado.
- El soporte de hardware se limita a RDNA4 (gfx1201) y Blackwell (sm_120); otras arquitecturas no están verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Radiance: https://github.com/rkcth/radiance
- Variante IQ8R: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ8R
- Variante IQ3R-v4: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ3R-v4
