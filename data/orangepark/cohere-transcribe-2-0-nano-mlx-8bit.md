# orangepark/cohere-transcribe-2.0-nano-mlx-8bit

## Resumen

Cohere Transcribe 2.0 Nano MLX 8-bit es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario orangepark. El paquete está pensado específicamente para Apple Silicon y se distribuye en formato MLX, la librería de cómputo de Apple para sus chips M-series. Con 455.985.527 parámetros reales según los safetensors, se trata de un modelo compacto que prioriza eficiencia y baja latencia en hardware de consumo frente a los grandes modelos ASR de servidor.

El modelo original lo desarrollaron Cohere y Cohere Labs, y esta versión aplica cuantización afín de 8 bits con tamaño de grupo 64 sobre 285 matrices de atención y feed-forward del encoder y el decoder, además de la proyección encoder-decoder. Las capas de embedding, las convoluciones de subsampling, las normas y los tensores auxiliares de timestamps conservan su precisión original (BF16 o FP32 según el caso). El resultado es un payload de 586.903.957 bytes (unos 0,6 GB) que mantiene una calidad prácticamente idéntica al modelo BF16 de referencia.

Es relevante ahora porque permite ejecutar un ASR multilingüe de 14 idiomas en un Mac con Apple Silicon con latencias de decenas de milisegundos y sin depender de la nube. La evaluación publicada por el autor sobre 832 enunciados en cuatro idiomas muestra un CER global del 4,64 %, empatando en la práctica con la versión BF16 (4,65 %) y superando a Qwen3-ASR 0.6B 8-bit (6,33 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (Cohere Transcribe v2), con backend nativo `cohere_asr_v2` |
| Parametros totales | 455.985.527 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit MLX affine, group size 64 (285 matrices); resto en BF16/FP32 |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), payload de 586.903.957 bytes |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo encoder-decoder transformer para reconocimiento del habla, identificado en los metadatos como `cohere_asr_v2`. El encoder procesa audio mono a 16 kHz y el decoder genera texto de forma autorregresiva con decodificación greedy en los benchmarks publicados. La conversión a MLX cuantiza en 8 bits las capas lineales de atención y feed-forward del encoder y el decoder, así como la proyección encoder-decoder (285 matrices en total), mientras que los embeddings de tokens, las convoluciones de subsampling, las normas y los tensores de timestamps mantienen su precisión de origen. Esta estrategia de cuantización selectiva explica que la degradación de calidad sea mínima respecto al BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original dentro de la información proporcionada. La model card sí menciona un `alignment_tokenizer` separado, lo que sugiere soporte de alineación temporal o timestamps, aunque la evaluación publicada se limita a transcripción de texto y no mide timestamps ni alineación forzada. La conversión se realizó con MLX 0.32.5 y el commit `41fef3e` de mlx-audio.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe.
- Modo de transcripción verbatim (`transcript_mode="verbatim"`), que reproduce el habla tal cual se pronuncia.
- Selección explícita de idioma mediante el parámetro `language` en la llamada de generación.
- Ejecución nativa en Apple Silicon mediante MLX, tanto desde Python (mlx-audio) como desde Swift (port propio del autor).
- Soporte de audio de entrada en WAV mono a 16 kHz.
- Presencia de un `alignment_tokenizer` en el paquete, orientado a alineación temporal (no evaluado en los benchmarks publicados).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local de reuniones y notas de voz en Mac: el modelo procesa clips cortos con latencias p50 de 75,5 ms y p95 de 132,4 ms en un M1 Max, lo que permite transcripciones casi en tiempo real sin enviar audio a la nube.
- Subtitulado y postproducción de vídeo: la baja latencia y el soporte de 14 idiomas permiten generar borradores de subtítulos en editores que corran sobre Apple Silicon, con revisión humana posterior.
- Asistentes de voz en aplicaciones de escritorio para macOS: al ocupar menos de 0,6 GB, puede integrarse en apps nativas que necesiten dictado multilingüe sin dependencias de servidor.
- Investigación en ASR y evaluación de cuantización: sirve como referencia ligera para comparar el impacto de la cuantización 8-bit MLX frente a BF16 sobre corpus como FLEURS o Earnings-21.
- Prototipado rápido de pipelines de transcripción: la API de mlx-audio (`load_model` + `generate`) permite montar un prototipo funcional en pocas líneas de Python en un portátil Mac.
- Procesamiento por lotes de archivos de audio en local: al no requerir GPU dedicada, se puede ejecutar en estaciones de trabajo Mac para transcribir colecciones de entrevistas o podcasts en varios idiomas.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real para usuarios con necesidades de accesibilidad en entornos macOS, con soporte de lenguas europeas y asiáticas.

## Benchmarks y rendimiento

Evaluación del autor sobre 832 enunciados humanos (208 en coreano, japonés, inglés y chino simplificado), con WAV mono a 16 kHz, batch size 1 y decodificación greedy. Latencia medida en Apple M1 Max con 64 GiB de RAM.

| Modelo | CER global | CER ko | CER ja | WER en | CER en | CER zh-Hans | p50 / p95 Python (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este paquete · 8-bit | 4,64 | 4,24 | 5,52 | 7,59 | 3,61 | 6,90 | 75,5 / 132,4 |
| Cohere Transcribe 2 Nano BF16 | 4,65 | 4,22 | 5,56 | 7,62 | 3,62 | 6,88 | 79,8 / 127,4 |
| Qwen3-ASR 0.6B 8-bit | 6,33 | 6,11 | 9,87 | 8,57 | 4,67 | 6,05 | 191,5 / 326,1 |

El port a Swift devolvió exactamente el mismo texto que el benchmark de Python en 812 de 832 enunciados (97,60 %), con p50/p95 de 73,5/122,6 ms. En un subconjunto balanceado de 200 enunciados, el paquete coincidió con Transformers en BF16 sobre MPS en 197 de 200 cadenas de transcripción (98,5 %). El autor advierte que son mediciones independientes sobre una muestra pequeña de cuatro idiomas y clips cortos, y que no cubren identificación automática de idioma, timestamps, alineación forzada ni audio de larga duración.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el payload es de unos 0,6 GB; con overhead de ejecución conviene reservar entre 1 y 2 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Los benchmarks se midieron en un M1 Max con 64 GiB de RAM.
- GPU dedicadas (NVIDIA/AMD): no soportadas por este paquete, que depende de MLX; para CUDA habría que usar el modelo original en Transformers.
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU de consumo dedicada.
- Despliegue: mlx-audio 0.6.10 (build Git en el commit `41fef3e`) con MLX 0.32.5 desde Python, o el port Swift del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p50 de 75,5 ms y p95 de 132,4 ms en Python; 73,5/122,6 ms en Swift, sobre clips cortos en M1 Max. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | CER global (evaluación del autor) | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este paquete (8-bit MLX) | 455.985.527 | 14 | 4,64 | Apache 2.0 | Apple Silicon (MLX) |
| Cohere Transcribe 2.0 Nano BF16 | ~456 M | 14 | 4,65 | Apache 2.0 | MLX (bf16) |
| Qwen3-ASR 0.6B 8-bit | ~600 M | No disponible | 6,33 | No disponible en la información | No disponible |

No se dispone de datos de otros modelos ASR comparables (Whisper, Parakeet, etc.) en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se limita a cuatro idiomas (coreano, japonés, inglés y chino) sobre clips cortos; el rendimiento en los otros diez idiomas declarados no está medido en la model card.
- No se evalúan timestamps, alineación forzada, identificación automática de idioma ni audio de larga duración, pese a la presencia del `alignment_tokenizer`.
- El paquete depende de versiones concretas (MLX 0.32.5 y mlx-audio en un commit específico); cambios de versión pueden romper la compatibilidad.
- Solo funciona en Apple Silicon; no es portable a CUDA ni a CPU genérica sin reconvertir el modelo.
- Es una conversión de la comunidad, no oficial de Cohere; la responsabilidad de mantenimiento recae en orangepark.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados o solapamiento de hablantes, habitual en modelos ASR de este tamaño.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar la licencia del modelo base original antes de desplegar en producción.
- No se documentan sesgos específicos ni métricas de robustez por dominio en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orangepark/cohere-transcribe-2.0-nano-mlx-8bit
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión BF16 de mlx-community: https://huggingface.co/mlx-community/cohere-transcribe-2.0-nano-bf16
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Commit de mlx-audio usado en la conversión: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
- Soporte Swift de Cohere Transcribe en mlx-audio-swift: https://github.com/Blaizzy/mlx-audio-swift/tree/main/Sources/MLXAudioSTT/Models/CohereTranscribe
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
