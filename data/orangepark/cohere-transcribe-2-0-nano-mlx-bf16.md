# orangepark/cohere-transcribe-2.0-nano-mlx-bf16

## Resumen

Cohere Transcribe 2.0 Nano MLX BF16 es una conversión al formato MLX en precisión BF16 del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere y Cohere Labs. La conversión la ha producido el equipo de mlx-community y la distribuye de forma independiente el usuario orangepark, sin afiliación con Cohere. El paquete está pensado específicamente para ejecutarse en Apple Silicon mediante la librería mlx-audio.

El modelo resuelve la transcripción de voz a texto en 14 idiomas (inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe) con un tamaño reducido de 456 millones de parámetros, lo que lo hace apto para inferencia local en equipos de sobremesa y portátiles con chip de Apple. Incluye modos de transcripción como verbatim y dispone de tokenizador de alineación para marcas temporales.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para ASR multilingüe en hardware de consumo, con latencias medidas por debajo de 130 ms en un Apple M1 Max y una tasa de error competitiva frente a modelos de tamaño similar como Qwen3-ASR 0.6B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR Cohere Transcribe v2; detalles internos no especificados en la información) |
| Parámetros totales | 455.985.527 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (sin cuantización entera); el autor indica que se omitieron las escalas de calibración FP8 del original |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 938.978.199 bytes en model.safetensors; payload total 942.522.306 bytes |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo original (tipo de encoder/decoder, mecanismo de atención ni composición del dataset de entrenamiento). Se sabe que el modelo base es CohereLabs/cohere-transcribe-2.0-nano, un sistema ASR de la familia Cohere Transcribe 2.0, y que el paquete distribuido aquí es una conversión de pesos al layout de tensores de MLX en BF16 realizada por mlx-community (commit 41fef3e de mlx-audio), que además eliminó las escalas de calibración FP8 presentes en el original.

El paquete incluye un tokenizador de alineación (alignment_tokenizer) y un chat_template.jinja, lo que sugiere soporte de marcas temporales mediante alineación forzada. No se dispone de datos sobre número de tokens de entrenamiento, composición del corpus ni si se aplicaron técnicas de RLHF o DPO. La model card del distribuidor menciona un informe técnico de Cohere (fechado en diciembre de 2026) titulado "Robust speech recognition with timestamps", que sería la fuente para detalles de entrenamiento.

## Capacidades

- Transcripción de voz a texto (ASR) en 14 idiomas: en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar.
- Modos de transcripción configurables, incluido transcript_mode="verbatim" para reproducción literal del habla.
- Soporte de marcas temporales y alineación forzada mediante el tokenizador de alineación incluido.
- Identificación de idioma: la evaluación del autor indica que el modelo no mide identificación automática de idioma en su harness, pero el parámetro language permite fijar el idioma de entrada.
- Ejecución en Apple Silicon mediante MLX (Python con mlx-audio y también mediante Swift MLX a través del port Cohere Transcribe 2).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local de reuniones en portátiles Apple Silicon: el modelo cabe en memoria unificada (payload de ~0,94 GB) y ofrece latencias p50 de 79,8 ms por clip corto en un M1 Max, lo que permite transcribir conversaciones en tiempo casi real sin enviar audio a la nube.
- Subtitulado automático multilingüe: con soporte de 14 idiomas y tokenizador de alineación, se puede usar para generar subtítulos con marcas temporales en vídeos y pódcasts.
- Dictado por voz en aplicaciones de escritorio macOS: la integración vía mlx-audio o Swift MLX permite añadir dictado en inglés, español, francés, alemán, etc., con un consumo de recursos reducido.
- Análisis de llamadas de atención al cliente: transcripción verbatim de grabaciones para auditoría de calidad y extracción de texto posterior para análisis con LLM.
- Investigación en ASR multilingüe: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve como línea base reproducible para experimentos con FLEURS, YODAS2.1 o Earnings-21.
- Accesibilidad: generación de transcripciones en directo para personas con discapacidad auditiva en entornos con varios idiomas, aprovechando el tamaño reducido del modelo para ejecución local.
- Procesamiento por lotes de archivos de audio en pipelines de datos: la latencia baja y el formato safetensors MLX permiten procesar grandes volúmenes de clips de 16 kHz mono en un solo equipo.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 832 enunciados de habla humana (208 en coreano, japonés, inglés y chino simplificado), compuestos por 540 clips de FLEURS, 266 de YODAS2.1 y 26 de Earnings-21, con WAV mono a 16 kHz, batch size 1, decodificación greedy y idioma proporcionado. Las tasas de error son porcentajes tras normalización de texto común; la latencia se midió en un Apple M1 Max con 64 GiB de RAM (MLX 0.32.5, mlx-audio 0.6.9).

| Modelo | CER global | CER ko | CER ja | WER en | CER en | CER zh-Hans | p50 / p95 Python (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este paquete · BF16 | 4,65 | 4,22 | 5,56 | 7,62 | 3,62 | 6,88 | 79,8 / 127,4 |
| Qwen3-ASR 0.6B BF16 | 6,46 | 6,06 | 10,22 | 8,69 | 4,80 | 6,09 | 221,8 / 378,0 |

Además, en un subconjunto equilibrado de 200 enunciados, el paquete coincidió exactamente con Transformers main (BF16 en MPS) en 196 de 200 cadenas de transcripción en bruto (98,0 %). El autor advierte que son mediciones independientes sobre una muestra pequeña de cuatro idiomas y clips cortos, y que no cubren identificación automática de idioma, marcas temporales, alineación forzada ni audio de larga duración.

## Requisitos de hardware

- VRAM/memoria: el payload del modelo ocupa ~0,94 GB en BF16; en Apple Silicon se usa memoria unificada, por lo que con 16 GiB de RAM unificada es suficiente para inferencia.
- GPU recomendadas: Apple Silicon (M1, M1 Max, M2, M3, M4 y posteriores). El autor midió en un M1 Max con 64 GiB de RAM.
- GPU de consumo: no está pensado para GPU NVIDIA/AMD; la librería es MLX, específica de Apple Silicon. No se documenta soporte CUDA.
- Opciones de despliegue: mlx-audio (Python, versión 0.6.10 desde el commit 41fef3e) con MLX 0.32.5; también Swift MLX mediante el port Cohere Transcribe 2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 79,8 ms y p95 de 127,4 ms por clip corto en M1 Max (batch 1, tras warmup). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | CER global (evaluación del autor) | p50 (ms) | Disponibilidad |
|---|---:|---|---|---:|---:|---|
| Cohere Transcribe 2.0 Nano MLX BF16 (este paquete) | 456 M | 14 | Apache 2.0 | 4,65 | 79,8 | Hugging Face (orangepark) |
| Qwen3-ASR 0.6B BF16 | 600 M (aprox.) | no disponible en la información | no disponible en la información | 6,46 | 221,8 | Hugging Face |
| Cohere Transcribe 2.0 Nano original (CohereLabs) | 456 M | 14 | Apache 2.0 | no disponible (benchmarks propios de Cohere) | no disponible | Hugging Face (CohereLabs) |

La comparación se limita a los datos publicados por el distribuidor; no se dispone de resultados de otros modelos ASR pequeños en la información proporcionada.

## Limitaciones y advertencias

- La evaluación es independiente y se basa en una muestra pequeña (832 enunciados) de solo cuatro idiomas y clips cortos; no cubre audio de larga duración, marcas temporales ni identificación automática de idioma.
- El modelo es una conversión de la comunidad (mlx-community) redistribuida por un tercero (orangepark) sin afiliación con Cohere; la calidad depende de la conversión y de la omisión de las escalas de calibración FP8 del original.
- Solo funciona en Apple Silicon mediante MLX; no hay soporte documentado para CUDA, ROCm ni CPU genérica en esta distribución.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados en el corpus de evaluación o dominios especializados (médico, legal, técnico).
- Sesgos lingüísticos: el rendimiento puede variar entre los 14 idiomas; la evaluación solo cubre coreano, japonés, inglés y chino simplificado.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo NOTICE con la atribución de la conversión y las modificaciones.
- Requiere versiones específicas de MLX (0.32.5) y mlx-audio (build 0.6.10 desde commit concreto); otras versiones pueden no ser compatibles.
- No se documentan capacidades de diarización de hablantes ni de traducción; es únicamente transcripción.

## Enlaces

- Hugging Face: https://huggingface.co/orangepark/cohere-transcribe-2.0-nano-mlx-bf16
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión de mlx-community: https://huggingface.co/mlx-community/cohere-transcribe-2.0-nano-bf16
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Commit de mlx-audio usado: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
- Soporte Swift MLX: https://github.com/Blaizzy/mlx-audio-swift/tree/main/Sources/MLXAudioSTT/Models/CohereTranscribe
- Informe técnico de Cohere: https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
