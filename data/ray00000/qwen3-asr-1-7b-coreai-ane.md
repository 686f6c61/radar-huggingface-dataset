# Ray00000/Qwen3-ASR-1.7B-CoreAI-ANE

## Resumen

Qwen3-ASR-1.7B-CoreAI-ANE es una conversión nativa al formato Core AI (`.aimodel`) de Apple del modelo de reconocimiento automático de voz Qwen3-ASR-1.7B, publicada por el usuario Ray00000. El paquete está compilado y verificado para inferencia offline sobre la Apple Neural Engine (ANE) de iPhone y Mac con iOS 27+ / macOS 27+, sin dependencias de SDK de inferencia de terceros.

El modelo resuelve la transcripción de voz en dispositivo con un bundle de 1854,6 MiB y una huella residente en ANE de unos 740 MiB, lo que lo hace viable en iPhone Pro con 8 GB o más de RAM. Alcanza 31–34 tokens por segundo con un RTF de 0,102 (unas 9,8 veces más rápido que tiempo real) y soporta sesgo de vocabulario mediante contexto de sistema con nombres propios y glosarios.

Su relevancia radica en que demuestra un pipeline completo de conversión de un ASR de 1,7B parámetros a bytecode ANE nativo, con optimizaciones específicas de precisión FP16 y de fusión de operaciones que reducen el número de despachos por token y eliminan lecturas de logits de 304 KB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR encoder-decoder: encoder de audio tipo Whisper de 24 capas + decoder transformer Qwen3 de 28 capas (hidden=2048) |
| Parametros totales | 1,7B (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; ventana de audio fija de 8 segundos por chunk (`mel_chunks: [8, 1, 128, 100]`) |
| Tipos de cuantizacion | Encoder: paletización KMeans de 8 bits. Decoder: paletización KMeans de 6 bits. Embeddings: int8 simétrico por fila con escala FP16 |
| Idiomas soportados | Chino (zh), inglés (en) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI, Apple), `embed_tokens.safetensors`, tokenizer JSON |

## Arquitectura y entrenamiento

El componente `audio_encoder.aimodel` (303,8 MiB) es un transformer de audio de 24 capas estilo Whisper reescrito en layout nativo ANE `BC1S` con `Conv2d`, `SafeMaxAbsLayerNorm` y `BidirectionalSDPA`. Emplea un frontend log-mel estándar de 128 bins (16 kHz, `n_fft=400`, `hop_length=160`, escala mel Slaney, ventana Hann periódica, reflect pad). Incluye un parche específico para iPhone que sustituye el `torch.clamp` de `MaxAbsLayerNorm` por escalado max-abs seguro en FP16-FTZ con suelos aditivos, eliminando un fallo de compilación offline en `h19p`.

El componente `decoder.aimodel` (1.242,8 MiB) es el backbone Qwen3 de 28 capas con `hidden=2048`, con todas las capas `RMSNorm` reemplazadas por `SafeFTZMaxAbsRMSNorm`. La decodificación se fusiona en una única llamada ANE (`extend_1024_8`, `extend_1024_16`, `extend_1024_64`) que integra la generación de `causal_mask` en FP16, el backbone de 28 capas con caché KV con `interleave=8`, la selección de fila activa, el `lm_head` de 6 bits (`Conv2d 2048 -> 151936`) y un argmax FP16 en dos etapas (`amax + where + amin`), devolviendo un par FP16 de 4 bytes. Los embeddings (`embed_tokens.safetensors`, 297,0 MiB) se sirven con `mmap` zero-copy en CPU con menos de 3 MiB de RAM residente y similitud coseno superior a 0,9999 frente a FP32. La conversión se realizó con `apple/coreai-models` (commit `f6657f7`) y `coreai-torch 0.4.3`.

## Capacidades

- Reconocimiento automático de voz (ASR) en chino, inglés y multilingüe.
- Transcripción de audio en campo lejano (far-field) y en condiciones de baja tasa de bits (AAC 24 kbps).
- Sesgo de vocabulario y nombres propios mediante contexto de sistema (`<|im_start|>system`).
- Inferencia 100% en dispositivo sobre Apple Neural Engine, sin SDK de terceros.
- Tokenización offline embebida (`tokenizer.json` + `tokenizer_config.json`).
- Procesamiento por ventanas de audio de 8 segundos con atención block-diagonal independiente.
- No se documentan capacidades de tool calling, agentes, visión ni audio bidireccional.

## Casos de uso

- Transcripción de reuniones en dispositivo: el modelo procesa audio far-field con un 5,80% de error en WenetSpeech `test_meeting`, lo que permite transcribir reuniones localmente en un iPhone Pro sin enviar audio a la nube.
- Subtitulado y notas de voz en apps iOS: con RTF 0,102 (unas 9,8 veces más rápido que tiempo real), puede transcribir grabaciones de voz en segundo plano con latencia baja y sin conexión.
- Dictado con vocabulario personalizado: el sesgo de glosario vía contexto de sistema permite mejorar la precisión de nombres propios y términos técnicos, con una reducción de error del 1,87% al 0,70% en el conjunto de prueba con hotwords.
- Transcripción de audio de baja tasa de bits (Apple Watch): el modelo mantiene un 0,82% de error en clips AAC de 24 kbps, adecuado para transcribir audio capturado por wearables.
- Asistentes de voz offline en iOS 27+: al ejecutarse íntegramente en ANE con 740 MiB residentes, encaja en apps de asistente que requieren privacidad y funcionamiento sin red.
- Pipelines de accesibilidad: transcripción en tiempo real de conversaciones para subtítulos en directo en dispositivos Apple con 8 GB o más de RAM.
- Procesamiento por lotes en Mac con macOS 27+: el bundle puede integrarse en herramientas de escritorio para transcribir archivos de audio localmente sin servicios externos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 35 clips (627,7 s de audio) en Apple Silicon ANE:

| Benchmark | Qwen3-ASR-0.6B ANE | Qwen3-ASR-1.7B ANE | RTF |
|---|---:|---:|---:|
| WenetSpeech `test_meeting` (15 clips far-field) | 6,60% | 5,80% | 0,131 |
| Multi-speaker chino/inglés limpio (10 clips) | 0,93% | 0,93% | 0,094 |
| Watch 24 kbps AAC far-field (10 clips) | 1,87% | 0,82% | 0,097 |
| Watch 24 kbps AAC far-field + hotwords (10 clips) | 1,63% | 0,70% | 0,105 |

Velocidad de decodificación en ANE: 31–34 tokens por segundo.

## Requisitos de hardware

- Bundle total: 1854,6 MiB (1.944.725.815 bytes).
- Hardware objetivo: iPhone Pro con 8 GB o más de RAM (iPhone 15 Pro, 16 Pro, 17 Pro, 18 Pro) con iOS 27+.
- Huella en ANE en caliente: unos 740 MiB de app; pico de compilación en frío de unos 2,38 GiB.
- Verificación de compilación con `xcrun coreai-build compile --platform iOS --min-deployment-version 27.3 --preferred-compute neural-engine`, con bytecode `ANE_region` emitido para `h16p`, `h17p`, `h18p` y `h19p`.
- Despliegue: exclusivamente mediante Core AI de Apple (iOS 27+ / macOS 27+). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 31–34 tokens por segundo, RTF 0,102 (unas 9,8 veces más rápido que tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-CoreAI-ANE | 1,7B | no disponible | 5,80% WER en `test_meeting`; RTF 0,102 en ANE | Apache 2.0 | Hugging Face (formato Core AI) |
| Qwen3-ASR-0.6B ANE | 0,6B | no disponible | 6,60% WER en `test_meeting`; RTF no disponible | Apache 2.0 | Incluido en el catálogo Echo del mismo repo |
| Qwen/Qwen3-ASR-1.7B (upstream) | 1,7B | no disponible | no disponible | Apache 2.0 | Hugging Face (formato original) |

## Limitaciones y advertencias

- Restringido a hardware Apple con Core AI (iOS 27+ / macOS 27+); no es portable a otras plataformas.
- Requiere iPhone Pro con 8 GB o más de RAM; el pico de compilación en frío de 2,38 GiB puede ser problemático en dispositivos con poca memoria libre.
- Ventana de audio fija de 8 segundos por chunk; el procesamiento de audio más largo depende de la segmentación en bloques.
- Idiomas documentados limitados a chino, inglés y multilingüe genérico; no se detalla la cobertura por idioma.
- No se documentan capacidades de tool calling, agentes ni visión.
- El paquete es una conversión de terceros (Ray00000) con 61 descargas y 1 like; no es una publicación oficial de Qwen.
- La cuantización agresiva (6 bits en decoder, 8 bits en encoder, int8 en embeddings) puede introducir degradación frente al modelo original, aunque el autor reporta similitud coseno superior a 0,9999 en embeddings.
- Riesgo de alucinación en audio con ruido extremo o voces superpuestas no evaluado en los benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Ray00000/Qwen3-ASR-1.7B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Toolchain de conversión: https://github.com/apple/coreai-models
- Catálogo Echo: https://huggingface.co/Ray00000/Qwen3-ASR-1.7B-CoreAI-ANE/resolve/main/v1/catalog.json
- Catálogo Echo (espejo CN): https://hf-mirror.com/Ray00000/Qwen3-ASR-1.7B-CoreAI-ANE/resolve/main/v1/catalog-cn.json
