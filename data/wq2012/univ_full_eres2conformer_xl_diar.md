# wq2012/univ_full_eres2conformer_xl_diar

## Resumen
`univ_full_eres2conformer_xl_diar` es un modelo de extraccion de embeddings de locutor (verificacion e identificacion de hablante) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion integral en JAX/Flax de los algoritmos clasicos de reconocimiento de locutor (GE2E, Dr-Vectors, ATP y PFAS) basada unicamente en los articulos publicados. El modelo emplea un backbone ERes2Conformer en configuracion `xl`, una cabeza de pooling atencional temporal con concatenacion (`catp`) y un objetivo de entrenamiento Sub-Center ArcFace (K=3, escala 32, margen 0.32), produciendo vectores de representacion de 256 dimensiones comparables mediante similitud coseno.

El checkpoint tiene 64.376.300 parametros de inferencia (codificador y cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento) y se entreno sobre 24.110 locutores y 2.481.542 enunciados limpios procedentes de siete corpus (VoxCeleb1/2, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome), con aumento de datos MUSAN/RIR y perturbacion de velocidad. La relevancia de este modelo radica en su caracter abierto y reproducible: pesos en SafeTensors, Flax Msgpack y exportaciones TFLite, licencia Apache 2.0, y un presupuesto de entrenamiento documentado (162.000 pasos, batch 512, semilla 42) con trazas de reproduccion publicadas.

La model card lo marca como checkpoint "legacy/baseline" archivado en la coleccion FlaxSpeaker Ablation Zoo para comparaciones de linea base y compatibilidad con trabajos posteriores. Para despliegues nuevos en produccion, el autor recomienda las variantes adaptadas o diarizacion specificas de la coleccion principal, como `univ_full_eres2conformer_xl_diar_adapt`, `univ_full_eres2conformer_xl_vox2_diar` o `univ_full_eres2conformer_base_diar`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer `xl` (encoder de audio) con pooling temporal `catp` y cabeza de scoring coseno |
| Parametros totales | 64.376.300 (inferencia: encoder + scoring head; el total de pesos del Hub indica 64.485.852) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio variable por tramos; entrenamiento con recortes de 80 a 220 frames) |
| Tipos de cuantizacion | no disponible explicitamente; existen exportaciones FP32 e INT8 en TFLite (`model_fp32.tflite`, `model_int8.tflite`) |
| Idiomas soportados | no disponible (identificacion de locutor, no de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite FP32/INT8 (`jax2tf`, solo encoder) |

Datos adicionales: dimension del embedding de salida 256; frontend de audio de 80 bandas log-mel naturales a 16.000 Hz con VAD basado en energia por frame y CMVN, implementado en `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face). Tamano del repositorio: 0.8 GB.

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de extraccion de caracteristicas basada en ERes2Conformer (`xl`), un codificador conformer de segunda generacion para reconocimiento de locutor. Sobre la representacion del codificador se aplica un pooling atencional temporal (`catp`, inspirado en el mecanismo ATP publicado para identificacion de idioma en streaming) y se proyecta a un embedding de 256 dimensiones. El entrenamiento usa un objetivo Sub-Center ArcFace con K=3 subcentros, escala 32 y margen 0.32, una variante del ArcFace con subcentros que reduce la varianza intraclase. El scoring de verificacion se realiza por similitud coseno entre embeddings.

El entrenamiento se realizo durante 162.000 pasos con batch de 512 enunciados (aproximadamente 32,19 epocas), con un calentamiento de 3.000 pasos y semilla 42, sobre un conjunto de 24.110 locutores y 2.481.542 enunciados limpios de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome (turnos conversacionales sustraidos de solapamiento), con aumento de datos MUSAN, RIR y perturbacion de velocidad en tres vias, y sin solapamiento de locutores con los conjuntos de evaluacion reservados. El checkpoint se entreno con recortes de longitud variable `U(80, 220)` frames y mascara de validez exacta. Los experimentos de la model card indican que la perdida del paso 0 del checkpoint archivado (12,4283) coincide con la ejecucion en `U(80, 220)` (12,4294, diferencia del orden de 0,001) mientras que una ejecucion con recortes fijos de 220 frames se aleja mas de 5 veces, lo que valida la reproducibilidad del pipeline. La desviacion tipica entre semillas 0-2 de EER agrupada de 1 enunciado es de 0,08-0,41 % absoluto, y la mitad de la anchura del intervalo de confianza bootstrap del 95 % con 8.000 pruebas es de aproximadamente 0,8 %.

## Capacidades
- Extraccion de embeddings de locutor de 256 dimensiones a partir de audio de 16 kHz.
- Verificacion de locutor (mismo/distinto hablante) mediante similitud coseno entre embeddings.
- Identificacion de locutor (comparacion contra un registro de embeddings precalculados).
- Uso en tareas de diarizacion de hablantes (el nombre del checkpoint incluye el sufijo `_diar`) y en pooling temporal atencional para audio de formato variable.
- Manejo de audio con perturbaciones de canal y ruido, dado el uso de MUSAN y RIR en entrenamiento.
- Deteccion de voz (VAD) por energia integrada en el frontend de audio.
- Exportacion a TFLite FP32 e INT8 del codificador para despliegue en entornos ligeros/moviles.
- Soporte de ejecucion en JAX/Flax (entorno de entrenamiento) y conversion a SafeTensors para interoperabilidad.
- No incluye capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.

## Casos de uso
- Verificacion de identidad en llamadas: extraer el embedding del audio del usuario y compararlo por coseno contra el embedding de referencia almacenado, con umbral EER calibrado, para autenticacion telefonica o acceso a servicios por voz.
- Diarizacion de reuniones y transcripciones: segmentar audio de AMI, ICSI o CallHome (los mismos dominios de entrenamiento) y clusterizar embeddings de locutor para anotar quien habla en cada tramo, aprovechando que el modelo se entreno con turnos conversacionales sin solapamiento.
- Enrolamiento y busqueda de locutor en archivos de audio: indexar un catalogo de audio (noticias, podcast, llamadas) generando embeddings por segmento y recuperar coincidencias contra una lista de locutores objetivo en tareas de archivo y analisis forense.
- Anti-suplantacion en contact centers: detectar si la voz de una llamada coincide con el locutor esperado o con patrones de voces sinteticas, usando embeddings de referencia para comparacion por lotes.
- Control de acceso fisico o aplicacion de escritorio con modelo ligero: usar las exportaciones TFLite INT8 del codificador para ejecutar la extraccion en dispositivos moviles o embedded con 16 kHz de audio y embeddings de 256 dimensiones.
- Agrupacion de grabaciones no etiquetadas: generar embeddings para cada grabacion de una base de datos de audio y aplicar clustering (por ejemplo, k-means) para separar hablantes sin etiquetas, usando el modelo como extractor agnostico de locutor en multiples idiomas.
- Evaluacion y linea base de investigacion: reutilizar el checkpoint y los `eval_results.json` como referencia reproducible en experimentos de comparacion de arquitecturas de reconocimiento de locutor (ablation), con trazas de reproducibilidad y semillas documentadas.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible, aunque el repositorio incluye `eval_results.json` con metricas multidominio (EER de 1 y 3 enunciados, minDCF, ROC-AUC, intervalos de confianza bootstrap del 95 % y subconjunto de 10 locutores de VoxCeleb1-O). Los valores concretos de esas metricas no aparecen en la model card proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Con 64,4 millones de parametros, el peso en FP32 ronda los 0,26 GB y en FP16 los 0,13 GB, pero el consumo real depende de la longitud del audio de entrada y del formato de ejecucion (JAX, TFLite).
- GPU recomendadas: no disponibles en la model card. El modelo se entreno en TPU con `bfloat16` (segun la model card, la sonda de perdida del paso 0 es CPU `float32` frente a TPU `bfloat16`), por lo que en inferencia se puede usar CPU, GPU consumer o aceleradores.
- Cabe en GPU consumer: si, dado el numero de parametros (64,4 M) y la disponibilidad de exportaciones TFLite FP32/INT8 del codificador; la VRAM exacta no esta especificada.
- Opciones de despliegue: JAX/Flax mediante la libreria `flaxspeaker` (PyPI), SafeTensors, Flax Msgpack, TFLite (`model_fp32.tflite` y `model_int8.tflite`) y, para el encoder, `jax2tf`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no aplica a un modelo de audio de reconocimiento de locutor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto/entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_full_eres2conformer_xl_diar` (este) | 64,4 M (inferencia) | audio 16 kHz, recortes 80-220 frames en entrenamiento | no disponible en la informacion | Apache 2.0 | Hugging Face, GitHub `wq2012/FlaxSpeaker`, PyPI |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (coleccion FlaxSpeaker) |
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (coleccion FlaxSpeaker) |
| `wq2012/univ_full_eres2conformer_base_diar` | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (coleccion FlaxSpeaker) |

La model card indica que el autor recomienda estas variantes para produccion y mantiene este checkpoint como linea base de la Ablation Zoo (55 modelos). No se dispone de resultados numericos de marcadores de otros modelos comparables.

## Limitaciones y advertencias
- El autor declara explicitamente que este checkpoint es "legacy/baseline" archivado en la Ablation Zoo y que para despliegues nuevos en produccion se prefieran las variantes adaptadas o especificas de diarizacion de la coleccion principal.
- No es un producto oficialmente soportado por Google; es una reimplementacion independiente en JAX/Flax a partir de articulos publicados, por lo que el soporte depende del autor del proyecto.
- Los resultados de evaluacion no se detallan en la informacion disponible; la exactitud real de verificacion (EER, minDCF) no puede consultarse sin leer `eval_results.json` del repositorio.
- Riesgo de degradacion en condiciones acusticas alejadas de los dominios de entrenamiento (VoxCeleb, CN-Celeb, LibriSpeech, Fisher, AMI, ICSI, CallHome) o sin perturbaciones MUSAN/RIR.
- El rendimiento se documenta con intervalos de confianza amplios: la desviacion entre semillas es de 0,08-0,41 % absoluto de EER y la mitad de anchura del bootstrap del 95 % es de aproximadamente 0,8 %.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`, log-mel de 80 bandas, VAD por energia, CMVN) y no un `AutoFeatureExtractor` de Hugging Face, lo que requiere usar la libreria `flaxspeaker` o replicar el preprocesado para resultados reproducibles.
- Uso sujeto a la licencia Apache 2.0, sin restricciones comerciales conocidas mas alla de las obligaciones de atribucion y aviso de la licencia.
- Modelo solo de audio de locutor: no realiza transcripcion, generacion de texto ni razonamiento; no debe usarse para tareas distintas de la investigacion de locutor sin reentrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Variable recomendada para produccion: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Articulo GE2E: https://arxiv.org/abs/1710.10467
- Articulo Dr-Vectors: https://arxiv.org/abs/2104.01989
- Articulo ATP: https://arxiv.org/abs/2202.12163
- Articulo PFAS: https://arxiv.org/abs/2203.05642
