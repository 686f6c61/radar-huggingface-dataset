# ofnordo/Sophon-Realtime-v2-29B-MLX-M1-M2

## Resumen

Sophon-Realtime-v2-29B-MLX-M1-M2 es una bifurcación (fork) del modelo Sophon-Realtime-v2-29B en formato MLX, publicada por el usuario ofnordo, que adapta la versión original de adventists-ai para su ejecución eficiente en Macs con chip Apple M1 y M2. El modelo es un asistente de voz full-duplex (audio-a-audio) que escucha, decide cuándo hablar, piensa mientras habla y puede ser interrumpido, sin pasar por un paso intermedio de reconocimiento de voz a texto: el audio entra directamente al modelo.

La bifurcación resuelve un problema concreto de hardware: las GPUs de M1 y M2 carecen de ejecución nativa de bfloat16 en Metal (introducida en M3). Por ello, el código adapta automáticamente los pesos y escalas BF16 a FP16 en tiempo de carga, manteniendo `A_log` en FP32 y los pesos de 4 bits intactos, lo que se traduce en mejoras de velocidad de hasta 1,74× en ciertos kernels y de en torno al 40 % en prefill del modelo de lenguaje.

El sistema combina un modelo de lenguaje DuplexJev-27B cuantizado a 4 bits (14 GB), una torre de audio y proyector de 0,75 GB en bf16, y un módulo de síntesis de voz Sophon-TTS-Flash r15 de 4,2 GB. El repositorio ocupa 20,5 GB y requiere aproximadamente 23 GB de memoria en ejecución. La licencia es Apache 2.0 y soporta 14 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex audio-a-audio; LLM DuplexJev-27B (4-bit) + torre de audio/proyector + TTS Sophon-TTS-Flash r15 |
| Parametros totales | 29B (nominal); componente LLM de 27B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (group size 64, 4,5 bits por peso) para el LLM; bf16/fp16 para torre de audio y TTS |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se articula en tres componentes: un modelo de lenguaje DuplexJev-27B cuantizado a 4 bits con mlx-lm (grupo de 64, 4,5 bits por peso, 14 GB), una torre de audio con su proyector en bf16 (0,75 GB) que procesa directamente las características mel del audio de entrada, y un módulo talker basado en Sophon-TTS-Flash r15 con las voces v2 (4,2 GB, mlx-audio `qwen3_tts`, bf16). Un único peso de 27B actúa como juez de turno, pensador y hablante. El motor full-duplex implementa la filosofía "hablar pronto, comprometerse tarde" (speak early, commit late), con cinco reglas de decisión de turno y control de ritmo.

La innovación principal de esta bifurcación es la gestión de tipos numéricos: en M1/M2, `engine.py` e `infer.py` convierten automáticamente pesos y escalas BF16 a FP16 al cargar, manteniendo `A_log` en FP32 y los pesos de 4 bits sin tocar; `mlx_ear.py` convierte las características mel de entrada al dtype de la torre de audio en lugar de promoverlas silenciosamente a FP32. En M3/M4 se mantiene BF16 nativo, y se puede forzar con `SOPHON_DTYPE=fp16` o `SOPHON_DTYPE=bf16`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Conversación de voz full-duplex: escucha y responde en tiempo real sin transcripción intermedia.
- Decisión autónoma de turno: determina cuándo hablar y puede ser interrumpido.
- Razonamiento concurrente con la síntesis: piensa mientras habla.
- Procesamiento directo de audio de entrada mediante torre de audio y proyector.
- Síntesis de voz con voces v2 y clonación de voz a partir de una grabación de 3 a 12 segundos.
- Entrada de texto mixta: permite escribir mensajes durante la conversación de voz.
- Capacidades multilingües en 14 idiomas (en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue).
- Soporte de etiquetas de sonido mediante prompts de sistema alternativos (`system_en_tags.txt`, `system_zh_tags.txt`).
- Cancelación de eco (AEC) para uso con altavoces.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de voz local en Mac: un desarrollador puede ejecutar `live.py` con micrófono y altavoces para mantener una conversación hablada completa en su propio equipo, sin depender de servicios en la nube, gracias a los 23 GB de memoria en ejecución y a la cancelación de eco integrada.
- Atención al cliente telefónica automatizada: el modelo gestiona conversaciones habladas multi-turno, detecta interrupciones y responde con voz sintetizada, lo que encaja en centralitas o sistemas de soporte que requieren interacción natural sin transcripción intermedia.
- Pruebas y evaluación reproducibles: `sim.py` permite reproducir conversaciones con audio grabado a velocidad real y obtener la conversación como wav con canales separados (usuario/modelo), útil para validación de calidad y benchmarks en CI.
- Clonación de voz para accesibilidad: con `--voice my_voice.wav` se puede dotar al asistente de una voz concreta a partir de una grabación corta, aplicable a interfaces personalizadas para personas con dificultades del habla.
- Prototipado de interfaces conversacionales en investigación: la arquitectura full-duplex con decisión de turno y razonamiento concurrente sirve para estudiar interacción humano-máquina en tiempo real sin infraestructura CUDA, usando MLX en Apple silicon.
- Despliegue en entornos sin GPU NVIDIA: al traer su propio motor para MLX, el modelo cubre escenarios donde vLLM o vLLM-Omni no son viables por requerir CUDA, como estaciones de trabajo Mac o instancias EC2 `mac2-m1ultra`.
- Asistente multilingüe de escritorio: con soporte para 14 idiomas y entrada de texto mixta, puede usarse como interfaz de voz para consultas en distintos idiomas dentro de una aplicación de escritorio.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en Apple M2 Max (GPU de 30 núcleos, 64 GB, MLX 0.32.5), comparando BF16 (upstream) frente a FP16 (automático en M1/M2):

| Benchmark | BF16 (upstream) | FP16 (auto en M1/M2) | Mejora |
|---|---:|---:|---:|
| Prefill Thinker 27B (128 tok) | 1228 ms (104,2 tok/s) | 885 ms (144,6 tok/s) | 1,39× |
| Prefill Thinker 27B (512 tok) | 4704 ms (108,8 tok/s) | 3312 ms (154,6 tok/s) | 1,42× |
| Decode Thinker 27B (32 tok) | 1796 ms (17,8 tok/s) | 1717 ms (18,6 tok/s) | 1,05× |
| `gated_delta_kernel` (T=256, Dk=128) | 1,195 ms | 0,687 ms | 1,74× |
| Torre de audio (`ear/`, 10 s de audio) | 42,5 ms | 33,1 ms | 1,28× |
| End-to-end `sim.py` (`hear_s` / `turn_check`) | 0,533 s / 0,924 s | 0,389 s / 0,668 s | 1,37× / 1,38× |
| End-to-end `sim.py` primer audio tras silencio | 1,788 s | 1,435 s | −353 ms (−20 %) |

La memoria pico se mantiene sin cambios (22,4 GB) y los logits greedy coincidieron en 32/32 tokens sin NaN/Inf. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 23 GB en ejecución (memoria pico medida de 22,4 GB).
- Espacio en disco: 20 GB (repositorio de 20,5 GB).
- GPU recomendadas: Apple silicon M1 y M2 (optimizado para `Apple7`/`applegpu_g13` y `Apple8`/`applegpu_g14`); también funciona en M3/M4 con BF16 nativo.
- Cabe en Mac consumer: debería caber en un Mac de 32 GB, aunque según la model card no se ha probado; probado en Mac Studio M2 Ultra de 192 GB y en AWS EC2 `mac2-m1ultra` (M1 Ultra, 128 GB).
- Requiere macOS 14 o posterior.
- Opciones de despliegue: motor propio para MLX (`engine.py`, `live.py`, `sim.py`, `infer.py`); dependencias mlx 0.32.5, mlx-lm 0.32.2, mlx-audio 0.6.9, mlx-whisper, transformers, soundfile, numpy, scipy, sounddevice, livekit. No usa vLLM (requiere CUDA).
- Latencia y throughput: prefill de 144,6 tok/s (128 tok) y 154,6 tok/s (512 tok); decode de 18,6 tok/s; primer audio tras silencio en 1,435 s en M2 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-v2-29B-MLX-M1-M2 (esta ficha) | 29B (LLM 27B) | no disponible | MLX, 4 bits, Apple M1/M2 | Apache 2.0 | Hugging Face |
| Sophon-Realtime-v2-29B (full precision) | 29B | no disponible | Pesos completos | Apache 2.0 | Hugging Face |
| Sophon-Realtime-v2-29B-4bit | 29B | no disponible | 4 bits para una GPU de 32 GB | Apache 2.0 | Hugging Face |
| Sophon-Realtime-v2-29B-GGUF | 29B | no disponible | GGUF para llama.cpp | Apache 2.0 | Hugging Face |

Las alternativas listadas son variantes del mismo modelo base orientadas a otras plataformas; no se dispone de información sobre modelos de otros desarrolladores comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas específicas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Longitud de contexto no especificada, lo que dificulta planificar conversaciones muy largas.
- Requiere hardware Apple silicon; no es desplegable en GPU NVIDIA ni en CPU convencional con este paquete.
- El funcionamiento en Macs de 32 GB no ha sido probado; el consumo de 23 GB deja poco margen.
- Necesita micrófono externo en Mac Studio y Mac mini (no tienen micrófono integrado).
- La clonación de voz debe limitarse a la propia voz o a voces con permiso explícito.
- El soporte multilingüe está declarado, pero el rendimiento por idioma no se detalla.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los componentes derivados (DuplexJev-27B, Sophon-TTS-Flash r15) según lo indicado por el autor original.

## Enlaces

- Hugging Face (esta bifurcación): https://huggingface.co/ofnordo/Sophon-Realtime-v2-29B-MLX-M1-M2
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Versión MLX original: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-MLX
- Versión full precision: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Versión 4-bit para GPU de 32 GB: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-4bit
- Versión GGUF para llama.cpp: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-GGUF
- Demo en vivo: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime-v2
- Documentación de arquitectura ("speak early, commit late"): https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B#how-it-works-speak-early-commit-late
