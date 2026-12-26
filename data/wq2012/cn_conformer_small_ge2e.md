# wq2012/cn_conformer_small_ge2e

## Resumen

`cn_conformer_small_ge2e` es un modelo de extracción de embeddings de hablante (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Consiste en un backbone Conformer de tamano pequeno con pooling temporal atento (ATP) y un objetivo de entrenamiento GE2E softmax, que produce representaciones de 192 dimensiones comparables mediante similitud coseno. Su proposito es generar embeddings de voz que permitan verificar o identificar hablantes en tareas de biometria de voz, diarizacion y segmentacion por hablante.

El modelo cuenta con 2.029.894 parametros de inferencia (encoder mas cabeza de scoring) y fue entrenado exclusivamente con CN-Celeb2, en concreto con un subconjunto de 119 hablantes y 2.909 enunciados, durante 1.600 pasos de gradiente (aproximadamente 17,60 epocas). Es relevante ahora por su caracter de implementacion reproducible desde cero en JAX/Flax a partir de articulos publicados, con pesos en safetensors y msgpack, y porque sirve como referencia controlada para comparativas relativas dentro del benchmark de FlaxSpeaker, no como modelo de estado del arte.

La model card advierte explicitamente de que no es un producto oficial de Google y de que se trata de un checkpoint de convergencia sobre un corpus pequeno, con EER in-domain en CN-Celeb2 de 21,93 % (1 utterance) y 17,50 % (3 utterances) al final del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atento (ATP) |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio con recortes variables U(90, 180) frames en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y Flax msgpack; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrenado con CN-Celeb2, corpus en mandarin; la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Dimension de embedding de salida | 192 |
| Objetivo de entrenamiento | GE2E softmax (Wan et al. 2018, Eq. 6; centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel de 80 dimensiones en escala logaritmica natural a 16.000 Hz, VAD por energia a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no un `AutoFeatureExtractor` de Hugging Face) |
| Libreria | flaxspeaker (>= 0.9.0), JAX/Flax |
| Datos de entrenamiento | CN-Celeb2 (119 hablantes, 2.909 enunciados) |
| Pasos / batch | 1.600 pasos x 32 utterances (~17,60 epocas), semilla 42 |
| Descargas en el Hub | 132 |
| Likes | 0 |
| Fecha de creacion | 2026-10-15 |
| Ultima actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer de tamano small con una cabeza de pooling temporal atento (ATP), una tecnica adaptada de un articulo de identificacion de idioma (arXiv:2202.12163), seguida de una cabeza de scoring GE2E. La funcion de perdida es GE2E softmax segun la formulacion de Wan et al. (2018, Eq. 6), con centroides leave-one-out exactos; la verificacion en inferencia se realiza con similitud coseno sobre embeddings de 192 dimensiones. La model card menciona tambien las lineas de trabajo Dr-Vectors (arXiv:2104.01989) y PFAS (arXiv:2203.05642) como referencia para las cabezas y el scoring, si bien la cabeza principal de este checkpoint es GE2E softmax.

El entrenamiento se realizo sobre CN-Celeb2 unicamente, con 119 hablantes y 2.909 enunciados, en mini-batches de 32 utterances (8 hablantes x 4 utterances) durante 1.600 pasos (aproximadamente 17,60 epocas) en una estacion de trabajo con CPU y semilla 42. Se aplico warmup de 160 pasos y un margen de seguridad `S_safe = X + 2 epocas`. Los recortes de audio en entrenamiento fueron de longitud variable U(90, 180) frames con mascara de validez exacta; la huella de perdida en el paso 0 (2,1592) confirma que el checkpoint se entreno con recortes variables y no con recortes fijos de 180 frames (2,0175). No se documenta uso de RLHF ni DPO, al tratarse de un modelo de extraccion de features y no de un modelo generativo.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante (speaker verification) mediante similitud coseno entre embeddings.
- Identificacion de hablante (speaker recognition) comparando el embedding contra una galeria de referencia.
- Scoring multi-utterance: la evaluacion incluida en `eval_results.json` reporta metricas para 1 utterance y 3 utterances, lo que indica soporte de agregacion de varias muestras por hablante.
- Evaluacion con metricas EER, minDCF y ROC-AUC con intervalos de confianza bootstrap al 95 %.
- Frontend de audio integrado con Mel de 80 dimensiones, VAD por energia y CMVN.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente ni modo de razonamiento extendido.
- Las capacidades multilingues no estan documentadas; el entrenamiento se limita a CN-Celeb2.

## Casos de uso

- Verificacion de identidad por voz en aplicaciones de acceso: el modelo extrae un embedding de 192 dimensiones de una muestra de audio y lo compara por similitud coseno con el embedding registrado del usuario; es adecuado para prototipos porque el pipeline completo (frontend VAD + CMVN, encoder y scoring) esta autocontenido en la libreria flaxspeaker.
- Diarizacion y segmentacion por hablante en grabaciones: ejecutando el encoder sobre ventanas de audio y agrupando los embeddings resultantes por similitud coseno, el modelo permite separar intervenciones de distintos hablantes en una reunion o llamada.
- Deteccion de fraude o suplantacion en call centers: comparando el embedding de la llamada entrante con la voz registrada del cliente, con la salvedad de que el EER del checkpoint (21,93 % en 1 utterance sobre CN-Celeb2) limita su uso en produccion sin un modelo entrenado con mas diversidad de hablantes.
- Benchmark academico y reproduccion de experimentos: el checkpoint sirve como referencia controlada dentro de FlaxSpeaker, con `eval_results.json` que incluye EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos bootstrap y subconjunto de 10 hablantes de VoxCeleb1-O, para comparar variantes de arquitectura o pooling en igualdad de condiciones.
- Investigacion sobre pooling atento y funciones de perdida: al implementar ATP, GE2E softmax, Dr-Vectors y PFAS en JAX/Flax, el modelo permite estudiar el efecto de cada componente en un entorno reproducible con semilla fija y configuracion completa en `config.json`.
- Clasificacion y agrupamiento de audios de un corpus en mandarin: sobre el dominio CN-Celeb2, los embeddings pueden indexarse en una base vectorial para recuperar muestras del mismo hablante, con la advertencia de que la diversidad de hablantes del entrenamiento es baja (119).
- Educacion y desarrollo de librerias: como ejemplo funcional de integracion de un modelo Flax con SafeTensors en el Hub, sirve para probar el flujo de carga de pesos y el frontend de audio en proyectos que adopten `flaxspeaker >= 0.9.0`.

## Benchmarks y rendimiento

Metricas reportadas en la model card para CN-Celeb2 (in-domain), segun la trayectoria de entrenamiento y la evaluacion final:

| Conjunto / Metrica | Resultado |
|---|---|
| CN-Celeb2 EER, paso 400, 1-utt / 3-utt | 23,50 % / 19,50 % |
| CN-Celeb2 EER, paso 1400, 1-utt / 3-utt | 22,77 % / 19,00 % |
| CN-Celeb2 EER, paso 1600 (final), 1-utt / 3-utt | 21,93 % / 17,50 % |
| Universal Pooled final, 1-utt / 3-utt | 25,68 % / 21,23 % |
| Desviacion estandar entre semillas 0-2 (1-utt EER agrupado) | 0,08 a 0,41 % absoluto |
| Intervalo bootstrap al 95 % (8.000 ensayos) | ~0,8 % de semiancho |

La model card indica que `eval_results.json` contiene EER, minDCF, ROC-AUC, intervalos bootstrap e resultados sobre un subconjunto de 10 hablantes de VoxCeleb1-O, pero no se reproducen aqui las cifras concretas de minDCF ni ROC-AUC porque no aparecen en la informacion proporcionada. No se han publicado resultados de MMLU, HumanEval ni GSM8K, al no tratarse de un modelo de texto.

## Requisitos de hardware

- Con 2.029.894 parametros, los pesos en precision de 32 bits ocupan aproximadamente 8 MB, por lo que el modelo cabe en cualquier GPU de consumo, CPU e incluso en dispositivos embebidos; no es necesario recurrir a tecnicas de cuantizacion.
- El cuello de botella no es la memoria, sino el frontend de audio (transformada Mel, VAD y CMVN) y el coste de inferencia en CPU durante evaluaciones extensas; el propio checkpoint se entreno en una estacion de trabajo con CPU.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM es suficiente; no se dispone de estimaciones especificas para A100, H100 o RTX 4090 porque el modelo no las requiere.
- Opciones de despliegue: la libreria nativa `flaxspeaker >= 0.9.0` sobre JAX/Flax; tambien se pueden cargar los pesos safetensors con otras herramientas, aunque la model card solo describe el flujo de carga via `flaxspeaker`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Datos de entrenamiento | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cn_conformer_small_ge2e` (este) | 2.029.894 | CN-Celeb2, 119 hablantes, 2.909 utterances | 21,93 % (1-utt) / 17,50 % (3-utt) en CN-Celeb2 | Apache-2.0 | Hugging Face Hub, PyPI (`flaxspeaker`) |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la informacion | VoxCeleb2-dev | ~0,9 % en VoxCeleb1-O completo | no disponible en la informacion | referencia bibliografica |
| EfficientTDNN (Wang et al., 2022) | sub-1M | no disponible en la informacion | ~2 % | no disponible en la informacion | referencia bibliografica |

La comparativa debe interpretarse con cautela: los EER de ECAPA-TDNN y EfficientTDNN corresponden a evaluaciones sobre VoxCeleb1-O con entrenamiento en VoxCeleb2-dev (5.994 hablantes, ~1,1 millones de utterances), mientras que este checkpoint se entrena en un corpus de 119 hablantes y menos de 3.000 utterances. La model card advierte de que el modelo esta pensado para comparaciones relativas controladas dentro del benchmark de FlaxSpeaker, no para competir con sistemas de estado del arte.

## Limitaciones y advertencias

- El propio autor advierte de que no es un producto oficial de Google y que la implementacion se ha hecho desde cero en JAX/Flax a partir de articulos publicados, sin codigo ni datos propietarios.
- Es un checkpoint de convergencia sobre corpus pequeno: 1.600 pasos, 119 hablantes y 2.909 utterances, con un EER absoluto elevado (21,93 % en 1-utt) que lo aleja de sistemas industriales.
- La diversidad de hablantes limita la generalizacion a voces fuera del dominio de CN-Celeb2; no hay evaluacion documentada en otros corpus salvo el subconjunto de 10 hablantes de VoxCeleb1-O mencionado en `eval_results.json`, cuyas cifras no se detallan en la informacion proporcionada.
- El frontend de audio es especifico de `flaxspeaker.AudioFrontend` y no un `AutoFeatureExtractor` de Hugging Face; integrarlo en un pipeline estandar requiere adaptacion.
- No se documentan sesgos concretos, pero al entrenarse solo con datos en mandarin (CN-Celeb2) puede tener un rendimiento degradado en otros idiomas o acentos.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el uso en produccion para biometria requiere evaluaciones adicionales y consideraciones legales sobre datos biomedicos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir puntuaciones de similitud erroneas ante ruido, canal o condiciones acusticas no vistas durante el entrenamiento.
- No se documentan variantes cuantizadas ni formatos GGUF; el despliegue se limita a los formatos proporcionados.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/cn_conformer_small_ge2e
- Coleccion FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub de FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS (Parameter-Free Attentive Scoring): https://arxiv.org/abs/2203.05642
