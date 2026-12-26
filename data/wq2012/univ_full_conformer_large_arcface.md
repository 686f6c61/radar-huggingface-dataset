# wq2012/univ_full_conformer_large_arcface

## Resumen
`univ_full_conformer_large_arcface` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion en JAX/Flax, hecha desde cero a partir de papers publicos, de algoritmos de reconocimiento de hablante (GE2E, Dr-Vectors, ATP y PFAS). No es un producto soportado oficialmente por Google.

El modelo emplea un backbone Conformer de tamano "large", pooling temporal atentivo (ATP) y un objetivo de entrenamiento ArcFace, y produce vectores de 256 dimensiones comparables por similitud coseno. Con aproximadamente 22 millones de parametros de inferencia (22.005.636 en el encoder y cabeza de scoring, segun la model card), resuelve tareas de verificacion e identificacion de hablante a partir de audio a 16 kHz.

Su relevancia actual radica en que es un checkpoint "universal" entrenado sobre un corpus abierto multi-dominio (VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h), con 12.193 hablantes y 464.557 utterances limpias mas aumentacion (MUSAN/RIR/perturbacion de velocidad), sin solapamiento de hablantes con los conjuntos de evaluacion. Ademas, el repositorio distribuye exportaciones TFLite (FP32 e INT8) del encoder y un calibrador de scores incluido, lo que facilita el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (backbone `conformer`, variante `large`) con pooling temporal atentivo (`ATP`) |
| Parametros totales | 22.005.636 (encoder + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento). Metadatos del Hub: 22.007.684 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto textual; la inferencia JAX enmascarada admite hasta 3000 frames (30 s). Las exportaciones TFLite usan una ventana fija sin mascara de 180 frames (1,8 s) |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones TFLite del encoder); pesos en SafeTensors y Msgpack (precisión nativa bfloat16 en TPU segun la card) |
| Idiomas soportados | No disponible (el modelo opera sobre audio; los corpus de entrenamiento incluyen ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors`, `flax_model.msgpack`, `model_fp32.tflite`, `model_int8.tflite` |

## Arquitectura y entrenamiento
El modelo es un Conformer de tamano large que procesa un frontend de audio de 80 dimensiones Mel logaritmicas naturales a 16 kHz, con VAD a nivel de frame y CMVN (implementado en `flaxspeaker.AudioFrontend`, no como un `AutoFeatureExtractor` de Hugging Face). El pooling temporal es ATP (Attentive Temporal Pooling, adaptado de un paper de identificacion de idioma) y el entrenamiento usa ArcFace como objetivo de clasificacion, con similitud coseno como scorer de verificacion. La salida es un embedding de 256 dimensiones.

El entrenamiento se realizo durante 81.000 pasos de gradiente con batch size 512 y warmup de 3.000 pasos (seed 42), aproximadamente 85,97 epocas sobre 12.193 hablantes base y 464.557 utterances limpias, expandidas con perturbacion de velocidad de 3 vias y aumentacion MUSAN/RIR. Los datos provienen de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, sin solapamiento de hablantes con los conjuntos de evaluacion. El entrenamiento utilizo crops de longitud variable U(140, 200) frames con mascara de validez exacta. La model card documenta la reproducibilidad del checkpoint mediante fingerprints de perdida en el paso 0 y evaluaciones con bootstrap de 8.000 ensayos.

## Capacidades
- Extraccion de embeddings de hablante de 256 dimensiones a partir de audio a 16 kHz (tarea `feature-extraction`).
- Verificacion de hablante (misma persona o distinta) mediante similitud coseno y, opcionalmente, calibracion con `model.verify(..., calibrate=True)`.
- Identificacion de hablante (1:N) comparando embeddings contra una base de perfiles.
- Agrupacion (diarizacion basica) mediante clustering de embeddings.
- Inferencia con secuencias largas en JAX (hasta 3000 frames / 30 s) mediante mascara de validez.
- Exportacion a TFLite FP32 e INT8 para despliegue en dispositivos con ventana fija de 180 frames.
- Normalizacion de scores AS-Norm incluida (`cohort_centroids.npz`) y calibrador QMF en NumPy puro (`calibration.json`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling: es un extractor de caracteristicas de audio.

## Casos de uso
- Verificacion de identidad por voz en banca o telefonia: el modelo compara el embedding de una llamada entrante con el perfil registrado del cliente usando similitud coseno calibrada (AS-Norm + QMF), con EER de referencia del 2,66 % en VoxCeleb1-O con inferencia JAX de secuencia completa.
- Control de acceso a aplicaciones: desplegando `model_int8.tflite` en movil o dispositivo empotrado, el modelo procesa una ventana fija de 180 frames (1,8 s) con fidelidad coseno de 0,999580 frente a FP32 y un EER medido del 6,01 % en esa configuracion.
- Diarizacion de reuniones y transcripciones: extraer un embedding por segmento de hablante y agruparlos mediante clustering para asignar turnos de palabra antes o despues de una transcripcion ASR.
- Deteccion de fraude o suplantacion: comparar la voz de una llamada con la del titular registrado y marcar anomalias cuando la similitud cae por debajo del umbral calibrado.
- Indexacion y busqueda de archivos de audio: almacenar embeddings de 256 dimensiones de grabaciones o podcasts y recuperar por voz mediante busqueda vectorial en un indice ANN.
- Analisis de datos de investigacion en habla: usar el modelo como extractor congelado de caracteristicas para tareas descendentes (clasificacion de hablante, analisis de variabilidad) sobre corpus como VoxCeleb o LibriSpeech.
- Autenticacion en asistentes de voz locales: como el pipeline (JAX/TFLite) se ejecuta sin dependencias de servicios en la nube, puede integrarse en dispositivos con requisitos de privacidad.

## Benchmarks y rendimiento
Los datos disponibles en la model card son parciales y se refieren a VoxCeleb1-O:

| Metrica | Valor | Configuracion |
|---|---|---|
| EER 1-utt, VoxCeleb1-O oficial (37.611 ensayos) | 2,66 % | Inferencia JAX de secuencia completa con mascara (hasta 3000 frames) |
| EER 1-utt, VoxCeleb1-O (37.611 ensayos, crop central 180 frames) | 5,98 % (FP32 TFLite) | Ventana fija de 180 frames |
| EER 1-utt, VoxCeleb1-O (37.611 ensayos, crop central 180 frames) | 6,01 % (INT8 TFLite) | Ventana fija de 180 frames |
| Fidelidad coseno media FP32 vs INT8 | 0,999580 | Entradas de 180 frames |

La model card indica que `eval_results.json` contiene metricas multi-dominio adicionales (EER 1-utt y 3-utt, minDCF, ROC-AUC con intervalos de confianza bootstrap del 95 %, y subconjunto VoxCeleb1-O de 10 hablantes), pero sus valores concretos no se incluyen en la informacion proporcionada. Tampoco se han publicado en la informacion disponible resultados comparativos frente a otros modelos concretos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. Como referencia dimensional, los pesos del encoder y la cabeza de scoring suman 22,0 M de parametros; en FP32 serian aproximadamente 88 MB de pesos (en bfloat16, ~44 MB), mas el estado de activaciones durante la extraccion.
- GPU recomendadas: no disponibles. El checkpoint se entreno y evaluo en TPU (bfloat16 segun la card) y hay exportaciones TFLite para despliegue en CPU o movil.
- Compatibilidad con GPU de consumo: no se especifica en la informacion disponible; por el tamano de parametros, no se esperan requisitos altos, pero no hay datos confirmados.
- Opciones de despliegue: `flaxspeaker >= 0.9.0` (Python API), `load_pretrained("wq2012/univ_full_conformer_large_arcface")`; exportaciones TFLite (`model_fp32.tflite`, `model_int8.tflite`) generadas con `jax2tf` para dispositivos con ventana fija de 180 frames. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone / objetivo | Ventana de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_full_conformer_large_arcface` | 22,0 M (inferencia) | Conformer large + ATP + ArcFace | Hasta 3000 frames (JAX); 180 frames (TFLite) | Apache 2.0 | Hugging Face (wq2012), GitHub wq2012/FlaxSpeaker, PyPI flaxspeaker |
| x-vector / ECAPA-TDNN clasicos (referencias de la literatura) | No disponible | TDNN / ECAPA-TDNN | No disponible | No disponible | No disponible |
| Otros checkpoints de FlaxSpeaker (variantes menores) | No disponible | Conformer / otras variantes de FlaxSpeaker | No disponible | Apache 2.0 (repositorio FlaxSpeaker) | Coleccion FlaxSpeaker en Hugging Face |

No se han proporcionado resultados de benchmarks de modelos comparables concretos en la informacion disponible, por lo que no es posible una comparativa numerica rigurosa.

## Limitaciones y advertencias
- Es una reimplementacion no oficial: la model card indica explicitamente que no es un producto soportado por Google.
- Las exportaciones TFLite ven un crop central fijo de 180 frames (1,8 s); el EER empeora del 2,66 % (JAX de secuencia completa) al ~6 % en esa configuracion, por lo que no son adecuadas para audios largos sin segmentacion previa.
- La evaluacion se ha realizado sobre VoxCeleb1-O (y, segun la card, otros conjuntos multi-dominio), pero no se detallan resultados fuera de esos dominios; el sesgo en idiomas, calidad de audio o condiciones acusticas no evaluadas no esta documentado.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud coseno puede dar falsos positivos entre hablantes con voces similares o en audio de baja calidad.
- La licencia Apache 2.0 permite uso comercial con atribucion y avisos; conviene revisar los terminos de los corpus de entrenamiento (VoxCeleb, CN-Celeb, LibriSpeech) si se requiere un analisis de cumplimiento detallado.
- Requiere la libreria `flaxspeaker >= 0.9.0`; el frontend de audio no es un `AutoFeatureExtractor` estandar de Hugging Face, lo que complica integrarlo en pipelines genericos.
- El autor advierte de que la evaluacion de las metricas archivadas depende de reproducir la configuracion de inferencia con la mascara de validez correcta; el uso de recortes fijos altera los resultados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_conformer_large_arcface
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
