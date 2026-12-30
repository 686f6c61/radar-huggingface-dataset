# tahmaz/TahmazASR

## Resumen

TahmazASR es un modelo de reconocimiento automático del habla (ASR) para azerbaiyano (`azj`) desarrollado por el usuario tahmaz, construido sobre la arquitectura `SeamlessM4Tv2ForSpeechToText` de Meta. El modelo parte de un encoder de voz podado a 12 capas y ha sido ajustado de extremo a extremo sobre 10 000 pares de audio y transcripción validados.

Con 1 211 678 784 parámetros y un tamaño de repositorio de 2,5 GB, el objetivo declarado es reducir el coste computacional del encoder manteniendo una precisión aceptable para una lengua con pocos recursos como el azerbaiyano. Tras el fine-tuning, el autor reporta un WER del 26-28 % y un CER de aproximadamente el 11 %, con un factor de tiempo real (RTF) de 0,07 sobre CUDA, lo que supone una inferencia aproximadamente 1,5 veces más rápida que la variante sin podar según el propio autor.

El modelo es relevante porque cubre un idioma escasamente servido por los sistemas ASR comerciales (el azerbaiyano del norte, `azj`) y lo hace con pesos abiertos en formato safetensors, aunque la licencia figura como "other" y requiere revisión antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SeamlessM4Tv2 (encoder de voz podado a 12 capas + decoder de texto) |
| Parametros totales | 1 211 678 784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | azerbaiyano (`azj`) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la clase `SeamlessM4Tv2ForSpeechToText`, una arquitectura encoder-decoder de tipo transformer diseñada para conversión de voz a texto. La innovación principal es la poda del encoder de voz a 12 capas, lo que reduce el coste de codificación respecto al encoder original de SeamlessM4T v2. El pipeline declarado en el Hub es `automatic-speech-recognition`.

El entrenamiento consistió en un fine-tuning de extremo a extremo sobre 10 000 pares validados de audio y transcripción en azerbaiyano. No se especifican en la información disponible el número total de tokens de audio, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla el esquema de poda (criterio de selección de capas, necesidad de destilación posterior). El autor afirma que la combinación de poda y fine-tuning mejora la velocidad de inferencia en torno a 1,5 veces con RTF de 0,07 en CUDA.

## Capacidades

- Transcripción de voz a texto en azerbaiyano (`azj`) con salida de texto plano.
- Reconocimiento de habla con encoder reducido, orientado a inferencia rápida.
- Manejo de audio de duración variable sujeta a la arquitectura SeamlessM4Tv2 (límite exacto no disponible).
- No se documentan capacidades de traducción, visión, audio generation, tool calling ni modo de razonamiento.
- Multilingüismo: solo azerbaiyano según los metadatos del Hub; no se documenta soporte para otras lenguas turquicas.

## Casos de uso

- Transcripción de reuniones y notas de voz internas en equipos azerbaiyanos: el modelo convierte grabaciones en texto en local sin enviar datos a servicios en la nube, con un RTF de 0,07 que permite transcribir aproximadamente 14 minutos de audio por minuto de GPU.
- Subtitulado de vídeo en azerbaiyano: se puede integrar en un pipeline con detección de actividad vocal y segmentación, usando el modelo para transcribir cada tramo y posteriormente alinear los subtítulos.
- Sistemas de atención al cliente con base de conocimiento: al transcribir las llamadas a texto, se pueden indexar las conversaciones para búsqueda posterior o análisis de calidad.
- Archivado y búsqueda de contenido audiovisual en azerbaiyano: transcribir una biblioteca de grabaciones y almacenar el texto en un índice de búsqueda (Elasticsearch, Meilisearch) para recuperación por palabras clave.
- Evaluación de calidad de locución y doblaje: el CER de ~11 % sobre el conjunto de validación permite usar el modelo como primera pasada de revisión automática de guiones frente a la transcripción real.
- Prototipado de asistentes de voz en azerbaiyano: el modelo actúa como primera etapa ASR de un pipeline de reconocimiento de intenciones o integración con un LLM de texto.

## Benchmarks y rendimiento

| Modelo | Dispositivo | Carga (s) | ENC (s) | DEC (s) | Total (s) | RTF | WER (%) | CER (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TahmazASR | CUDA | 0,80 | 0,020 | 0,247 | 0,267 | 0,07 | 28,0 | 11,0 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos ASR en azerbaiyano (Whisper, MMS, SeamlessM4T sin podar), por lo que no es posible tracing una comparativa numérica fiable. El autor afirma una mejora de ~1,5x en velocidad respecto a la variante sin podar, pero no aporta la tabla comparativa correspondiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 4,8 GB solo de pesos (1,21 B × 4 bytes), más overhead de activaciones. En fp16/bf16 se reduce a unos 2,4 GB, y en cuantización de 8 bits a aproximadamente 1,2 GB (los ficheros GGUF o cuantizados para este modelo no están disponibles en la información proporcionada).
- GPU recomendadas: cualquier GPU CUDA con al menos 6-8 GB de VRAM para fp16, como RTX 3060, RTX 4060, RTX 4070 o superiores. Para cargas concurrentes con mayor throughput, A10, L4, A100 o H100.
- GPU de consumo: cabe en GPUs de consumo con 8 GB o más en fp16 usando vLLM o transformers; en cuantización de 8 bits cabría en GPUs de 6 GB.
- Opciones de despliegue: el modelo se ha validado con la librería `transformers` de Hugging Face (clase `SeamlessM4Tv2ForSpeechToText`). No hay evidencia publicada de soporte en llama.cpp, Ollama o TGI. vLLM no incluye actualmente arquitecturas SeamlessM4T de forma estable en todas las versiones, por lo que hay que comprobar el soporte en la versión concreta.
- Latencia y throughput: el autor reporta RTF 0,07 en CUDA, con 0,267 s totales para el clip evaluado (load 0,80 s, encode 0,020 s, decode 0,247 s). Esto implica que un minuto de audio tarda ~4,2 s en GPU, y una hora de audio se transcribe en unos 4 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad | Rendimiento en azerbaiyano |
|---|---:|---|---|---|---|
| TahmazASR | 1,21 B | azj | other | Hugging Face (34 descargas) | WER 28 %, CER 11 % (autor) |
| SeamlessM4T v2 (base sin podar) | ~2,3 B (SeamlessM4T v2 large) | ~100 | CC-BY-NC-4.0 | Hugging Face (Meta) | no disponible en la información proporcionada |
| Whisper large-v3 | 1,55 B | 99 | MIT | Hugging Face (OpenAI) | no disponible en la información proporcionada |
| MMS (Meta) | 300 M - 1 B | 1100+ | CC-BY-NC | Hugging Face (Meta) | no disponible en la información proporcionada |

No se dispone de resultados numéricos de modelos comparables en el benchmark concreto empleado por el autor, por lo que la comparativa se limita a dimensiones de parámetros, cobertura idiomática y licencia.

## Limitaciones y advertencias

- Calidad: WER del 26-28 % sobre el conjunto de validación del autor. Es un rendimiento limitado para la mayoría de aplicaciones en producción y conviene validar con datos propios.
- Sesgos y dominio: los 10 000 pares de entrenamiento no se describen en la información disponible; es probable que el modelo esté sesgado hacia el dominio del dataset, la duración de los clips y los acentos presentes en él.
- Riesgo de alucinación: los sistemas ASR basados en encoder-decoder pueden producir texto plausible en segmentos con ruido o silencio. No se documenta ningún filtro de confianza ni umbral.
- Idiomas: solo azerbaiyano (`azj`). No se documenta soporte para `azb` (azerbaiyano del sur) ni para otras lenguas turquicas.
- Contexto: no se especifica la duración máxima de audio; probablemente heredada de SeamlessM4T v2, pero no confirmada. Para clips largos será necesario fragmentar.
- Licencia: figura como "other". Hay que revisar la licencia completa en el repo antes de uso comercial, ya que SeamlessM4T v2 de Meta suele estar bajo CC-BY-NC-4.0, lo que restringiría el uso comercial.
- Reproducibilidad: el modelo tiene 34 descargas y 0 likes, sin evidencia de validación independiente. No hay paper asociado ni reporte de terceros.
- Cuantizaciones: no hay versiones GGUF, GPTQ o AWQ publicadas; las cuantizaciones habría que generarlas manualmente y validar el impacto en WER.

## Enlaces

- Hugging Face: https://huggingface.co/tahmaz/TahmazASR
- Repositorio base SeamlessM4T v2 (Meta): https://huggingface.co/facebook/seamless-m4t-v2-large
- Paper SeamlessM4T v2: https://arxiv.org/abs/2312.05187
