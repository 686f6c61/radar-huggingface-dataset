# wq2012/univ_full_eres2conformer_large

## Resumen

`univ_full_eres2conformer_large` es un extractor de embeddings de locutor (speaker embeddings) desarrollado por el autor `wq2012` dentro del proyecto FlaxSpeaker. No es un modelo de lenguaje generativo, sino un sistema de verificacion e identificacion de locutor que transforma una utterance de audio en un vector de 256 dimensiones, sobre el cual se calcula similitud coseno para decidir si dos grabaciones pertenecen al mismo hablante. Se distribuye como checkpoint de la libreria `flaxspeaker`, implementada desde cero en JAX/Flax a partir de articulos publicados.

La arquitectura combina un backbone ERes2Conformer en configuracion `large` con un pooling temporal atencional (`catp`) y un objetivo de entrenamiento Sub-Center ArcFace (K=3, escala 32, margen 0.3). El modelo es "universal" en el sentido de que se entrena sobre un pool multi-corpus (VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h), lo que le permite generalizar entre dominios de audio distintos: entrevistas web, videos de YouTube, mandarin y lectura en ingles.

El checkpoint tiene 31.834.352 parametros de inferencia (31.906.992 en el fichero safetensors, incluyendo pesos auxiliares) y un tamano de repositorio de 0.4 GB. Es relevante para quien necesite un sistema de diarizacion o verificacion de locutor reproducible en JAX, con exportaciones TFLite para despliegue en dispositivo, y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`large`) con pooling temporal atencional `catp` |
| Parametros totales | 31.906.992 (safetensors); 31.834.352 de inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de inferencia hasta 3000 frames (30 s) en JAX; exportaciones TFLite con ventana fija de 180 frames (1.8 s) |
| Tipos de cuantizacion | FP32 y INT8 (exportaciones TFLite); pesos en safetensors y msgpack sin cuantizar |
| Idiomas soportados | no disponible como lista cerrada; entrenado con corpus en ingles (VoxCeleb, LibriSpeech) y mandarin (CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, flax_model.msgpack, TFLite (FP32 e INT8) |

## Arquitectura y entrenamiento

El backbone es un ERes2Conformer de tamano `large`, una variante de Conformer orientada a reconocimiento de locutor que combina bloques convolucionales y de auto-atencion. Sobre la salida del encoder se aplica un pooling temporal atencional (`catp`) que agrega la secuencia en un unico vector de 256 dimensiones. El objetivo de entrenamiento es Sub-Center ArcFace con K=3 subcentros por clase, escala 32 y margen 0.3, siguiendo el trabajo de Deng et al. (2020). La verificacion se realiza por similitud coseno entre embeddings.

El frontend de audio es propio de `flaxspeaker` y no es un `AutoFeatureExtractor` de Hugging Face: calcula 80 dimensiones de Mel en escala logaritmica natural a 16 kHz, aplica VAD a nivel de frame basado en energia y normalizacion CMVN. El entrenamiento se realizo durante 93.000 pasos con batch de 512 utterances (aproximadamente 46,87 epocas), semilla 42, sobre 12.193 locutores y 972.254 utterances limpias extraidas de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con aumento de datos mediante perturbacion de velocidad en tres vias, MUSAN y RIR. Los crops de entrenamiento son de longitud variable U(140, 200) frames con mascara de validez exacta, y el autor documenta la reproducibilidad del paso 0 con una huella de perdida de 11.7771 archivada frente a 11.781 en la reproduccion actual (coincidencia `variable_approx`). No se menciona RLHF ni DPO, ya que no es un modelo generativo.

## Capacidades

- Extraccion de embeddings de locutor de 256 dimensiones a partir de audio.
- Verificacion de locutor (1:1) mediante similitud coseno.
- Identificacion de locutor (1:N) por comparacion contra una galeria de embeddings.
- Agregacion multi-utterance (3-utt) para mejorar la robustez de la verificacion.
- Procesamiento de audio de hasta 30 s (3000 frames) con mascara de validez en inferencia JAX.
- Exportacion a TFLite FP32 e INT8 para inferencia en dispositivo con ventana fija de 1,8 s.
- Soporte multi-dominio: entrenado sobre audio web, video y lectura en ingles y mandarin.
- No soporta tool calling, agentes, generacion de texto ni vision: es un modelo puramente de representacion de audio.

## Casos de uso

- Verificacion biométrica por voz: el modelo genera un embedding de 256 dimensiones por utterance y se compara contra el embedding de enrolamiento del usuario mediante coseno; la ventana de hasta 30 s permite usar frases de contrasena largas y reducir falsos positivos.
- Diarizacion de reuniones: extrayendo embeddings por segmento y agrupandolos con clustering (por ejemplo, k-means o agglomerative), se pueden separar los turnos de habla de una reunion grabada, aprovechando que el modelo esta entrenado sobre dominios diversos (VoxCeleb, CN-Celeb).
- Control de acceso en dispositivos empotrados: las exportaciones TFLite INT8 con ventana fija de 1,8 s y 31,8 M de parametros permiten ejecutar la verificacion en un telefono o un SoC sin GPU, con una EER de 2,41% en VoxCeleb1-O con crop central de 180 frames.
- Autenticacion en call centers: verificacion de que el cliente que llama es quien dice ser, comparando su voz contra un embedding almacenado, con la ventaja de que el modelo no requiere transcripcion ni ASR y funciona sobre audio en crudo.
- Indexado y busqueda de archivos de audio: generacion de embeddings para catalogos de podcasts o archivos de video, permitiendo busquedas del tipo "encuentra todas las intervenciones de este locutor" mediante similitud coseno sobre la galeria.
- Deteccion de suplantacion en conjuntos de datos: comparar la distribucion de embeddings de un nuevo corpus contra el modelo para detectar locutores duplicados o inconsistencias de etiquetado antes de entrenar otros sistemas.
- Preprocesado para pipelines de ASR multi-locutor: asignar embeddings a cada segmento para enrutar el audio a modelos especificos por hablante o para mantener coherencia en la transcripcion de reuniones.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren a EER de verificacion de locutor. La tabla siguiente recoge los valores citados; no se dispone de MMLU, HumanEval ni GSM8K por no ser un modelo de lenguaje.

| Metrica | Valor | Condiciones |
|---|---|---|
| EER 1-utt (VoxCeleb1-O) | 0.84% | Inferencia JAX completa con mascara, hasta 3000 frames |
| EER 1-utt TFLite FP32 | 2.38% | VoxCeleb1-O oficial, 37.611 trials, crop central de 180 frames |
| EER 1-utt TFLite INT8 | 2.41% | VoxCeleb1-O oficial, 37.611 trials, crop central de 180 frames |
| Fidelidad coseno FP32 vs INT8 | 0.999707 (media) | Sobre entradas de 180 frames |
| Desviacion entre semillas (EER 1-utt agrupada) | 0.08-0.41% absoluto | Semillas 0-2, presupuesto `S_safe` |
| Intervalo de confianza bootstrap 95% | ~0.8% de semi-anchura | 8.000 trials |

La model card indica que `eval_results.json` contiene las metricas multi-dominio completas (EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos bootstrap y subconjunto de 10 locutores de VoxCeleb1-O), pero no se han transcrito en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el encoder de 31,8 M de parametros; en la practica, el cuello de botella es el audio y no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, RTX 4090 o RTX 3090 quedan sobredimensionadas para una sola utterance, pero utiles para procesar lotes grandes.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para una sola utterance.
- Opciones de despliegue: `flaxspeaker` (JAX/Flax) como via principal, TFLite (FP32/INT8) para dispositivo, y exportacion a otros runtimes a partir de los pesos safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explicita; la model card solo reporta fidelidad coseno y EER, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | EER VoxCeleb1-O | Licencia | Formato |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_large` | 31,8 M (inferencia) | hasta 30 s (JAX); 1,8 s (TFLite) | 0,84% (JAX) / 2,38% (TFLite FP32) | Apache 2.0 | safetensors, msgpack, TFLite |
| ECAPA-TDNN (referencia habitual en la literatura) | ~20 M tipico | variable | no disponible en la informacion | variable segun checkpoint | varía |
| WavLM-based speaker models (p. ej. WavLM Large fine-tuned) | ~300 M | variable | no disponible en la informacion | variable segun checkpoint | varía |
| X-vector / TDNN clasico | ~5 M | variable | no disponible en la informacion | variable segun checkpoint | varía |

No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada; la comparativa se limita a tamano, licencia y formato. El modelo aqui descrito destaca por su licencia Apache 2.0 y por ofrecer exportaciones TFLite, algo menos comun en los checkpoints de la literatura.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementacion independiente en JAX/Flax a partir de articulos publicados.
- El frontend de audio es propio de `flaxspeaker` y no es un `AutoFeatureExtractor` de Hugging Face; los pipelines estandar de `transformers` no funcionan directamente.
- Las exportaciones TFLite usan una ventana fija de 180 frames (1,8 s) y crop central; la EER sube de 0,84% a 2,38% (FP32) y 2,41% (INT8) respecto a la inferencia JAX completa, por lo que no son equivalentes en precision.
- La cuantizacion INT8 introduce una degradacion pequena pero medible (fidelidad coseno media de 0,999707 frente a FP32).
- El modelo esta entrenado sobre corpus en ingles y mandarin; el rendimiento en otros idiomas no esta documentado y podria degradarse.
- Riesgo de sesgo por composicion del corpus: VoxCeleb y CN-Celeb sobrerrepresentan ciertos acentos, edades y generos; no se han publicado analisis de equidad.
- No se han publicado resultados de minDCF ni ROC-AUC en la informacion disponible, solo EER y las metricas agregadas en `eval_results.json`.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo sobre el dominio objetivo antes de desplegarlo en produccion.
- El modelo no genera texto ni razona: cualquier caso de uso que requiera comprension semantica del audio necesita un ASR o un modelo de lenguaje adicional.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_large
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS (Parameter-Free Attentive Scoring): https://arxiv.org/abs/2203.05642
