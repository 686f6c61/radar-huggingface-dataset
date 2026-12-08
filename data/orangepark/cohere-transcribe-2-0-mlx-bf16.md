# orangepark/cohere-transcribe-2.0-mlx-bf16

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) de 2.147 millones de parámetros desarrollado originalmente por Cohere y Cohere Labs. Esta ficha concreta, publicada por el usuario independiente `orangepark`, es una conversión a formato MLX en precisión BF16 orientada a Apple Silicon, que replica byte a byte la conversión de la comunidad `mlx-community`. El modelo resuelve la transcripción de audio a texto en 14 idiomas y añade soporte de marcas de tiempo, una capacidad poco habitual en modelos ASR de este tamaño.

La relevancia de esta distribución es de infraestructura: permite ejecutar un modelo ASR de 2B parámetros de forma nativa en Apple Silicon mediante MLX, sin cuantización entera, con latencias del orden de 200 ms p50 en un M1 Max. No introduce cambios algorítmicos respecto al modelo base; su valor está en el empaquetado, la verificabilidad (checksums SHA-256 de todos los ficheros) y la integración con `mlx-audio`.

El modelo base se publicó el 7 de diciembre de 2026 junto con un informe técnico de Cohere. Esta conversión se publicó el 8 de diciembre de 2026 bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR, familia `cohere_asr_v2`; el informe técnico de Cohere no se detalla en la información disponible) |
| Parámetros totales | 2.147.268.983 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (sin cuantización entera); el modelo base usa FP8 con escalas de calibración que se omiten en esta conversión |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repo de 4,3 GB, payload de 4.340.855.388 bytes |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la información proporcionada. La librería de ejecución es MLX y el backend nativo se denomina `cohere_asr_v2`. El modelo base original se distribuye en FP8 con escalas de calibración; la conversión a MLX adapta los tensores al layout de MLX y elimina esas escalas, trabajando en BF16 sin cuantización entera.

El modelo incorpora un tokenizador de alineación (`alignment_tokenizer/tokenizer.json`) y una plantilla de chat (`chat_template.jinja`), lo que sugiere soporte de marcas de tiempo y posiblemente de alineación forzada, aunque la model card no detalla el mecanismo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona un modo de transcripción "verbatim" y la posibilidad de pasar el idioma de forma explícita.

La conversión se realizó con `mlx-audio` en el commit `41fef3e` y se validó contra Transformers en MPS: coincidencia exacta en 199 de 200 transcripciones (99,5%) sobre un subconjunto balanceado de 200 utterances.

## Capacidades

- Transcripción de audio a texto en 14 idiomas: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe.
- Modo de transcripción "verbatim" (transcripción literal) seleccionable mediante el parámetro `transcript_mode`.
- Selección explícita de idioma mediante el parámetro `language`.
- Soporte de marcas de tiempo según el título del informe técnico de Cohere ("robust speech recognition with timestamps"); la model card no detalla la API exacta.
- Tokenizador de alineación incluido, orientado a alineación temporal.
- Ejecución nativa en Apple Silicon vía MLX (Python) y vía Swift MLX mediante el port de Cohere Transcribe 2.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio generativo; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa audio de 16 kHz mono y devuelve texto con marcas de tiempo, lo que permite generar actas con segmentación temporal sin enviar audio a la nube. Adecuado por su tamaño (4,3 GB) y su licencia Apache 2.0.
- Subtitulado de vídeo multilingüe: con 14 idiomas y salida alineada, se puede usar para generar subtítulos en inglés, español, japonés o árabe desde una única instalación en un Mac.
- Aplicaciones de dictado en Apple Silicon: la latencia p50 de 202 ms y p95 de 324 ms en M1 Max permite dictado casi en tiempo real integrado en apps de escritorio mediante MLX o Swift MLX.
- Anonimización y análisis de llamadas: transcripción verbatim de audio de atención al cliente para posterior búsqueda, clasificación o redacción de datos personales, ejecutándose íntegramente en local.
- Investigación en ASR multilingüe: el modelo sirve como referencia reproducible (checksums publicados) para comparar CER/WER en coreano, japonés, inglés y chino frente a otros modelos como Qwen3-ASR.
- Pipeline de accesibilidad: generación de transcripciones para contenido educativo o institucional en varios idiomas, con despliegue en estaciones de trabajo Mac sin GPU dedicada.
- Preprocesado de corpus de audio: transcripción por lotes de grabaciones (FLEURS, YODAS, Earnings) para construir datasets de texto alineado con audio.

## Benchmarks y rendimiento

Evaluación del autor sobre 832 utterances humanas (208 en coreano, japonés, inglés y chino simplificado), con clips de FLEURS (540), YODAS2.1 (266) y Earnings-21 (26), audio 16 kHz mono, batch size 1, decodificación greedy y idioma proporcionado. CER y WER en porcentaje tras normalización de texto. Latencia medida en Apple M1 Max con 64 GiB de RAM (MLX 0.32.5, mlx-audio 0.6.9).

| Modelo | CER global | CER ko | CER ja | WER en | CER en | CER zh-Hans | p50 / p95 Python (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este pack · BF16 | 3,58 | 3,42 | 3,82 | 6,44 | 3,13 | 4,78 | 202,3 / 323,9 |
| Qwen3-ASR 1.7B BF16 | 4,51 | 3,89 | 6,87 | 6,62 | 3,31 | 5,27 | 460,5 / 811,3 |

El autor advierte que son mediciones independientes sobre una muestra pequeña de cuatro idiomas y clips cortos, y que no cubren identificación automática de idioma, marcas de tiempo, alineación forzada ni audio de larga duración. Los resultados publicados por Cohere usan otros benchmarks y ajustes. No se han publicado en la información disponible resultados de benchmarks del modelo base de Cohere.

## Requisitos de hardware

- VRAM/RAM estimada: el payload pesa 4,34 GB en BF16; se recomienda al menos 6-8 GB de memoria unificada libre para cargar el modelo y procesar audio.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4). El benchmark se realizó en un M1 Max con 64 GiB de RAM.
- GPU dedicadas (A100, H100, RTX 4090): no es el objetivo de este pack MLX; para esas GPU conviene usar el modelo base en Transformers o vLLM/TGI si el modelo base lo soporta (no confirmado en la información disponible).
- Cabe en GPU de consumo Apple Silicon de gama media; no se documenta soporte CUDA en esta conversión.
- Despliegue: MLX 0.32.5 con `mlx-audio` (commit `41fef3e`) en Python; también Swift MLX mediante el port de Cohere Transcribe 2.
- Latencia: p50 de 202,3 ms y p95 de 323,9 ms en M1 Max (lectura de WAV a texto, tras warmup, batch 1). Throughput no documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | CER global (muestra del autor) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Cohere Transcribe 2.0 MLX BF16 (este pack) | 2,147 B | 14 | 3,58 | Apache 2.0 | Hugging Face, MLX |
| Qwen3-ASR 1.7B BF16 | 1,7 B | no disponible | 4,51 | no disponible en esta información | Hugging Face |
| Cohere Transcribe 2.0 (base, FP8) | 2,147 B | 14 | no disponible | Apache 2.0 | Hugging Face, Transformers |

La comparación se limita a la muestra del autor (cuatro idiomas, clips cortos) y no debe extrapolarse a otros dominios. No se dispone de datos comparativos de Whisper u otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- La evaluación cubre solo cuatro idiomas (coreano, japonés, inglés y chino) y clips cortos; el rendimiento en los otros diez idiomas no está medido en la información disponible.
- No se evalúan identificación automática de idioma, marcas de tiempo, alineación forzada ni audio de larga duración; el soporte de marcas de tiempo se anuncia pero no se cuantifica.
- La conversión omite las escalas de calibración FP8 del modelo original; puede haber diferencias numéricas menores respecto al modelo base, aunque la validación reporta 99,5% de coincidencia exacta con Transformers en MPS.
- Riesgo de alucinación en audio con ruido, solapamiento de hablantes o acentos no representados; no hay datos publicados al respecto.
- Sesgos: no se documentan sesgos específicos; al ser un modelo entrenado con corpus web y de habla (FLEURS, YODAS, Earnings), es esperable un sesgo hacia registro periodístico y de lectura.
- Licencia Apache 2.0 permite uso comercial, pero esta distribución es independiente y no está afiliada a Cohere; conviene revisar el fichero NOTICE para las modificaciones registradas.
- Dependencia de versiones concretas: MLX 0.32.5 y mlx-audio en el commit `41fef3e`; otras versiones pueden romper la carga (`strict=True`).
- El modelo base se publicó en diciembre de 2026; el ecosistema de herramientas (vLLM, TGI, llama.cpp) no está confirmado para esta arquitectura en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orangepark/cohere-transcribe-2.0-mlx-bf16
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversión de la comunidad: https://huggingface.co/mlx-community/cohere-transcribe-2.0-bf16
- Commit de mlx-audio usado: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
- Soporte Swift MLX: https://github.com/Blaizzy/mlx-audio-swift/tree/main/Sources/MLXAudioSTT/Models/CohereTranscribe
- Informe técnico de Cohere: https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
