# whispernotes/cohere-transcribe-2-nano-coreml

## Resumen
`whispernotes/cohere-transcribe-2-nano-coreml` es una conversión a Core ML del modelo de reconocimiento automático del habla Cohere Transcribe 2 Nano, desarrollado originalmente por Cohere y Cohere Labs. El trabajo de conversión lo firma el usuario independiente whispernotes y no cuenta con aval oficial de Cohere. El objetivo es ejecutar transcripción con marcas de tiempo a nivel de palabra de forma local en iPhone y Mac con Apple Silicon, aprovechando el Apple Neural Engine y sin enviar audio a la nube.

El repositorio ocupa 0,5 GB e incluye los pesos cuantizados (519 MB) más un runtime de 0,8 MB. Soporta 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que, según las mediciones del autor, es la conversión Core ML pública más rápida de las cinco comparadas, con un consumo de memoria de 64 MiB en iPhone 12 mini y 106 MiB en MacBook Air M5 durante la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer para ASR (arquitectura interna del modelo base no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio; el runtime decodifica varias ventanas en modo batch) |
| Tipos de cuantizacion | Pesos del decoder en INT8; pesos empaquetados en ZIP con verificacion SHA-256 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (repo de 0,5 GB; 519 MB de pesos + 0,8 MB de runtime) |

## Arquitectura y entrenamiento
La ficha disponible no detalla la arquitectura interna del modelo base Cohere Transcribe 2 Nano ni sus datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos figuran como no disponibles. Lo que sí se describe es la ingeniería de la conversión a Core ML: el encoder se ejecuta con la más corta de tres longitudes de entrada que encaje con el audio; las marcas de tiempo por palabra puntúan solo los tokens presentes en la transcripción en lugar de todo el vocabulario, lo que reduce la memoria pico; las búsquedas de token y posición se ejecutan en Swift fuera del grafo del decoder (idea tomada de la conversión de typealias); y los pesos del decoder se almacenan en INT8.

El runtime admite dos modos: `single`, para una petición y salida inmediata, y `batch`, que decodifica simultáneamente las ventanas de una grabación finalizada (hasta seis en el M5 y dos en el iPhone 12 mini). La compilación se realiza una sola vez mediante `prepare.py`, que verifica el SHA-256 de los pesos y de cada fichero del runtime; en el M5 MacBook Air tardó unos 90 segundos. El perfil de compilación se selecciona con `--profile M5` (Mac) o `--profile A14` (iPhone, iOS 18+).

## Capacidades
- Reconocimiento automático del habla (ASR) con salida en JSON, una línea por ventana, con texto y tiempos de inicio y fin por palabra.
- Marcas de tiempo a nivel de palabra integradas en el decoder.
- Procesamiento por lotes de ventanas de audio para grabaciones largas (modo `batch`).
- Ejecución totalmente local en dispositivo (on-device), con soporte de Apple Neural Engine en Apple Silicon.
- 14 idiomas: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi y zh.
- El idioma se especifica en cada llamada; el runtime no realiza detección automática de idioma.
- Transcripción literal (verbatim).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento.

## Casos de uso
- Notas de voz en iPhone: una app iOS 18+ puede transcribir grabaciones locales con marcas de tiempo por palabra usando el perfil A14, sin conexión y con un pico de 64 MiB de memoria en iPhone 12 mini.
- Actas de reuniones en Mac: con el modo `batch`, una grabación de 15 minutos se decodifica en 5,4 s en MacBook Air M5 (11,0 s en iPhone 12 mini), lo que permite generar transcripciones con tiempos por palabra para revisión posterior.
- Subtitulado y sincronización: los tiempos de inicio y fin por palabra permiten alinear subtítulos o generar ficheros SRT/VTT en pipelines locales de edición de vídeo.
- Dictado offline en aplicaciones de escritorio: el runtime `single` procesa una petición y termina, adecuado para dictado puntual con bajo consumo de memoria (106 MiB pico en Mac).
- Transcripción multilingüe en atención al cliente: con 14 idiomas y selección explícita de idioma por llamada, se pueden transcribir grabaciones de soporte en español, inglés, alemán, japonés, etc., sin salida a la nube.
- Investigación en ASR: el repositorio incluye código de conversión, runtime y benchmarks, útil para reproducir mediciones o comparar conversiones Core ML sobre hardware Apple.
- Archivado y búsqueda de audio: transcribir lotes de grabaciones en Mac con marcas de tiempo para indexar contenido y permitir búsquedas por palabra.

## Benchmarks y rendimiento
El autor publica una comparativa de cinco conversiones Core ML públicas, con la mediana de 12 procesos nuevos por dispositivo, modelo cargado y marcas de tiempo activadas, sobre 8 clips con 80 s de voz:

| Implementacion | Tiempo, MacBook Air M5 | Tiempo, iPhone 12 mini | Memoria pico, M5 | Memoria pico, iPhone 12 mini |
|---|---:|---:|---:|---:|
| **Ours (whispernotes)** | **0,97 s** | **1,23 s** | **106 MiB** | **64 MiB** |
| typealias INT8 | 1,36 s | 1,92 s | 179 MiB | 124 MiB |
| FluidVoice-Labs 8-bit | 1,99 s | 2,37 s | 106 MiB | 79 MiB |
| SYMPHONICS | 2,13 s | 2,66 s | 181 MiB | 135 MiB |
| FluidInference v4 | 2,74 s | 3,50 s | 190 MiB | 261 MiB |

En modo `batch` sobre una grabación de 15 minutos: 5,4 s en Mac (typealias tardó 14,1 s en esa prueba) y 11,0 s en iPhone, con picos de 213 MiB y 92 MiB respectivamente.

Precisión: sobre 224 clips de FLEURS en 14 idiomas, el texto y los tiempos por palabra coincidieron con la primera versión del autor en cada dispositivo. En Mac, la tasa de error de palabra fue del 5,06 % en 11 idiomas y la tasa de error de carácter del 6,05 % en chino, japonés y coreano. Las seis implementaciones comparadas quedaron a dos ediciones de palabra y dos de carácter entre sí.

## Requisitos de hardware
- Mac con Apple Silicon y macOS 15 o posterior; Xcode con Swift 6 y Python 3.9 o posterior para la compilación.
- iPhone con iOS 18 o posterior (perfil de compilación A14) para la app.
- Memoria pico en inferencia: 106 MiB en MacBook Air M5 y 64 MiB en iPhone 12 mini (modo `single`); en `batch`, 213 MiB y 92 MiB respectivamente.
- No requiere GPU dedicada: se ejecuta en Apple Silicon y Apple Neural Engine.
- Despliegue mediante el runtime incluido (`nano-runtime.zip`) y el script `prepare.py`; el modelo se descarga con `hf download` desde Hugging Face.
- Tiempos de referencia: 0,97 s en M5 y 1,23 s en iPhone 12 mini para 8 clips con 80 s de voz; 5,4 s y 11,0 s para una grabación de 15 minutos en modo `batch`.
- Latencia de arranque: la carga más la primera pasada tarda entre un 15 % y un 18 % más que con el decoder anterior en Mac, y un 34 % más en iPhone.
- No se documentan requisitos para vLLM, llama.cpp, Ollama ni TGI: el formato es Core ML y está orientado a Apple.

## Comparativa con modelos similares

| Modelo | Formato | Tiempo 8 clips (M5 / iPhone 12 mini) | Memoria pico (M5 / iPhone 12 mini) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whispernotes/cohere-transcribe-2-nano-coreml | Core ML | 0,97 s / 1,23 s | 106 / 64 MiB | Apache 2.0 | Hugging Face |
| typealias/cohere-transcribe-2.0-nano-CoreML | Core ML | 1,36 s / 1,92 s | 179 / 124 MiB | no disponible | Hugging Face |
| FluidVoice-Labs (Core ML 8-bit) | Core ML | 1,99 s / 2,37 s | 106 / 79 MiB | no disponible | Hugging Face |
| SYMPHONICS/cohere-transcribe-2.0-nano-CoreML | Core ML | 2,13 s / 2,66 s | 181 / 135 MiB | no disponible | Hugging Face |
| FluidInference/cohere-transcribe-2.0-nano-coreml | Core ML | 2,74 s / 3,50 s | 190 / 261 MiB | no disponible | Hugging Face |

Todas las alternativas comparadas son conversiones Core ML del mismo modelo base Cohere Transcribe 2 Nano; las licencias de las conversiones de terceros no se detallan en la información disponible.

## Limitaciones y advertencias
- La carga más la primera pasada es entre un 15 % y un 18 % más lenta en Mac y un 34 % más lenta en iPhone que con el decoder anterior; para una única petición y salida inmediata, el autor recomienda el decoder anterior.
- El modo `batch` incrementa la memoria pico (213 MiB en Mac y 92 MiB en iPhone frente a 127 MiB y 72 MiB del decoder anterior en una grabación de 15 minutos).
- No hay detección automática de idioma: el idioma debe indicarse en cada llamada.
- Las transcripciones son literales (verbatim), sin normalización ni puntuación documentada más allá de lo que genere el modelo base.
- Las mediciones se hicieron en un único MacBook Air M5 y un único iPhone 12 mini; el autor recomienda probar en hardware propio.
- La conversión es independiente y no cuenta con aval de Cohere; la calidad puede diferir de la del modelo original.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de los 14 idiomas soportados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio tiene pocas descargas (32) y 5 likes en el momento de la consulta, lo que indica adopción limitada.

## Enlaces
- Hugging Face: https://huggingface.co/whispernotes/cohere-transcribe-2-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio GitHub (conversión, runtime y benchmarks): https://github.com/WhisperNotesHQ/cohere-transcribe-2-nano-coreml
- Benchmarks Apple Silicon: https://github.com/WhisperNotesHQ/cohere-transcribe-2-nano-coreml/tree/main/benchmarks/apple-silicon
- Metodología de la comparativa de seis vías: https://github.com/WhisperNotesHQ/cohere-transcribe-2-nano-coreml/tree/main/benchmarks/apple-silicon/Six-way
- Guía Swift para iOS: https://github.com/WhisperNotesHQ/cohere-transcribe-2-nano-coreml/tree/main/benchmarks/apple-silicon/runtime
- Write-up técnico: https://whispernotes.app/research/cohere-transcribe-2-nano-core-ml
- Conversión de typealias: https://huggingface.co/typealias/cohere-transcribe-2.0-nano-CoreML/tree/1ed760071ce095bb9b489db193529571e70d1c67
- Conversión de SYMPHONICS: https://huggingface.co/symphonics/cohere-transcribe-2.0-nano-CoreML/tree/fd7d4e83c042eedcff38d39cff1d15f940a05e7a
- FluidInference (Core ML): https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- SDK FluidAudio: https://github.com/FluidInference/FluidAudio
