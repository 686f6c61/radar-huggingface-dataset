# twn39/cohere-transcribe-2.0-nano-CoreML

## Resumen

Cohere Transcribe 2.0 Nano CoreML es una conversión optimizada para Apple Neural Engine (ANE) del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, desarrollado originalmente por Cohere Labs y adaptado a CoreML por el usuario twn39. El modelo base cuenta con 456 millones de parámetros, soporta 14 idiomas y ofrece transcripción verbatim/clean junto con alineación de timestamps a nivel de palabra con precisión de 10 ms. Esta versión CoreML está pensada para ejecución totalmente local en dispositivos Apple con iOS 18+ y macOS 15+.

La conversión emplea `MLProgram` precompilado (`.mlmodelc`) y una estrategia de precisión mixta heterogénea que reduce el peso total a 465,5 MB, un 49 % menos que el checkpoint BF16 original de 912 MB. Se ha verificado de extremo a extremo en un iPhone 17 Pro físico (A19 Pro) con una coincidencia exacta de tokens del 100 % frente a PyTorch FP32 en pruebas con inglés, chino, japonés y alemán.

La relevancia de esta ficha radica en que demuestra que un modelo ASR multilingüe de calidad puede ejecutarse íntegramente en el Neural Engine de un teléfono, con residencia ANE del 100 % en el encoder y del 94,7 % en el decoder, y un consumo de RAM pico de 230,8 MB. Es una referencia práctica para quienes necesiten ASR on-device sin conexión, con timestamps de palabra y sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de 24 capas) + decoder autorregresivo GQA de 4 capas; conversión CoreML `MLProgram` |
| Parametros totales | 456 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio: 3501 frames tras subsampling 8x, salida 438 frames) |
| Tipos de cuantizacion | LUT8 (kmeans, g=32) en lineales 2D; W8A16 per_channel en convoluciones 1x1; FP16 en convoluciones espaciales 3x3 y k=9; FP16 deduplicado en embed_tokens/lm_head; FP32 en word_boundary_head; palettization LUT8 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlmodelc` (MLProgram precompilado); tokenizer en JSON/Jinja |
| Tamano total del repo | 0,5 GB (465,5 MB de artefactos; 447,1 MB sin WordAligner) |
| Plataformas | iOS 18+, macOS 15+ |
| Precisión verificada | Coincidencia exacta de tokens 100 % vs PyTorch FP32 en 6 clips E2E |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR basado en FastConformer con un encoder de 24 capas que aplica subsampling 8x (de 3501 a 438 frames) y un decoder autorregresivo de 4 capas con atención GQA (8 cabezas de query, 4 de key/value) que opera con `T=1` en modo incremental. La conversión CoreML divide el encoder en dos chunks (`AudioEncoderPart1` con capas 0-11 y `AudioEncoderPart2` con capas 12-23) para respetar el límite de memoria de compilación XPC del `ANECompilerService` de iOS, logrando residencia ANE del 100 % en ambos chunks. El decoder alcanza el 94,7 % de residencia ANE y el `WordAligner` combina una cabeza CTC (11,51 M parámetros) en ANE con una cabeza de límites de palabra (1,94 M) en FP32 sobre CPU.

Las innovaciones técnicas de la conversión incluyen: reescritura de la atención del encoder como `matmul + softmax + matmul` explícito para evitar la corrupción de máscaras de padding en `ios18.scaled_dot_product_attention` (mejora de +48,25 dB de paridad, hasta 52,88 dB con cos = 0,999998); `RMSNorm` espejado bidireccional con escalado a `max|xs| = 16,0` para manejar 10 órdenes de magnitud de varianza de activación; sustitución de `SiLU` por una formulación exacta sin desbordamiento; plegado en FP64 de 24 capas `BatchNorm1d` en `Conv2d` depthwise 4D; y preservación de todas las convoluciones espaciales en FP16 para evitar la corrupción INT8 de convoluciones espaciales del A19 Pro. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 14 idiomas.
- Transcripción en modo verbatim y modo clean (normalización de texto).
- Alineación de timestamps a nivel de palabra con precisión de 10 ms mediante `WordAligner` (CTC a 80 ms + refinamiento de límites a 10 ms).
- Extracción de características CTC a través de taps intermedios (`layer8_hidden` y `layer18_hidden`).
- Decodificación autorregresiva incremental con caché KV empaquetada en un único `MLState` 4D.
- Ejecución totalmente on-device en Apple Silicon (ANE, GPU o mixto).
- No se menciona soporte de tool calling, function calling, agentes ni visión en la información disponible.

## Casos de uso

- Transcripción de reuniones en local: el modelo permite transcribir audio multi-hablante en el propio iPhone o Mac sin enviar datos a la nube, con timestamps de palabra que facilitan la generación de actas y la búsqueda dentro del texto.
- Subtitulado automático de vídeo: los timestamps de 10 ms permiten generar subtítulos sincronizados en 14 idiomas, adecuados para plataformas de vídeo y accesibilidad.
- Dictado por voz en aplicaciones iOS: con 233 tok/s en el decoder y 4,29 ms por token en el A19 Pro, la latencia es compatible con dictado en tiempo real dentro de apps nativas.
- Indexación y búsqueda de archivos de audio: la transcripción verbatim con alineación de palabras permite construir índices de búsqueda sobre grabaciones largas (entrevistas, podcasts, notas de voz) ejecutándose en segundo plano en macOS.
- Atención al cliente y análisis de llamadas: el procesamiento on-device de grabaciones de soporte permite extraer transcripciones y métricas sin exponer conversaciones sensibles a servicios externos.
- Investigación lingüística y corpus multilingües: la cobertura de 14 idiomas y la salida verbatim facilitan la anotación automática de corpus en árabe, griego, japonés, coreano, vietnamita, etc.
- Accesibilidad para personas con discapacidad auditiva: la conversión a texto en tiempo real en el dispositivo, sin conexión, permite aplicaciones de subtitulado en vivo con bajo consumo de RAM (230,8 MB pico).

## Benchmarks y rendimiento

Resultados medidos en iPhone 17 Pro físico (A19 Pro, iOS 26.2) según la model card:

| Configuracion (465,5 MB) | Recarga cacheada | Encoder 35 s (caliente) | Decoder T=1 (caliente) | WordAligner (caliente) | RAM pico | Coincidencia exacta E2E (6 clips) | Top-1 / KL teacher-forced |
|---|---|---|---|---|---|---|---|
| Full ANE (2 chunks, recomendado) | 137 ms (54+49+22+12 ms) | 87,8 ms (399x RT) | 4,29 ms/token (233 tok/s) | 13,6 ms | 230,8 MB | 6/6 (100 %) | 100,0 % / KL <= 0,00024 |
| Monolithic Enc GPU + Dec/Align ANE | 35 ms (primera compilación GPU 4,97 s) | 96,8 ms | 4,13 ms/token (242 tok/s) | 14,6 ms | 378,8 MB | 6/6 (100 %) | 100,0 % / KL <= 0,00005 |
| Todo Metal GPU | 265 ms (primera compilación ~5,7 s) | 95,4 ms | 7,38 ms/token (136 tok/s) | 21,8 ms | 616,7 MB | 6/6 (100 %) | 100,0 % / KL <= 0,00005 |

Datos adicionales: el `TextDecoder` logra una tasa de acierto de `outputBackings` zero-copy del 100 % (352/352) sobre `logits [1, 16384]`. La primera compilación en frío en ANE tarda ~10,9 s por chunk de encoder, ~1,7 s para el decoder y ~0,16 s para el aligner. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: 230,8 MB de `phys_footprint` pico en configuración Full ANE; 378,8 MB en configuración mixta GPU+ANE; 616,7 MB en configuración todo GPU.
- GPU/dispositivos recomendados: iPhone 17 Pro (A19 Pro) verificado; cualquier dispositivo Apple Silicon con iOS 18+ o macOS 15+ que soporte `MLProgram`.
- Cabe en dispositivos consumer Apple: sí, el footprint de 465,5 MB y la RAM pico de 230,8 MB lo hacen apto para iPhone y Mac modernos.
- Opciones de despliegue: CoreML nativo (`MLProgram` precompilado `.mlmodelc`), integrable en apps iOS/macOS vía Core ML framework.
- Latencia y throughput: 87,8 ms para un encoder de 35 s (399x tiempo real), 233 tok/s en decoder, 13,6 ms en WordAligner, en el A19 Pro.
- No se dispone de datos de rendimiento en otras GPU (NVIDIA, AMD) porque el artefacto es específico de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano CoreML (este) | 456 M | 3501 frames (subsampling 8x) | 14 | Apache 2.0 | CoreML, ANE, on-device Apple | Timestamps de palabra 10 ms, 465,5 MB |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 456 M | no disponible | 14 | Apache 2.0 | PyTorch, BF16 (912 MB) | Referencia de precisión FP32 |
| Whisper large-v3 (referencia de categoria) | ~1550 M | 30 s ventana | ~99 | MIT | PyTorch, GGUF, CoreML, etc. | Mayor tamano y cobertura, sin timestamps de palabra nativos a 10 ms |
| Whisper small (referencia consumer) | ~244 M | 30 s ventana | ~99 | MIT | Multiples | Menor precision relativa, sin alineacion de palabra nativa |

La comparativa con Whisper se ofrece como referencia de categoria; no se dispone de datos de benchmarks cruzados en la información proporcionada.

## Limitaciones y advertencias

- El artefacto es específico de Apple Silicon (ANE/GPU); no es ejecutable en GPU NVIDIA ni en CPU x86 sin reconversión.
- Requiere iOS 18+ o macOS 15+; no funciona en versiones anteriores.
- La primera compilación en frío en ANE tarda varios segundos (~10,9 s por chunk de encoder), lo que afecta al arranque inicial.
- El `WordAligner` es opcional; sin él se pierde la alineación de timestamps a 10 ms (footprint baja a 447,1 MB).
- No se dispone de información sobre sesgos del modelo base ni sobre tasas de alucinación en la documentación proporcionada.
- La cobertura lingüística se limita a los 14 idiomas listados; no se garantiza calidad en otros.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base (`CohereLabs/cohere-transcribe-2.0-nano`) para uso comercial en producción.
- El rendimiento medido corresponde a un único dispositivo (iPhone 17 Pro); en hardware Apple más antiguo la latencia y la residencia ANE pueden diferir.
- No se proporcionan datos sobre robustez frente a ruido, acentos o audio de baja calidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/twn39/cohere-transcribe-2.0-nano-CoreML
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
