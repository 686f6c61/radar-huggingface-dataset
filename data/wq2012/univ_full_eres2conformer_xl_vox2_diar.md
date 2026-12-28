# wq2012/univ_full_eres2conformer_xl_vox2_diar

## Resumen

`univ_full_eres2conformer_xl_vox2_diar` es un modelo de extraccion de embeddings de hablante (speaker verification / speaker recognition) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo emplea una arquitectura ERes2Conformer de tamano `xl` con pooling temporal `catp`, una cabeza de puntuacion Sub-Center ArcFace (K=3, escala 32, margen 0,32) y similitud coseno para verificar si dos fragmentos de audio pertenecen al mismo hablante, produciendo embeddings de 256 dimensiones.

El checkpoint es un modelo "flagship" universal entrenado con datos abiertos de siete corpus (VoxCeleb2-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome), con 22.929 hablantes base y 2.345.502 enunciados limpios, fuertemente aumentados con perturbacion de velocidad, MUSAN y RIR. Se excluyeron estrictamente todos los hablantes de VoxCeleb1 para permitir evaluacion zero-shot en VoxCeleb1-O, VoxCeleb1-E y VoxCeleb1-H. Con 64.376.300 parametros de inferencia (64.485.852 segun los metadatos del Hub) y un repo de 1,2 GB, es relevante para quienes necesitan un modelo de embeddings de hablante de calidad universal, exportable a ONNX y TFLite, y con licencia Apache 2.0 permisiva para uso comercial.

El modelo incluye variantes exportadas en ONNX y TFLite (FP32 e INT8) del encoder con una ventana fija de 180 fotogramas (1,8 s), lo que facilita su despliegue en entornos edge y moviles sin depender de JAX en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`xl`) con pooling temporal `catp` y cabeza Sub-Center ArcFace |
| Parametros totales | 64.485.852 (metadatos del Hub) / 64.376.300 de inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 3000 fotogramas (30 s) en inferencia JAX con mascara completa; ventana fija de 180 fotogramas (1,8 s) en exportaciones TFLite/ONNX |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones TFLite y ONNX); pesos en safetensors y Msgpack |
| Idiomas soportados | no disponibles (el modelo opera sobre audio independientemente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Flax Msgpack, TFLite (FP32/INT8), ONNX (FP32/INT8) |

## Arquitectura y entrenamiento

El backbone es un ERes2Conformer en variante `xl`, un modelo hibrido que combina bloques convolucionales con atencion de tipo Conformer. La salida del encoder se resume mediante pooling temporal atencional (`catp`, adaptado de la propuesta de attentive temporal pooling para identificacion de idioma en audio largo) y se proyecta a un embedding de 256 dimensiones. El objetivo de entrenamiento es Sub-Center ArcFace con K=3 subcentros, escala 32 y margen 0,32, y la verificacion se realiza por similitud coseno. El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face: consiste en 80 Mel en escala logaritmica natural a 16.000 Hz, con deteccion de actividad de voz (VAD) a nivel de fotograma y CMVN, implementado en `flaxspeaker.AudioFrontend`.

El entrenamiento se llevo a cabo durante 162.000 pasos con batch de 512 enunciados (aproximadamente 33,40 epocas), con warmup de 3.000 pasos y semilla 42, usando recortes de longitud variable `U(80, 220)` fotogramas con mascara de validez exacta. El pool de datos son siete corpus abiertos (VoxCeleb2-dev, CN-Celeb1/2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome, con turnos conversacionales sin solapamiento), excluyendo por completo los hablantes de VoxCeleb1 para evaluacion zero-shot. El autor documenta un analisis de reproducibilidad: la perdida del paso 0 con recortes variables coincide en 0,0005 con la perdida archivada en TPU bfloat16, mientras que la variante de recorte fijo de 220 fotogramas queda mas de 5 veces mas lejos. La desviacion estandar entre semillas del EER agrupado (1-utt) en el presupuesto `S_safe` es de 0,08-0,41 puntos porcentuales absolutos, frente a un intervalo de confianza bootstrap al 95 % de aproximadamente 0,8 puntos porcentuales con 8.000 ensayos.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones mediante `feature-extraction`.
- Verificacion e identificacion de hablante por similitud coseno entre embeddings.
- Funcionamiento independiente del idioma en los corpus de entrenamiento (varios idiomas y dominios: lectura, conversacional, telefonico, multilingual).
- Dirigido a escenarios de diarizacion (el nombre del checkpoint incluye `diar`), es decir, segmentacion y agrupacion de hablantes en audio conversacional.
- Robustez documentada frente a variaciones de canal y ruido gracias al entrenamiento con MUSAN, RIR y perturbacion de velocidad.
- Exportaciones optimizadas para inferencia: TFLite y ONNX en FP32 e INT8, con ventana fija de 180 fotogramas.
- No es un modelo generativo: no hace tool calling, no razona, no procesa texto ni vision.
- Etiquetas no relevantes: no emplea etiquetas think ni modos de razonamiento.

## Casos de uso

- Verificacion biométrica de voz en aplicaciones de autenticacion: extraer el embedding del audio de enrolamiento y comparar por coseno con el del audio de prueba; el modelo maneja audio telefonico y conversacional por su entrenamiento en CallHome y CN-Celeb.
- Diarizacion de reuniones y llamadas: segmentar audio en ventanas, extraer embeddings y agrupar por hablante; su entrenamiento en AMI, ICSI y CallHome con turnos conversacionales lo hace adecuado para transcripciones con multiples interlocutores.
- Deteccion de fraude o suplantacion de identidad por telefono: comparar la voz de la llamada entrante contra la del cliente registrado usando el embedding de 256 dimensiones y un umbral de coseno.
- Indexacion y busqueda de archivos de audio: generar un indice vectorial de embeddings por segmento de hablante para recuperar fragmentos por voz en archivos de podcast o grabaciones largas.
- Control de calidad en pipelines de datos de habla: detectar cuando un locutor etiquetado no coincide con la voz en el dataset de entrenamiento (gracias a la evaluacion zero-shot sobre corpus no vistos).
- Despliegue en dispositivo (edge/movil): usar las exportaciones TFLite INT8 o ONNX INT8 con ventana de 180 fotogramas para autenticacion local sin depender de JAX, con una fidelidad coseno frente al INF FP32 reportada de 0,999269.
- Preprocesado para reconocimiento de hablante en produccion basado en vectores: alimentar un verifier de coseno o un clasificador ligero aguas abajo sin reentrenar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados completos de benchmarks en la informacion disponible mas alla de los siguientes datos documentados en la model card:

| Metrica | Valor |
|---|---|
| EER 1-utt VoxCeleb1-O (JAX, secuencia completa con mascara) | 0,87 % (referencia citada por el autor) |
| EER 1-utt VoxCeleb1-O, TFLite FP32 (37.611 trials, recorte centrado 180 frames) | 2,20 % |
| EER 1-utt VoxCeleb1-O, TFLite INT8 (37.611 trials, recorte centrado 180 frames) | 2,16 % |
| Fidelidad coseno media FP32 vs INT8 (TFLite, 180 frames) | 0,999269 |
| Desviacion estandar entre semillas (EER agrupado 1-utt) | 0,08-0,41 pp absolutos |
| CI bootstrap 95 % (8.000 ensayos) | ~0,8 pp |

Nota: el archivo `eval_results.json` del repo contiene las metricas multi-dominio completas (EER 1-utt y 3-utt, minDCF, ROC-AUC, IC bootstrap y subset de 10 hablantes de VoxCeleb1-O), pero sus valores no se detallan en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia FP32: ~257 MB solo de pesos (64,49 M parametros); en INT8, ~65 MB de pesos. La VRAM efectiva depende del tamano del lote y de la longitud de audio procesada (hasta 3000 fotogramas en JAX).
- Cabe en cualquier GPU consumer: el modelo es pequeno en parametros y cabe en GPUs de 4 GB o menos incluso con lotes moderados.
- GPUs recomendadas: para lotes grandes o inferencia masiva, A100/H100 o L4; para despliegue local, cualquier RTX o incluso CPU funciona por la baja cuenta de parametros.
- Opciones de despliegue: JAX/Flax (`flaxspeaker`), ONNX Runtime (FP32/INT8), TensorFlow Lite (FP32/INT8) para edge y movil. No hay soporte documentado en la informacion disponible para vLLM, llama.cpp u Ollama (no es un LLM).
- Latencia y throughput: no disponibles en la informacion proporcionada; la ventana fija de 180 fotogramas (1,8 s) en TFLite/ONNX reduce el coste computacional a una pasada unica por fragmento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | 64,49 M | hasta 30 s (JAX) / 1,8 s fijo (TFLite/ONNX) | ERes2Conformer + Sub-Center ArcFace | Apache 2.0 | Hugging Face, GitHub, PyPI |
| Modelos ERes2Conformer originales (WeNet) | no disponible | no disponible | ERes2Conformer | no disponible | no disponible en esta informacion |
| Modelos ECAPA-TDNN tipicos | ~20-30 M | ~2-10 s | TDNN + attentive statistics pooling | varian | no disponible en esta informacion |
| Modelos ResNet-based (VoxCeleb) | no disponible | no disponible | ResNet + GE2E/ArcFace | varian | no disponible en esta informacion |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. El rasgo diferencial documentado del modelo es la reimplementacion limpia en JAX/Flax con entrenamiento en siete corpus, exclusion estricta de VoxCeleb1 y exportaciones ONNX/TFLite incluidas.

## Limitaciones y advertencias

- Sesgos: no hay analisis documentado de sesgos por genero, edad, acento o idioma en la informacion disponible; el entrenamiento usa Mayoritariamente corpus en ingles y chino, lo que puede penalizar voces con acentos u otras lenguas no representadas.
- Riesgo de alucinacion: no aplica en sentido clasico (no es generativo), pero si existe riesgo de falsos positivos/negativos en la verificacion; los umbrales debe calibrarlos el integrador.
- Limitacion de contexto: las exportaciones TFLite/ONNX usan una ventana fija de 180 fotogramas (1,8 s) sin mascara, lo que degrada el EER respecto a la inferencia completa con mascara (0,87 % vs 2,20 % reportado en VoxCeleb1-O). Para audio largo con varios hablantes hay que segmentar previamente.
- Frontend no estandar: no usa `AutoFeatureExtractor`; integrar en pipelines de Hugging Face requiere replicar el frontend (80 Mel log natural, VAD y CMVN) implementado en `flaxspeaker.AudioFrontend`.
- Reproducibilidad: las metricas dependen del recorte de cropping; el autor documenta diferencias de 0,0005 al usar recortes variables frente a uno fijo.
- Licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; el aviso de descargo indica que no es un producto oficialmente soportado por Google.
- No es un modelo oficial de Google: no hay soporte empresarial asociado.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Coleccion FlaxSpeaker Core Flagships: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (attentive temporal pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Datasets en tags: librispeech_asr, cnceleb, voxceleb
