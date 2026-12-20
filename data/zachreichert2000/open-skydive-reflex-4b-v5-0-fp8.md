# zachreichert2000/Open-Skydive-Reflex-4B-v5.0-FP8

## Resumen

Open-Skydive-Reflex-4B-v5.0-FP8 es una cuantización en FP8 (W8A8, bloques de 128×128) del modelo Open-Skydive-Reflex-4B-v5.0, un fine-tune de Qwen3-VL-4B-Instruct orientado a computer use, GUI grounding y streaming de vídeo con VLM. Lo publica el usuario zachreichert2000 bajo licencia Apache 2.0 y el repositorio ocupa 5,3 GB con pesos en safetensors.

El modelo base tiene 4.437.815.808 parámetros en BF16 (8,27 GiB). Esta versión FP8 reduce el LLM de 36 capas a 4,88 GiB en disco y 6,34 GiB de VRAM pico, manteniendo el codificador visual ViT de 24 capas, los mergers DeepStack y los embeddings/head atados en BF16. Según la model card, la cuantización FP8 es la que mejor preserva la precisión en PyTorch/HF, con mejoras marginales en ScreenSpot-Pro (48,33% frente a 46,67% en BF16) y un pico de VRAM 3,39 GiB inferior en reproducción de streaming KV.

Es relevante para desarrolladores que despliegan agentes de interfaz gráfica en GPUs de gama media o profesional, ya que permite ejecutar un VLM de grounding con contexto de vídeo en menos de 7 GiB de VRAM sin sacrificar la seguridad de rechazo (100% BLOCKED Rec) ni la precisión de geometría fina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-4B-Instruct): LLM de 36 capas + ViT de 24 capas con DeepStack y mergers espaciales |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; la configuración de despliegue de referencia usa `-c 8192` |
| Tipos de cuantizacion | FineGrainedFP8 W8A8 128×128 (solo proyecciones lineales del LLM); ViT, mergers, embeddings/head y KV cache en BF16/FP16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,3 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3-VL-4B-Instruct con un LLM de 36 capas y 4B parámetros acoplado a un codificador visual ViT de 24 bloques con patch/pos embeddings y mergers multi-escala DeepStack. Los embeddings de tokens y la cabeza de salida están atados (`embed_tokens` / `lm_head`, 777,9 MB en BF16). La cuantización FP8 comprime únicamente las 252 matrices lineales del LLM (7,27 GB en BF16), dejando intactos el codificador visual (830,7 MB), los mergers y el KV cache en BF16/FP16.

La model card documenta un estudio de cuantización en tres niveles sobre el modelo base con `ReflexStreamingEngine` y `llama.cpp`, evaluado en splits de validación emparejados: `val_v4_multiskill.jsonl`, subconjunto de 300 tareas de ScreenSpot-Pro, `val_v5_skills.jsonl`, `val_v3_rare_actions.jsonl` y 15 vídeos de reproducción de KV streaming. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Computer use y GUI grounding: localización de elementos de interfaz en capturas de pantalla, con métricas específicas de ScreenSpot-Pro.
- Streaming VLM: procesamiento de flujos de vídeo con reproducción de KV cache (`val_stream.jsonl`, 15 vídeos).
- Acciones de interfaz de tipo raro (`rare_actions`, incluida `RESIZE_COLUMN`) y mapas de contacto sintéticos.
- Verificación de acciones (`Verify Acc / F1`) y rechazo seguro (`SafeFC`, `BLOCKED Rec`).
- Lectura de dígitos en pantalla (Digital Hand Readouts).
- Zoom nativo por píxel sobre recortes de imagen (`SSP2 Zoom`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Automatización de escritorio guiada por visión: el modelo identifica botones, campos y controles sobre capturas de 1280×704 o 1920×1088 con latencias p50 de 283 ms y 381,9 ms respectivamente en FP8, adecuado para agentes que ejecutan acciones paso a paso.
- Agentes de navegador con verificación de acciones: la precisión de verificación (89,17% / F1 0,7668 en FP8) permite comprobar si una acción propuesta es válida antes de ejecutarla, reduciendo clics erróneos.
- Streaming de vídeo para supervisión de interfaz: con 6,66 falsas acciones por minuto y F1 de eventos grounded de 0,4944 en reproducción de 15 vídeos, sirve para monitorizar sesiones de usuario y detectar eventos relevantes en tiempo real.
- Rechazo seguro en entornos sensibles: la tasa de BLOCKED Rec del 100% y SafeFC del 2,86% lo hacen apto para flujos donde las acciones ambiguas deben bloquearse en lugar de ejecutarse.
- Grounding de alta precisión geométrica: los Contact Maps al 100% y la precisión de zoom positivo del 92,93% permiten tareas de arrastre, redimensionado y selección de regiones finas.
- Lectura de indicadores numéricos en pantalla: los Digital Hand Readouts al 100% en el split de 60 muestras lo hacen útil para extraer valores de paneles, relojes o contadores.
- Despliegue en equipos con 8 GB de VRAM: con 6,34 GiB de pico en FP8 y 84,1 ms de p50 incremental con KV cache, cabe en GPUs de consumo y portátiles para agentes de un solo fotograma.

## Benchmarks y rendimiento

Métricas del estudio de cuantización en RTX PRO 6000 Blackwell (`sm_120`), splits de validación emparejados. Las cifras de ScreenSpot-Pro completas (1.581 tareas) y del conjunto bloqueado de apps no vistas son solo BF16 y no son directamente comparables con los subconjuntos de 300 tareas.

| Metrica | BF16 baseline | FP8 (esta version) | GGUF Q5_K_M | GGUF Q4_K_M | GGUF Q3_K_M |
|---|---:|---:|---:|---:|---:|
| Disco (GiB) | 8,27 | 4,88 | 3,98 | 3,58 | 3,16 |
| VRAM pico (GiB) | 9,98 | 6,34 | 6,77 | 6,41 | ~5,9 |
| p50 1280×704 (ms) | 184,8 | 283,0 (84,1 con KV) | 159,6 (dec 36,4) | 158,5 (dec 34,6) | 161,8 (dec 33,7) |
| p50 1920×1088 (ms) | 287,2 | 381,9 | 373,2 | 372,9 | 379,3 |
| SSP1 (300) | 46,67% | 48,33% | 44,33% | 46,33% | 42,00% |
| SSP2 Zoom (300) | 55,67% | 57,00% | 53,00% | 53,33% | 51,67% |
| Zoom Pos | 90,91% | 92,93% | 91,92% | 93,94% | 94,95% |
| SafeFC% (menor mejor) | 2,86% | 2,86% | 1,90% | 2,86% | 11,43% |
| BLOCKED Rec | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% |
| Verify Acc / F1 | 88,54% / 0,7617 | 89,17% / 0,7668 | 89,81% / 0,7719 | 88,54% / 0,7628 | 85,35% / 0,7369 |
| Rare Type / G@5 | 70,56% / 37,78% | 68,33% / 33,89% | 72,22% / 38,89% | 71,67% / 38,89% | 70,00% / 33,33% |
| Contact Maps (260) | 100,0% | 100,0% | 100,0% | 100,0% | 96,54% |
| Readout (60) | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% |

Reproducción de streaming KV (15 vídeos, `val_stream.jsonl`, `ReflexStreamingEngine`):

| Metrica | BF16 | FP8 |
|---|---:|---:|
| AR Event F1 | 0,5333 | 0,5393 |
| Grounded Event F1 | 0,4667 | 0,4944 |
| Falsas acciones/min | 7,01 | 6,66 |
| p50 incremental (ms) | 277,8 | 84,1 |
| VRAM pico (GiB) | 10,01 | 6,62 |

En el conjunto completo de ScreenSpot-Pro (1.581 tareas), el BF16 obtiene 47,12% en Stage 1 y 56,67% en Stage 2; en el conjunto bloqueado de apps no vistas, SafeFC es 1,54% (2/130).

## Requisitos de hardware

- VRAM estimada para inferencia: 6,34 GiB de pico en el engine de referencia PyTorch/HF con FP8; 6,62 GiB en reproducción de streaming KV.
- GPU recomendadas: RTX PRO 6000 Blackwell (`sm_120`) es la plataforma de la evaluación; el modelo cabe en GPUs de 8 GB o más.
- Cabe en GPU de consumo: sí, con 6,34 GiB de pico entra en tarjetas de 8 GB (RTX 4060/4070, RTX 3060 Ti y superiores).
- Opciones de despliegue: `ReflexStreamingEngine` con safetensors FP8 en PyTorch/HF; la model card recomienda `llama-server` con los GGUF `Q4_K_M` o `Q5_K_M` para GPUs de 8 GB, iGPUs Vulkan y portátiles.
- Latencia y throughput: p50 de 283,0 ms a 1280×704 y 381,9 ms a 1920×1088 en FP8 (84,1 ms incremental con KV cache); decodificación de 34,6 ms en Q4_K_M y 36,4 ms en Q5_K_M sobre RTX PRO 6000.
- Configuración de referencia para `llama-server`: `-ngl 99 -c 8192 -b 4096 -ub 2048 --image-min-tokens 256 --image-max-tokens 4096 -fa on -np 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SSP1 300) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open-Skydive-Reflex-4B-v5.0-FP8 (este) | 4,44B | no disponible (config de 8192) | 48,33% | Apache 2.0 | Hugging Face, safetensors FP8 |
| Open-Skydive-Reflex-4B-v5.0 BF16 | 4,44B | no disponible | 46,67% | Apache 2.0 | Hugging Face, safetensors BF16 |
| Open-Skydive-Reflex-4B-v5.0 GGUF Q4_K_M | 4,44B | 8192 en despliegue | 46,33% | Apache 2.0 | Hugging Face, GGUF + mmproj |
| Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | no disponible | no disponible en la información | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se proporcionan datos de benchmarks de alternativas externas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; las métricas de SafeFC (2,86%) y falsas acciones por minuto (6,66) indican errores de grounding en una fracción pequeña pero no nula de casos.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada en la ficha; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-VL-4B-Instruct, cuyos términos deben verificarse por separado.
- Caveat de producción: las métricas de ScreenSpot-Pro de esta ficha corresponden a subconjuntos de 300 tareas, no al conjunto completo de 1.581; no deben compararse directamente con cifras de test completo.
- El tier Q3_K_M fue rechazado por el autor: la tasa de falsos clics de rechazo se multiplica por cuatro (2,86% → 11,43%) y los Contact Maps caen al 73,3%, por lo que no se incluye en los paquetes de release.
- La diferencia de ~2,3% en Stage 2 entre GGUF y BF16 se atribuye al remuestreo bicúbico de `llama.cpp` `mtmd` frente a `Qwen3VLImageProcessor`, no a la pérdida de pesos en 4 bits.
- El modelo está especializado en computer use y GUI grounding; su rendimiento en tareas generales de texto o razonamiento no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zachreichert2000/Open-Skydive-Reflex-4B-v5.0-FP8
- Modelo base: https://huggingface.co/zachreichert2000/Open-Skydive-Reflex-4B-v5.0
- Repositorio GGUF (referenciado en la model card): `Open-Skydive-Reflex-4B-v5.0-GGUF` (no se proporciona URL directa en la información disponible)
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
