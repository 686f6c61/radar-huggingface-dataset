# wq2012/univ_full_eres2conformer_base_diar

## Resumen

`univ_full_eres2conformer_base_diar` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Su funcion es convertir fragmentos de audio en vectores de 256 dimensiones que representan la identidad de la voz, lo que permite tareas de verificacion de hablante (decidir si dos audios pertenecen a la misma persona), reconocimiento de hablante y diarizacion. No es un producto oficial de Google: es una reimplementacion desde cero en JAX/Flax basada unicamente en papers publicos (GE2E, Dr-Vectors, ATP y PFAS), sin codigo ni datos propietarios.

El modelo emplea una arquitectura ERes2Conformer de tamano `base` con pooling temporal `catp` y un objetivo de entrenamiento Sub-Center ArcFace (K=3, escala 32, margen 0.32). El checkpoint publicado suma 7.278.042 parametros totales en el Hub (7.249.162 en el encoder y la cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento) y genera embeddings de 256 dimensiones comparados mediante similitud coseno.

Su relevancia actual reside en que es un modelo abierto (Apache 2.0) entrenado con un presupuesto amplio: 140.000 pasos de gradiente con lote de 512, sobre 22.929 hablantes y 2.345.502 utterances limpias de siete corpus (VoxCeleb2-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome), excluyendo estrictamente todos los hablantes de VoxCeleb1 para permitir evaluacion zero-shot. Se distribuye en multiples formatos (SafeTensors, Flax Msgpack, TFLite FP32/INT8 y ONNX FP32/INT8), lo que facilita su integracion en pipelines de audio en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`base`), con pooling temporal `catp` |
| Parametros totales | 7.278.042 (metadatos del Hub); 7.249.162 en encoder y cabeza de scoring |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto textual; ventana de audio completa de hasta 3000 frames (30 s) en inferencia JAX con mascara. Las exportaciones TFLite usan una ventana fija sin mascara de 180 frames (1,8 s) |
| Tipos de cuantizacion | FP32, INT8, bfloat16 (entrenamiento en TPU) |
| Idiomas soportados | No disponible (modelo de audio independiente del idioma; datos de habla en ingles, chino y conversacional multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite FP32/INT8, ONNX FP32/INT8 |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Dimension del embedding de salida | 256 |
| Objetivo de entrenamiento | Sub-Center ArcFace (K=3, scale=32, margin=0.32) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz, VAD por energia a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`) |
| Libreria | `flaxspeaker` (JAX/Flax) |
| Pipeline | `feature-extraction` |

## Arquitectura y entrenamiento

El backbone es un ERes2Conformer en configuracion `base`, una arquitectura que combina capas convolucionales con bloques Conformer (atencion mas convolucion) para extraer representaciones de audio robustas. Sobre el encoder se aplica un pooling temporal atencional (`catp`, repurposing de un cabezal de un paper de identificacion de idioma) y una cabeza de scoring Sub-Center ArcFace con K=3 subcentros por hablante, escala 32 y margen 0.32. La verificacion se realiza por similitud coseno entre embeddings de 256 dimensiones.

El entrenamiento se ejecuto durante 140.000 pasos de gradiente con lote de 512 utterances (aproximadamente 29,47 epocas), semilla 42, y warmup de 2500 pasos. El corpus combina VoxCeleb2-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome (turnos conversacionales con solapamiento sustraido), con 22.929 hablantes base y 2.345.502 utterances limpias, expandidas mediante perturbacion de velocidad en tres vias, MUSAN y RIR. Todos los hablantes de VoxCeleb1 se excluyeron para permitir evaluacion zero-shot en VoxCeleb1-O/E/H. El entrenamiento uso recortes de longitud variable U(80, 220) frames con mascara de validez exacta. La reproducibilidad se documento con huellas de perdida en el paso 0 y un control de varianza entre semillas (desviacion estandar de EER pooled 1-utt de 0,08-0,41 % absoluto entre semillas 0-2; intervalo de confianza bootstrap al 95 % de 8000 ensayos con semiancho aproximado de 0,8 %).

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones para verificacion y reconocimiento de voz.
- Verificacion de hablante one-to-one mediante similitud coseno.
- Identificacion de hablante one-to-many comparando contra una galeria de embeddings.
- Diarizacion de hablantes (el sufijo `diar` y el entrenamiento con datos conversacionales AMI, ICSI y CallHome indican soporte para separar quien habla en cada turno).
- Evaluacion zero-shot en VoxCeleb1-O/E/H, al no haberse entrenado con hablantes de VoxCeleb1.
- Robustez a condiciones acusticas variadas gracias al entrenamiento con MUSAN, RIR y perturbacion de velocidad.
- Inferencia por lotes en JAX/Flax con secuencias de audio de hasta 30 s y enmascarado de frames.
- Exportacion a TFLite y ONNX (FP32/INT8) para despliegue en dispositivos de borde y entornos no-JAX.

## Casos de uso

- Verificacion de hablante en control de acceso: comparar el embedding de la voz capturada contra el embedding de referencia del usuario y aceptar o rechazar segun el umbral coseno. El modelo es adecuado porque devuelve embeddings de 256 dimensiones con head Sub-Center ArcFace entrenada para separar identidades.
- Identificacion forense de audio: indexar una base de embeddings de hablantes conocidos y buscar coincidencias sobre audios nuevos mediante similitud coseno, con evaluacion zero-shot en corpus no vistos.
- Diarizacion de reuniones y llamadas: segmentar una grabacion multi-hablante y agrupar fragmentos por identidad usando los embeddings producidos por el modelo, aprovechando su entrenamiento con corpus conversacionales (AMI, ICSI, CallHome).
- Enmascaramiento o etiquetado de transcripciones: pasar los embeddings de cada turno a un pipeline ASR para asociar cada frase a un hablante y generar transcripciones etiquetadas.
- Deteccion de suplantacion o fraude en call centers: comparar la voz entrante contra la registrada por el cliente para marcar llamadas sospechosas; el modelo es ligero (7,2 M de parametros) y puede ejecutarse con latencia baja.
- Despliegue en dispositivos de borde: usar las exportaciones TFLite INT8 (2,74 % EER en VoxCeleb1-O sobre ventana de 180 frames) para verificacion en movil o embebido sin dependencia de JAX.
- Analisis de corpus de investigacion en reconocimiento de hablante: extraer embeddings en lote con JAX sobre secuencias completas de hasta 30 s y mascara de validez, reutilizables para comparar sistemas con metricas EER, minDCF y ROC-AUC.

## Benchmarks y rendimiento

Los datos de la informacion proporcionada sobre EER provienen de la propia model card y se especifican en dos regimenes distintos, por lo que no se pueden presentar en una tabla comparativa completa contra otros modelos: no hay resultados comparativos con sistemas de terceros en la informacion disponible.

| Escenario | Modelo / formato | EER 1-utt | Observaciones |
|---|---|---|---|
| VoxCeleb1-O, inferencia JAX completa con mascara (hasta 3000 frames) | `univ_full_eres2conformer_base_diar` | 1,12 % | Cifra de referencia de la model card |
| VoxCeleb1-O, 37.611 ensayos, recorte central de 180 frames, TFLite FP32 | `model_fp32.tflite` | 2,73 % | Fidelidad coseno >= 0,9999 frente a JAX |
| VoxCeleb1-O, 37.611 ensayos, recorte central de 180 frames, TFLite INT8 | `model_int8.tflite` | 2,74 % | cos(FP32, INT8) medio = 0,999403 |

Metricas adicionales declaradas como evaluadas (sin valores numericos en la informacion disponible): EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos de confianza bootstrap al 95 % y subconjunto de 10 hablantes de VoxCeleb1-O, alojadas en `eval_results.json`. La desviacion estandar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto. No se han publicado en la informacion disponible resultados de benchmarks frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,2 M de parametros en FP32 el peso ocupa aproximadamente 29 MB, mas activaciones; en INT8 ronda los 7 MB. No se han publicado cifras exactas de memoria pico en la informacion disponible.
- GPU recomendadas: no se especifican en la informacion disponible. Dado el tamano del modelo, cualquier GPU consumer es suficiente; el autor menciona entrenamiento en TPU en `bfloat16` y una sonda de inferencia en CPU con `float32`.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer; tambien es viable en CPU.
- Opciones de despliegue: JAX/Flax con la libreria `flaxspeaker` (via PyPI), TFLite (`model_fp32.tflite`, `model_int8.tflite`) y ONNX (`model_fp32.onnx`, `model_int8.onnx`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings de audio.
- Latencia y throughput estimados: no disponibles. La model card solo indica que la evaluacion JAX con mascara procesa secuencias de hasta 30 s (3000 frames) y que las exportaciones TFLite operan sobre ventanas fijas de 180 frames (1,8 s).
- Nota de despliegue: el frontend de audio (`flaxspeaker.AudioFrontend`, Mel log-natural de 80 dimensiones a 16 kHz, VAD y CMVN) no es un `AutoFeatureExtractor` de Hugging Face; debe replicarse correctamente para que los embeddings sean comparables.

## Comparativa con modelos similares

No se han incluido en la informacion proporcionada datos de modelos comparables de terceros (parametros, contexto, rendimiento, licencia y disponibilidad). La model card solo referencia como inspiracion los articulos de GE2E, Dr-Vectors, ATP y PFAS, sin ofrecer resultados comparativos. Por tanto, la comparativa con alternativas de la misma categoria queda como no disponible.

| Modelo | Parametros | Ventana de audio | EER 1-utt VoxCeleb1-O | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_full_eres2conformer_base_diar` | 7,28 M | Hasta 30 s (JAX); 1,8 s fijas en TFLite | 1,12 % (JAX, secuencia completa); 2,73 % FP32 / 2,74 % INT8 (TFLite, 180 frames) | Apache 2.0 | Hugging Face, PyPI `flaxspeaker`, GitHub |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento combina siete corpus con predominio de ingles y chino (VoxCeleb, LibriSpeech, CN-Celeb, Fisher, AMI, ICSI, CallHome); el rendimiento en otras lenguas o acentos no esta documentado en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la decision de verificacion; el umbral coseno debe calibrarse por escenario por debajo de la tasa de error de igual error (EER).
- Limitaciones de contexto o audio: las exportaciones TFLite y ONNX operan con ventana fija sin mascara de 180 frames (1,8 s), lo que eleva el EER de 1,12 % (JAX secuencia completa) a 2,73 % en FP32. La model card advierte de que las cifras principales corresponden a inferencia JAX con mascara y a recortes mas largos, no a las exportaciones.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con atribucion y conservacion del aviso; no es un producto oficial de Google, por lo que no debe presentarse como tal.
- Caveats para produccion: el frontend de audio propio (Mel 80 dim a 16 kHz, VAD por energia y CMVN) no es un `AutoFeatureExtractor` de Hugging Face y debe reimplementarse con exactitud; la model card documenta que la huella de perdida en el paso 0 solo coincide de forma aproximada (`variable_approx`) con el pipeline actual, aunque las metricas archivadas se reproducen con el codigo actual; la evaluacion con intervalos bootstrap tiene semiancho de aproximadamente 0,8 %, por lo que diferencias menores no son significativas; el modelo esta disenado para embeddings y scoring, no para generacion de texto ni ASR.
- Idiomas: la informacion disponible indica "no disponibles" en el metadato de idiomas del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
- Coleccion FlaxSpeaker Core Flagships: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Referencia citada en los tags (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
