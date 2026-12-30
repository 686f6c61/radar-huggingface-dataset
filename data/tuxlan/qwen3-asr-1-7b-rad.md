# tuxlan/Qwen3-ASR-1.7B-RAD

## Resumen

Qwen3-ASR-1.7B-RAD es una conversion cuantizada en formato RAD de Qwen/Qwen3-ASR-1.7B, el modelo de reconocimiento automatico del habla (ASR) de 1.700 millones de parametros de la familia Qwen3. La conversio, publicada por el usuario tuxlan, adapta el checkpoint original de Hugging Face al motor de inferencia Radiance mediante un recetario de cuantizacion mixta GGML Q8_0 y un plugin de arquitectura especifico (`qwen3asr`).

El objetivo de esta conversion es habilitar la transcripcion de voz sobre hardware AMD Radeon (gfx1201) en Linux x86_64, algo que el checkpoint original en Transformers no cubre de forma directa en ese entorno. Se trata de una conversion de pesos, no de un fine-tune, y no deriva del GGUF publicado en Ollama sino del checkpoint original de Hugging Face.

La relevancia practica de esta ficha es limitada por su alcance: solo se ha validado en versiones concretas de Radiance (2.13.0 con ABI 53 y 2.14.0 con ABI 54), requiere parches especificos del operador y no cuenta con benchmarks de calidad (WER/CER) publicados. Para desarrolladores que evaluen ASR en entornos AMD con Radiance, sirve como punto de partida reproducible; para el resto de entornos, no es una ruta recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer con torre de audio propia); contenedor RAD `qwen3asr` |
| Parametros totales | 1,7 B (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens en servidor validado (una secuencia, max batch 1.024 tokens) |
| Tipos de cuantizacion | GGML Q8_0 para proyecciones del decoder y cabeza de salida; resto de tensores a precision de origen (BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RAD (`qwen3-asr-1.7b-q8_0.rad`); no es Transformers, GGUF, llama.cpp ni Ollama |

Datos adicionales del contenedor:

| Parametro | Valor |
|---|---|
| Tamano del repo | 3,1 GB (pesos 2,87 GiB; archivo ~2,88 GiB) |
| Vocabulario del tokenizer | 151.705 entradas |
| Tensores | 528 logicos (113 en Q8_0, 415 retenidos) |
| SHA-256 del RAD | `a8833593c846062617683297038dc3128516c3642de6c635d59e80bae0d109a3` |
| Motor validado | Radiance 2.14.0 (ABI 54, plugin `qwen3asr_bf16` 0.4.0) y Radiance 2.13.0 (ABI 53, plugin 0.3.0) |
| Hardware de validacion | AMD Radeon AI PRO R9700 (gfx1201, ~32 GiB VRAM), Intel Core i7-13700T, ~128 GiB RAM |
| Libreria | radiance |

## Arquitectura y entrenamiento

La conversion parte del checkpoint Qwen3-ASR-1.7B, un modelo de voz a texto con un decoder estilo transformer y una torre de audio seguida de un proyector. La recipe de conversion de tuxlan no modifica los bytes de los tensores, sino que adapta configuracion y nombres de tensor al formato RAD: se cuantizan en Q8_0 las matrices combinadas QKV y gate/up, la proyeccion de salida de atencion, la proyeccion down del FFN (en las 28 capas) y la cabeza de salida. El formato Q8_0 codifica bloques de 32 valores de 8 bits con una escala de 16 bits, es decir 8,5 bits por peso.

La torre de audio, el proyector, los embeddings de entrada y los tensores de normalizacion no se tocan por la recipe y permanecen a precision de origen; las activaciones se mantienen en BF16 en la ruta parcheada del decoder. El plugin de arquitectura reutiliza kernels de multiplicacion de matrices GGML existentes en lugar de anadir kernels GPU nuevos. No se menciona alineamiento forzado en el alcance de esta release, y no consta informacion sobre datos de entrenamiento, numero de tokens ni etapas de RLHF/DPO del modelo base en la documentacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion voz a texto) con el pipeline `automatic-speech-recognition`.
- Inferencia en el motor Radiance sobre GPU AMD Radeon (gfx1201) con el plugin de arquitectura `qwen3asr`.
- Carga y descarga dinamica (parking/restore) de la sesion ASR dentro del servidor Radiance.
- Contexto de servidor validado de 4.096 tokens, una secuencia y maximo 1.024 tokens por lote.
- Uso a traves de un proxy local (TuxLAN KI Proxy V0.4.8) y del harness del operador.
- No consta soporte de tool calling, razonamiento multi-paso, vision, audio bidireccional ni capacidades multilingues verificadas en la informacion disponible.

## Casos de uso

- Transcripcion de voz en entornos AMD bajo Radiance: el modelo permite procesar audio en un servidor Linux x86_64 con Radeon AI PRO R9700 sin depender de CUDA, usando el plugin y los parches publicados.
- Pipeline de dictado interno en una red local: con 3,20 GiB de VRAM residentes, el modelo deja espacio en la misma GPU para otros modelos del servidor (por ejemplo, el modelo principal pinneado y modelos parkeados), lo que encaja en un despliegue de asistente local.
- Prototipado de ASR sobre Radiance 2.14.0: sirve como caso de prueba reproducible para validar la integracion ABI 54 y el plugin `qwen3asr_bf16` 0.4.0 antes de incorporar mas modelos de voz.
- Evaluacion de cuantizacion Q8_0 en voz: los errores de reconstruccion de pesos (Frobenius relativo medio 0,00535-0,00562) permiten estudiar la perdida de fidelidad de la cuantizacion, aunque no sustituyen una medicion de WER.
- Servicio de transcripcion con gestion de memoria dinamica: el parking y restore observados (1 park, 1 restore, 0 unloads) permiten rotar el modelo ASR con otros modelos en un mismo servidor sin reinicios completos.
- Base para conversiones a RAD de otros modelos Qwen3-ASR: la recipe de cinco reglas y el plugin de arquitectura son reutilizables para integrar checkpoints ASR de la familia en el mismo motor.
- Reproducibilidad y auditoria de artefactos: el SHA-256 publicado y los informes de conversion permiten verificar la integridad del archivo en despliegues regulados o de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER/CER, multilingue, audio largo, precision de timestamps) ni de rendimiento (throughput, latencia) en la informacion disponible. Los unicos numeros publicados son errores de reconstruccion de pesos de la cuantizacion y medidas operativas de VRAM y memoria:

| Medicion | Radiance 2.13.0 | Radiance 2.14.0 |
|---|---|---|
| VRAM residente del ASR | 3,20 GiB | 3,20 GiB |
| VRAM parkeada | ~0,12 GiB | no muestreado |
| Memoria host parkeada | ~2,40 GiB | no muestreado |
| Memoria host tras restore | no muestreado | 2,29 GiB |
| Parking / restore | observado | 1 park, 1 restore, 0 unloads |
| Tiempo de conversion (CPU) | 9 s (un run) | no rerun |

El autor advierte explicitamente de que los errores de Frobenius (~0,00535-0,00562) son errores de reconstruccion de pesos, no tasas de error de palabras, y de que no se ha comparado la calidad BF16 frente a Q8_0.

## Requisitos de hardware

- VRAM estimada en inferencia: 3,20 GiB residentes observados en Radeon AI PRO R9700 con el archivo Q8_0 de ~2,88 GiB; unos 0,12 GiB en estado parkeado.
- GPU recomendada: AMD Radeon AI PRO R9700 (gfx1201, ~32 GiB de VRAM); no se reclama compatibilidad con otras arquitecturas GPU.
- Memoria del sistema: ~2,29-2,40 GiB de RAM en estado parkeado; el equipo de validacion tenia ~128 GiB.
- Cabe en GPU de consumo: no disponible; no se ha validado en GPUs consumer.
- Opciones de despliegue: exclusivamente Radiance en Docker/Linux x86_64, con imagen `stilldeadcode/radiance:2.14.0` (ABI 54, overlay v0.2.0) o `stilldeadcode/radiance:2.13.0` (ABI 53, overlay v0.1.0); requiere KTQ overlay presente durante las pruebas. No es compatible con Transformers, llama.cpp, Ollama ni Text Generation Inference, y no se ha validado sin parches.
- Latencia y throughput: no disponibles; no se realizo comparativa de velocidad ASR entre 2.13.0 y 2.14.0. El tiempo de conversion CPU fue de 9 s en un run sobre 2.13.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto servidor | Formato | Hardware validado | Licencia |
|---|---|---|---|---|---|
| tuxlan/Qwen3-ASR-1.7B-RAD | 1,7 B | 4.096 tokens | RAD (Q8_0 mixto + BF16) | AMD Radeon (gfx1201), Radiance 2.13/2.14 | Apache 2.0 |
| Qwen/Qwen3-ASR-1.7B | 1,7 B | no disponible | checkpoint Hugging Face | no disponible | Apache 2.0 |
| Release GGUF de Qwen3-ASR-1.7B en Ollama | 1,7 B | no disponible | GGUF | no disponible | Apache 2.0 |

La conversion RAD es un derivado del checkpoint original de Qwen con la misma licencia Apache 2.0, por lo que no anade restricciones legales pero si restricciones de ejecucion: solo funciona en el motor Radiance con los parches indicados. Frente al checkpoint de Transformers o a la release GGUF, la ventaja es la ejecucion sobre AMD Radeon y el footprint reducido (~2,88 GiB frente a pesos BF16); la desventaja es la ausencia de compatibilidad fuera de Radiance y la falta de mediciones de calidad. No consta informacion de benchmarks para ninguno de los tres.

## Limitaciones y advertencias

- Alcance de validacion muy restringido: solo Radiance 2.13.0 (ABI 53) y 2.14.0 (ABI 54) sobre Linux x86_64 con Radeon AI PRO R9700; no se reclama compatibilidad con Radiance sin parche, otras versiones, otras GPUs, Windows ni configuraci�nes ROCm-only o sin Docker.
- Requiere el parche ASR de TuxLAN y el plugin de arquitectura correspondiente; los binarios de 2.13.0 y 2.14.0 no son intercambiables.
- Sin benchmarks de calidad: no hay WER, CER, pruebas multilingues, de audio largo ni de precision de timestamps; la calidad real de transcripcion tras la cuantizacion Q8_0 no esta medida.
- Las cifras de VRAM y memoria son observaciones del operador, no tests independientes ni requisitos minimos; el parking depende del backend, driver y configuracion.
- El SHA-256 publicado fue reportado por el operador y no se recalculo de forma independiente desde los bytes del Hub.
- El pipeline `automatic-speech-recognition` se atribuye del modelo base; no se ha validado ningun widget de inferencia alojado ni proveedor externo.
- No se ha validado la generacion de voz TTS, los embeddings ni los restore asociados en esta actualizacion; el alineamiento forzado queda fuera del alcance.
- Licencia Apache 2.0 en el modelo base: el uso comercial es en principio permitido, pero debe verificarse la cadena de atribuciones del derivado y las licencias del motor Radiance y del plugin asociado.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no existe evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tuxlan/Qwen3-ASR-1.7B-RAD
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Paper referenciado en tags: arxiv:2601.21337 (no consta URL directa en la informacion disponible)
- Overlay y tests ABI 54: `radiance-2.14.0-qwen3asr-q8_0-v0.2.0/README.md` y `radiance-2.14.0-qwen3asr-q8_0-v0.2.0/TESTS.txt` (en el propio repo)
- Overlay y tests ABI 53: `radiance-2.13.0-qwen3asr-q8_0-v0.1.0/README.md` y `radiance-2.13.0-qwen3asr-q8_0-v0.1.0/TESTS.txt` (en el propio repo)
- Informe de validacion: `VALIDATION.md` (en el propio repo)
- Imagenes del motor: `stilldeadcode/radiance:2.14.0` y `stilldeadcode/radiance:2.13.0`
