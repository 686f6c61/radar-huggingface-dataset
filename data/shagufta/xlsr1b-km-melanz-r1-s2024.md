# Shagufta/xlsr1b-km-melanz-r1-s2024

## Resumen

xlsr1b-km-melanz-r1-s2024 es un modelo de reconocimiento automatico del habla (ASR) obtenido mediante ajuste fino de facebook/wav2vec2-xls-r-1b, un transformer convolucional preentrenado de forma autosupervisada sobre audio multilingue. Lo publica el usuario Shagufta en Hugging Face bajo licencia Apache 2.0 y esta pensado para transcripcion de voz a texto en un dominio linguistico concreto, presumiblemente una variedad de melanesio (el sufijo "km" podria referirse al idioma kastom o a una convencion interna del autor, dato no confirmado en la informacion disponible).

El modelo cuenta con 962.558.896 parametros (algo menos de mil millones) y un repositorio de 3,9 GB en formato safetensors. Se distribuye a traves de la libreria transformers y es compatible con los endpoints de inferencia de Hugging Face. La model card es practicamente automatica: no especifica el conjunto de datos de entrenamiento, los idiomas cubiertos ni las limitaciones, por lo que buena parte de la ficha debe marcarse como no disponible.

Su relevancia es limitada pero concreta: sirve como ejemplo de ajuste fino de un modelo XLS-R de gran tamano para una lengua de bajos recursos, con un WER de validacion del 18,59 % tras 20 epocas. Es util para quien necesite una base de ASR en melanesio o quiera reproducir el pipeline de entrenamiento, pero no es un modelo de proposito general ni compite con los sistemas ASR comerciales actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer convolucional + encoder de autoatencion, preentrenamiento autosupervisado) |
| Parametros totales | 962.558.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana tipica de Wav2Vec2 de unos 20-30 s por segmento, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a int8/fp16 posible via transformers, no documentada por el autor) |
| Idiomas soportados | no disponible (la model card no especifica; el nombre sugiere melanesio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-xls-r-1b, un Wav2Vec2 de gran escala preentrenado de forma autosupervisada sobre audio multilingue (el prefijo XLS-R indica cross-lingual speech representations). La arquitectura combina un extractor de caracteristicas convolucional con un encoder transformer que procesa las representaciones latentes; el ajuste fino anade una cabeza de clasificacion CTC para producir transcripciones.

El ajuste fino se realizo con AdamW fused, learning rate de 3e-5, scheduler coseno con 150 pasos de calentamiento, batch efectivo de 32 (batch 4 con 8 pasos de acumulacion), 20 epocas y precision mixta nativa AMP, con semilla 2024. El conjunto de datos de entrenamiento aparece como "None" en la model card, por lo que no se puede confirmar su composicion, tamano ni procedencia. La evolucion del entrenamiento muestra una convergencia clara: el WER de validacion baja de 1,0 en el paso 100 a 0,1851 en el paso 1600 y se estabiliza en 0,1859 al final. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto (ASR) mediante CTC sobre audio en el dominio de entrenamiento.
- Reconocimiento de una lengua de bajos recursos, presumiblemente melanesia, segun el nombre del modelo.
- Inferencia compatible con la pipeline `automatic-speech-recognition` de transformers.
- Compatible con los endpoints de inferencia alojados de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de traduccion, diarizacion, deteccion de idioma, tool calling ni agentes.
- No se documentan modos de razonamiento, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de grabaciones de campo en melanesio: el modelo puede convertir entrevistas o corpus orales en texto para proyectos de documentacion linguistica, aprovechando el ajuste fino sobre la variedad concreta.
- Subtitulado de contenido audiovisual en esa lengua: integrado en un pipeline de segmentacion de audio y posterior ASR, permite generar subtitulos para videos divulgativos o educativos.
- Archivado y busqueda de audio historico: transcribir archivos sonoros para hacerlos consultables por texto en bibliotecas o archivos nacionales.
- Asistentes de voz para servicios publicos locales: reconocimiento de comandos o consultas habladas en la lengua objetivo en entornos con conectividad limitada.
- Investigacion en ASR de bajos recursos: servir como punto de partida o baseline para comparar estrategias de ajuste fino sobre XLS-R en lenguas minoritarias.
- Evaluacion de calidad de transcripcion: usar el WER de validacion (18,59 %) como referencia para decidir si el modelo es apto para un flujo de revision humana posterior.
- Prototipado rapido con la API de inferencia de Hugging Face: al ser compatible con endpoints, permite desplegar una demo sin infraestructura propia.

## Benchmarks y rendimiento

La model card solo declara metricas de validacion durante el entrenamiento; no hay resultados en el model-index (lista vacia) ni comparaciones con otros modelos.

| Metrica | Valor |
|---|---|
| Loss de evaluacion | 0,3040 |
| WER de evaluacion | 0,1859 (18,59 %) |

Evolucion del WER de validacion durante el entrenamiento (seleccion):

| Paso | Epoca | WER |
|---|---|---|
| 200 | 2,22 | 0,5942 |
| 500 | 5,56 | 0,2505 |
| 900 | 10,0 | 0,2077 |
| 1300 | 14,45 | 0,1907 |
| 1600 | 17,79 | 0,1851 |
| 1800 | 20,0 | 0,1859 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,9 GB solo para pesos, mas activaciones y buffers de audio; en la practica unos 5-6 GB.
- En fp16: alrededor de 2 GB para pesos, con un total estimado de 3-4 GB.
- GPU recomendadas: A100, H100 o L4 para lotes grandes; RTX 3090/4090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060, RTX 4060, RTX 2070 en adelante) usando fp16.
- Opciones de despliegue: transformers con pipeline `automatic-speech-recognition`, TGI, vLLM (soporte ASR segun version), o exportacion a ONNX; llama.cpp y Ollama no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del hardware y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlsr1b-km-melanz-r1-s2024 | 962,6 M | no disponible | 18,59 % (validacion propia) | Apache 2.0 | Hugging Face |
| facebook/wav2vec2-xls-r-1b | ~1 B | no disponible | no disponible (modelo base) | Apache 2.0 | Hugging Face |
| whisper-large-v3 | 1,55 B | 30 s por ventana | no disponible en esta ficha | MIT | Hugging Face / OpenAI |
| facebook/mms-1b-all | ~1 B | no disponible | no disponible en esta ficha | CC-BY-NC 4.0 | Hugging Face |

La comparacion es orientativa: los WER no son directamente comparables porque dependen del conjunto de evaluacion, que en este caso no se especifica. Whisper y MMS cubren muchas mas lenguas, mientras que este modelo esta especializado en un dominio concreto.

## Limitaciones y advertencias

- La model card es automatica y no documenta el conjunto de entrenamiento, los idiomas ni el dominio de aplicacion; el uso en produccion exige validacion propia.
- El WER del 18,59 % es alto para estandares actuales de ASR y probablemente requiera revision humana.
- Riesgo de alucinacion y de transcripciones incorrectas en audio con ruido, acentos no vistos o vocabulario fuera del dominio.
- Sesgos desconocidos: al no publicarse la composicion del dataset, no se puede evaluar el sesgo de hablantes, genero o registro.
- Cobertura limitada a una unica lengua o variedad; no se debe usar como modelo multilingue general.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentacion sobre el dataset de entrenamiento puede plantear dudas sobre la procedencia de los datos.
- Solo 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- No hay garantias de mantenimiento ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shagufta/xlsr1b-km-melanz-r1-s2024
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-1b
- Documentacion de Wav2Vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Paper de XLS-R: https://arxiv.org/abs/2111.09296
- Paper original de Wav2Vec2: https://arxiv.org/abs/2006.11477
