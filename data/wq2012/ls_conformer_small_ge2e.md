# wq2012/ls_conformer_small_ge2e

## Resumen

`ls_conformer_small_ge2e` es un modelo de extraccion de embeddings de hablante (speaker verification y speaker recognition) publicado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Se trata de una reimplementacion desde cero en JAX/Flax, basada unicamente en articulos publicados, de los algoritmos GE2E, Dr-Vectors y PFAS para reconocimiento de hablante. El modelo no es un producto oficial de Google y no reproduce a gran escala los resultados de los papers originales.

La arquitectura es un Conformer de tamano "small" con pooling temporal atencional (ATP) y una cabeza de clasificacion entrenada con GE2E softmax. El checkpoint contiene 2.029.894 parametros de inferencia y genera embeddings de 192 dimensiones que se comparan mediante similitud coseno. Es relevante como referencia reproducible y ligera: cabe en CPU, se exporta a TFLite en FP32 e INT8 y permite comparaciones controladas dentro del banco de pruebas de FlaxSpeaker.

El entrenamiento se limita a LibriSpeech (232 hablantes, 5.788 enunciados) durante 2.400 pasos (~13,27 epocas), con un EER final en dominio de 12,07 % (1 enunciado) y 7,50 % (3 enunciados). No debe confundirse con un sistema estado del arte entrenado sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atencional (ATP); frontend de 80 Mel-log a 16 kHz con VAD y CMVN |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto textual; entrada de audio en ventanas variables (crops de entrenamiento U(90, 180) frames) y exportacion TFLite con 180 frames fijos (1,8 s sin mascara) |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones TFLite del encoder) |
| Idiomas soportados | No disponible (entrenado solo con LibriSpeech, audio en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite (`model_fp32.tflite`, `model_int8.tflite`) |

## Arquitectura y entrenamiento

El modelo es un encoder Conformer "small" que procesa caracteristicas de audio de 80 dimensiones Mel-log a 16 kHz, con deteccion de actividad de voz por energia a nivel de frame y normalizacion CMVN. Sobre las representaciones del encoder se aplica un pooling temporal atencional (ATP, tomado de un trabajo de identificacion de idioma) que produce un embedding de hablante de 192 dimensiones. La verificacion se realiza con similitud coseno.

El entrenamiento usa la funcion de perdida GE2E softmax (Wan et al. 2018, ecuacion 6) con centroides leave-one-out exactos, y la libreria incorpora tambien cabezas Dr-Vector y PFAS. El checkpoint se entreno durante 2.400 pasos de gradiente con lotes de 32 enunciados (8 hablantes x 4 enunciados), es decir, unas 13,27 epocas sobre 5.788 enunciados de 232 hablantes de LibriSpeech, en una estacion de trabajo con CPU y semilla 42. No se indica uso de RLHF ni DPO, al no tratarse de un modelo generativo de texto. Los crops de entrenamiento fueron variables en longitud U(90, 180) frames con mascara de validez exacta.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio.
- Speaker verification: comparacion de dos embeddings mediante similitud coseno para decidir si pertenecen al mismo hablante.
- Speaker recognition / identificacion: comparacion de un embedding contra un conjunto de referencia de hablantes enrolados.
- Evaluacion con metricas EER, minDCF y ROC-AUC, con intervalos de confianza bootstrap del 95 %.
- Exportacion a TFLite (FP32 e INT8) para despliegue en dispositivos.
- Ejecucion en JAX/Flax y en CPU sin GPU dedicada.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio-a-texto.

## Casos de uso

- Verificacion de identidad por voz en sistemas de acceso: el modelo genera un embedding de 192 dimensiones por cada muestra de audio y el sistema compara con el embedding enrolado usando coseno, con un umbral ajustado segun la tasa objetivo de falsos positivos. Es adecuado como punto de partida reproducible en entornos de investigacion.
- Identificacion de hablante en grabaciones cortas: con ventanas de 1-2 segundos y el pipeline de 1 o 3 enunciados, el modelo produce embeddings lo bastante discriminativos para poblaciones pequenas (decenas de hablantes), como los 10 hablantes del subconjunto VoxCeleb1-O evaluado.
- Control de calidad de datasets de voz: detectar posibles duplicados o hablantes solapados entre particiones de entrenamiento y validacion calculando las matriculas coseno entre embeddings.
- Prototipado de pipelines diarizacion-hablante: usar el modelo como extractor de embeddings para segmentos previamente separados por un sistema de diarizacion y agruparlos por hablante.
- Despliegue en dispositivos con recursos limitados: los binarios TFLite FP32 e INT8 del encoder encajan en 0,1 GB de repositorio, lo que permite ejecucion local en movil o embebido con ventanas fijas de 1,8 s.
- Banco de pruebas de investigacion: comparar de forma controlada cambios de arquitectura (Conformer, pooling ATP) y funciones de perdida (GE2E, Dr-Vectors, PFAS) bajo el mismo presupuesto de entrenamiento y corpus.

## Benchmarks y rendimiento

Los datos disponibles provienen del entrenamiento y evaluacion dentro del corpus LibriSpeech, mas un subconjunto de VoxCeleb1-O de 10 hablantes.

| Metrica | 1 enunciado | 3 enunciados |
|---|---|---|
| EER LibriSpeech in-domain (final, paso 2400) | 12,07 % | 7,50 % |
| EER LibriSpeech in-domain (paso 2000, knee) | 12,40 % | 7,50 % |
| EER LibriSpeech in-domain (paso 400) | 19,50 % | 14,80 % |
| EER Universal Pooled (final) | 20,20 % | 16,93 % |

Otros datos reportados: desviacion estandar entre semillas 0-2 del EER pooled 1-utt de 0,08-0,41 puntos absolutos; semiancho del intervalo bootstrap de 8.000 ensayos al 95 % de aproximadamente 0,8 puntos; fingerprint de perdida en paso 0 de 2,2379 con crops U(90,180). Como referencia del autor, sistemas ECAPA-TDNN entrenados con VoxCeleb2-dev alcanzan ~0,9 % EER en la lista completa VoxCeleb1-O y sistemas de menos de 1 M de parametros ~2 %.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los 2,03 M de parametros, incluyendo buffers del Conformer y del frontend; el checkpoint se entreno y evalua en CPU.
- GPU recomendadas: innecesaria; cualquier GPU consumer (RTX 3060, RTX 4090, A100, H100) ejecuta la inferencia con sobrada holgura. El uso principal es CPU.
- Cabe en GPU consumer: si, y tambien en CPU y en dispositivos moviles mediante TFLite.
- Opciones de despliegue: libreria `flaxspeaker` (JAX/Flax), SafeTensors con JAX, Flax Msgpack, y TFLite (FP32 e INT8) para entornos sin JAX.
- Latencia y throughput: no disponibles de forma explicita; el modelo entreno 2.400 pasos en CPU con lotes de 32 enunciados de 90-180 frames, lo que sugiere throughput de decenas de enunciados por segundo en CPU de escritorio, sin cifra confirmada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_ge2e` | 2,03 M | Cursos de 90-180 frames, TFLite 180 frames | 12,07 % EER 1-utt en LibriSpeech | Apache-2.0 | Hugging Face y GitHub |
| ECAPA-TDNN (VoxCeleb2-dev, Desplanques et al.) | No disponible | Segmentos de audio completos | ~0,9 % EER VoxCeleb1-O | No disponible | Publicado en paper |
| EfficientTDNN (Wang et al. 2022) | <1 M | Segmentos de audio | ~2 % EER VoxCeleb1 | No disponible | Publicado en paper |
| Modelos de verificacion de hablante en Hugging Face (p. ej. de SpeechBrain) | Varios | Segmentos de audio | No disponible para comparacion directa | MIT o Apache-2.0 segun modelo | Hugging Face |

No se dispone de resultados homogeneos para comparar directamente el checkpoint con sistemas entrenados sobre corpus de miles de hablantes; las cifras de la tabla provienen de fuentes distintas y no son directamente comparables.

## Limitaciones y advertencias

- Checkpoint de pequeno corpus: entrenado sobre 232 hablantes y 5.788 enunciados; el EER absoluto esta acotado por la diversidad de hablantes y empeora claramente fuera de dominio (20,20 % pooled 1-utt).
- No es una reimplementacion oficial ni un producto de Google; los resultados de los papers originales no se reproducen a gran escala.
- Entrenado solo con LibriSpeech: sesgo hacia ingles y lectura de libros; sin evaluacion en otros idiomas ni en condiciones de ruido, telefonia o reverberacion.
- Riesgo de sobreajuste a las condiciones de grabacion y a los hablantes del corpus; sesgos de genero, edad o acento no cuantificados.
- La exportacion TFLite solo cubre el encoder, con ventanas fijas de 180 frames sin mascara: recortes de audio mas cortos o con silencio pueden degradar el embedding.
- El frontend no es un `AutoFeatureExtractor` de Hugging Face; es necesario usar `flaxspeaker.AudioFrontend`, lo que complica la integracion con pipelines estandar.
- Licencia Apache-2.0 compatible con uso comercial, pero no hay garantia de precision adecuada para produccion en verificacion de identidad sin evaluacion propia.
- Los intervalos de confianza de las metricas son amplios (~0,8 puntos absolutos) y las cifras por semilla son estables solo dentro del mismo banco de pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_ge2e
- Coleccion FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
