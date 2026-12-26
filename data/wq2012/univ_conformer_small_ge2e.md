# wq2012/univ_conformer_small_ge2e

## Resumen

`univ_conformer_small_ge2e` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo convierte una grabacion de audio en un vector de 192 dimensiones que permite verificar o identificar hablantes mediante similitud coseno.

Sobre una arquitectura Conformer de tamano `small` con pooling temporal atencional (ATP) y funcion de perdida GE2E softmax, el checkpoint integra aproximadamente 2,03 millones de parametros de inferencia (encoder y cabeza de scoring, excluyendo los pesos del clasificador de entrenamiento). Su relevancia practica no esta en competir con sistemas entrenados a gran escala: esta entrenado sobre un corpus multi-dominio controlado de 381 hablantes (LibriSpeech, CN-Celeb2 y VoxCeleb1, 9.447 enunciados) y se publica como referencia reproducible y ligera para comparaciones relativas dentro del benchmark de FlaxSpeaker, exportable a TFLite int8 y ejecutable incluso en CPU.

El repo ocupa unos 0,1 GB y la libreria de inferencia no es un `AutoFeatureExtractor` estandar de Hugging Face, sino un frontend propio (`flaxspeaker.AudioFrontend`) con 80 bandas Mel en escala logaritmica natural a 16 kHz, VAD a nivel de trama y CMVN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer `small` con pooling temporal atencional (ATP) |
| Parametros totales | 2.029.892 (metadatos del Hub; encoder + cabeza de scoring) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana fija de 180 tramas (1,8 s) en las exportaciones TFLite sin mascara; entrenamiento con recortes variables U(90, 180) tramas y mascara de validez exacta |
| Tipos de cuantizacion | FP32 (`model_fp32.tflite`) e INT8 (`model_int8.tflite`) para el encoder; pesos originales en safetensors y Msgpack |
| Idiomas soportados | no disponible (modelo de audio; el idioma no aplica como tal) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite FP32 e INT8 (solo encoder) |

Otros datos tecnicos: dimension del vector de salida 192, puntuacion de verificacion por similitud coseno, frontend de 80 dimensiones Mel logaritmicas a 16.000 Hz, VAD por energia de trama y CMVN.

## Arquitectura y entrenamiento

El backbone es un Conformer de configuracion `small`, una arquitectura hibrida que combina bloques de auto-atencion con convoluciones moduleadas dentro del bloque. Sobre la salida del encoder se aplica un pooling temporal atencional (ATP), tomado de un articulo de identificacion de idioma, que agrega la informacion temporal en un unico vector de 192 dimensiones. La cabeza de entrenamiento implementa la perdida GE2E softmax de Wan et al. (2018, ecuacion 6) con centroides leave-one-out exactos; la verificacion en inferencia usa similitud coseno. El repo tambien contempla cabezas Dr-Vector y PFAS de los articulos citados.

El entrenamiento se realizo en una estacion de trabajo con CPU, semilla 42, durante 4.600 pasos con lotes de 32 enunciados (8 hablantes x 4 enunciados por lote), lo que equivale a unas 15,58 epocas sobre un conjunto controlado de 9.447 enunciados y 381 hablantes (antecedente maximo de 25 enunciados por hablante) procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1. El regimen de calentamiento fue de 460 pasos y se aplico un margen de seguridad de 2 epocas sobre el presupuesto de convergencia. El EER agregado universal evoluciono desde el paso 400 (25,52 % con 1 enunciado / 22,37 % con 3) hasta el paso 4.600 (17,54 % / 13,87 %). La desviacion tipica entre semillas (0-2) del EER con 1 enunciado y pooling es de 0,08-0,41 puntos absolutos, con un intervalo de confianza bootstrap al 95 % de ~0,8 % con 8.000 ensayos. El modelo se entrenó con recortes variables de 90 a 180 tramas y mascara de validez exacta; la huella de perdida en el paso 0 (`2.2212`) coincide con el pipeline actual.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificacion de hablante (mismo hablante o distinto) mediante similitud coseno entre embeddings.
- Identificacion de hablante por comparacion contra una galeria de embeddings (ecosistema GE2E / multi-enunciado, con evaluacion a 1 y 3 enunciados).
- Alimentacion de sistemas de diarizacion y agrupamiento por voz (scoring por pares).
- Pooling temporal atencional que agrega fragmentos de hasta 180 tramas (~1,8 s) por ventana en el encoder exportado.
- Exportacion a TFLite con solo codigo JAX (`jax2tf`) y cuantizacion INT8 para despliegue en el borde.
- No soporta tool calling, agentes ni capacidades multimodales distintas de audio.

## Casos de uso

- Autenticacion de voz en aplicaciones moviles: el modelo puede ejecutarse con la exportacion TFLite INT8 en un dispositivo y comparar el embedding de una frase corta (1,8 s) contra el embedding registrado del usuario usando similitud coseno, gracias al reducido tamano del encoder (2 M de parametros y repo de 0,1 GB).
- Enrolamiento y verificacion en call centers: generar un embedding por cliente al inicio de una llamada y compararlo con la galeria para detectar suplantaciones o enrutar la llamada al historial correcto, dado el soporte multi-enunciado con 1 o 3 tomas.
- Clustering y diarizacion de reuniones: segmentar grabaciones en ventanas de 180 tramas, extraer un embedding por ventana y agrupar por similitud coseno para separar participaciones de hasta varios hablantes por sesion.
- Control de acceso fisico en dispositivos empotrados: integrado como modelo TFLite en un lector de acceso con microcontrolador o SBC, con cuantizacion INT8 y latencia baja en ventanas de 1,8 s.
- Investigacion comparativa de arquitecturas de hablante: usar el checkpoint como referencia reproducible (semillas documentadas, particiones controladas y metricas de `eval_results.json`) para validar nuevas cabezas de perdida o cambios en el frontend dentro del marco FlaxSpeaker.
- Deteccion de fraude o coincidencia de voces en archivos archivados: generar embeddings de segmentos de audio y compararlos con una base de referencia para localizar coincidencias de hablante en catalogos de miles de horas.
- Evaluacion de pipelines de ingesta de audio: comprobar con la VAD y el frontend Mel del modelo la calidad de segmentacion y el impacto del recorte variable (90-180 tramas) en las metricas de verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos de evaluacion publicados en la model card corresponden a metricas internas del benchmark FlaxSpeaker:

| Metrica | Paso 400 (inicio) | Paso 4.000 (rodilla) | Paso 4.600 (final) |
|---|---|---|---|
| EER 1-utt (pooling universal) | 25,52 % | 17,91 % | 17,54 % |
| EER 3-utt (pooling universal) | 22,37 % | 13,90 % | 13,87 % |

Metricas adicionales presentes en `eval_results.json`: EER, minDCF, ROC-AUC e intervalos bootstrap al 95 %, mas un subconjunto de 10 hablantes de VoxCeleb1-O. Como referencia publicada (no comparable directamente, ya que estos sistemas usan VoxCeleb2-dev con 5.994 hablantes y ~1,1 M de enunciados), ECAPA-TDNN alcanza ~0,9 % de EER en VoxCeleb1-O completo y sistemas sub-1M llegan a ~2 % (EfficientTDNN, Wang et al., 2022).

## Requisitos de hardware

- Inferencia en CPU: viable para el encoder de 2 M de parametros; la model card indica entrenamiento en CPU, y las exportaciones TFLite FP32 e INT8 estan pensadas para despliegue ligero sin GPU.
- VRAM en GPU: no disponible como dato publicado; por tamano del modelo no es necesario GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (GTX/RTX desde la generacion Turing) o incluso aceleracion en CPU/TPU es suficiente dado el tamano del checkpoint.
- Cabe en GPU consumer: si, con amplio margen; el checkpoint completo ocupa ~0,1 GB.
- Opciones de despliegue: JAX/Flax con la libreria `flaxspeaker` (formato nativo Msgpack y safetensors) y TFLite mediante `jax2tf` para el encoder. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de generacion de texto.
- Latencia y throughput: no disponible; la ventana de inferencia de las exportaciones TFLite es fija de 180 tramas (1,8 s), lo que fija la latencia minima por peticion segun el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Datos de entrenamiento | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_ge2e` (wq2012) | ~2,03 M | 381 hablantes, 9.447 enunciados (LibriSpeech + CN-Celeb2 + VoxCeleb1) | 17,54 % (1-utt) / 13,87 % (3-utt) en split controlado propio | Apache 2.0 | Hugging Face + GitHub `wq2012/FlaxSpeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | VoxCeleb2-dev (5.994 hablantes, ~1,1 M enunciados) | ~0,9 % en VoxCeleb1-O | no disponible (implementaciones variadas) | Articulo y varias implementaciones de terceros |
| EfficientTDNN (Wang et al., 2022) | <1 M | VoxCeleb2-dev | ~2 % (VoxCeleb1-O) | no disponible | Articulo |
| Otros modelos de embeddings de hablante tipo ECAPA o x-vector | no disponible | no disponible | no disponible | no disponible | Hugging Face y SpeechBrain (Speakers) |

La divergencia de datos de entrenamiento (381 hablantes frente a ~6.000) explica la diferencia de EER; el checkpoint de FlaxSpeaker no pretende igualar resultados de produccion sino servir de referencia reproducible.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google: es una reimplementacion independiente hecha a partir de articulos publicados.
- EER absoluto elevado (17,54 % con 1 enunciado y 13,87 % con 3) comparado con sistemas entrenados en VoxCeleb2-dev; no se recomienda como sistema de produccion frente a modelos de kilobit de hablantes.
- El EER esta acotado por la diversidad de hablantes del conjunto (381 hablantes, maximo 25 enunciados por hablante). La desviacion entre semillas (0,08-0,41 % absolutos) y el IC bootstrap (~0,8 %) acotan la precision de comparaciones finas.
- La cuantizacion INT8 se ha exportado solo para el encoder en TFLite con ventana fija y sin mascara; no es aplicable a entradas de longitud variable.
- La inferencia no usa `AutoFeatureExtractor` de Hugging Face; es obligatorio usar `flaxspeaker.AudioFrontend` (80 Mel logaritmicas a 16 kHz, VAD y CMVN) para obtener resultados equivalentes a los publicados.
- No hay informacion sobre sesgos por idioma, genero o acento; los datos incluyen LibriSpeech (mayoritariamente ingles) y CN-Celeb2 (chino), lo que puede sesgar el rendimiento hacia estos dominios.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero un embedding puede producir similitud alta entre hablantes distintos en condiciones adversas de ruido o canales de audio.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; el autor declara explicitamente que no es un producto de Google.
- No se documentan resultados en VoxCeleb1-O completo, solo en un subconjunto de 10 hablantes.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (Wan et al., 2018): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (2021): https://arxiv.org/abs/2104.01989
- Paper ATP para identificacion de idioma (2022): https://arxiv.org/abs/2202.12163
- Paper PFAS (2022): https://arxiv.org/abs/2203.05642
- Datasets: LibriSpeech ASR, CN-Celeb2 y VoxCeleb (enlazados en los metadatos del modelo)
