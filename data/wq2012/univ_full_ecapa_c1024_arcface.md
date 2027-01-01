# wq2012/univ_full_ecapa_c1024_arcface

## Resumen

`univ_full_ecapa_c1024_arcface` es un checkpoint de extraccion de embeddings de hablante (speaker verification) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos publicados de reconocimiento de hablante. El modelo emplea un backbone ECAPA-TDNN de tamano grande con pooling atencional (`asp`), entrenado con perdida ArcFace y puntuado mediante similitud coseno, y produce vectores de 256 dimensiones por utterance.

Con 14,8 millones de parametros de inferencia (14.856.832), el checkpoint se entrena sobre un corpus universal de 12.193 hablantes y 464.557 utterances limpios (VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h) con aumento de datos MUSAN/RIR y perturbacion de velocidad, durante 81.000 pasos con batch de 512. El autor lo clasifica explicitamente como checkpoint legacy/baseline de su "Ablation Zoo", archivado para comparaciones de articulo y compatibilidad aguas abajo, y recomienda sus modelos ERes2Conformer flagships para despliegues nuevos. Su interes practico reside en la licencia Apache 2.0, la disponibilidad de pesos en safetensors, Flax msgpack, ONNX y TFLite (incluida una variante int8), y su valor como linea base reproducible de un pipeline completo de verificacion de locutor en codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (`ecapa_tdnn`, variante `large`) con pooling temporal atencional (`asp`) |
| Parametros totales | 14.856.832 (parametros de inferencia: encoder + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento). Dato de metadatos del Hub: 14.886.272 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No es un LLM; ventana de audio de inferencia completa hasta 3000 frames (~30 s). Los modelos TFLite exportados usan una ventana fija sin mascara de 180 frames (1,8 s), entrada `[1, 180, 80]`, centro recortado |
| Tipos de cuantizacion | float32 y int8 (via exportacion `jax2tf` a TFLite: `model_fp32.tflite`, `model_int8.tflite`) |
| Idiomas soportados | No disponibles en los metadatos. El entrenamiento cubre dominios en ingles (VoxCeleb, LibriSpeech) y chino (CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), Flax msgpack (`flax_model.msgpack`), TFLite (fp32 e int8); el repo tambien incluye `onnx` entre sus tags |

Otros datos del modelo: dimension de la representacion de salida 256; scorer de verificacion por similitud coseno; frontend de audio de 80 dimensiones de Mel en escala logaritmica natural a 16000 Hz, con VAD por energia a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face). Tamano del repositorio: 1,2 GB.

## Arquitectura y entrenamiento

El backbone es un ECAPA-TDNN de configuracion grande que procesa其特征 80-dim de Mel logaritmico y agrega la representacion temporal mediante Attentive Statistics Pooling (`asp`), una variante del pooling atencional tomada de un articulo de identificacion de idioma (arXiv:2202.12163). Sobre el embedding resultante se aplica una cabeza de ArcFace de 256 dimensiones, y la verificacion se realiza por similitud coseno entre embeddings. El frontend incluye VAD por energia por frame y normalizacion CMVN, implementados en la libreria `flaxspeaker`.

El entrenamiento se realizo en bfloat16 sobre TPU, con 81.000 pasos de gradiente, warmup de 2.500 pasos y batch de 512 utterances (aproximadamente 85,97 epocas), semilla 42, utilizando crops de longitud variable `U(140, 200)` frames con mascara de validez exacta. El pool de entrenamiento combina VoxCeleb1/2, CN-Celeb1/2 y LibriSpeech 960h (12.193 hablantes base, 464.557 utterances limpias) expandido con perturbacion de velocidad de 3 vias y MUSAN/RIR, sin solapamiento de hablantes con los conjuntos de evaluacion. Los algoritmos de referencia son GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642). El autor documenta un proceso de verificacion de reproducibilidad con huellas de perdida en el paso 0 (`step0_fingerprints.json`, perdida archivada 12.4876) y una desviacion estandar entre semillas de 0,08-0,41 % absoluto en EER pooled con 1 utterance, frente a un intervalo de confianza bootstrap al 95 % de ~0,8 % (8.000 ensayos).

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones por utterance (pipeline `feature-extraction`).
- Verificacion de hablante (1:1) mediante similitud coseno entre embeddings.
- Reconocimiento de hablante (1:N) construyendo un indice de embeddings y consultando el mas cercano.
- Entrada de audio de hasta ~30 s en inferencia JAX con mascara completa.
- Exportaciones TFLite fp32 e int8 para despliegue en dispositivos con ventana fija de 1,8 s.
- Compatibilidad con pesos safetensors, Flax msgpack y ONNX (tag presente en el repo).
- Robustez declarada frente a ruido y reverberacion por el aumento MUSAN/RIR y perturbacion de velocidad durante el entrenamiento.
- No soporta: generacion de texto, codigo, vision, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Control de acceso por voz: comparar el embedding del hablante frente a una plantilla enrolada mediante coseno, con umbral calibrado por el EER del conjunto de validacion propio.
- Deteccion de suplantacion en call centers: verificar que la voz del interlocutor coincide con la registrada en el expediente tras un paso previo de autenticacion, combinando el modelo con un componente de anti-spoofing.
- Diarizacion y agrupacion de locutores: segmentar una reunion de hasta 30 s por peticion, extraer el embedding de cada turno y agrupar por similitud coseno para separar intervenciones de distintos participantes.
- Indexacion y busqueda de archivos personales de audio: generar embeddings por fragmento de audio y buscar al hablante por consulta vectorial en una base de datos como FAISS o Qdrant.
- Investigacion en reconocimiento de hablante: linea base reproducible (el propio autor la llama baseline de su Ablation Zoo) para comparar arquitecturas, funciones de perdida o politicas de aumento bajo condiciones identicas.
- Despliegue en dispositivos embebidos: usar `model_int8.tflite` con ventana fija de 1,8 s en telefonos o hardware con runtime TFLite cuando la latencia de descarga importa mas que la precision de inferencia sobre audio largo.
- Conteo de hablantes en encuestas o reuniones offline: extraer embeddings por utterance y aplicar clustering aglomerativo para estimar el numero de participantes.

## Benchmarks y rendimiento

La model card indica que `eval_results.json` contiene metricas de evaluacion multidominio (EER con 1 y 3 utterances, minDCF, ROC-AUC, intervalos bootstrap al 95 % y subconjunto VoxCeleb1-O de 10 hablantes), pero los valores numericos concretos no figuran en la informacion proporcionada.

Solo se dispone de estos datos de reproducibilidad, no de resultados comparativos:

| Metrica | Valor |
|---|---|
| Desviacion entre semillas 0-2, EER pooled 1-utt | 0,08-0,41 % absoluto |
| Intervalo de confianza bootstrap al 95 % (8.000 ensayos) | ~0,8 % |
| Perdida en el paso 0 (semilla de publicacion) | 12,4876 (match `variable_approx`, diferencia < 0,0005 frente a sonda CPU float32) |

No se han publicado resultados de benchmarks completos (EER, minDCF, ROC-AUC) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: con 14,86 millones de parametros, los pesos ocupan aproximadamente 59 MB en float32 y 30 MB en float16; el cuello de botella es la activacion sobre secuencias de hasta 3000 frames (~30 s), no el peso del modelo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia JAX en bfloat16/float32; modelos tipo A100 o H100 solo son necesarios si se busca alto throughput en batch de evaluacion masiva.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU NVIDIA reciente (por ejemplo RTX 3060, RTX 4090) incluso con lotes grandes.
- Despliegue: JAX/Flax (`flaxspeaker`), runtime TFLite (`model_fp32.tflite`, `model_int8.tflite`) y ONNX (tag disponible). El modelo TFLite int8 es la opcion natural para CPU y movil.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los modelos TFLite procesan una ventana fija de 180 frames (1,8 s), lo que fija un coste computacional constante por peticion.
- Nota: la ventana de inferencia JAX (hasta 3000 frames) y la ventana TFLite (180 frames) usan configuraciones distintas; las EER de la model card proceden de inferencia JAX completa con mascara, mientras que los TFLite ven un recorte central.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Embedding | Licencia | Estado |
|---|---|---|---|---|---|
| `wq2012/univ_full_ecapa_c1024_arcface` (este) | ECAPA-TDNN large | 14,86 M | 256 | Apache 2.0 | Checkpoint legacy/baseline del Ablation Zoo |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` | ERes2Conformer XL | No disponible | No disponible | No disponible (mismo proyecto) | Flaghip recomendado por el autor |
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | ERes2Conformer XL | No disponible | No disponible | No disponible (mismo proyecto) | Flagship recomendado por el autor |
| `wq2012/univ_full_eres2conformer_base_diar` | ERes2Conformer base | No disponible | No disponible | No disponible (mismo proyecto) | Flagship recomendado por el autor |

El autor recomienda los tres ERes2Conformer citados para despliegues nuevos. No se dispone en la informacion proporcionada de datos de otros modelos de la categoria (VoxCeleb SOTA comerciales o academicos) para una comparativa numerica.

## Limitaciones y advertencias

- Es un checkpoint legacy/baseline mantenido para comparaciones de articulo y compatibilidad aguas abajo; el autor no lo recomienda como modelo principal de produccion.
- Sesgos conocidos: no se documentan y no hay datos de desglose por genero, edad, acento o idioma. El entrenamiento combina dominios en ingles y chino, por lo que el comportamiento en espanol u otros idiomas no esta validado en la model card.
- Riesgo de falsos aceptados y falsos rechazados: el umbral coseno debe calibrarse con datos propios; el EER pooled puede variar entre semillas en 0,08-0,41 % absoluto y el intervalo de confianza bootstrap es ~0,8 %, del mismo orden que las diferencias que se suelen comparar.
- La ventana de inferencia con mascara en JAX llega a ~30 s (3000 frames); los TFLite solo ven un recorte central de 1,8 s, lo que degrada la comparabilidad de metricas.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face: incluye VAD por energia y CMVN propios, por lo que usarlo fuera de `flaxspeaker` exige replicar exactamente ese preprocesado (80-dim Mel log natural a 16 kHz).
- No es un producto oficial de Google: la model card declara explicitamente que no cuenta con soporte oficial.
- Limitacion de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento (VoxCeleb, CN-Celeb, LibriSpeech) tienen sus propias condiciones que deben revisarse si el modelo se usa comercialmente.
- En reconocimiento de hablante, el riesgo de alucinacion no aplica, pero si el de suplantacion (replay, sintesis de voz); el modelo no incluye deteccion de anti-spoofing.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_ecapa_c1024_arcface
- Coleccion FlaxSpeaker (main): https://huggingface.co/collections/wq2012/flaxspeaker
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper de referencia del proyecto: https://arxiv.org/abs/2612.45261
- Flagship recomendado 1: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Flagship recomendado 2: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Flagship recomendado 3: https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
