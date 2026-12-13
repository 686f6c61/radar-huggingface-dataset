# vasanth009/gemma4-e2b-diar-halo-champion

## Resumen

Gemma 4 E2B Diar Halo Champion es un ajuste fino (post-entrenamiento) del modelo multimodal `google/gemma-4-E2B-it` de Google, desarrollado por el usuario vasanth009 para la competición White Circle Halo (pista de socios `ft-gemma` + `modal`). El modelo aborda una tarea concreta y difícil: la diarización de hablantes con solapamiento y el reconocimiento de voz con marcas de tiempo en una sola pasada, sin necesidad de VAD, diarizador ni separador de voz externos.

La innovación principal es una arquitectura de congelación selectiva: las capas inferiores del Conformer (`subsample_conv_projection` y `layers.0..3`) se restauran a los pesos originales de Google y se congelan con un 0,0 % de deriva, mientras que las capas superiores (`layers.4..11`, `embed_audio` y el proyector) se ajustan mediante LoRA con una técnica denominada Seam-Healing. Sobre esa base se aplica RLVR con GRPO anti-backchannel fantasma para mejorar la robustez en audio real.

El checkpoint `v17i` es el finalista de la competición y reporta mejoras sustanciales frente al modelo base: reduce el cpWER de 89,64 % a 52,15 % y el DER de 99,69 % a 36,17 % en el conjunto Halo 300, y eleva la precisión en GSM8K del 24,0 % al 64,0 %. El modelo tiene 5.104 millones de parámetros totales (2.300 millones activos) y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con Conformer para audio; ajuste LoRA en capas superiores |
| Parametros totales | 5.104.297.539 |
| Parametros activos | 2.300 millones (aproximado, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles; con enfasis en ingles singapurense y acentuado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y aplica un esquema de congelacion selectiva. Las capas inferiores del Conformer de audio (`subsample_conv_projection` y `layers.0..3`) se restauran a los pesos preentrenados de Google y se congelan con un 0,0 % de deriva respecto al base, lo que elimina la deriva fonetica en ingles acentuado. Las capas superiores (`layers.4..11`), `embed_audio` y el proyector se ajustan con LoRA mediante la tecnica Seam-Healing, que repara la transicion entre las capas congeladas y las ajustadas.

El entrenamiento combina mezcla dinamica destructiva en linea de 1 a 5 hablantes, Masked Per-Layer Embedding (PLE-32) y RLVR con GRPO anti-backchannel fantasma. El objetivo es que el modelo aprenda a separar hablantes solapados, rechazar silencio con la etiqueta `[NO_SPEECH]` y conservar la fonetica de audio real. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Transcripcion de voz con marcas de tiempo en una sola pasada, sin VAD ni diarizador externo.
- Diarizacion de hablantes con solapamiento de hasta 6 hablantes simultaneos.
- Rechazo limpio de silencio mediante la etiqueta `[NO_SPEECH]`.
- Reconocimiento de voz robusto en ingles acentuado (singapurense) y audio fuera de distribucion.
- Razonamiento general y matematicas (GSM8K) preservado y mejorado respecto al base.
- Procesamiento de audio de hasta 3 minutos en pruebas de reunion.
- Capacidad multimodal audio-texto (pipeline `audio-text-to-text`).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Transcripcion de reuniones con multiples participantes: el modelo procesa audios de hasta 3 minutos y separa hablantes solapados en una sola pasada, adecuado para actas automaticas sin pipeline externo de diarizacion.
- Analisis forense de audio real: las pruebas de puerta forense (`talk18`, `bus15`, `mix2`, `3-way`, `silence15`) muestran rechazo de silencio y separacion de 3 hablantes en paralelo, util para verificación de grabaciones.
- Subtitulado con etiquetas de hablante: la salida con marcas de tiempo y separacion de hablantes permite generar subtitulos enriquecidos para contenido con conversaciones cruzadas.
- Atencion al cliente con audio telefónico: el modelo mantiene un WER bajo en audio limpio (2,93 % en LibriSpeech test-clean) y rechaza silencio, lo que facilita el filtrado de llamadas vacias.
- Investigacion en diarizacion: sirve como checkpoint de referencia para estudiar el efecto de la congelacion de capas Conformer y el RLVR en tareas de solapamiento.
- Procesamiento de audio con acentos no estandar: su entrenamiento en ingles singapurense y su evaluacion en FLEURS-en y Earnings-22 lo hacen util para transcripcion de audio corporativo y multicultural.
- Evaluacion de robustez en entornos ruidosos: los resultados en Hard Audio Lab (11 clips con solapamiento real) permiten usarlo como banco de pruebas para comparar separadores de voz.

## Benchmarks y rendimiento

| Benchmark | Base Gemma 4 E2B | v13a | v17i Champion |
|---|---:|---:|---:|
| Halo 300 cpWER (↓) | 89,64 % | 53,56 % (±0,31) | 52,15 % (±0,59) |
| Halo 300 DER (↓) | 99,69 % | 37,34 % (±0,18) | 36,17 % (±0,36) |
| AgnWER (↓) | no disponible | ~35,5 % | 33,48 % |
| FA (↓) | no disponible | ~12 %+ | 8,09 % |
| Hard Audio Lab cpWER / DER / Cnt | 96,4 % / 99,7 % / 0 % | 66,15 % / 38,97 % / 45,5 % | 65,7 % / 35,8 % / 54,5 % |
| VoxConverse DER (↓, n=50) | no disponible | 40,44 % | 31,10 % |
| Earnings-22 raw / Whisper-norm (↓, n=100) | no disponible | 22,34 % (94 % 1-spk) | 20,40 % / 16,39 % (99,0 % 1-spk) |
| FLEURS-en raw / Whisper-norm (↓, n=100) | no disponible | 11,74 % (100 % 1-spk) | 10,64 % / 9,01 % (100,0 % 1-spk) |
| LibriSpeech test-clean WER (↓) | no disponible | 2,88 % greedy | 2,93 % greedy / 2,97 % beam-4 |
| Reuniones de 3 min cpWER / DER (↓) | 96,36 % / 99,71 % | no disponible | 80,43 % / 66,95 % |
| GSM8K (↑, n=50) | 24,0 % | 60,0 % | 64,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5.104 millones de parametros totales, en fp16 requeriria aproximadamente 10,2 GB solo para pesos, mas overhead de activaciones y audio.
- GPU recomendadas: no disponible; por tamano, una RTX 4090 (24 GB) o A100/H100 serian suficientes en fp16, pero no se confirma en la model card.
- Cabe en GPU de consumo: probable en RTX 4090 y posible en GPUs de 16 GB con cuantizacion, aunque no se documentan tipos de cuantizacion.
- Opciones de despliegue: la libreria indicada es `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Halo 300 cpWER / DER | VoxConverse DER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma 4 E2B Diar Halo v17i | 5,1 B totales / 2,3 B activos | no disponible | 52,15 % / 36,17 % | 31,10 % | Apache 2.0 | Hugging Face |
| NVIDIA Nemotron 3.5 + Diar | 30 B (A4B) | no disponible | 59,05 % / 63,14 % | no disponible | no disponible | no disponible |
| Cohere Transcribe 2.0 | no disponible | no disponible | 70,40 % / 56,21 % (+PyA) | no disponible | no disponible | no disponible |
| pyannoteAI Precision-3 | no disponible | no disponible | no disponible (33,27 % DER en 35 clips, sin ASR) | 18,08 % (Comm-1 n=25) | no disponible | no disponible |
| gemini-transcribe-1 (cloud) | no disponible | no disponible | no disponible | 23,53 % (n=8) | propietaria | API cloud |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`en`); no se garantiza rendimiento en castellano ni en otros idiomas.
- Los benchmarks de Halo 300 y Hard Audio Lab son internos de la competicion y no estan replicados de forma independiente.
- El rendimiento en audio telefonico y financiero sin solapamiento sigue por detras de ASR en la nube (Earnings-22: 20,40 % frente a 6,64 % de gemini-transcribe-1).
- Riesgo de alucinacion en audio con ruido extremo o hablantes no vistos; el propio autor reporta fallos en la puerta forense de versiones anteriores.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base de Google puede tener condiciones adicionales que deben verificarse.
- No se documentan tipos de cuantizacion ni contexto maximo, lo que limita la planificacion de despliegue en produccion.
- El enfasis en ingles singapurense y acentuado puede introducir sesgos foneticos en otras variedades del ingles.
- El modelo esta orientado a audio; sus capacidades de texto y razonamiento se evaluan solo de forma secundaria (GSM8K n=50).

## Enlaces

- Hugging Face: https://huggingface.co/vasanth009/gemma4-e2b-diar-halo-champion
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- No se han encontrado enlaces adicionales a papers, blogs, repositorios o demos en la informacion disponible.
