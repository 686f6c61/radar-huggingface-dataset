# wq2012/univ_full_ecapa_c1024_arcface

## Resumen

FlaxSpeaker `univ_full_ecapa_c1024_arcface` es un modelo de reconocimiento y verificacion de hablante (speaker verification/recognition) que produce embeddings de voz de 256 dimensiones a partir de audio. Lo desarrolla el usuario wq2012 como parte de la libreria `flaxspeaker`, una reimplementacion desde cero en JAX/Flax de algoritmos publicados de reconocimiento de hablante (GE2E, Dr-Vectors, ATP, PFAS). La tarea principal es *feature extraction*: convertir una locucion en un vector de embedding util para comparar identidades con similitud coseno.

Su arquitectura es un backbone `ecapa_tdnn` de tamano `large` con pooling temporal atencional (`asp`), funcion de perdida ArcFace y un cabezal de scoring por similitud coseno. En inferencia (encoder + cabezal de scoring) tiene 14.856.832 parametros activos, con la salida en 256 dimensiones. El checkpoint completo del repositorio ocupa 1,2 GB y los pesos totales reportados por el Hub son 14.886.272 parametros.

Se entreno con el corpus universal completo: VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con 12.193 hablantes, 464.557 locuciones limpias y aumento con MUSAN/RIR y perturbacion de velocidad. Es relevante porque sirve de baseline archivable y reproducible en el *Ablation Zoo* de FlaxSpeaker, con detalle inusual de presupuesto de entrenamiento, semillas y huellas de perdida inicial para verificar reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante `large`), pooling temporal `asp`, cabezal de scroring coseno |
| Parametros totales | 14.886.272 (pesos reportados por el Hub) / 14.856.832 en inferencia (encoder + cabezal de scoring) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible como contexto textual. Inferencia JAX con mascara completa y hasta 3000 frames (30 s); exportaciones TFLite con ventana fija de 180 frames (1,8 s) |
| Tipos de cuantizacion | Conjunto completo: `model_fp32.tflite`, `model_int8.tflite`, `model.safetensors`, `flax_model.msgpack` |
| Idiomas soportados | No disponible; depende del dataset (voz inglesa y china) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, Flax Msgpack y TFLite (`fp32` / `int8`) |
| Dimension de salida | 256 |
| Frontend de audio | Mel log natural de 80 dimensiones a 16000 Hz + VAD por energia por frame + CMVN (`flaxspeaker.AudioFrontend`) |
| Piepline | `feature-extraction` |
| Libreria | `flaxspeaker` |
| Entrenamiento | VoxCeleb2-dev + VoxCeleb1-dev + CN-Celeb1/2 + LibriSpeech 960h; 81.000 pasos, batch 512, ~85,97 epocas, semilla 42 |

## Arquitectura y entrenamiento

El modelo usa un backbone ECAPA-TDNN de tamano `large` con pooling temporal atencional (`asp`) y una funcion de perdida ArcFace para el entrenamiento de embeddings, con verificacion por similitud coseno. El frontend de audio es propio de `flaxspeaker`: 80 dimensiones de mel log natural a 16 kHz, VAD a nivel de frame basado en energia y normalizacion CMVN. No es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo sobre el corpus universal completo con 12.193 hablantes, 464.557 locuciones limpias, sin solapamiento de hablantes con los conjuntos de evaluacion retenidos, y con aumento mediante MUSAN/RIR y perturbacion de velocidad en tres vias. Se ejecutaron 81.000 pasos de gradiente con batch de 512 y semilla 42. Los recortes de entrenamiento fueron variables en el rango U(140, 200) frames con mascara de validez exacta. La model card documenta una huella de perdida en el paso 0 (12,4876 archivado frente a 12,4881 con la configuracion actual) para verificar la reproducion del checkpoint.

## Capacidades

- Extraccion de embeddings de voz de 256 dimensiones para verificacion de identidad.
- Reconocimiento y agrupacion de hablantes (speaker recognition / clustering) usando similitud coseno.
- Segmentacion temporal con pooling atencional; puede procesar hasta 30 s (3000 frames) con mascara completa en JAX.
- Funciona como *feature extractor* dentro de pipelines de audiospeaker.
- Exportaciones TFLite `fp32` e `int8` del encoder para despliegue en dispositivos limitados, con ventana fija de 180 frames.
- Soporte de inferencia en JAX/Flax y conversion via `jax2tf`.
- No tiene capacidades de generacion de texto, razonamiento textual ni vision.

## Casos de uso

- Verificacion de identidad por voz: registrando un audio de referencia, el modelo genera un embedding de 256 dimensiones que se compara con el embedding del audio candidato mediante similitud coseno; el umbral se fija con las metricas EER y minDCF del archivo `eval_results.json`.
- Control de acceso en aplicaciones de telefono o voz: el encoder procesa segmentos cortos (ventana de 1,8 s en TFLite `int8`) y compara el embedding contra la plantilla del usuario, con tolerancia de similitud configurable.
- Diarizacion y clustering de hablantes: extraer embeddings por segmento y agruparlos por similitud coseno para identificar cuantos hablantes participan en una grabacion de reuniones o llamadas.
- Autenticacion en llamadas bancarias o de soporte: combinando el score coseno con un umbral ajustado al minDCF del dominio, permite confirmar la identidad del interlocutor antes de dar acceso a informacion sensible.
- Pipeline de anonimizacion o indexacion de audios: indexar locales de conferencias o archivos de archivo con el embedding para buscar por voz similar y desduplicar grabaciones.
- Baseline reproducible para investigacion en reconocimiento de hablante: el checkpoint sirve de comparacion en el Ablation Zoo y permite evaluar cambios de arquitectura o datos con la misma configuracion de perdida ArcFace y scoring coseno.
- Integracion en sistemas de atencion al cliente automatica: identificar al cliente por voz en la entrada del bucle y usar el embedding para verificacion en llamadas repetidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. La model card referencia metricas de EER (1-utt y 3-utt), minDCF y ROC-AUC con intervalos bootstrap del 95 % y el subconjunto VoxCeleb1-O de 10 hablantes, pero los valores concretos no se incluyen en los datos disponibles. Tampoco hay valores de latencia o throughput.

## Requisitos de hardware

- Con 14,86 M de parametros en fp32 (unos 59 MB de pesos efectivos), la VRAM minima de inferencia es reducida; la informacion disponible no especifica un valor exacto.
- Encaja en cualquier GPU de consumo, desde GTX/RTX de gama media, y tambien en CPU.
- Opciones de despliegue documentadas: JAX/Flax nativo, exportaciones TFLite (`fp32` e `int8`) para movil o dispositivos embebidos via `jax2tf`, y pesos safetensors compatibles con frameworks que carguen ese formato.
- No se reportan datos concretos de latencia ni throughput; las exportaciones TFLite tienen entrada fija de `[1, 180, 80]` -> `[1, 256]` (1,8 s).
- Para inferencia de secuencias largas (hasta 30 s) se recomienda JAX con mascara completa; las variantes TFLite usan recorte central.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas en la informacion proporcionada para establecer una comparativa cuantitativa. Como referencia cualitativa, los modelos recomendados por el propio autores en la Coleccion FlaxSpeaker (`univ_full_eres2conformer_xl_diar_adapt`, `univ_full_eres2conformer_xl_vox2_diar`, `univ_full_eres2conformer_base_diar`) estan pensados para despliegues nuevos, mientras que este checkpoint queda archivado como baseline. Para comparar con otros modelos de speaker verification (por ejemplo ECAPA-TDNN de SpeechBrain o x-vectors) harian falta sus datos especificos, que no constan aqui.

## Limitaciones y advertencias

- Es un checkpoint legacy/baseline archivado en el Ablation Zoo; el autor recomienda usar los 6 modelos flagship para nuevos despliegues.
- Los resultados se basan en VoxCeleb y CN-Celeb (voz en ingles y chino); el rendimiento fuera de esos dominios e idiomas no esta documentado.
- La varianza entre semillas en EER es de 0,08-0,41 % absoluto, mientras que el intervalo de confianza bootstrap al 95 % con 8000 pruebas es de ~0,8 %: diferencias pequeñas en EER pueden no ser significativas.
- Las exportaciones TFLite tienen una ventana fija de 180 frames sin mascara; no estan recomendadas para audios largos o con silencios no recortados.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`) y no un `AutoFeatureExtractor` de Hugging Face, por lo que no se puede cargar directamente con la pipeline estandar de transformers.
- No es un producto oficialmente soportado por Google; es una reimplementacion independiente.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion.
- Riesgo de alucinacion en sentido tradicional no aplica (no genera texto), pero si hay que vigilar falsos positivos/negativos en verificacion segun el umbral elegido.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/wq2012/univ_full_ecapa_c1024_arcface)
- [Coleccion FlaxSpeaker Ablation Zoo](https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo)
- [Coleccion principal FlaxSpeaker](https://huggingface.co/collections/wq2012/flaxspeaker)
- [Repositorio GitHub FlaxSpeaker](https://github.com/wq2012/FlaxSpeaker)
- [Paquete PyPI flaxspeaker](https://pypi.org/project/flaxspeaker/)
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
