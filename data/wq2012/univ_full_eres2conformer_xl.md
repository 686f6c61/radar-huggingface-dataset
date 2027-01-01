# wq2012/univ_full_eres2conformer_xl

## Resumen

`univ_full_eres2conformer_xl` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion en JAX/Flax de algoritmos clasicos de reconocimiento de hablante a partir de sus articulos publicados. El modelo resuelve tareas de verificacion e identificacion de hablante: dada una grabacion, devuelve un vector de 256 dimensiones que representa la identidad vocal y que puede compararse mediante similitud coseno.

Arquitecturalmente es un backbone `eres2conformer` en tamano `xl` con pooling temporal `catp` (attentive temporal pooling) y entrenamiento con objetivo Sub-Center ArcFace. Cuenta con 64.376.300 parametros de inferencia (64.485.852 en los metadatos del Hub) y un frontend de audio fijo de 80 dimensiones Mel a 16 kHz con VAD y CMVN a nivel de trama, lo que lo aleja de los procesadores `AutoFeatureExtractor` habituales de Hugging Face.

Es relevante ahora por su caracter abierto: licencia Apache 2.0, pesos en safetensors, conversiones a TFLite (fp32 e int8) y entrenamiento sobre un corpus multi-dominio (VoxCeleb, CN-Celeb y LibriSpeech) con 12.193 hablantes. No obstante, el propio autor lo marca como checkpoint legacy o baseline del FlaxSpeaker Ablation Zoo y recomienda variantes mas recientes para despliegues nuevos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`xl`) con pooling temporal `catp` (attentive temporal pooling) |
| Parametros totales | 64.376.300 (encoder + cabeza de scoring; excluye clasificador solo de entrenamiento); 64.485.852 segun metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como contexto de texto; entrada de audio en ventanas variables con mascara de validez, y exportacion TFLite con ventana fija de 180 tramas (1,8 s) |
| Tipos de cuantizacion | fp32 y int8 (exportaciones `model_fp32.tflite` y `model_int8.tflite` del encoder); pesos safetensors en precision nativa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Flax Msgpack (`flax_model.msgpack`), TFLite (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo combina un backbone Conformer con mecanismos de atencion mejorados (`eres2conformer`) y una cabeza de pooling `catp` inspirada en trabajo previo de identificacion de idioma, disenada para agregar informacion temporal en audio de duracion variable. La representacion final es un embedding de 256 dimensiones, y la verificacion se realiza con similitud coseno. El entrenamiento usa el objetivo Sub-Center ArcFace (K=3, scale=32, margin=0.32), que anade subcentros por clase para mejorar la separabilidad angular de los embeddings.

La cabecera de audio es un frontend de 80 coeficientes Mel en escala logaritmica natural a 16.000 Hz, con deteccion de actividad vocal (VAD) por energia a nivel de trama y normalizacion CMVN, implementado en `flaxspeaker.AudioFrontend` y no como `AutoFeatureExtractor` de Hugging Face. El entrenamiento se realizo en 145.000 pasos con batch de 512 y semilla 42, lo que equivale a unas 41,95 epocas sobre un conjunto de 12.193 hablantes y 1.708.852 emisiones limpias, ampliado con perturbacion de velocidad en 3 vias y corrupciones MUSAN/RIR. Los recortes de entrenamiento fueron variables en el rango U(140, 200) tramas con mascara de validez exacta; el propio autor documenta que la sonda CPU en float32 reproduce el step-0 loss archivado en TPU bfloat16 con una diferencia de 0,0007.

Curiosamente, los enlaces a articulos incluyen GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642), de los cuales se reutilizan o repurposan componentes y cabeceras de scoring. El checkpoint no es un producto oficialmente soportado por Google.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante (1-a-1) mediante similitud coseno, con metricas de referencia EER, minDCF y ROC-AUC.
- Identificacion de hablante (1-a-N) por comparacion de embeddings frente a una galeria.
- Procesamiento de audio de duracion variable con mascara de validez en inferencia JAX (el export TFLite usa ventana fija).
- Exportaciones a TFLite en fp32 e int8 para despliegue en dispositivos y entornos sin JAX.
- Compatibilidad con el ecosistema FlaxSpeaker (paquete en PyPI) y el resto del Ablation Zoo.
- No dispone de generacion de texto, tool calling, agentes ni vision; es un modelo puramente de representacion de voz.

## Casos de uso

- Verificacion de locutor en acceso biométrico: el modelo genera un embedding de 256 dimensiones por grabacion y se compara con el patron del usuario registrado mediante coseno, con umbral calibrado por EER.
- Enrolamiento y reconocimiento en centros de atencion telefonica: serviria para validar al cliente antes de operar con datos sensibles, aprovechando el entrenamiento multi-dominio sobre VoxCeleb, CN-Celeb y LibriSpeech.
- Diarizacion de reuniones y transcripciones: los embeddings sirven como entrada a pipelines de clustering para segmentar quien habla en cada tramo de una grabacion conjunta.
- Indexacion y busqueda de archivos de audio por voz: precomputar embeddings de archivos largos permite agrupar o recuperar grabaciones de un mismo hablante en archivos o plataformas.
- Deteccion de fraude y suplantacion: comparar la voz entrante con patrones conocidos para marcar llamadas sospechosas en sistemas de antifraude financiero.
- Control de calidad en datasets de voz: agrupar y deduplicar emisiones por hablante durante la construccion de corpus de entrenamiento o validacion.
- Integracion en aplicaciones moviles o embebidas: las exportaciones TFLite int8 permiten llevar la verificacion a dispositivos sin JAX en la frontera.

## Benchmarks y rendimiento

El repositorio publica `eval_results.json` con metricas multi-dominio (EER de 1 y 3 emisiones, minDCF, ROC-AUC, intervalos bootstrap al 95 % y subconjunto de 10 hablantes de VoxCeleb1-O). Sin embargo, en la informacion proporcionada no aparecen tablas de resultados numericos concretos con las cifras de esas metricas, solo la descripcion de que existen y de que se obtuvieron con inferencia JAX enmascarada de secuencia completa. Por disciplina editorial no se reproducen cifras que no figuran en los datos suministrados.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 64,4 M de parametros, los pesos ocupan aproximadamente 258 MB en fp32 y 129 MB en fp16/bfloat16; el pico de memoria depende de la longitud del audio enmascarado y del batch.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; A100/H100 solo tendrian sentido para evaluacion a gran escala o por lotes.
- Cabe en GPU de consumo: sí, practicamente en cualquier tarjeta consumer (RTX 4090, 3090, 3060, e incluso iGPUs via CPU).
- Opciones de despliegue: JAX/Flax con el paquete `flaxspeaker`; TFLite (fp32 e int8) para Android/Linux embebido; ONNX y `tflite` figuran entre las etiquetas del Hub, aunque la informacion disponible no detalla el contenido exacto de esas variantes.
- Latencia y throughput estimados: no disponibles; la ventana fija de TFLite es de 180 tramas (1,8 s), lo que da una idea del coste minimo por inferencia en estos exports.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_xl` | 64,4 M (inferencia) | Audio variable con mascara; TFLite fijo 180 tramas | Sub-Center ArcFace, coseno | Apache 2.0 | Hugging Face, GitHub, PyPI |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` | no disponible | no disponible | no disponible | Apache 2.0 (asumida, no verificada) | Variante recomendada por el autor para diarizacion |
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | no disponible | no disponible | no disponible | Apache 2.0 (asumida, no verificada) | Variante recomendada por el autor para diarizacion Vox2 |
| `wq2012/univ_full_eres2conformer_base_diar` | no disponible | no disponible | no disponible | Apache 2.0 (asumida, no verificada) | Variante base recomendada para diarizacion |

Para alternativas externas en la misma categoria (embeddings de hablante, tipo x-vector, ECAPA-TDNN o WavLM-based speaker), no dispongo de datos verificados en la informacion suministrada, por lo que no se ofrecen cifras comparativas.

## Limitaciones y advertencias

- Checkpoint legacy o baseline: el propio autor lo archiva en el Ablation Zoo y recomienda modelos mas recientes del catalogo principal para despliegues nuevos.
- No es un producto oficialmente soportado por Google; la reimplementacion procede solo de articulos publicados.
- Riesgo de alucinacion en el sentido de falsos positivos o falsos negativos en la verificacion: la calidad depende del umbral coseno elegido, del SNR y de si el audio esta fuera de dominio respecto a VoxCeleb, CN-Celeb y LibriSpeech.
- Frontend no estandar: no es un `AutoFeatureExtractor` de Hugging Face, por lo que no se integra directamente en pipelines estandar de Hugging Face sin usar `flaxspeaker.AudioFrontend`.
- Diferencia entre entrenamiento e inferencia exportada: el export TFLite usa ventana fija de 1,8 s y no aplica mascara; las metricas publicadas provienen de inferencia JAX enmascarada, por lo que los resultados en TFLite pueden diferir.
- Estabilidad estadistica: los intervalos bootstrap al 95 % rondan 0,8 puntos porcentuales en EER de 1 emision, y la variabilidad entre semillas es de 0,08 a 0,41 puntos absolutos; no conviene sobreinterpretar diferencias menores.
- Idiomas soportados no declarados explicitamente en los metadatos; el corpus de entrenamiento incluye CN-Celeb (voz en chino) y LibriSpeech (ingles), pero no se certifica cobertura multilingue.
- Licencia Apache 2.0: permisiva para uso comercial, sin restriccion explicita adicional, pero verificar siempre la adecuacion al uso concreto en sistemas de identificacion biometrica segun normativa aplicable (RGPD, regulacion biometrica local).

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Variante recomendada: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Variante recomendada: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Variante recomendada: https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper (arxiv:2612.45261, referenciado en las etiquetas del modelo): https://arxiv.org/abs/2612.45261
