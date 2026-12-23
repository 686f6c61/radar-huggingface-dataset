# smkrv/parakeet-ultra-coreml

## Resumen

`parakeet-ultra-coreml` es una conversión a Core ML de `moondream/parakeet-ultra`, un ajuste posterior de precisión completa del modelo `nvidia/parakeet-tdt-0.6b-v3` de NVIDIA para reconocimiento automático del habla (ASR). Lo publica el usuario `smkrv` y está pensado para ejecutarse en Apple Silicon (ANE, Neural Engine) mediante la librería FluidAudio, con soporte para iOS 17+ y macOS 14+.

El modelo mantiene la arquitectura, el tokenizador y las convenciones de salida de Parakeet TDT 0.6B v3, por lo que funciona como sustituto directo (drop-in) del componente v3 en cualquier pipeline que ya lo use. La conversión cuantiza el encoder a int8 lineal por canal (595 MB) y reexporta decoder y joint desde el checkpoint Ultra en fp16, con el preprocesador y vocabulario de v3.

Su relevancia radica en que ofrece ASR multilingüe (25 idiomas) ejecutable íntegramente en local sobre hardware de Apple, con mejor precisión que v3 en todos los idiomas evaluados de FLEURS (WER medio de 11,67 % frente a 14,81 %) y sin penalización medible de velocidad respecto a v3 en el ANE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Transducer con decodificación tipo token-and-duration), encoder + decoder RNNT + joint |
| Parametros totales | 0,6 B (heredados de parakeet-tdt-0.6b-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana fija de 15 s de audio por inferencia (`mel [1,128,1501]` → `encoder [1,1024,188]`) |
| Tipos de cuantizacion | Encoder int8 lineal por canal; decoder y joint en fp16 |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (`.mlmodelc`), con vocabulario JSON |

## Arquitectura y entrenamiento

El modelo es un sistema ASR de tipo transducer (RNNT) con decodificación TDT (token-and-duration transducer), derivado de `nvidia/parakeet-tdt-0.6b-v3`. Se compone de cuatro artefactos Core ML: `Encoder.mlmodelc` (595 MB, int8 lineal por canal, ventana fija de 15 s), `Decoder.mlmodelc` (red de predicción RNNT en fp16), `JointDecisionv3.mlmodelc` (joint de un paso con top-K 64 en fp16) y `Preprocessor.mlmodelc` (front-end mel de v3). El vocabulario (`parakeet_vocab.json`, `parakeet_v3_vocab.json`) también procede de v3.

El checkpoint base `moondream/parakeet-ultra` es un ajuste posterior de precisión completa sobre `nvidia/parakeet-tdt-0.6b-v3`, conservando arquitectura, tokenizador y convenciones de salida. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La receta de conversión a Core ML está publicada en el repositorio `FluidInference/mobius` (ruta `models/stt/parakeet-ultra/coreml`).

## Capacidades

- Reconocimiento automático del habla en 25 idiomas europeos, con salida de transcripción y marcas de tiempo gestionadas por FluidAudio.
- Decodificación TDT con ventana fija de 15 s de audio por paso de inferencia.
- Ejecución nativa en Apple Silicon mediante Core ML y el Neural Engine (ANE).
- Integración directa con la librería FluidAudio (Swift) y su CLI `fluidaudiocli`.
- Sustitución directa del componente v3 en contratos de pipeline existentes (mismo vocabulario y convenciones de salida).
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni razonamiento multi-paso; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción local en aplicaciones macOS/iOS: integrar el modelo con FluidAudio para transcribir audio del usuario sin enviar datos a la nube, aprovechando la ejecución en el ANE y la ventana de 15 s por inferencia.
- Subtitulado y actas de reuniones multilingües: procesar grabaciones en cualquiera de los 25 idiomas soportados y generar transcripciones con marcas de tiempo para posterior post-procesado.
- Asistentes de voz offline: usar el modelo como front-end ASR en asistentes embebidos en dispositivos Apple, donde la latencia y la privacidad son críticas.
- Dictado por voz en editores y herramientas de productividad: transcripción en tiempo casi real de fragmentos cortos (≤15 s) con WER bajo en inglés (2,13 % en LibriSpeech test-clean).
- Indexación y búsqueda de archivos de audio: transcribir grandes volúmenes de audio en local para alimentar motores de búsqueda textual o sistemas RAG sobre contenido hablado.
- Aplicaciones de accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en dispositivos Apple, con soporte multilingüe europeo.
- Pipelines de análisis de llamadas o atención al cliente: transcripción por lotes en servidores macOS con Apple Silicon para extraer texto de grabaciones antes de aplicar análisis posteriores.

## Benchmarks y rendimiento

Datos publicados en la model card (FluidAudio, Mac con chip M-series, corpus completos, WER a nivel de corpus):

| Corpus | v3 (Core ML) | ultra (este repo) |
|---|---:|---:|
| LibriSpeech test-clean (2620 archivos) | 2,27 % | 2,13 % |
| LibriSpeech test-other (2939 archivos) | 4,12 % | 3,81 % |
| FLEURS, 24 idiomas × 100 muestras, media | 14,81 % | 11,67 % |

Notas adicionales de la model card: Ultra gana en los 24 idiomas de FLEURS; el encoder int8 obtiene el mismo WER que una exportación fp16 (2,13 % / 3,79 %); la velocidad está dentro de unos pocos puntos porcentuales de v3 ejecutado consecutivamente en la misma máquina (126,7× frente a 128,6× en el ANE para test-clean).

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 0,6 GB; el encoder int8 pesa 595 MB y decoder/joint en fp16 son de tamaño reducido.
- Hardware objetivo: Apple Silicon (M-series) con Neural Engine; requiere iOS 17+ o macOS 14+.
- No está pensado para GPU NVIDIA/AMD ni para CPU x86: el formato Core ML y la librería FluidAudio lo limitan al ecosistema Apple.
- Despliegue: FluidAudio (Swift) con `AsrModels.downloadAndLoad(version: .ultra)` y CLI `swift run fluidaudiocli transcribe audio.wav --model-version ultra`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo ASR Core ML).
- Rendimiento: ~126,7× tiempo real en test-clean sobre el ANE (según la model card), dentro de unos pocos puntos porcentuales de v3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-ultra-coreml (este) | 0,6 B | 15 s fijos | 2,13 % LS clean; 11,67 % FLEURS media | CC-BY-4.0 | Core ML / FluidAudio |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | 15 s (según exportación) | 2,27 % LS clean; 14,81 % FLEURS media (Core ML) | no disponible en la información | Checkpoint NVIDIA original |
| moondream/parakeet-ultra | 0,6 B | no disponible | no disponible (checkpoint base de este repo) | CC-BY-4.0 | Hugging Face |
| GigaAM Multilingual v2 | no disponible | no disponible | no disponible | no disponible | Empaquetado junto a este modelo en Letopis |

## Limitaciones y advertencias

- Ventana fija de 15 s de audio por inferencia: los audios más largos deben segmentarse externamente.
- Solo ASR: no realiza traducción, diarización ni razonamiento; cualquier tarea adicional requiere modelos auxiliares.
- Dependencia estricta del ecosistema Apple (Core ML, iOS 17+/macOS 14+, FluidAudio); no es portable a otras plataformas sin reconversión.
- Requiere una versión de FluidAudio posterior a la actual ("≥ next release" según la model card); versiones anteriores pueden no reconocer la versión `.ultra`.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario cumplir los términos de atribución del checkpoint upstream.
- No se documentan sesgos específicos ni tasas de alucinación; como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- El WER en FLEURS (11,67 % de media) es notablemente superior al de LibriSpeech, lo que indica un rendimiento desigual entre idiomas y dominios.
- No se dispone de información sobre el dataset de entrenamiento ni sobre posibles evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/smkrv/parakeet-ultra-coreml
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Checkpoint original NVIDIA: `nvidia/parakeet-tdt-0.6b-v3` (referenciado en la model card)
- Receta de conversión: https://github.com/FluidInference/mobius (ruta `models/stt/parakeet-ultra/coreml`)
- Aplicación Letopis: https://letopisapp.com/
- Idiomas soportados en Letopis: https://letopisapp.com/languages/
