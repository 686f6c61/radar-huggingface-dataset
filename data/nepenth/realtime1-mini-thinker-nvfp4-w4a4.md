# nepenth/realtime1-mini-thinker-NVFP4-W4A4

## Resumen

`nepenth/realtime1-mini-thinker-NVFP4-W4A4` es un checkpoint cuantizado del modelo `fishaudio/realtime1-mini-thinker`, un modelo omni (audio y texto) de tipo MoE con 35B parámetros totales y 3B activos. Lo publica el usuario `nepenth` sobre la base desarrollada por Fish Audio, y está optimizado para inferencia de baja latencia en GPUs Blackwell (`SM120`/`SM121`) con paralelismo tensorial TP2.

La cuantización es mixta: los expertos MoE enrutados se almacenan en NVFP4 W4A4, las proyecciones de atención y DeltaNet en MXFP8, y el codificador de audio causal de 16 kHz se mantiene en BF16 como sidecar. El objetivo es reducir la huella de memoria y el ancho de banda para poder co-alojar el modelo junto a un LLM principal de contexto largo en un nodo de dos GPUs.

Es relevante para desarrolladores que despliegan pipelines de voz en tiempo real (transcripción, asistencia por voz, tool calling sobre audio) en hardware Blackwell como DGX Spark, donde la cuantización NVFP4 permite un equilibrio entre latencia y fidelidad acústica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet + Gated GQA + MoE de 256 expertos (top-8) + codificador de audio causal de 16 kHz (3× Conv2d stride-2 + transformer de 24 capas) |
| Parámetros totales | 35B (según model card del modelo base; no verificado) |
| Parámetros activos | 3B (MoE top-8, según model card del modelo base; no verificado) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | NVFP4 W4A4 (E2M1, escalas FP8 por bloque de 16), MXFP8 (E4M3, escalas UE8M0 por bloque de 32), BF16/FP32 en capas sensibles |
| Idiomas soportados | No disponible |
| Licencia | Fish Audio Community License 1.1 (`other`) |
| Formato de pesos | safetensors (tamaño del repo: 23,5 GB; ~22 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base combina tres bloques principales: 30 capas de Gated DeltaNet (atención lineal recurrente) con proyecciones lineales, 10 capas de Gated GQA (atención con consultas agrupadas), y un MoE con 256 expertos enrutados top-8 más un experto compartido. Adicionalmente incorpora un codificador de audio causal a 16 kHz compuesto por 3 convoluciones Conv2d con stride 2 y 24 capas de transformer, que permite entrada de audio en streaming.

La cuantización de este checkpoint aplica NVFP4 W4A4 a los 40 bloques de expertos MoE (gate/up/down), MXFP8 a las proyecciones de DeltaNet y GQA, y conserva en BF16/FP32 las normas sensibles, `conv1d` del GDN, `A_log`, `dt_bias`, routers MoE y gates del experto compartido. El codificador de audio se mantiene en BF16 como sidecar (`audio_encoder_bf16_sidecar.safetensors`) cargado en el rango 0 y difundido por RoCEv2 al rango 1, junto a una versión MXFP8 (`model-audio-encoder.safetensors`). `embed_tokens` y `lm_head` (252.288 × 2048) se conservan en MXFP8/BF16 con el vocabulario completo. No se dispone de datos sobre el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo "think" activable/desactivable (etiquetas think).
- Comprensión de audio en streaming (entrada de audio-texto a texto) con codificador causal de 16 kHz.
- Transcripción literal de clips de voz (verificado con un clip de 9,68 s → 41 tokens de salida).
- Tool calling estructurado con etiquetas `<tool_call>`, verificado con el parser de herramientas de QwenCoder.
- Recuerdo de aguja (needle recall) verificado en prompts de una y varias páginas, incluidos chunks de más de 256 tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el tool calling estructurado lo habilita parcialmente.

## Casos de uso

- Transcripción de voz en tiempo real: el modelo procesa audio de 16 kHz en streaming con un TTFT de 44,5 ms y transcribe clips de ~10 s en 572,6 ms totales, adecuado para subtitulado o dictado en vivo.
- Asistente de voz con tool calling: la verificación con parser QwenCoder (424 ms con think-off, 860 ms con think-on) permite integrar el modelo en pipelines donde el usuario habla y el modelo invoca APIs o funciones estructuradas.
- Co-alojamiento con un LLM principal: su huella de 12,18 GiB (rango 0) y 10,57 GiB (rango 1) en TP2 permite servir un modelo de voz junto a un LLM de contexto largo en un mismo nodo DGX Spark, útil para asistentes conversacionales con memoria extensa.
- Atención al cliente por voz: el modo think permite razonamiento antes de responder cuando se necesita precisión, y el modo sin think reduce latencia a 44,5 ms de TTFT para respuestas rápidas.
- Búsqueda y recuperación sobre audio: el needle recall verificado en prompts multi-chunk permite responder preguntas sobre transcripciones largas o archivos de audio extensos.
- Pipelines de evaluación acústica: el sidecar BF16 del codificador de audio conserva fidelidad acústica para tareas donde la precisión de transcripción es crítica (por ejemplo, dominios técnicos o médicos).
- Prototipado en DGX Spark: el checkpoint está pensado para hardware Blackwell SM120/SM121, lo que facilita el desarrollo local en estaciones con GB10 antes de escalar a producción.

## Benchmarks y rendimiento

Datos medidos en vivo por el autor (2× NVIDIA GB10 SM121, Dual-CX7 200GbE RoCEv2, Hyperflare TP2, co-alojado con un LLM MoE de 1M de contexto):

| Métrica | Resultado |
|---|---|
| Huella en dispositivo (rango 0, con codificador BF16) | 12,18 GiB |
| Huella en dispositivo (rango 1, solo recepción RoCE) | 10,57 GiB |
| TTFT en streaming (texto, think-off) | 44,5 ms |
| Throughput de decodificación (texto, C=1) | 102,0 tok/s |
| Clip de audio de 16 kHz (9,68 s → transcripción literal, 41 tokens) | 572,6 ms totales |
| Tool calling estructurado (think-off / think-on) | 424 ms / 860 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~12,2 GiB por GPU en configuración TP2 (rango 0 con codificador BF16) y ~10,6 GiB en rango 1; ~22 GiB en disco.
- GPU recomendadas: NVIDIA Blackwell SM120/SM121 (DGX Spark con GB10) para las instrucciones NVFP4/MXFP8; no se garantiza funcionamiento en GPUs sin soporte nativo de FP4.
- Cabe en GPU consumer: no disponible; el checkpoint está diseñado para Blackwell, no para RTX 4090 (Ada Lovelace, sin NVFP4 nativo).
- Opciones de despliegue: Hyperflare con TP2 sobre RoCEv2; no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: TTFT 44,5 ms (think-off), 102 tok/s en decodificación C=1, 572,6 ms para un clip de audio de 9,68 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `nepenth/realtime1-mini-thinker-NVFP4-W4A4` | 35B totales / 3B activos (no verificado) | No disponible | Fish Audio Community License 1.1 | Hugging Face (0 descargas, 0 likes) |
| `fishaudio/realtime1-mini-thinker` (base) | 35B totales / 3B activos (no verificado) | No disponible | Fish Audio Community License 1.1 | Hugging Face |
| Otros modelos omni audio-texto | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (modelos omni audio-texto de tamaño similar).

## Limitaciones y advertencias

- Licencia: Fish Audio Community License 1.1, con restricciones específicas para uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en producción.
- Hardware: el checkpoint depende de instrucciones NVFP4/MXFP8 nativas de Blackwell (SM120/SM121); no es portable a GPUs anteriores sin conversión adicional.
- Idiomas: no se documenta el conjunto de idiomas soportados, lo que impide garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; el needle recall se verificó en prompts multi-chunk, pero no se indica el límite máximo.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad en dominios abiertos; la transcripción literal se verificó solo en un clip de prueba.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Reputación del checkpoint: publicado por un usuario individual (`nepenth`) con 0 descargas y 0 likes; conviene validar la cuantización frente al modelo base antes de usarlo en producción.
- El recuento de parámetros no está verificado por el autor y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/nepenth/realtime1-mini-thinker-NVFP4-W4A4
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Licencia: https://huggingface.co/nepenth/realtime1-mini-thinker-NVFP4-W4A4/blob/main/LICENSE
