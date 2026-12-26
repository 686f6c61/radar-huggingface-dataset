# Ray00000/MOSS-Transcribe-Diarize-0.9B-CoreAI-ANE

## Resumen

MOSS-Transcribe-Diarize 0.9B CoreAI ANE es una conversión nativa para Apple Core AI (`.aimodel`) del modelo `OpenMOSS-Team/MOSS-Transcribe-Diarize`, publicada por el usuario Ray00000 el 19 de diciembre de 2026. El objetivo es ejecutar en el Apple Neural Engine de iPhone (iOS 27+) y Macs con Apple Silicon (macOS 27+) una pipeline conjunta de reconocimiento automático de voz, diarización de hablantes, marcas temporales por intervención y gestión de solapamiento de voces (crosstalk), sin SDKs de inferencia de terceros.

El bundle ocupa 769,3 MiB (806.667.177 bytes) y combina un encoder de audio de 24 capas tipo Whisper-medium con un decoder de 28 capas basado en Qwen3-0.6B, cuantizados con paletización KMeans de 6 y 4 bits. La longitud de contexto es de 2.048 tokens, suficiente para ventanas de audio continuo de unos 55-60 segundos con más de 1.100 tokens de margen de salida. El modelo base es de OpenMOSS-Team y se distribuye con licencia Apache 2.0.

La relevancia ahora es práctica: demuestra que un sistema de ASR con diarización puede caber y ejecutarse íntegramente en el Neural Engine de un iPhone de gama alta con alrededor de 1 GiB de memoria residente, alcanzando un factor de tiempo real (RTF) de 0,122 (~8,2× tiempo real) en un iPhone 18 Pro. Incluye correcciones específicas para FP16 con flush-to-zero en ANE, como `SafeFTZMaxAbsRMSNorm` y `SafeMaxAbsLayerNorm`, sin las cuales las activaciones de attention sink colapsan numéricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida encoder-decoder: encoder de audio de 24 capas (tipo Whisper-medium, d_model=1024, 16 cabezas) con frontend convolucional stride-2 y adaptador MLP de fusión temporal 4×; decoder transformer de 28 capas Qwen3-0.6B (hidden=1024, GQA 16Q/8KV) |
| Parametros totales | 0,9B nominales en el decoder base; el bundle completo ocupa 769,3 MiB (806.667.177 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (~55-60 s de audio multihablante por ventana) |
| Tipos de cuantizacion | Paletización KMeans agrupada: 6 bits g=16 en encoder y atención/capas de borde/lm_head del decoder; 4 bits g=8 en FFN de capas intermedias (2..25); embeddings int8 con pread/mmap (~304 KiB de escalas) |
| Idiomas soportados | Chino, inglés y multilingüe (más de 50 idiomas según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI de Apple), v3 recomendado; v1 y v2 preservados para runtimes heredados |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento nuevo: se toma `OpenMOSS-Team/MOSS-Transcribe-Diarize` (commit `e6d68cdfcddbdad1a7e8454f0cb859cad76e2502`) y se compila con `apple/coreai-models` (commit `f6657f71417cf52ed68e940e4a237beb56c20f09`) y `coreai-torch 0.4.3`. El `audio_encoder.aimodel` (229,1 MiB) reescribe el encoder Whisper-medium en layout BC1S nativo de ANE, con `Conv2d`, `SafeMaxAbsLayerNorm` y SDPA bidireccional por cabeza con disposición `key`. La entrada es fija de 30 segundos (`mel_features: [1, 80, 1, 3000]` FP16), con frontend Whisper log-mel de 80 bins (16 kHz, n_fft=400, hop_length=160, escala mel Slaney, ventana Hann periódica, relleno reflectante y padding a 480.000 muestras antes de la STFT).

El `decoder.aimodel` (380,7 MiB) mantiene atención, capas frontera (0, 1, 26, 27) y `lm_head` en 6 bits, y comprime la FFN de las capas 2..25 a 4 bits para reducir ancho de banda de memoria. La innovación clave es `SafeFTZMaxAbsRMSNorm`: las activaciones del token `im_start` alcanzan |x| ≈ 34.480 en la capa 2, lo que en FP16 hace que `1/max(|x|)` caiga por debajo del mínimo normal y se vacíe a cero en ANE (flush-to-zero), colapsando el attention sink. El escalado `m = max(|x|) * 0.0625 + 1e-4` mantiene el rango seguro. Además, la decodificación usa Split-Prefill (`prefill_2048_{8,16,64,128}`) y un extend fusionado `extend_2048_8` con Top-K 3 seguro en FP16.

No hay datos en la información proporcionada sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz con salida de transcripción compacta en formato `[start][Sxx]text[end]`.
- Diarización multihablante con etiquetas `[S01]`, `[S02]`, etc.
- Marcas temporales a nivel de intervención y soporte de solapamiento de voz (crosstalk).
- Anclas temporales numéricas cada 5 segundos, con una tasa de emisión de 12,5 tokens/s.
- Candidatos acústicos Top-K 3 nativos en el dispositivo (`next_token_topk`) para re-puntuación offline o en la nube de nombres propios.
- Cobertura multilingüe de más de 50 idiomas, con chino e inglés declarados de forma explícita.
- Ejecución 100 % en ANE: verificación de `mps.fullyPlacedOnANE` y `mps.noGPUActivity` en los 6 puntos de entrada.
- No se declara soporte de tool calling, agentes ni capacidades de visión.

## Casos de uso

- Transcripción de reuniones en el dispositivo: el modelo produce en una sola pasada texto, hablantes y marcas temporales para ventanas de 55-60 segundos, útil en apps de notas para iPhone que no pueden enviar audio a la nube por privacidad.
- Subtitulado y actas automáticas de entrevistas: las anclas temporales cada 5 segundos permiten alinear subtítulos y generar resúmenes con atribución de voz sin post-procesado pesado.
- Diarización de llamadas y grabaciones de atención al cliente: las etiquetas `[S01]`/`[S02]` y la gestión de crosstalk permiten separar agente y cliente en grabaciones de campo con solapamiento.
- Dictado y entrada de voz en apps iOS 27+: con RTF 0,122 (unas 8,2× tiempo real) en iPhone 18 Pro, es viable la transcripción casi inmediata de dictados cortos y medios.
- Re-puntuación de nombres propios en pipelines híbridos: los candidatos Top-K 3 exportados localmente permiten corregir entidades en servidor o con un modelo de lenguaje ligero, manteniendo el audio en el dispositivo.
- Procesado por lotes en Mac con Apple Silicon: la conversión macOS 27+ sirve para transcribir archivos de audio grandes sin GPU dedicada, usando el Neural Engine de la máquina.
- Investigación en ASR on-device: al ser una conversión reproducible con código de exportación, sirve de base para estudiar cuantización 6/4 bits y correcciones FP16-FTZ en ANE.

## Benchmarks y rendimiento

La model card no incluye benchmarks académicos (MMLU, WER, etc.). Los únicos datos de rendimiento son mediciones de inferencia del autor:

| Metrica | Valor |
|---|---|
| RTF en iPhone 18 Pro (h19p, iOS 27.3) | 0,122 (~8,2× tiempo real), media sobre 278 grabaciones (v1) |
| Latencia de encoder en M4 ANE | 234,6 ms (v1) → 158,1 ms (v3), -32,6 % |
| Tiempo de compilación offline en h19p | 140,3 s → 102,0 s (v3), -27,3 % |
| Latencia E2E en 83 clips | -6,35 % en v3 frente a v2 |
| Paridad numérica v3 vs v2 | coseno = 1,000000, transcripciones/hablantes/marcas idénticas |
| Tamaño del bundle | 769,3 MiB en v3 (-134 MiB frente a v1) |
| Memoria residente en caliente | ~1,0 GiB |

No se han publicado resultados de benchmarks estándar (como WER o DER) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: ~1,0 GiB residente en caliente; el bundle pesa 769,3 MiB.
- Hardware objetivo: iPhone con 8 GB o más de RAM (iPhone 15 Pro, 16, 17, 18 Pro) con iOS 27+, y Macs con Apple Silicon con macOS 27+.
- Cabe en hardware de consumo: sí, en iPhone recientes con Neural Engine compatible y en Mac Apple Silicon; no está dirigido a GPU NVIDIA ni a CPU genérica.
- Despliegue: Apple Core AI con `.aimodel` y `xcrun coreai-build`; se recomienda la versión `v3/`. El repositorio `github.com/elloray/moss-on-iphone` ofrece el paquete Swift `MossCoreAI` y la CLI `moss-cli` para macOS 27+. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput/latencia: RTF 0,122 en iPhone 18 Pro y 158,1 ms de encoder en M4 ANE según el autor.

## Comparativa con modelos similares

No hay en la información disponible comparativas con modelos ASR-diarización alternativos (por ejemplo, Whisper, Parakeet o SenseVoice). Datos del propio modelo frente a su base:

| Aspecto | MOSS-Transcribe-Diarize (base) | Esta conversión CoreAI ANE v3 |
|---|---|---|
| Formato | Pesos Hugging Face | `.aimodel` Core AI |
| Cuantización | No detallada | 6 y 4 bits KMeans agrupada |
| Hardware objetivo | No especificado | ANE de iPhone/Mac |
| Diarización y timestamps | Sí (capacidad del base) | Sí, con Top-K 3 acústico añadido |
| Licencia | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- Es una conversión cuantizada a 6/4 bits: aunque el autor reporta paridad coseno 1,000000 frente a v2, conviene validar el WER y el DER en el dominio propio antes de producción.
- Entrada fija de 30 segundos por chunk de encoder; el contexto de 2.048 tokens cubre ventanas de ~55-60 s, por lo que audios más largos requieren segmentación.
- Depende de iOS 27+/macOS 27+ y de compiladores Core AI; no es ejecutable en versiones anteriores ni fuera del ecosistema Apple.
- Los propios autores documentan que un fallo FP16-FTZ en ANE provocaba colapso numérico; cualquier re-exportación debe conservar `SafeFTZMaxAbsRMSNorm` y `SafeMaxAbsLayerNorm`.
- Riesgo de alucinación típico de ASR en audio con ruido, habla solapada intensa o idiomas poco representados, pese a declarar más de 50 idiomas.
- No se documentan sesgos específicos ni datos de composición del entrenamiento en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero las dependencias de Apple Core AI y el runtime iOS/macOS imponen sus propias condiciones de plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/Ray00000/MOSS-Transcribe-Diarize-0.9B-CoreAI-ANE
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Motor de inferencia Swift, parser en streaming y exportador: https://github.com/elloray/moss-on-iphone
- `apple/coreai-models`: https://github.com/apple/coreai-models
- arXiv:2601.01554 (referenciado en los tags del repo)
