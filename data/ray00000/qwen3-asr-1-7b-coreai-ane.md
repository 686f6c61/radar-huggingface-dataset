# Ray00000/Qwen3-ASR-1.7B-CoreAI-ANE

## Resumen

Qwen3-ASR-1.7B-CoreAI-ANE es una conversion nativa a Apple Core AI (formato `.aimodel`) del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B, realizada por el usuario Ray00000. El paquete esta compilado y verificado sin conexion para inferencia en el Apple Neural Engine (ANE) de iPhone con iOS 27+ y macOS 27+, sin depender de SDK de inferencia de terceros.

El modelo resuelve la transcripcion de voz en local sobre hardware Apple, con un bundle de 1.854,6 MiB y una huella en ANE en caliente de aproximadamente 740 MiB. Alcanza 31-34 tok/s con un RTF de 0,102 (unas 9,8 veces mas rapido que tiempo real) en iPhone Pro de 8 GB o mas. Su relevancia actual radica en que permite ASR multilingue (chino, ingles y multilingue) completamente en dispositivo en la plataforma iOS 27, con soporte de sesgo por hotwords y sin salida de audio a la nube.

La arquitectura combina un encoder de audio estilo Whisper de 24 capas y un decoder transformer Qwen3 de 28 capas con `hidden=2048`, ambos cuantizados mediante paletizacion KMeans (8 bits para el encoder, 6 bits para el decoder).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio estilo Whisper (24 capas) + decoder transformer Qwen3 (28 capas, hidden=2048) |
| Parametros totales | 1.700 millones (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio fija de 8 s por bloque mel; atencion en bloques independientes de 800 frames) |
| Tipos de cuantizacion | Paletizacion KMeans 8-bit (audio encoder), 6-bit (decoder), int8 simetrico por fila con escala FP16 (embed_tokens) |
| Idiomas soportados | Chino (zh), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI), `embed_tokens.safetensors`, `tokenizer.json` |

## Arquitectura y entrenamiento

El paquete se compone de tres artefactos principales. El `audio_encoder.aimodel` (303,8 MiB, paletizacion KMeans de 8 bits) es un transformer de audio de 24 capas reescrito en layout nativo ANE `BC1S` con `Conv2d`, `SafeMaxAbsLayerNorm` y `BidirectionalSDPA`. Utiliza una ventana fija de 8 segundos (`mel_chunks: [8, 1, 128, 100]` FP16) que es matematicamente exacta para cualquier audio de 1,0 s o mas, porque el `Qwen3ASRAudioEncoder` original emplea ventanas de atencion block-diagonal independientes de 800 frames. El frontend es log-mel estandar de 128 bins estilo Whisper (16 kHz, `n_fft=400`, `hop_length=160`, escala mel Slaney, ventana Hann periodica, padding reflect).

El `decoder.aimodel` (1.242,8 MiB, paletizacion KMeans de 6 bits) es un backbone Qwen3 de 28 capas con `RMSNorm` sustituidas por `MaxAbsRMSNorm(floor="add")` seguras frente a desbordamiento FP16. El `lm_head` esta desacoplado en cuatro entrypoints ANE (`extend_1024_8`, `extend_1024_16`, `extend_1024_64` y un `lm_head` de un solo token con `Conv2d` de 6 bits), lo que elimina un bug del compilador ANE de Core AI con embeddings atados int8, reduce el pico de RAM mas de 3 veces y acelera la decodificacion mas de 3 veces. Los embeddings (`embed_tokens.safetensors`, 297,0 MiB) usan int8 simetrico por fila con escala FP16 y lookup `mmap` sin copia en CPU (menos de 3 MiB residentes, similitud coseno superior a 0,9999 frente a FP32).

La conversion se realizo con `apple/coreai-models` (commit `f6657f71417cf52ed68e940e4a237beb56c20f09`) y `coreai-torch 0.4.3`. Se aplico una correccion especifica para iPhone en `SafeMaxAbsLayerNorm`, sustituyendo `torch.clamp` por suelos aditivos seguros en FP16 (`+ 1e-4` y `+ tiny`), que elimina un fallo de `ANECCompileOffline` en `h19p` manteniendo paridad exacta en los 9 objetivos de chip iOS 27 (`h13g` a `h19p`). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) en chino, ingles y multilingue.
- Transcripcion de audio en campo lejano (far-field) y en condiciones de baja tasa de bits (AAC a 24 kbps).
- Sesgo por hotwords y glosarios de nombres propios mediante contexto nativo `<|im_start|>system`.
- Inferencia completamente en dispositivo sobre ANE, sin SDK de terceros ni conexion a red.
- Tokenizacion offline mediante `tokenizer.json` y `tokenizer_config.json` embebidos.
- Procesamiento de audio de cualquier duracion igual o superior a 1,0 s mediante ventanas independientes de 8 s.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones en dispositivo: el modelo procesa audio de campo lejano con un 5,80% de tasa de error en WenetSpeech `test_meeting`, adecuado para grabar y transcribir reuniones en un iPhone sin enviar audio a servidores.
- Subtitulado y notas de voz en apps iOS: con un RTF de 0,102 (unas 9,8 veces mas rapido que tiempo real), permite transcribir notas de voz y mensajes de audio casi instantaneamente en el propio telefono.
- Dictado con vocabulario tecnico: el sesgo por hotwords y glosarios permite mejorar la precision de nombres propios y terminos especializados, con una tasa de error del 0,70% en audio AAC de 24 kbps con hotwords.
- Transcripcion de audio comprimido de smartwatch: el modelo mantiene un 0,82% de tasa de error en audio AAC a 24 kbps de campo lejano, util para transcribir grabaciones de baja calidad procedentes de relojes.
- Asistentes de voz multilingues en local: soporta chino e ingles en el mismo modelo, lo que permite construir asistentes que alternan idiomas sin depender de servicios en la nube.
- Procesamiento por lotes en macOS: el mismo bundle `.aimodel` compilado para macOS 27 permite transcribir archivos de audio en equipos Apple Silicon con ANE, integrable en pipelines locales de transcripcion.
- Privacidad y cumplimiento normativo: al ejecutarse integramente en el dispositivo con un footprint en caliente de unos 740 MiB, es adecuado para aplicaciones que no pueden enviar audio a la nube por requisitos de privacidad.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 35 clips (627,7 s de audio) en Apple Silicon ANE:

| Benchmark | Qwen3-ASR-0.6B ANE | Qwen3-ASR-1.7B ANE | RTF |
|---|---:|---:|---:|
| WenetSpeech `test_meeting` (15 clips reales de campo lejano) | 6,60% | 5,80% | 0,131 |
| Chino/ingles limpio multi-hablante (10 clips) | 0,93% | 0,93% | 0,094 |
| Watch 24 kbps AAC campo lejano (10 clips) | 1,87% | 0,82% | 0,097 |
| Watch 24 kbps AAC campo lejano + hotwords (10 clips) | 1,63% | 0,70% | 0,105 |

Velocidad de decodificacion en ANE: 31-34 tok/s, RTF 0,102 (aproximadamente 9,8 veces mas rapido que tiempo real).

## Requisitos de hardware

- Hardware objetivo: iPhone Pro con 8 GB o mas (iPhone 15 Pro, 16 Pro, 17 Pro, 18 Pro) con iOS 27+, y macOS 27+ en Apple Silicon.
- Huella en ANE en caliente: aproximadamente 740 MiB de footprint de app (los pesos residen en el demonio `aned` del sistema); pico de compilacion en frio de unos 2,38 GiB.
- Tamano total del bundle: 1.854,6 MiB (1.944.662.993 bytes).
- Compilacion verificada con `xcrun coreai-build compile --platform iOS --min-deployment-version 27.3 --preferred-compute neural-engine`, con bytecode `ANE_region` nativo para los objetivos `h16p`, `h17p`, `h18p` y `h19p` (y paridad en `h13g` a `h19p`).
- No requiere GPU dedicada ni SDK de inferencia de terceros; la inferencia se ejecuta en el Apple Neural Engine.
- No se dispone de datos de despliegue en vLLM, llama.cpp, Ollama o TGI, ya que el formato `.aimodel` es especifico de Core AI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WenetSpeech test_meeting) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-CoreAI-ANE | 1,7B | No disponible (ventana de audio de 8 s por bloque) | 5,80% | Apache 2.0 | Hugging Face (Core AI / ANE) |
| Qwen3-ASR-0.6B ANE | 0,6B | No disponible | 6,60% | Apache 2.0 | Incluido en el catalogo Echo del mismo repo |
| Qwen/Qwen3-ASR-1.7B (original) | 1,7B | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El paquete esta restringido a Apple Core AI y al Apple Neural Engine con iOS 27+ o macOS 27+; no es portable a otras plataformas ni a versiones anteriores de iOS.
- Requiere iPhone Pro con 8 GB de RAM o mas; los modelos no Pro o con menos memoria no estan soportados segun la model card.
- El pico de compilacion en frio de unos 2,38 GiB puede provocar presion de memoria en dispositivos con poca RAM libre.
- La ventana de audio es fija de 8 segundos por bloque; el audio debe ser de al menos 1,0 s.
- Idiomas documentados: chino, ingles y multilingue; no se detalla la lista completa de idiomas soportados ni su calidad por idioma.
- No se dispone de informacion sobre sesgos del modelo base, tasas de alucinacion ni evaluaciones fuera de los 35 clips publicados.
- El modelo es una conversion cuantizada (8-bit y 6-bit KMeans, int8 en embeddings); puede haber perdidas de precision frente al modelo original, aunque el autor reporta similitud coseno superior a 0,9999 en los embeddings.
- No se documentan capacidades de generacion de texto, razonamiento ni tool calling; el uso previsto es exclusivamente ASR.
- La licencia Apache 2.0 permite uso comercial, pero la toolchain de conversion (`apple/coreai-models`) es BSD-3-Clause y debe respetarse su atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ray00000/Qwen3-ASR-1.7B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Toolchain de conversion: https://github.com/apple/coreai-models
- Catalogo Echo: https://huggingface.co/Ray00000/Qwen3-ASR-1.7B-CoreAI-ANE/resolve/main/v1/catalog.json
- Catalogo Echo (espejo CN): https://hf-mirror.com/Ray00000/Qwen3-ASR-1.7B-CoreAI-ANE/resolve/main/v1/catalog-cn.json
