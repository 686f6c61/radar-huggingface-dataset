# PageEcho/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano Core ML es una conversión a Core ML del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, realizada por FluidInference y replicada de forma idéntica por PageEcho. El modelo original tiene 450 millones de parámetros y licencia Apache 2.0, y está orientado a transcripción de voz en dispositivo (on-device) en iOS, con 14 idiomas soportados: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.

La versión Core ML utiliza un encoder cuantizado a INT8 y un decoder en FP16 con caché KV externa, con un tamaño total de 505 MB (encoder de 345 MB, decoder de 160 MB y vocabulario). Se ejecuta mediante la librería FluidAudio (CoherePipeline, v0.18.6 o superior) y está pensada para transcripción precisa de notas de voz en aplicaciones iOS, con mediciones publicadas en iPhone 15 Pro que muestran tasas de error inferiores a las de Apple SpeechTranscriber en coreano, japonés e inglés.

Su relevancia radica en que demuestra que un modelo ASR de 450M parámetros puede superar al sistema nativo de Apple en precisión y velocidad (hasta 38× tiempo real) ejecutándose íntegramente en el Neural Engine de un smartphone, sin conexión y con un consumo de memoria de unos 550 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (transformer) para ASR; encoder INT8, decoder FP16 con caché KV externa |
| Parametros totales | 450M (modelo base CohereLabs/cohere-transcribe-2.0-nano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 35 s de audio por ventana; hasta 251 tokens de salida por ventana |
| Tipos de cuantizacion | INT8 (encoder), FP16 (decoder) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc): cohere_encoder.mlmodelc (345 MB), cohere_decoder_cache_external_v3.mlmodelc (160 MB), vocab.json |
| Entrada | Audio mono a 16 kHz |
| Runtime | FluidAudio CoherePipeline v0.18.6+ |
| Tamano del repo | 0.5 GB |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de 450M parámetros desarrollado por CohereLabs. La conversión a Core ML, realizada por FluidInference, mantiene el encoder en INT8 y el decoder en FP16 con una caché KV externa, lo que permite ejecutar la inferencia en el Neural Engine de dispositivos Apple. Los archivos son idénticos byte a byte a la revisión `dc066bf4cafdb54044d0584666a125deb5859087` del repositorio original de FluidInference; no se ha reconvertido ni recuantizado nada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card tampoco detalla innovaciones arquitectónicas específicas más allá de la propia arquitectura encoder-decoder y la gestión de ventanas de audio de hasta 35 segundos con un máximo de 251 tokens de salida por ventana.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción de audio mono a 16 kHz en ventanas de hasta 35 segundos.
- Modo de transcripción verbatim (seleccionable mediante `transcriptMode: .verbatim`).
- Selección explícita de idioma en la inferencia (`language: .korean`, etc.).
- Ejecución on-device en iOS mediante FluidAudio, con aceleración en Neural Engine, GPU o CPU.
- Procesamiento de grabaciones largas mediante segmentación en ventanas (hasta 66 minutos medidos, con 198 ventanas).
- No soporta timestamps a nivel de palabra.
- No dispone de modo streaming.
- Devuelve únicamente texto; no genera puntuación ni normalización adicional más allá de lo que produce el modelo.

## Casos de uso

- Transcripción de notas de voz en apps iOS: el modelo procesa audio de hasta 35 s por ventana con un consumo de ~550 MB en Neural Engine, adecuado para transcribir notas de voz de forma local sin enviar datos a la nube.
- Dictado y entrada de texto por voz multilingüe: con 14 idiomas y selección explícita de idioma, puede integrarse en teclados o asistentes de escritura que necesiten cambiar de idioma sin reconexión.
- Actas y resúmenes de reuniones largas: las mediciones muestran 38× tiempo real en grabaciones de 11 a 66 minutos, lo que permite transcribir reuniones completas en menos de dos minutos en un iPhone 15 Pro.
- Subtitulado offline de contenido audiovisual: al no requerir conexión y soportar japonés, coreano e inglés con tasas de error del 2-5%, es viable para generar subtítulos en dispositivos sin red.
- Aplicaciones de accesibilidad: transcripción en tiempo casi real de conversaciones para personas con discapacidad auditiva, ejecutándose localmente y sin coste de API.
- Procesamiento de audio confidencial en entornos sanitarios o legales: al ejecutarse íntegramente en el dispositivo, los datos de voz no salen del terminal, lo que facilita el cumplimiento de requisitos de privacidad.
- Integración en pipelines de análisis de llamadas o entrevistas: la API de FluidAudio permite procesar lotes de grabaciones segmentadas por pausas, con la advertencia de cortar ventanas en pausas y no en longitudes fijas.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, realizadas el 2026-12-08 en un iPhone 15 Pro (A17 Pro, 8 GB) con FluidAudio `5ce7314` (v0.18.6), unidades de cómputo por defecto (CPU + Neural Engine). Conjunto FLEURS test, 50 frases por idioma. CER para coreano y japonés, WER para inglés; menor es mejor.

| Tasa de error (%) | Coreano | Japonés | Inglés |
|---|---:|---:|---:|
| Este modelo (Core ML q8), sin dígitos | 2.08 | 5.21 | 5.79 |
| Apple SpeechTranscriber, sin dígitos | 2.98 | 6.80 | 9.72 |
| Este modelo, frases con dígitos | 3.87 | 3.77 | 4.98 |
| Apple SpeechTranscriber, frases con dígitos | 4.87 | 4.45 | 9.58 |

Grabaciones largas (frases unidas con 0,8 s de silencio, ventanas cortadas en límites de frase, mediana de 17 s):

| Grabación | Ventanas | Tiempo | Velocidad | Tasa de error, Apple → este modelo | Estado térmico |
|---|---:|---:|---:|---|---|
| Coreano, 11 min (664 s) | 33 | 17.3 s | 38× tiempo real | 3.11 → 2.48 | nominal |
| Coreano, 66 min (3.983 s) | 198 | 106.6 s | 37× tiempo real | 3.39 → 2.57 | nominal |
| Japonés, 11.5 min (693 s) | 31 | 18.3 s | 38× tiempo real | 5.77 → 4.60 | nominal |

Tiempos de carga y memoria:

| Unidades de cómputo | Primera carga | Cargas posteriores | Memoria tras carga | 644 s de coreano |
|---|---:|---:|---:|---:|
| CPU + Neural Engine (por defecto) | 18.5 s | 0.2 s | 538-561 MB | 19.1 s (34× tiempo real) |
| CPU + GPU | 2.2 s | — | 65 MB | 142.6 s (4.5× tiempo real) |
| Todas | 20.6 s | — | 599 MB | — |

La salida Core ML coincide casi exactamente con la build MLX de 8 bits en Mac: texto normalizado idéntico en 49/50 frases de coreano, 44/50 de japonés y 49/50 de inglés, con tasas de error de 2.08 / 4.88 / 5.79 para MLX.

## Requisitos de hardware

- Memoria: ~550 MB de huella física del proceso con el modelo cargado en Neural Engine (538-561 MB medidos); 65 MB con CPU + GPU; 599 MB con todas las unidades.
- GPU/dispositivo recomendado: iPhone 15 Pro (A17 Pro, 8 GB) es el dispositivo de referencia medido. No se han publicado mediciones en otros iPhone ni en iPad o Mac.
- Cabe en consumer hardware: sí, en iPhone con Neural Engine; el modelo completo ocupa 505 MB en disco.
- Opciones de despliegue: FluidAudio CoherePipeline (v0.18.6+) en iOS; la build original de FluidInference está disponible en Hugging Face; existe una build MLX de 8 bits para Mac.
- Latencia y throughput: ~0.54 s por ventana (mediana, máximo 0.8 s); 34-38× tiempo real en Neural Engine; 4.5× tiempo real en CPU + GPU.
- Primera carga: 18.5 s (compilación para Neural Engine, luego cacheada por el sistema); cargas posteriores: 0.2 s.
- Estado térmico: nominal en ejecuciones de hasta 66 minutos; ejecutar dos veces seguidas una grabación de 66 minutos eleva el estado a `fair`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Idiomas | Licencia | Disponibilidad | Rendimiento (FLEURS) |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano Core ML (este) | 450M | 35 s / 251 tokens | 14 | Apache 2.0 | Hugging Face (Core ML) | 2.08 CER ko, 5.21 CER ja, 5.79 WER en |
| Apple SpeechTranscriber | No disponible | No disponible | No disponible | Propietaria (iOS) | Integrado en iOS | 2.98 CER ko, 6.80 CER ja, 9.72 WER en |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 450M | 35 s / 251 tokens | 14 | Apache 2.0 | Hugging Face | No disponible en la información proporcionada |
| Build MLX 8-bit (FluidInference) | 450M | 35 s / 251 tokens | 14 | Apache 2.0 | Hugging Face | 2.08 CER ko, 4.88 CER ja, 5.79 WER en |

## Limitaciones y advertencias

- Solo devuelve texto: no genera timestamps a nivel de palabra ni soporta modo streaming.
- Las ventanas deben cortarse en pausas, no en longitudes fijas de 35 s. Con ventanas fijas el modelo puede omitir voz tras una pausa dentro de la ventana (81 caracteres perdidos en una ejecución en Mac con japonés; 21 al cortar en límites de frase, similar a Apple con 23).
- El Neural Engine no se ejecuta en segundo plano: si la app pasa a background a mitad de una ejecución, el trabajo se detiene y se reanuda al volver a primer plano.
- El silencio produce texto vacío: 60 s de silencio, ruido rosa o un tono devuelven cadena vacía (ejecución en Mac con build MLX).
- Las mediciones son limitadas: un solo dispositivo, 50 frases de habla leída por idioma, audio limpio de estudio. No se han medido habla conversacional, salas ruidosas, otros iPhone, consumo de batería ni los once idiomas restantes en el teléfono.
- La conversión es un espejo fijado a una revisión concreta de FluidInference; no es una conversión propia de PageEcho.
- Uso comercial permitido bajo Apache 2.0, la misma licencia que el modelo original.
- Riesgo de alucinación en ASR: no se han publicado datos específicos sobre inserciones espurias en audio ruidoso o con acentos no representados en FLEURS.
- El modelo base no documenta en esta ficha el número de tokens de entrenamiento ni la composición del dataset, por lo que no se puede evaluar el sesgo de dominio.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/PageEcho/cohere-transcribe-2.0-nano-coreml
- Repositorio original de la conversión (FluidInference): https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Modelo base (CohereLabs): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime FluidAudio: https://github.com/FluidInference/FluidAudio
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- App PageEcho (App Store): https://apps.apple.com/app/id6755965837
