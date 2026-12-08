# orangepark/cohere-transcribe-2.0-nano-mlx-4bit

## Resumen

Cohere Transcribe 2.0 Nano MLX 4-bit es una distribución comunitaria del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, convertido a formato MLX y cuantizado a 4 bits para su ejecución nativa en Apple Silicon. Lo publica el usuario orangepark, no está afiliado a Cohere y se apoya en la conversión BF16 previa de mlx-community y en el backend `cohere_asr_v2` de mlx-audio. El paquete ocupa unos 0,4 GB y contiene 455.985.527 parámetros.

El modelo resuelve transcripción de voz a texto multilingüe en 14 idiomas (inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe) sobre hardware de Apple, sin depender de GPU dedicadas ni de servicios en la nube. Es relevante porque permite desplegar ASR de calidad cercana a BF16 en un portátil o Mac mini con memoria unificada, con latencias de decodificación en torno a 100 ms p50 para clips cortos.

La cuantización afecta a 285 matrices de atención y feed-forward del encoder y el decoder, además de la proyección encoder-decoder, con cuantización afín de grupo 64. Las convoluciones de subsampling, las normas y los embeddings mantienen su precisión original. El resultado es una degradación mínima frente al BF16 (CER global 4,73 % frente a 4,65 % en el conjunto de evaluación del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (cohere_asr_v2), con subsampling convolucional y proyección encoder-decoder |
| Parametros totales | 455.985.527 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX affine, group size 64 (285 matrices); resto de tensores en BF16/FP32 según origen |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), payload de 397.242.318 bytes |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo ASR encoder-decoder de tipo transformer con front-end convolucional de subsampling, definido en el backend `cohere_asr_v2` de mlx-audio. La conversión a MLX aplica cuantización afín de 4 bits con grupo de 64 sobre las capas lineales de atención y feed-forward del encoder y del decoder y sobre la proyección encoder-decoder; los embeddings de tokens, la salida atada, las convoluciones de subsampling y proyección, las demás convoluciones y las normas conservan la precisión del modelo fuente. Los tensores auxiliares de timestamps y las estadísticas de normalización mantienen sus dtypes originales, incluido FP32 cuando corresponde.

El modelo original lo desarrollaron Cohere y Cohere Labs; la conversión BF16 a MLX la produjo mlx-community sobre el commit `c1deba9` y esta distribución parte de ese artefacto usando mlx-audio en el commit `41fef3e`. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, ni si hubo RLHF o DPO en el modelo base. La model card tampoco documenta innovaciones como decodificación especulativa o atención lineal; el modo de decodificación empleado en la evaluación es greedy con idioma forzado y modo verbatim.

## Capacidades

- Transcripción de voz a texto en 14 idiomas, con modo verbatim configurable mediante el parámetro `transcript_mode`.
- Selección explícita de idioma en inferencia (`language="en"`, etc.), lo que estabiliza la decodificación en clips cortos.
- Soporte de timestamps y tokenizador de alineación incluidos en el paquete (`alignment_tokenizer`), aunque no se documenta su rendimiento en la evaluación.
- Procesamiento de audio a 16 kHz mono en formato WAV en los ejemplos oficiales.
- Ejecución nativa en Apple Silicon vía MLX, tanto en Python (mlx-audio) como en Swift (port propio del autor).
- Compatibilidad con Transformers en BF16 sobre MPS para validación cruzada, según la comparación del autor.
- No se documenta soporte de tool calling, agentes, visión, audio generation ni modo thinking; es un modelo puramente ASR.

## Casos de uso

- Transcripción local en portátiles Mac: un desarrollador puede transcribir reuniones o notas de voz sin enviar audio a la nube, usando `mlx_audio.stt.utils.load_model` y el backend `cohere_asr_v2` con latencias p50 de ~105 ms por clip corto en un M1 Max.
- Subtitulado de vídeo multilingüe: el soporte de 14 idiomas y el tokenizador de alineación permiten generar transcripciones con marcas temporales para plataformas de contenido, forzando el idioma por pista.
- Aplicaciones de accesibilidad en macOS/iOS: integración vía el port Swift del autor para dictado en tiempo real en editores de texto, aprovechando que el paquete de 4 bits ocupa menos de 0,4 GB.
- Análisis de llamadas de atención al cliente: transcripción verbatim de grabaciones en inglés, español o portugués para alimentar pipelines de análisis de sentimiento o extracción de entidades, con la ventaja de ejecutarse on-premise.
- Investigación en ASR multilingüe: servir como baseline ligero y reproducible en Apple Silicon para comparar con Qwen3-ASR 0.6B u otros modelos, dado que el autor publica CER por idioma y latencias.
- Prototipado rápido en entornos sin GPU: al no requerir CUDA, permite iterar en un Mac mini o MacBook Air con memoria unificada, reduciendo el coste de infraestructura frente a alternativas en la nube.
- Transcripción de corpus académicos pequeños: con 832 utterances de evaluación (FLEURS, YODAS2.1, Earnings-21), el modelo es adecuado para experimentos de investigación con clips cortos en coreano, japonés, inglés y chino simplificado.

## Benchmarks y rendimiento

Evaluación del autor sobre 832 utterances (208 cada una en coreano, japonés, inglés y chino simplificado), WAV 16 kHz mono, batch 1, decodificación greedy, idioma forzado, en un Apple M1 Max con 64 GiB de RAM. Errores en porcentaje tras normalización de texto.

| Modelo | CER global | CER ko | CER ja | WER en | CER en | CER zh-Hans | p50 / p95 Python (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este paquete 4-bit | 4,73 | 4,22 | 5,78 | 7,42 | 3,67 | 7,00 | 104,7 / 182,3 |
| Cohere Transcribe 2 Nano BF16 | 4,65 | 4,22 | 5,56 | 7,62 | 3,62 | 6,88 | 79,8 / 127,4 |
| Qwen3-ASR 0.6B 4-bit | 8,33 | 8,81 | 15,36 | 9,48 | 5,19 | 6,01 | 178,4 / 303,8 |

El port Swift del autor devolvió el mismo texto que el benchmark Python en 806 de 832 utterances (96,88 %), con p50/p95 de 72,8 / 117,9 ms y CER de 4,305 % en coreano, 5,727 % en japonés y 6,921 % en chino simplificado; WER en inglés de 7,445 %. En un subconjunto equilibrado de 200 utterances, el paquete coincidió exactamente con Transformers main (BF16 en MPS) en 160 de 200 cadenas (80,0 %). Estas mediciones son independientes, sobre una muestra pequeña de cuatro idiomas y clips cortos; no cubren identificación automática de idioma, timestamps, alineación forzada ni audio de larga duración.

## Requisitos de hardware

- VRAM/memoria: el payload es de 397 MB, por lo que la inferencia cabe holgadamente en memoria unificada de cualquier Mac con 8 GB o más.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El benchmark se ejecutó en un M1 Max con 64 GiB.
- GPU consumer: no aplica a GPU NVIDIA/AMD; el paquete es específico de MLX. Para CUDA habría que usar el modelo base en Transformers o una conversión GGUF, no disponible en esta distribución.
- Despliegue: MLX 0.32.5 + mlx-audio (build Git en el commit `41fef3e`) en Python; port Swift MLX del autor para apps nativas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p50/p95 de 104,7 / 182,3 ms en Python y 72,8 / 117,9 ms en Swift sobre M1 Max, para clips cortos tras warmup.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER global (muestra del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Cohere Transcribe 2 Nano 4-bit MLX) | 456 M | No disponible | 4,73 | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Cohere Transcribe 2 Nano BF16 | 456 M | No disponible | 4,65 | Apache 2.0 | Hugging Face (mlx-community y CohereLabs) |
| Qwen3-ASR 0.6B 4-bit | ~600 M | No disponible | 8,33 | No disponible en la información | Hugging Face |

La comparación se limita a los datos publicados por el autor de esta conversión; no se dispone de resultados de Whisper large-v3, Parakeet u otros ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon mediante MLX; no es desplegable en GPU NVIDIA ni en CPU x86 sin otra conversión.
- La evaluación cubre únicamente cuatro idiomas (ko, ja, en, zh-Hans) y clips cortos; el rendimiento en los otros diez idiomas declarados no está medido.
- No se evalúan identificación automática de idioma, timestamps, alineación forzada ni audio de larga duración, pese a incluir tokenizador de alineación.
- La cuantización 4-bit introduce una degradación pequeña pero real: CER global 4,73 % frente a 4,65 % en BF16, y latencia p50 un 31 % mayor en Python (104,7 ms frente a 79,8 ms).
- Riesgo de alucinación en audio con ruido, música o habla solapada no cuantificado en la model card; conviene validar en el dominio de producción.
- Posibles sesgos lingüísticos y de acento heredados del modelo base y del corpus de evaluación (FLEURS, YODAS2.1, Earnings-21), no documentados por el autor.
- La licencia Apache 2.0 permite uso comercial, pero esta distribución es no oficial y no está afiliada a Cohere; para producción conviene evaluar también el modelo base oficial.
- El paquete omite el índice de shards BF16 (`model.safetensors.index.json`), lo que puede afectar a herramientas que esperen ese fichero.
- Dependencia de versiones concretas (MLX 0.32.5, mlx-audio commit `41fef3e`); cambios posteriores pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orangepark/cohere-transcribe-2.0-nano-mlx-4bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión BF16 de mlx-community: https://huggingface.co/mlx-community/cohere-transcribe-2.0-nano-bf16
- Commit de mlx-audio usado: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
- Soporte Swift de mlx-audio: https://github.com/Blaizzy/mlx-audio-swift/tree/main/Sources/MLXAudioSTT/Models/CohereTranscribe
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Informe técnico de Cohere: enlace truncado en la model card, no disponible completo
