# smoothovalrock/Qwen4-35B-A3B-Plato-v3-Duplex

## Resumen

Qwen4-35B-A3B-Plato-v3-Duplex es un adaptador de audio a audio (pipeline `audio-to-audio`) derivado del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario smoothovalrock (Clifford Swartz). Convierte el tronco Qwen4-35B-A3B en un "Thinker" de interaccion de voz full-duplex con pasos de 80 ms (12,5 Hz), deteccion de barge-in en menos de 40 ms y ejecucion silenciosa de herramientas a mas de 500 tok/s mediante el cabezal especulativo DFlash2 en modo "Gear-2" dentro del runtime JAC (jac-rs).

El artefacto principal es un adaptador LoRA de rango 64 en formato GGUF v3 (`lora-Plato-Duplex-ASR-Rank64-Qwen4-35B-A3B.gguf`, 203 MiB) cargable con `--lora` en llama.cpp sobre cualquier GGUF de Qwen4-35B-A3B, acompanado de un checkpoint PEFT canonico, un delta de tronco sin recuantizacion y un bundle de runtime que incluye el tronco MoE empaquetado, el cabezal de borrador DFlash2, el tokenizador Qwen4, un encoder ASR Nemotron extraido, un sintetizador TTS Kokoro y cabezales de proyeccion de audio.

Su relevancia radica en que propone un pipeline completo de agente de voz de baja latencia (ASR en streaming, fusion de canal de usuario causal, deteccion de barge-in y TTS) sobre un modelo MoE de 35B con 3B activos, pensado para ejecutarse en GPUs de consumo de 24 GB como RTX 3090, 4090 o 5090, o AMD RX 7900 XTX. El repositorio ocupa 20,5 GB y la licencia es `mitnc-1.0` (MIT + No Claude) para los deltas propios, mientras que los pesos base de Qwen siguen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (tag `qwen4_moe`), con tronco hibrido que incluye tensores `ssm_beta_alpha`; adaptador LoRA de rango 64 sobre el tronco |
| Parametros totales | 35B (segun nomenclatura del modelo base); el adaptador LoRA tiene 53,2M parametros en 250 matrices del tronco (rango 64) y el AudioProjector 6,3M |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (adaptador v3 rango 64), PEFT safetensors, delta safetensors, ONNX (Kokoro TTS), formato propietario `q4iq` para el runtime JAC; shard de embeddings IQ4_NL (4,37 GiB) |
| Idiomas soportados | no disponible (el entrenamiento full-duplex se realizo con 112.000 sesiones en ingles; validacion en ingles) |
| Licencia | `mitnc-1.0` (MIT + No Claude) para deltas, adaptadores, pesos de runtime y evaluaciones; pesos base `Qwen/Qwen4-35B-A3B` bajo Apache-2.0 |
| Formato de pesos | GGUF, safetensors, ONNX y `q4iq` (runtime JAC) |

## Arquitectura y entrenamiento

El modelo parte del tronco MoE Qwen4-35B-A3B (35B totales, 3B activos) en la variante Plato-v3 / Plato-v5.5 Heretic. Sobre el se anade un adaptador LoRA de rango 64 con 220 objetivos fusionados en el tronco (440 tensores, incluida la fusion exacta de `ssm_beta_alpha`), un AudioProjector de 13 MB, una fusion causal de canal de usuario de 38 fotogramas (`UserChannelFusion`) y un cabezal de deteccion de barge-in (`CausalAudioYieldHead`). El pipeline de audio combina un encoder FastConformer de Nemotron 3.5 ASR (0,6B, 16 kHz a 80 ms) y un sintetizador TTS Kokoro v1.0 en ONNX a 24 kHz.

El entrenamiento consta de tres etapas hasta el paso 3500. La etapa 1 alinea el AudioProjector (6,3M parametros) durante 1.500 pasos sobre EmiliaDuplex-Compact, reduciendo la perdida de 5,08 a 0,71 y elevando la precision de token por fotograma del 37,8% al 83,4%. La etapa 2 entrena el LoRA ASR de rango 64 (53,2M parametros en 250 matrices) durante 2.000 pasos con 64.000 enunciados (50/50 LibriSpeech y EmiliaDuplex-Compact), alcanzando un 4,40% de WER en LibriSpeech test.clean. La etapa 3 entrena el turn-taking full-duplex, barge-in y `<tool_call>` Gear-2 durante 3.500 pasos con 112.000 sesiones full-duplex en ingles.

Como innovacion destacable, el runtime JAC incorpora decodificacion especulativa con el cabezal DFlash2 (`dflash2_plato_v4_q8.q4iq`, 512 MiB) para ejecucion silenciosa de herramientas a mas de 500 tok/s, y un perfil de enrutamiento de expertos MoE (`expert_profile_q4ep.bin`, 41 KB). El shard de embeddings por capa (engram) de 4,37 GiB se transmite desde RAM de host sin coste de VRAM.

## Capacidades

- Interaccion de voz full-duplex con pasos de 80 ms (12,5 Hz) y deteccion de barge-in en menos de 40 ms.
- Reconocimiento automatico del habla en streaming (encoder Nemotron FastConformer a 16 kHz), con 4,40% de WER en LibriSpeech test.clean.
- Sintesis de voz en streaming a 24 kHz mediante Kokoro v1.0 (ONNX).
- Ejecucion silenciosa de herramientas (`<tool_call>`) en modo Gear-2 con mas de 500 tok/s mediante decodificacion especulativa DFlash2; 100% de precision en `<tool_call>` en el split de delegacion.
- Gestion de turnos de conversacion con precision de inicio de turno de 96,75% en `validation/qa` y 90,56% en `validation/delegation` (ventana de ±240 ms).
- Deteccion de escucha (PAD) con 98,82% de precision en `validation/qa` y 95,98% en `validation/delegation`.
- Capacidades de razonamiento, codigo y agentes heredadas del tronco Qwen4-35B-A3B (no evaluadas en la model card).
- Capacidades multilingues: no disponible (entrenamiento y validacion en ingles).

## Casos de uso

- Agentes de voz en tiempo real: el modelo permite conversaciones full-duplex con pasos de 80 ms y barge-in en menos de 40 ms, adecuado para asistentes telefonicos o de escritorio donde el usuario debe poder interrumpir a mitad de frase.
- Atencion al cliente automatizada: la combinacion de ASR en streaming, gestion de turnos (96,75% de precision de inicio de turno) y TTS Kokoro permite mantener conversaciones multi-turno con latencia baja en GPUs de 24 GB.
- Ejecucion de herramientas durante llamadas de voz: el modo Gear-2 con `<tool_call>` al 100% de precision en el split de delegacion permite lanzar acciones (reservas, consultas a bases de datos, control de dispositivos) sin bloquear el flujo de audio.
- Integracion en pipelines llama.cpp existentes: el adaptador GGUF v3 de 203 MiB se carga con `--lora` sobre cualquier GGUF de Qwen4-35B-A3B, lo que facilita anadir la capa duplex a despliegues ya existentes sin recuantizar.
- Aplicaciones de escritorio nativas: el runtime JAC (jac-rs) ofrece una app nativa para Windows 11 (CUDA/HIP) y Linux (ROCm/CUDA) con instalador de una linea, orientada a estaciones de trabajo con RTX 3090/4090/5090 o RX 7900 XTX y 32 GB de RAM.
- Transcripcion y diarizacion en directo: el encoder Nemotron extraido y la fusion causal de canal de usuario permiten separar la voz del usuario del flujo del asistente en sesiones de audio continuas.
- Prototipado de investigacion en interaccion full-duplex: el delta de tronco sin recuantizacion (`plato_v3_duplex_delta.safetensors`, 1,22 GiB) y el script `patch_qwen4_gguf.py` permiten reproducir el adaptador sobre otros GGUF de Qwen4 en unos 18 segundos en CPU.

## Benchmarks y rendimiento

| Split | Non-PAD Acc | PAD Listening Acc | Turn-Start (±240 ms) | `<tool_call>` Acc | Barge-In Yield (thr=0.30) |
|---|---:|---:|---:|---:|---:|
| `validation/qa` (30 EN) | 73,76% | 98,82% | 96,75% (119/123) | — | 91,2% recall @ 0,29% FPR |
| `validation/delegation` (30 EN) | 90,10% | 95,98% | 90,56% (163/180) | 100,00% (36/36) | 100,0% recall @ 0,14% FPR |
| `LibriSpeech test.clean` | — | — | — | — | 4,54% WER |

Resultados adicionales de entrenamiento: etapa 1 con perdida 5,08 -> 0,71 y precision de token por fotograma 37,8% -> 83,4%; etapa 2 con 4,40% WER en LibriSpeech test.clean. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,2 GiB para el tronco MoE duplex empaquetado (`plato_v3_duplex_iq3xxs.q4iq`, 14,19 GiB), mas 512 MiB del cabezal DFlash2, 329 MiB del TTS Kokoro, 2,38 GiB del encoder Nemotron extraido y 78 MB de cabezales de audio; el shard de embeddings de 4,37 GiB se transmite desde RAM de host sin coste de VRAM.
- GPU recomendadas: NVIDIA RTX 3090, 4090 o 5090 (24 GB, CUDA) y AMD RX 7900 XTX (24 GB, ROCm/HIP), con 32 GB de RAM de sistema segun el instalador oficial.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como las indicadas; no se documenta soporte para GPUs de menos VRAM.
- Opciones de despliegue: runtime JAC (jac-rs) con motor CUDA/ROCm (`qwen4_fast_iq`), llama.cpp con `--lora` sobre GGUF de Qwen4-35B-A3B, y el patcher `patch_qwen4_gguf.py` para aplicar el delta de tronco.
- Latencia y throughput: 80 ms por paso (12,5 Hz) en el Thinker full-duplex, barge-in en menos de 40 ms y mas de 500 tok/s en ejecucion silenciosa de herramientas Gear-2 con DFlash2; el parcheo del delta tarda unos 18 segundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v3-Duplex | 35B totales / 3B activos + LoRA rango 64 | no disponible | 4,40% WER LibriSpeech; 100% `<tool_call>` en delegacion; >500 tok/s Gear-2 | mitnc-1.0 (deltas) + Apache-2.0 (base) | Hugging Face, 19 descargas, 0 likes |
| Qwen4-35B-A3B-Plato-v5 | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face (misma coleccion Plato) |
| Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face (misma coleccion Plato) |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; el entrenamiento full-duplex se realizo exclusivamente en ingles (112.000 sesiones), por lo que el comportamiento en otros idiomas no esta validado.
- Riesgo de alucinacion: no evaluado; la ejecucion de herramientas (`<tool_call>`) alcanza el 100% de precision en el split de delegacion, pero la precision global de tokens no-PAD en `validation/qa` es del 73,76%.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y los idiomas soportados figuran como no disponibles; la validacion se limita a 30 muestras en ingles por split.
- Restricciones de licencia: los deltas, adaptadores, pesos de runtime y evaluaciones usan `mitnc-1.0` (MIT + No Claude), que prohibe el uso con Claude; los pesos base de Qwen siguen bajo Apache-2.0 y deben cumplirse ambas condiciones.
- Caveat de produccion: el modelo depende de un runtime especifico (JAC / jac-rs) y de artefactos adicionales (shard de embeddings engram de 4,37 GiB, encoder Nemotron, TTS Kokoro) descargados mediante scripts; el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El repositorio tiene un uso muy bajo (19 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la madurez y el soporte comunitario son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3-Duplex
- Coleccion Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Qwen4-35B-A3B-Plato-v5: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Qwen4-35B-A3B-Plato-v5-Coding-GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF
- Repositorio de runtime y puente de voz: https://github.com/Clifford-Swartz/plato-duplex
- Guia de configuracion para agentes de codigo: https://github.com/Clifford-Swartz/plato-duplex/blob/main/AI_SETUP_GUIDE.md
- Motor CUDA/ROCm HIP (qwen4_fast_iq): https://github.com/Clifford-Swartz/qwen4-radeon-500-tok-sec
- App nativa JAC (jac-rs): https://github.com/Clifford-Swartz/jac-rs/releases/latest
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
