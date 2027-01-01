# wq2012/univ_full_eres2conformer_v2_large

## Resumen

`univ_full_eres2conformer_v2_large` es un modelo de extracción de embeddings de locutor (speaker recognition y speaker verification) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos publicados de verificación de locutor (GE2E, Dr-Vectors, ATP y PFAS). El modelo emplea un backbone ERes2Conformer en variante `large`, con pooling temporal `catp`, una cabeza de clasificación entrenada con Sub-Center ArcFace y un puntuador de verificación basado en similitud coseno. Genera representaciones de 256 dimensiones a partir de audio a 16 kHz.

El checkpoint se entrenó con un presupuesto de 162.000 pasos de gradiente (batch de 512, semilla 42, aproximadamente 46,74 épocas) sobre un corpus multi-dominio de 12.193 locutores y 1.708.852 enunciados limpios procedentes de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, ampliado con perturbación de velocidad de tres vías y aumentación MUSAN/RIR. Cuenta con 36.324.302 parámetros de inferencia (codificador y cabeza de puntuación, excluyendo los pesos del clasificador usados solo en entrenamiento) y un tamaño de repositorio de 0,5 GB.

Su relevancia actual es doble: por un lado, ofrece un baseline reproducible y abierto bajo licencia Apache 2.0 con métricas de evaluación multi-dominio publicadas (EER de 1 y 3 enunciados, minDCF, ROC-AUC e intervalos de confianza bootstrap); por otro, el autor lo archiva explícitamente como checkpoint heredado de su Ablation Zoo, destinado a comparaciones de línea base y compatibilidad con código existente, y recomienda modelos insignia más recientes para despliegues de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`large`), backbone Conformer para speaker recognition |
| Parametros totales | 36.402.318 (metadatos del Hub); 36.324.302 parámetros de inferencia (codificador + cabeza de puntuación) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como ventana de contexto lingüístico; ventana fija de 180 tramas (1,8 s) en las exportaciones TFLite del codificador |
| Tipos de cuantizacion | float32 y int8 (exportaciones TFLite del codificador); pesos principales en safetensors y msgpack |
| Idiomas soportados | no disponible (modelo agnóstico al idioma: procesa audio, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite (`model_fp32.tflite`, `model_int8.tflite`) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Pooling temporal | `catp` (attentive temporal pooling, reutilizado de un artículo de identificación de idioma) |
| Objetivo de entrenamiento | Sub-Center ArcFace (Deng et al. 2020; K=3, scale=32, margin=0.32) |
| Puntuador de verificación | Similitud coseno |
| Dimensión de salida del embedding | 256 |
| Frontend de audio | Mel logarítmico natural de 80 dimensiones a 16.000 Hz + VAD por energía a nivel de trama + CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Biblioteca | `flaxspeaker` (JAX/Flax) |
| Pipeline | feature-extraction |
| Datos de entrenamiento | VoxCeleb2-dev + VoxCeleb1-dev + CN-Celeb1/2 + LibriSpeech 960h (12.193 locutores, 1.708.852 enunciados) |

## Arquitectura y entrenamiento

El modelo se basa en un backbone ERes2Conformer `large`, una arquitectura Conformer (convolución + self-attention) orientada a reconocimiento de locutor, sobre la que se aplica un pooling temporal atencional de tipo `catp`. La salida es un embedding de 256 dimensiones que se compara mediante similitud coseno en la tarea de verificación (misma persona / distinta persona). Durante el entrenamiento se añade una cabeza clasificatoria con pérdida Sub-Center ArcFace (K=3 subcentros, escala 32, margen 0,32), que no forma parte de los parámetros de inferencia exportados.

El entrenamiento cubrió 162.000 pasos con warmup de 2.500 pasos, batch de 512 enunciados y semilla 42, sobre 12.193 locutores base y 1.708.852 enunciados limpios procedentes de VoxCeleb1/2, CN-Celeb 1/2 y LibriSpeech 960h, sin solapamiento de locutores con los conjuntos de evaluación retenidos. Los datos se expandieron con perturbación de velocidad de tres vías y aumentación MUSAN/RIR. El checkpoint se entrenó con recortes de longitud variable `U(140, 200)` tramas y máscara de validez exacta; el autor documenta la procedencia de los recortes con huellas de pérdida en el paso 0 (11,7756 archivado frente a 11,7803 con recortes variables y 11,7063 con recortes fijos de 200 tramas en el código actual). La desviación estándar entre semillas del EER agrupado de 1 enunciado es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de aproximadamente 0,8 %. El proyecto es una reimplementación desde cero en JAX/Flax basada únicamente en artículos publicados, sin código ni datos propietarios, y no es un producto oficialmente soportado por Google.

## Capacidades

- Extracción de embeddings de locutor de 256 dimensiones para verificación y reconocimiento de hablante.
- Verificación de locutor (1:1) mediante similitud coseno entre embeddings.
- Reconocimiento e identificación de locutor (1:N) mediante comparación contra una galería de embeddings.
- Evaluación con múltiples enunciados por locutor: los resultados publicados incluyen EER de 1 y 3 enunciados.
- Funcionamiento sobre audio a 16 kHz con frontend Mel de 80 dimensiones, VAD por energía y CMVN integrados.
- Exportación a TFLite (float32 e int8) del codificador para despliegue en entornos con restricciones de memoria o sin JAX.
- Entrenamiento multilingüe y multi-dominio: corpus en inglés y chino (VoxCeleb, CN-Celeb, LibriSpeech).
- No soporta generación de texto, razonamiento, código, visión, tool calling ni agentes; es exclusivamente un modelo de extracción de características de audio.

## Casos de uso

- Verificación biométrica de voz en control de acceso: el modelo genera un embedding de 256 dimensiones por enunciado y se compara por similitud coseno con la plantilla del usuario registrado; su entrenamiento con Sub-Center ArcFace y aumentación MUSAN/RIR lo hace adecuado para condiciones acústicas variables.
- Identificación de hablante en reuniones y transcripciones: permite agrupar segmentos de audio por locutor (diarización simple) comparando embeddings contra una galería, útil como paso previo a la transcripción con etiquetado de participantes.
- Detección de locutor en llamadas y atención al cliente: verificación 1:1 del cliente antes de operar con datos sensibles, con umbral de similitud coseno configurable según la tolerancia a falsos positivos.
- Filtrado y deduplicación de corpus de audio: calcular embeddings de grandes volúmenes de grabaciones para detectar locutores duplicados o solapados entre conjuntos de entrenamiento y evaluación, evitando fugas de datos en pipelines de machine learning.
- Automatización de locución en medios y podcasts: almacenar plantillas de voz de presentadores y verificar automáticamente la identidad del hablante en archivos recibidos antes de su publicación.
- Despliegue en dispositivos con recursos limitados: las exportaciones TFLite en float32 e int8 del codificador, con ventana fija de 180 tramas (1,8 s) y entrada `[1, 180, 80]` a salida `[1, 256]`, permiten ejecutar la extracción de embeddings en móviles o sistemas embebidos sin JAX.
- Línea base para investigación en verificación de locutor: el checkpoint está archivado en el Ablation Zoo precisamente para reproducir comparativas de artículo con métricas documentadas (EER, minDCF, ROC-AUC e intervalos bootstrap).

## Benchmarks y rendimiento

El repositorio incluye un archivo `eval_results.json` con métricas multi-dominio (EER de 1 y 3 enunciados, minDCF, ROC-AUC, intervalos de confianza bootstrap al 95 % y subconjunto de 10 locutores de VoxCeleb1-O). Sin embargo, los valores numéricos concretos no están disponibles en la información proporcionada; la model card solo muestra el inicio de la sección de tablas, truncado antes de las cifras.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 36,3 millones de parámetros de inferencia, el peso en float32 ronda los 145 MB y en int8 unos 36 MB, pero no se han publicado mediciones oficiales de memoria.
- GPU recomendadas: no disponible. El entrenamiento se realizó en TPU con `bfloat16` según la model card, pero no se especifican requisitos de inferencia.
- Cabe en GPU de consumo: no confirmado en la documentación, aunque el tamaño de parámetros (36,3 M) y las exportaciones TFLite int8 sugieren viabilidad en hardware modesto; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: JAX/Flax con la biblioteca `flaxspeaker` (formato nativo `msgpack` y `safetensors`); TFLite para el codificador mediante `jax2tf` (float32 e int8, entrada fija `[1, 180, 80]`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este checkpoint ni de alternativas en la información proporcionada, por lo que no es posible una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_v2_large` | 36,3 M (inferencia) | ventana TFLite fija de 180 tramas (1,8 s) | Apache 2.0 | Hugging Face, GitHub, PyPI | no disponible |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` (recomendado por el autor) | no disponible | no disponible | no disponible | Hugging Face | no disponible |
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` (recomendado por el autor) | no disponible | no disponible | no disponible | Hugging Face | no disponible |
| `wq2012/univ_full_eres2conformer_base_diar` (recomendado por el autor) | no disponible | no disponible | no disponible | Hugging Face | no disponible |

## Limitaciones y advertencias

- Checkpoint heredado: el autor lo archiva como baseline del Ablation Zoo y recomienda para producción los seis modelos insignia de la colección principal de FlaxSpeaker.
- Sesgos conocidos: no documentados en la información disponible; el entrenamiento combina corpus en inglés y chino, por lo que el comportamiento en otras lenguas o acentos no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la verificación puede producir falsos positivos o falsos negativos según el umbral de similitud coseno; el intervalo bootstrap del 95 % tiene una semianchura de ~0,8 %, lo que debe tenerse en cuenta al fijar umbrales.
- Limitación de ventana en TFLite: las exportaciones `model_fp32.tflite` y `model_int8.tflite` cubren solo el codificador y usan una ventana fija sin máscara de 180 tramas (1,8 s); los EER de las tablas principales no provienen de esas exportaciones, sino de la secuencia completa.
- Frontend no estándar: el modelo requiere `flaxspeaker.AudioFrontend` (Mel log de 80 dimensiones a 16 kHz, VAD por energía y CMVN) y no funciona con un `AutoFeatureExtractor` de Hugging Face.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el proyecto no es un producto oficialmente soportado por Google y es una reimplementación independiente de artículos publicados.
- Reproducibilidad: las métricas dependen de la procedencia del recorte de entrenamiento (`U(140, 200)` con máscara de validez exacta); el autor documenta diferencias de pérdida en el paso 0 entre variantes de recorte.
- Datos no disponibles: no se publican idiomas soportados, resultados numéricos de benchmarks en la información proporcionada ni requisitos de hardware de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_v2_large
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Modelo recomendado `univ_full_eres2conformer_xl_diar_adapt`: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Modelo recomendado `univ_full_eres2conformer_xl_vox2_diar`: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Modelo recomendado `univ_full_eres2conformer_base_diar`: https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Artículo GE2E: https://arxiv.org/abs/1710.10467
- Artículo Dr-Vectors: https://arxiv.org/abs/2104.01989
- Artículo ATP: https://arxiv.org/abs/2202.12163
- Artículo PFAS: https://arxiv.org/abs/2203.05642
- Artículo citado en etiquetas (arXiv:2612.45261): no disponible como enlace verificado en la información proporcionada
