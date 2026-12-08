# orangepark/cohere-transcribe-2.0-mlx-8bit

## Resumen

Cohere Transcribe 2 MLX 8-bit es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0, publicada por el usuario orangepark. El modelo original lo desarrollan Cohere y Cohere Labs, y esta variante lo adapta al framework MLX de Apple para su ejecución nativa en chips de la serie M. Con 2.147 millones de parámetros, cubre 14 idiomas y se distribuye bajo licencia Apache 2.0.

El pack aplica cuantización afín de 8 bits con tamaño de grupo 64 sobre 569 matrices de las capas de atención y feed-forward del codificador y el decodificador, además de la proyección codificador-decodificador. Las convoluciones de submuestreo, las normas y las embeddings mantienen su precisión original en BF16. El resultado ocupa 2,59 GB en disco, frente a los aproximadamente 4,3 GB que exigiría la versión BF16, lo que facilita su uso en portátiles y equipos de sobremesa con memoria unificada.

Su relevancia radica en que ofrece transcripción multilingüe de alta calidad con latencias bajas (mediana de 192 ms y p95 de 314 ms en un M1 Max) y una degradación mínima respecto al modelo BF16 (3,59 % CER global frente a 3,58 %). Es una opción práctica para desarrolladores que quieran integrar ASR local en aplicaciones macOS o iOS sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (cohere_asr_v2) |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8-bit, group size 64 |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder orientada a reconocimiento automático del habla. El codificador procesa la señal de audio (WAV mono a 16 kHz en los experimentos del autor) y el decodificador genera la transcripción de forma autorregresiva. La conversión a MLX aplica cuantización afín de 8 bits con grupo 64 sobre 569 matrices de atención y feed-forward, dejando en BF16 las convoluciones de submuestreo, las normas y las embeddings de tokens. Los tensores auxiliares de timestamps y las estadísticas de normalización conservan sus dtypes originales, incluido FP32 cuando estaba presente.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original, ya que la model card de esta conversión no los documenta. El autor sí detalla el proceso de cuantización: MLX 0.32.5, grupo 64, y la conversión BF16 previa realizada por mlx-community a partir del checkpoint original de Cohere Labs. La evaluación se hizo con decodificación greedy, batch size uno y el idioma proporcionado explícitamente.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe.
- Modo de transcripción verbatim (literal) configurable mediante el parámetro `transcript_mode`.
- Selección explícita de idioma mediante el parámetro `language`.
- Gestión de audio WAV mono a 16 kHz como entrada.
- Ejecución nativa en Apple Silicon mediante MLX, tanto en Python (mlx-audio) como en Swift (port propio del autor).
- Soporte de alineación temporal a través de los tensores auxiliares de timestamps incluidos en el pack, aunque el autor indica que la evaluación no mide timestamps ni forced alignment.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local de reuniones en macOS: el modelo procesa audio WAV a 16 kHz con una latencia mediana de 192 ms por clip corto, lo que permite transcribir conversaciones en tiempo casi real sin enviar datos a la nube.
- Subtitulado de vídeo multilingüe: con soporte para 14 idiomas y modo verbatim, se puede integrar en pipelines de postproducción para generar subtítulos en inglés, español, japonés o coreano con un CER en torno al 3-4 %.
- Dictado por voz en aplicaciones iOS o macOS: el port en Swift MLX permite incrustar el modelo en apps nativas, con una coincidencia del 98,80 % respecto a la implementación Python en las pruebas del autor.
- Atención al cliente con grabaciones: transcripción de llamadas para análisis de calidad y extracción de texto indexable, aprovechando el bajo coste de inferencia en hardware de consumo.
- Investigación en ASR: reproducción de benchmarks sobre FLEURS, YODAS2.1 y Earnings-21 con un modelo de 2B cuantizado que cabe en memoria unificada de 16 GB.
- Archivado y búsqueda de audio: transcripción por lotes de bibliotecas de audio en varios idiomas para habilitar búsqueda full-text sobre el contenido hablado.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos donde no se permite el envío de audio a servicios externos.

## Benchmarks y rendimiento

Evaluación del autor sobre 832 enunciados de habla humana (208 en coreano, japonés, inglés y chino simplificado), con clips de FLEURS (540), YODAS2.1 (266) y Earnings-21 (26). CER y WER en porcentaje tras normalización; latencias medidas en un Apple M1 Max con 64 GiB de RAM.

| Modelo | CER global | CER ko | CER ja | WER en | CER en | CER zh-Hans | p50 / p95 Python (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este pack 8-bit | 3,59 | 3,42 | 3,87 | 6,47 | 3,14 | 4,78 | 192,0 / 314,0 |
| Cohere Transcribe 2 BF16 | 3,58 | 3,42 | 3,82 | 6,44 | 3,13 | 4,78 | 202,3 / 323,9 |
| Qwen3-ASR 1.7B 8-bit | 4,41 | 3,80 | 6,90 | 6,38 | 3,19 | 5,01 | 341,3 / 588,2 |

El port en Swift obtuvo idéntico texto que el benchmark Python en 822 de 832 enunciados (98,80 %), con p50/p95 de 200,1/351,9 ms y CER de 3,438 % en coreano, 3,866 % en japonés y 4,797 % en chino simplificado. En un subconjunto equilibrado de 200 enunciados, el pack coincidió exactamente con Transformers main (BF16 en MPS) en 196 de 200 cadenas de transcripción (98,0 %). El autor advierte que son mediciones independientes sobre una muestra pequeña de cuatro idiomas y clips cortos, y que no cubren identificación automática de idioma, timestamps, forced alignment ni audio de larga duración.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 2,59 GB; con overhead de ejecución conviene disponer de al menos 8 GB de memoria unificada, y 16 GB para trabajar con comodidad.
- Hardware objetivo: Apple Silicon (serie M1, M2, M3, M4). El autor reporta latencias en un M1 Max con 64 GiB de RAM.
- No está pensado para GPUs NVIDIA ni CUDA: el formato es MLX y requiere el framework de Apple.
- Despliegue en Python con `mlx==0.32.5` y `mlx-audio` (build Git en el commit 41fef3e), o en Swift mediante el port MLXAudioSTT del autor.
- Latencia observada: p50 de 192 ms y p95 de 314 ms por clip corto en Python; p50 de 200,1 ms y p95 de 351,9 ms en Swift.
- Throughput: no disponible (la evaluación usa batch size uno).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | CER global (bench del autor) | Licencia | Formato |
|---|---|---|---|---|---|
| Este pack (Cohere Transcribe 2 8-bit MLX) | 2,147 B | 14 | 3,59 | Apache 2.0 | safetensors MLX |
| Cohere Transcribe 2 BF16 | 2,147 B | 14 | 3,58 | Apache 2.0 | safetensors MLX |
| Qwen3-ASR 1.7B 8-bit | 1,7 B | no disponible | 4,41 | no disponible | MLX 8-bit |

La comparativa se limita a los modelos incluidos en la evaluación del autor. No se dispone de datos sobre Whisper large-v3 u otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- La evaluación cubre solo cuatro idiomas (coreano, japonés, inglés y chino) sobre clips cortos; el rendimiento en los otros diez idiomas declarados no está medido en esta model card.
- No se han evaluado timestamps, identificación automática de idioma, forced alignment ni audio de larga duración.
- El modelo está atado al ecosistema MLX y Apple Silicon; no es directamente usable en CUDA, ROCm ni CPU convencional sin reconversión.
- La cuantización 8-bit introduce una degradación mínima pero medible (98,0 % de coincidencia exacta con BF16 en 200 enunciados).
- Riesgo de alucinación inherente a los modelos generativos de ASR, especialmente en audio con ruido o solapamiento de hablantes; no cuantificado en la información disponible.
- Sesgos lingüísticos y demográficos del corpus original (FLEURS, YODAS2.1, Earnings-21) no documentados en esta conversión.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base de Cohere Labs para uso comercial.
- El autor indica que la conversión es una modificación de la comunidad y no está afiliada oficialmente a Cohere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orangepark/cohere-transcribe-2.0-mlx-8bit
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversión BF16 de mlx-community: https://huggingface.co/mlx-community/cohere-transcribe-2.0-bf16
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Commit de mlx-audio usado: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
- Port Swift MLXAudioSTT: https://github.com/Blaizzy/mlx-audio-swift/tree/main/Sources/MLXAudioSTT/Models/CohereTranscribe
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
