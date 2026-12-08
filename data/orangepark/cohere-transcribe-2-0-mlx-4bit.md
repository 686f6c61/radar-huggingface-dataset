# orangepark/cohere-transcribe-2.0-mlx-4bit

## Resumen

Cohere Transcribe 2.0 MLX 4-bit es una conversión cuantizada del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0, publicada por el usuario independiente orangepark. El paquete está optimizado para Apple Silicon mediante el framework MLX y reduce el peso del modelo original de BF16 a 4 bits con cuantización afín y tamaño de grupo 64, dejando el payload en aproximadamente 1,66 GB. El modelo original lo desarrollaron Cohere y Cohere Labs, y esta distribución no tiene afiliación con la empresa.

Se trata de un modelo de 2.147.268.983 parámetros orientado a transcripción de voz a texto en 14 idiomas (inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe). La conversión intermedia a BF16 la realizó el equipo de mlx-community, y esta versión aplica cuantización de 4 bits sobre 569 matrices de las capas de atención y feed-forward del encoder y del decoder, además de la proyección encoder-decoder.

Su relevancia práctica radica en que permite ejecutar un sistema ASR de 2B parámetros en hardware de consumo de Apple con una latencia de unos 296 ms de mediana (p50) y 544 ms de p95 en un M1 Max, manteniendo una tasa de error muy cercana a la del modelo BF16 original. La licencia Apache 2.0 facilita su uso comercial y su integración en aplicaciones de transcripción locales sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (cohere_asr_v2) |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX affine, group size 64 (569 matrices); embeddings, convoluciones y normas en BF16/FP32 |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR con arquitectura encoder-decoder de tipo transformer, identificado en el ecosistema MLX como `cohere_asr_v2`. El encoder procesa la señal de audio (WAV mono a 16 kHz) y el decoder genera el texto de la transcripción; la conversión cuantizada afecta a las capas lineales de atención y feed-forward de ambos bloques y a la proyección encoder-decoder, mientras que las convoluciones de subsampling, los embeddings de tokens y las normas conservan su precisión original. Los tensores auxiliares de timestamps y las estadísticas de normalización mantienen sus dtypes originales, incluido FP32 cuando corresponde.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. El proceso de cuantización sí está documentado: se aplicó cuantización afín de 4 bits con grupo de 64 usando MLX 0.32.5, y el paquete se validó con mlx-audio 0.6.10 sobre un commit concreto del repositorio. La conversión BF16 intermedia la produjo mlx-community a partir del checkpoint original de CohereLabs. Como innovación destacable, el modelo soporta un modo de transcripción "verbatim" y acepta el idioma como parámetro explícito, lo que evita depender de identificación automática de idioma.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe.
- Modo de transcripción verbatim, que reproduce el habla tal cual se pronuncia.
- Selección explícita del idioma de entrada mediante el parámetro `language`.
- Ejecución nativa en Apple Silicon a través de MLX, tanto desde Python (mlx-audio) como desde Swift (port propio del autor).
- Compatibilidad con el backend `cohere_asr_v2` de mlx-audio.
- No se documentan capacidades de tool calling, agentes, visión, audio generation ni modo de razonamiento; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción local en macOS: el paquete permite transcribir audio sin conexión en equipos Apple Silicon, con una latencia p50 de 296 ms en un M1 Max, adecuado para aplicaciones de dictado y notas de voz.
- Subtitulado de vídeo y podcasts: al soportar 14 idiomas y modo verbatim, puede generar transcripciones fieles de contenido hablado para plataformas de accesibilidad.
- Actas de reuniones multilingües: la selección explícita de idioma y el soporte de coreano, japonés, chino, inglés y lenguas europeas permiten procesar reuniones internacionales en local.
- Atención al cliente con grabaciones: la licencia Apache 2.0 y la ejecución local facilitan transcribir llamadas sin enviar audio a terceros, útil por requisitos de privacidad.
- Investigación en ASR: el paquete sirve como referencia cuantizada para comparar CER/WER frente a otros modelos (Qwen3-ASR 1.7B 4-bit) en entornos Apple.
- Aplicaciones Swift nativas: el port Swift MLX del autor permite integrar transcripción en apps de iOS/macOS con los mismos resultados de texto (98,20% de coincidencia con Python en 832 utterances).
- Procesamiento por lotes de archivos de audio: el tamaño reducido (1,66 GB) permite mantener el modelo cargado en memoria en equipos con 16-64 GiB de RAM unificada.

## Benchmarks y rendimiento

El autor publica una evaluación independiente sobre 832 utterances humanas (208 en coreano, japonés, inglés y chino simplificado; 540 clips FLEURS, 266 YODAS2.1 y 26 Earnings-21), con WAV mono a 16 kHz, batch size 1, decodificación greedy y latencia medida en un Apple M1 Max de 64 GiB.

| Modelo | CER global | CER ko | CER ja | WER en | CER en | CER zh-Hans | p50 / p95 Python (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este paquete 4-bit | 3,63 | 3,51 | 3,84 | 6,47 | 3,17 | 4,87 | 296,4 / 543,7 |
| Cohere Transcribe 2 BF16 | 3,58 | 3,42 | 3,82 | 6,44 | 3,13 | 4,78 | 202,3 / 323,9 |
| Qwen3-ASR 1.7B 4-bit | 4,97 | 4,67 | 8,03 | 6,53 | 3,31 | 5,54 | 299,9 / 506,9 |

El port Swift obtuvo el mismo texto que Python en 817 de 832 utterances (98,20%), con p50/p95 de 190,3/309,6 ms y CER de 3,520% (ko), 3,854% (ja) y 4,797% (zh-Hans), además de un WER de 6,499% en inglés. En un subconjunto equilibrado de 200 utterances, el paquete coincidió exactamente con Transformers main (BF16 en MPS) en 182 de 200 cadenas (91,0%). Estas mediciones son independientes, sobre muestras pequeñas de clips cortos, y no cubren identificación automática de idioma, timestamps, alineamiento forzado ni audio de larga duración.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el payload de 1,66 GB permite inferencia con holgura en equipos Apple Silicon con 16 GiB o más de memoria unificada.
- GPU recomendadas: Apple M1 Max (medido), M2/M3/M4 y variantes Pro/Max/Ultra; no está pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo Apple: sí, en cualquier chip de la familia M con al menos 16 GiB de memoria unificada.
- Opciones de despliegue: MLX 0.32.5 con mlx-audio (commit `41fef3e` o posterior, probado con 0.6.10) en Python; port Swift MLX del autor para apps nativas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 296,4 ms y p95 de 543,7 ms en Python sobre M1 Max; p50 de 190,3 ms y p95 de 309,6 ms en el port Swift. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER global (muestra del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete 4-bit | 2,15B | no disponible | 3,63 | Apache 2.0 | MLX (Apple Silicon) |
| Cohere Transcribe 2 BF16 | 2,15B | no disponible | 3,58 | Apache 2.0 | MLX, Transformers |
| Qwen3-ASR 1.7B 4-bit | 1,7B | no disponible | 4,97 | no disponible | MLX |

La comparación se limita a los datos publicados por el autor; no hay cifras de MMLU, HumanEval ni GSM8K porque el modelo no es de propósito general. Cohere Transcribe 2 BF16 ofrece una precisión ligeramente superior (3,58 frente a 3,63 de CER global) a cambio de un mayor peso y una latencia menor en Python (202 ms frente a 296 ms), aunque el port Swift de este paquete mejora la latencia del BF16 en Python.

## Limitaciones y advertencias

- La evaluación se realizó sobre 832 utterances cortas de cuatro idiomas; no hay datos sobre audio largo, ruido, acentos o los otros diez idiomas declarados.
- No se midieron identificación automática de idioma, timestamps, alineamiento forzado ni rendimiento en long-form, por lo que su comportamiento en esos escenarios es desconocido.
- La cuantización de 4 bits introduce una degradación pequeña pero medible (CER global 3,63 frente a 3,58 del BF16).
- Riesgo de alucinación en pasajes con silencio, ruido o habla solapada, habitual en modelos ASR; no hay evaluación específica publicada.
- Solo funciona en Apple Silicon mediante MLX; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- El paquete es una distribución independiente no afiliada a Cohere; la licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base original.
- El índice de shards BF16 se omitió del paquete cuantizado, lo que puede afectar a herramientas que esperen esa estructura.
- La fecha de creación indicada (diciembre de 2026) y las referencias a versiones futuras de MLX y mlx-audio deben tratarse con cautela; verifique la compatibilidad real de las versiones antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/orangepark/cohere-transcribe-2.0-mlx-4bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversión BF16 de mlx-community: https://huggingface.co/mlx-community/cohere-transcribe-2.0-bf16
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Commit de mlx-audio usado: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
- Port Swift MLX: https://github.com/Blaizzy/mlx-audio-swift/tree/main/Sources/MLXAudioSTT/Models/CohereTranscribe
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Informe técnico de Cohere: https://cohere.com/research/papers/cohere-trans
