# yorganci/whisper-large-v3-6bit-coreml

## Resumen

whisper-large-v3-6bit-coreml es una conversión a Core ML del modelo de reconocimiento automático del habla Whisper large-v3 de OpenAI, empaquetada específicamente para su ejecución en Apple Silicon (CPU y Neural Engine). El autor, yorganci, ha compilado los pesos originales (1.550 millones de parámetros) en tres submodelos Core ML —frontend, encoder y decoder— aplicando compresión de pesos de 6 bits mediante paletas k-means por tensor en encoder y decoder, lo que reduce el paquete a 1.110 MiB en 17 ficheros.

El modelo no introduce cambios arquitectónicos: es un transformer encoder-decoder de Whisper en float16 (constantes del frontend en float32), portado desde los pesos originales de PyTorch y convertido con coremltools 9.0. Su relevancia radica en que permite ejecutar transcripción multilingüe de alta calidad (100 idiomas) en portátiles y equipos de sobremesa con chip Apple, sin GPU dedicada, aprovechando el Neural Engine para el encoder y el decoder.

La licencia es MIT, heredada de Whisper large-v3, y requiere macOS 15.0 o superior sobre Apple Silicon. El paquete se carga mediante la crate Rust `transcribe-model-darwin`, lo que lo hace adecuado para aplicaciones nativas de macOS que necesiten transcripción local con baja latencia y sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), convertido a Core ML |
| Parametros totales | 1.550 millones (heredados de Whisper large-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento; soporte long-form con timestamps (evaluado con clip de 62 s) |
| Tipos de cuantizacion | 6 bits con paletas k-means por tensor en encoder y decoder; frontend sin comprimir; float16 en el resto |
| Idiomas soportados | 100 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, ha, haw, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh) |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete de modelos compilados, 17 ficheros, 1.110 MiB) |
| Requisitos de plataforma | macOS 15.0 sobre Apple Silicon |
| Unidades de computo | frontend en CPU; encoder y decoder en CPU y Neural Engine |
| Tamano del repositorio | 1.8 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura original de Whisper large-v3: un transformer encoder-decoder entrenado por OpenAI sobre 680.000 horas de audio etiquetado y 5 millones de horas de audio sin etiquetar, con 32 capas de encoder y 32 de decoder, dimensión de modelo 1.280 y 20 cabezas de atención. La conversión a Core ML no reentrena ni modifica los pesos; únicamente los reempaqueta. El frontend (extracción de características mel) se ejecuta en CPU sin compresión, mientras que encoder y decoder se comprimen a 6 bits mediante paletas k-means por tensor y se despliegan preferentemente en el Neural Engine.

La innovación técnica principal es el pipeline de conversión de `transcribe-models` 0.0.1 (commit ff6f17639ee4d20f3724f9dfa6d99c34755dc77b) con coremltools 9.0, que genera tres funciones de audio (`audio_160000`, `audio_320000`, `audio_480000`) para distintas longitudes de entrada y compila los modelos para el Neural Engine en la primera carga (de segundos a un par de minutos). No se documentan pasos de RLHF, DPO ni fine-tuning adicionales sobre el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 100 idiomas, con detección de idioma heredada de Whisper large-v3.
- Transcripción long-form con marcas de tiempo (evaluada con un clip de 62 s).
- Ejecución local en Apple Silicon con aceleración por Neural Engine para encoder y decoder.
- Carga mediante la crate Rust `transcribe-model-darwin` (`AnyModel::load`), con verificación de integridad por SHA-256 a través de `manifest.json`.
- Manejo de audio de entrada a 16 kHz (formato esperado por la API `Audio::new(&samples, 16_000)`).
- No incluye tool calling, function calling, agentes, visión ni audio generation; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de reuniones en local: una aplicación macOS nativa puede cargar el paquete Core ML y transcribir audio de reuniones sin enviar datos a la nube, aprovechando el Neural Engine para reducir consumo energético en portátiles.
- Subtitulado de vídeo con timestamps: el soporte long-form con marcas de tiempo permite generar subtítulos sincronizados para contenido de varios minutos, útil en herramientas de edición en Mac.
- Dictado por voz en aplicaciones de escritorio: latencia baja tras la primera compilación y ejecución en CPU/Neural Engine lo hacen adecuado para dictado continuo en editores de texto y IDEs.
- Investigación en ASR multilingüe: el error del 3,79 % en FLEURS de y 4,30 % en FLEURS es permite evaluar el rendimiento de Whisper large-v3 cuantizado a 6 bits frente al modelo original en flotante.
- Procesamiento por lotes de archivos de audio en estaciones de trabajo Apple: scripts en Rust que recorran directorios y transcriban con `transcribe-eval` o la API de la crate, sin GPU dedicada.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva en entornos macOS, con independencia de conectividad.
- Análisis de llamadas o entrevistas: transcripción local de grabaciones para extracción posterior de texto, cumpliendo requisitos de privacidad al no salir el audio del equipo.

## Benchmarks y rendimiento

Resultados publicados por el autor con `transcribe-eval` en Apple M4 (caracteres para japonés, palabras para el resto):

| Conjunto | Tasa de error | Sustituciones | Deleciones | Inserciones | Unidades de referencia |
|---|---|---|---|---|---|
| LibriSpeech test-clean, 20 utterances | 1,40 % | 4 | 2 | 1 | 500 |
| LibriSpeech test-clean, clip de 62 s, long-form con timestamps | 0,70 % | 1 | 0 | 0 | 142 |
| FLEURS de, 10 utterances | 3,79 % | 5 | 1 | 2 | 211 |
| FLEURS fr, 10 utterances | 11,11 % | 6 | 3 | 19 | 252 |
| FLEURS es, 10 utterances | 4,30 % | 3 | 3 | 5 | 256 |
| FLEURS ja, 10 utterances | 3,90 % | 14 | 3 | 1 | 462 |

No se han publicado comparaciones directas con Whisper large-v3 en float16 ni con otras cuantizaciones en la información disponible.

## Requisitos de hardware

- Plataforma obligatoria: macOS 15.0 o superior sobre Apple Silicon (M1, M2, M3, M4 o posteriores).
- VRAM: no aplica; el modelo usa memoria unificada del chip Apple. El paquete ocupa 1.110 MiB en disco y requiere memoria adicional durante la compilación inicial para el Neural Engine.
- GPU recomendadas: no aplica (no usa GPU dedicada); se apoya en CPU y Neural Engine.
- Cabe en cualquier Mac con Apple Silicon; no se documenta un mínimo de memoria unificada, pero el tamaño del paquete y los buffers de inferencia sugieren al menos 8 GB recomendables.
- Opciones de despliegue: crate Rust `transcribe-model-darwin` (`AnyModel::load`) con `transcribe-core`; descarga y verificación de ficheros vía `manifest.json` y SHA-256. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al ser un formato Core ML específico.
- Latencia: la primera carga compila los modelos para el Neural Engine (de segundos a un par de minutos); las cargas posteriores son rápidas. No se publican cifras de throughput ni de latencia por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| whisper-large-v3-6bit-coreml (este) | 1.550 M | 30 s por segmento, long-form con timestamps | 100 | MIT | Core ML, macOS 15+ Apple Silicon |
| openai/whisper-large-v3 (original) | 1.550 M | 30 s por segmento, long-form con timestamps | 100 | MIT | PyTorch (safetensors/bin), GPU CUDA o CPU |
| whisper-large-v3-turbo | 809 M | 30 s por segmento | 100 | MIT | PyTorch, múltiples runtimes |
| faster-whisper (large-v3, CTranslate2) | 1.550 M | 30 s por segmento | 100 | MIT | CTranslate2, CPU/GPU |

La comparativa se limita a variantes de Whisper porque no se dispone de datos de otros modelos ASR en la información proporcionada. No se han publicado métricas comparativas directas entre esta conversión y las alternativas en la información disponible.

## Limitaciones y advertencias

- Requiere macOS 15.0 y Apple Silicon; no es portable a Linux, Windows ni GPUs NVIDIA.
- La cuantización a 6 bits con paletas k-means puede degradar ligeramente la precisión frente al modelo original en float16; el autor no publica comparación directa con el base.
- El error en FLEURS fr es notablemente alto (11,11 %, con 19 inserciones), lo que sugiere cautela en producción para francés.
- Las evaluaciones se basan en conjuntos pequeños (10-20 utterances), por lo que las tasas de error tienen alta varianza y no deben extrapolarse sin validación adicional.
- Riesgo de alucinación inherente a Whisper large-v3 en audio con ruido, silencios largos o dominios alejados del entrenamiento.
- Sesgos lingüísticos y de acento heredados del modelo base de OpenAI.
- La primera carga implica compilación para el Neural Engine, lo que añade latencia inicial no despreciable en entornos con arranques frecuentes.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright de OpenAI incluido en LICENSE y NOTICE.
- No soporta tool calling, agentes ni otras capacidades beyond ASR; no debe presentarse como modelo generativo general.

## Enlaces

- Hugging Face: https://huggingface.co/yorganci/whisper-large-v3-6bit-coreml
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio del proyecto transcribe: https://github.com/atahanyorganci/transcribe
- Pesos originales de OpenAI: https://openaipublic.azureedge.net/main/whisper/models/e5b1a55b89c1367dacf97e3e19bfd829a01529dbfdeefa8caeb59b3f1b81dadb/large-v3.pt
- Repositorio de Whisper: https://github.com/openai/whisper
- coremltools: no disponible como enlace en la información proporcionada
