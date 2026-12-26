# wq2012/ls_conformer_small_ext_softmax

## Resumen

`ls_conformer_small_ext_softmax` es un modelo de extraccion de embeddings de hablante (speaker embeddings) implementado en JAX/Flax y publicado por el usuario `wq2012` bajo el paraguas de la libreria `flaxspeaker`. Se trata de una reimplementacion desde cero de algoritmos de reconocimiento de hablante descritos en la literatura academica (GE2E, Dr-Vectors, ATP y PFAS), desarrollada unicamente a partir de los papers publicados, sin codigo ni datos propietarios.

El modelo combina un backbone Conformer de tamano "small" con 2.029.894 parametros de inferencia (encoder mas cabeza de scoring) y pooling temporal atentivo ATP, y produce embeddings de 192 dimensiones para tareas de verificacion e identificacion de hablante. La verificacion se realiza por similitud coseno entre embeddings.

Su relevancia es fundamentalmente metodologica: es un checkpoint de referencia convergido sobre un corpus pequeno (LibriSpeech, 232 hablantes, 5.788 utterances, 2.400 pasos de entrenamiento, ~13,27 epocas) pensado para comparaciones relativas controladas dentro del benchmark de FlaxSpeaker. El autor advierte explicitamente de que no es un modelo de estado del arte ni una reproduccion a gran escala de los resultados de los papers originales; sus EER absolutos estan limitados por la diversidad de hablantes del corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `small`) con pooling temporal atentivo (ATP) |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como ventana de tokens; entrenado con recortes variables de 90 a 180 frames de audio (U(90, 180)) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (datos de entrenamiento en ingles, LibriSpeech; salida es un embedding, no texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

| Parametro adicional | Valor |
|---|---|
| Dimension del embedding | 192 |
| Objetivo de entrenamiento | Extended-Set Softmax ponderado (variante FlaxSpeaker: 0,50 row-softmax + 0,50 extended-set con desplazamiento -log N) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz + VAD por energia a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`) |
| Libreria | flaxspeaker (JAX/Flax) |
| Framework | JAX / Flax |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es un extractor de embeddings de hablante basado en Conformer `small` con pooling temporal atentivo ATP (Attentive Temporal Pooling, tomado de un paper de identificacion de idioma, arXiv:2202.12163) y una cabeza de clasificacion para entrenamiento basada en GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989) y PFAS (arXiv:2203.05642). El frontend de audio es propio de la libreria: Mel log-natural de 80 dimensiones a 16 kHz, VAD por energia y CMVN, sin que sea un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo sobre LibriSpeech exclusivamente (232 hablantes, 5.788 utterances), con mini-batches de 32 utterances (8 hablantes x 4 utterances), 2.400 pasos de gradiente (~13,27 epocas), warmup de 240 pasos, semilla 42 y un margen de seguridad de `S_safe = X + 2 epocas`, sobre una estacion de trabajo CPU. Se usaron recortes variables de 90 a 180 frames con mascara de validez exacta. El objetivo de perdida es una variante propia del autor: 0,50 de row-softmax + 0,50 de extended-set con desplazamiento de -log N en los logits.

La trayectoria reportada muestra una progresion de EER en LibriSpeech dentro de dominio: en el paso 400 era 24,90 % (1-utt) / 22,20 % (3-utt); en el paso 2.000 (codo) 14,27 % / 9,20 %; y en el paso 2.400 (final) 14,00 % / 9,20 %. El resultado final del pool universal fue 22,32 % (1-utt) / 18,23 % (3-utt). La variacion entre semillas (0-2) en EER 1-utt agrupado es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95% con 8.000 ensayos tiene una semianchura de ~0,8 %. El autor advierte de que el checkpoint converge en una meseta de corpus pequeno y que los EER absolutos estan acotados por la diversidad de hablantes (232 en un split abierto con <=25 utterances por hablante).

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante (speaker verification) mediante similitud coseno entre embeddings.
- Reconocimiento de hablante (speaker recognition) y tareas derivadas como identificacion y agrupamiento de hablantes.
- Extraccion de features de audio para pipelines de procesamiento de voz (pipeline `feature-extraction`).
- Entrenamiento y evaluacion de metricas EER, minDCF y ROC-AUC segun la model card.
- Evaluacion multi-dominio (1-utt y 3-utt EER, minDCF, ROC-AUC, subconjunto VoxCeleb1-O de 10 hablantes).
- No se reporta soporte de tool calling, agentes, generacion de texto, vision, matematicas ni capacidades multilingues mas alla de los datos de entrenamiento.
- No se reporta modo "thinking" ni etiquetas think.

## Casos de uso

- Verificacion biométrica de locutor en aplicaciones de autenticacion: el modelo genera un embedding de 192 dimensiones del audio recibido y lo compara por similitud coseno contra el embedding de referencia del usuario; es adecuado como bloque de extraccion en un sistema de control de acceso con umbral de decision configurable.
- Desduplicacion de audios en repositorios de grabaciones: se extraen embeddings de cada clip y se agrupan por similitud para detectar grabaciones del mismo hablante en distintos archivos o formatos.
- Diarizacion ligera con embeddings: combinado con un algoritmo de clustering (por ejemplo, k-means), sirve para segmentar y agrupar turnos de palabra de distintos hablantes en grabaciones de reuniones o llamadas, aunque con la precision propia de un modelo pequeno entrenado sobre 232 hablantes.
- Construccion de un banco de pruebas (benchmark) reproducible en JAX/Flax: el checkpoint sirve como punto de referencia convergido para comparar variantes de pooling, funciones de perdida y tamanos de backbone dentro de la libreria FlaxSpeaker.
- Evaluacion de pipelines de frontend de audio: al exponerse el frontend (Mel de 80 dimensiones, VAD por energia y CMVN) como parte de la configuracion, el modelo permite estudiar el impacto de cambios de preprocesado sobre metricas de verificacion.
- Indexacion de archivos de voz para recuperacion por hablante: almacenar los embeddings junto a los metadatos de cada grabacion permite consultas de similitud sobre colecciones de audio.
- Investigacion academica sobre objetivos de perdida en verificacion de hablante: el checkpoint implementa la variante extended-set softmax patentada por el autor y sirve para reproducir comparaciones relativas con seeds y presupuestos fijos.

## Benchmarks y rendimiento

Resultados reportados en la model card (LibriSpeech, corpus de entrenamiento; EER en porcentaje):

| Paso de entrenamiento | EER 1-utt | EER 3-utt | Nota |
|---|---|---|---|
| 400 | 24,90 % | 22,20 % | Fase temprana |
| 2.000 | 14,27 % | 9,20 % | Codo de la curva |
| 2.400 (final) | 14,00 % | 9,20 % | Checkpoint publicado |
| Pool universal (final) | 22,32 % | 18,23 % | Evaluacion universal pooled |

Otros datos reportados: desviacion estandar entre semillas (0-2) del EER 1-utt agrupado de 0,08-0,41 % absoluto; semianchura del intervalo de confianza bootstrap al 95% con 8.000 ensayos de ~0,8 %. La model card menciona la existencia de `eval_results.json` con metricas multi-dominio (EER 1-utt y 3-utt, minDCF, ROC-AUC e intervalo de confianza bootstrap) y un subconjunto de 10 hablantes de VoxCeleb1-O, pero los valores concretos no se incluyen en la informacion proporcionada.

Datos de referencia citados por el autor para orientacion (no son resultados de este modelo): ECAPA-TDNN publicados sobre VoxCeleb2-dev alcanzan ~0,9 % EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020), y sistemas con menos de 1M de parametros ~2 % (Wang et al., EfficientTDNN, 2022).

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,03M de parametros, el peso en fp32 ocupa ~8,1 MB; en fp16 ~4,1 MB. La mayor parte del consumo viene del audio y del frontend, no de los pesos. No se publica una estimacion oficial de VRAM.
- GPU recomendadas: no disponible dato especifico; por tamano, cualquier GPU consumer (incluso integrada) es suficiente.
- Cabe en GPU consumer: si, en cualquier GPU consumer; el entrenamiento del checkpoint se realizo de hecho en una estacion de trabajo CPU.
- Opciones de despliegue: inferencia mediante la libreria `flaxspeaker` (JAX/Flax); el checkpoint incluye `model.safetensors` y `flax_model.msgpack`. No se reportan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de embeddings de audio).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrenamiento | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_conformer_small_ext_softmax` | 2.029.894 | LibriSpeech, 232 hablantes, 5.788 utterances | 14,00 % (1-utt) / 9,20 % (3-utt) in-domain; 22,32 % / 18,23 % pooled | apache-2.0 | Hugging Face (wq2012), 147 descargas |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la informacion | VoxCeleb2-dev (5.994 hablantes, ~1,1M utterances) | ~0,9 % en VoxCeleb1-O completo | no disponible | Referencia bibliografica |
| EfficientTDNN (Wang et al., 2022) | <1M | no disponible | ~2 % en VoxCeleb1-O | no disponible | Referencia bibliografica |

La comparacion directa de EER entre estos modelos no es valida: los modelos industriales se entrenan sobre corpus con miles de hablantes, mientras que este checkpoint usa 232 hablantes. La model card advierte que el uso previsto es la comparacion relativa controlada dentro del benchmark de FlaxSpeaker, no la comparacion absoluta con sistemas de estado del arte.

## Limitaciones y advertencias

- El propio autor declara que el modelo no es un producto oficialmente soportado por Google; es una reimplementacion desde cero de los papers.
- Es un checkpoint de benchmark de corpus pequeno convergido (2.400 pasos, ~13,27 epocas, 232 hablantes), no una reproduccion a gran escala de los resultados de los papers; los EER absolutos estan acotados por la diversidad de hablantes del entrenamiento.
- Entrenado unicamente con LibriSpeech (ingles, audiolibros); el comportamiento sobre otros dominios, ruido real, telefonía o acentos no ingleses no esta documentado.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`, Mel log-natural de 80 dimensiones a 16 kHz, VAD por energia, CMVN) y no es un `AutoFeatureExtractor` de Hugging Face; no se puede usar directamente con pipelines estandar de transformers.
- La funcion de perdida extended-set softmax es una variante del autor (0,50 row-softmax + 0,50 extended-set con desplazamiento de -log N) que no coincide con la Ecuacion 2 del paper original.
- El pool universal arroja EER considerablemente peores que la evaluacion por dominio (22,32 % frente a 14,00 % en 1-utt), lo que indica sensibilidad al cambio de dominio.
- Riesgo de alucinacion: no aplica como tal al ser un modelo de embeddings, pero la similitud coseno puede dar falsos positivos entre hablantes distintos, especialmente fuera del dominio de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- No se han publicado datos de sesgos demograficos ni evaluaciones de equidad; el catalogo de idiomas figura como no disponible.
- El repo ocupa 0,0 GB segun los metadatos del Hub; conviene verificar los ficheros antes de integrar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_ext_softmax
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
