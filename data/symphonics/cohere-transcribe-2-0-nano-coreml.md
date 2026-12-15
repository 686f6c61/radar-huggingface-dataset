# symphonics/cohere-transcribe-2.0-nano-CoreML

## Resumen

Cohere Transcribe 2.0 Nano — Core ML es una conversión no oficial del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano al formato Core ML, realizada por Symphonics. El objetivo es ejecutar transcripción de voz totalmente offline sobre Apple Silicon, aprovechando el Neural Engine (ANE) y el formato FP16, con marcas de tiempo a nivel de palabra. El paquete se distribuye como un conjunto de modelos compilados (`.mlmodelc`) junto con el tokenizador y los recursos de extracción de características necesarios para ejecutar todo el pipeline sin Python.

El modelo base es un sistema de ASR multilingüe (14 idiomas) con arquitectura FastConformer en el encoder y un decoder autorregresivo con cross-attention. La conversión mantiene las cabezas de temporización del modelo original (CTC forced alignment y boundary head), lo que permite obtener timestamps por palabra incluso en idiomas sin espacios como japonés y chino. Es relevante ahora porque demuestra que un modelo de transcripción multilingüe de calidad puede ejecutarse en portátiles Mac sin conexión, con una velocidad de transcripción muy superior a la tiempo real (RTF 0.021–0.026 en un M2 Max).

La conversión incluye un paquete Swift de ejemplo (CLI) que transcribe ficheros de audio y emite resultados en texto, JSON o SRT, con soporte para modos `verbatim` y `clean`. No está afiliada ni respaldada por Cohere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + decoder autorregresivo con cross-attention y KV cache en estado Core ML; cabezas CTC y boundary para timestamps |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s; audio más largo se divide en ventanas) |
| Tipos de cuantizacion | FP16 (encoder, cross-KV, decoder, embeddings); FP32 (boundary head, filtros mel) |
| Idiomas soportados | 14: árabe, chino mandarín, neerlandés, inglés, francés, alemán, griego, italiano, japonés, coreano, polaco, portugués, español, vietnamita |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc`), binarios float16/float32, JSON de metadatos y tokenizadores |

## Arquitectura y entrenamiento

La conversión reproduce el pipeline del modelo base CohereLabs/cohere-transcribe-2.0-nano en cuatro componentes Core ML: un encoder FastConformer (FP16, ~740 MB) que incluye la cabeza CTC de timestamps y características de frontera; una cabeza de frontera de palabras (FP32, ejecutada en CPU); una proyección cross-KV que transforma la salida del encoder en K/V de cross-attention para todas las capas del decoder; y un paso de decoder con estado (`MLState`) que mantiene la KV cache y el cross-KV dentro del estado de Core ML. Los embeddings del decoder se almacenan como float16 [16384 x 1024] y se consultan en CPU.

El decoder es autorregresivo y usa un vocabulario BPE de 16384 tokens. La alineación de palabras se obtiene combinando la cabeza CTC con la boundary head, lo que permite timestamps por palabra en idiomas sin espacios (japonés, chino). El modelo base fue entrenado por CohereLabs; los detalles de datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada.

La innovación técnica destacable de esta conversión es el uso de modelos Core ML con estado (`MLState`) para mantener la KV cache del decoder, lo que evita reenviar el contexto en cada paso y permite ejecutar el decoder en el Neural Engine. Además, el pipeline completo (extracción de características mel, tokenización, decodificación y alineación) funciona sin Python.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas, con detección automática de idioma si no se especifica.
- Marcas de tiempo a nivel de palabra mediante CTC forced alignment y boundary head, incluyendo japonés y chino.
- Dos modos de transcripción: `verbatim` (transcripción literal) y `clean` (texto normalizado).
- Salida en texto plano, JSON o subtítulos SRT.
- Procesamiento de audio en cualquier formato legible por AVFoundation; conversión interna a 16 kHz mono.
- Segmentación automática de audio de más de 30 s en ventanas cortadas en el punto más silencioso cercano a cada frontera.
- Ejecución totalmente offline en Apple Silicon, con opción de forzar CPU (`--cpu`).
- Paquete Swift de ejemplo con API `CohereEngine` para integrar en aplicaciones macOS/iOS.
- No incluye tool calling, agentes ni capacidades de visión o audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en Mac: el modelo procesa audio de forma local sin enviar datos a la nube, con RTF de 0.021–0.026 en un M2 Max, lo que permite transcribir una hora de audio en algo más de un minuto.
- Generación de subtítulos SRT para vídeo: la salida `--srt` con timestamps por palabra y por frase facilita la creación de subtítulos sincronizados para contenido en cualquiera de los 14 idiomas soportados.
- Aplicaciones de accesibilidad en macOS/iOS: integración mediante el paquete Swift de ejemplo para mostrar transcripciones en tiempo real o cuasi real en sobreimpresiones o interfaces de la app.
- Dictado por voz en editores de texto: el modo `clean` y la detección automática de idioma permiten dictar en varios idiomas sin configurar el idioma manualmente.
- Análisis de contenido audiovisual en local: transcripción con timestamps por palabra para indexar y buscar fragmentos en archivos de audio o vídeo sin depender de servicios externos.
- Sistemas de atención al cliente o grabación de llamadas en entornos con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, los datos de audio no salen del equipo, lo que facilita el cumplimiento de normativas de protección de datos.
- Investigación en lingüística o análisis de conversaciones: los timestamps por palabra y las probabilidades por token (en japonés y chino) permiten estudios de duración, pausas y alineación temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER, MMLU, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son mediciones de velocidad en un Mac Studio M2 Max con Neural Engine:

| Metrica | Valor |
|---|---|
| RTF (transcripción, incluye alineación de palabras) | 0.021–0.026 |
| Ejemplo japonés (12.9 s de audio) | 0.3 s de transcripción |
| Ejemplo inglés (7.8 s de audio) | 0.2 s de transcripción |
| Carga del modelo (primera vez) | ~30 s (compilación Core ML para ANE) |
| Carga del modelo (posterior) | ~0.4 s |

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 0.9 GB; el encoder FP16 pesa ~740 MB y el resto de componentes (boundary head FP32, cross-KV, decoder, embeddings, assets) completan el tamaño.
- GPU recomendadas: Apple Silicon con Neural Engine (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Las mediciones proporcionadas son de un Mac Studio M2 Max.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon; también puede ejecutarse solo en CPU con `--cpu`.
- Requisitos de sistema: macOS 15 / iOS 18 o posterior (el decoder usa modelos Core ML con estado, `MLState`); Xcode 16.3+ y Swift 6.1+ para el paquete de ejemplo.
- Opciones de despliegue: Core ML nativo en macOS/iOS; paquete Swift de ejemplo incluido en `swift/`; descarga mediante `huggingface_hub` (`hf download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: RTF 0.021–0.026 en M2 Max; carga inicial ~30 s por compilación para ANE, ~0.4 s en cargas posteriores.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia directa es el modelo base CohereLabs/cohere-transcribe-2.0-nano, del que esta conversión deriva:

| Modelo | Formato | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| symphonics/cohere-transcribe-2.0-nano-CoreML | Core ML (.mlmodelc) | no disponible | ventana de audio de 30 s | apache-2.0 | Hugging Face (6 descargas, 1 like) |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se conocen otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Cohere; el código Swift se proporciona como ejemplo, no como biblioteca mantenida.
- Requiere macOS 15 / iOS 18 o posterior por el uso de modelos Core ML con estado; no funciona en versiones anteriores.
- La primera carga del modelo tarda decenas de segundos (~30 s) porque Core ML compila para el Neural Engine.
- El audio se procesa en ventanas de 30 s como máximo; audios más largos se dividen en el punto más silencioso cercano a cada frontera, lo que puede introducir cortes en palabras si no hay silencios claros.
- No se han publicado métricas de calidad (WER) en la información disponible; el rendimiento en precisión de transcripción no está documentado.
- El modelo base y la conversión pueden presentar sesgos lingüísticos o de acento no documentados; no hay información sobre sesgos conocidos.
- Riesgo de alucinación en pasajes de audio con ruido, música o silencios largos, comportamiento habitual en modelos ASR autorregresivos; no se documenta en la información disponible.
- Licencia apache-2.0: permite uso comercial, pero al ser una conversión de un modelo base, conviene verificar la licencia y condiciones del modelo original CohereLabs/cohere-transcribe-2.0-nano antes de producción.
- El repositorio tiene muy poca tracción (6 descargas, 1 like) y fue creado en diciembre de 2026; no hay garantía de mantenimiento.
- Los enlaces de la búsqueda web (symphonics.fr, symphonics.ai, LinkedIn) corresponden a entidades distintas y no aportan información técnica sobre el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/symphonics/cohere-transcribe-2.0-nano-CoreML
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Paquete Swift de ejemplo: https://huggingface.co/symphonics/cohere-transcribe-2.0-nano-CoreML/tree/main/swift
- Sitio del autor de la conversión: https://symphonics.biz
- Enlaces de la búsqueda web no relacionados con el modelo: https://symphonics.fr/, https://symphonics.fr/application/, https://fr.linkedin.com/company/symphonics, https://symphonics.ai/
