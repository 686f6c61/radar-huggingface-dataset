# wq2012/univ_full_eres2conformer_v2_large

## Resumen

`univ_full_eres2conformer_v2_large` es un modelo de extracción de embeddings de hablante (speaker verification y speaker recognition) desarrollado por el autor de usuario `wq2012` dentro de la familia FlaxSpeaker. Implementa una arquitectura ERes2Conformer en su variante `large`, con pooling temporal CATP y un objetivo de entrenamiento Sub-Center ArcFace, y produce representaciones de dimensión 256 para verificación por similitud coseno. Cuenta con 36,4 millones de parámetros y está entrenado sobre un corpus universal multi-dominio que combina VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h (12.193 hablantes y 1,7 millones de enunciados limpios, ampliados con MUSAN, RIR y perturbación de velocidad).

El checkpoint se distribuye como parte del FlaxSpeaker Ablation Zoo, una colección de 55 modelos orientada a comparaciones de ablación y reproducibilidad de paper. El propio autor lo etiqueta como legacy/baseline y recomienda, para nuevos despliegues en producción, usar alguna de las seis variantes flagship de la colección principal FlaxSpeaker. No obstante, la licencia Apache 2.0 y la disponibilidad de pesos en safetensors, Msgpack de Flax y exports TFLite (fp32 e int8) lo hacen utilizable como componente de pipelines de diarización, control de acceso por voz o índices de similitud de hablante.

Es relevante ahora porque propone una reimplementación desde cero en JAX/Flax, basada únicamente en papers publicados y sin datos ni código propietarios, de algoritmos clásicos de reconocimiento de hablante (GE2E, Dr-Vectors, ATP y PFAS). Para investigadores que necesitan un baseline abierto, reproducible y de entrenamiento documentado (162.000 pasos, batch 512, semilla 42) en el ámbito de speaker embeddings, este checkpoint cubre esa necesidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer `large` (backbone convolucional-recursivo-transformer) con pooling temporal CATP y cabeza Sub-Center ArcFace |
| Parametros totales | 36.324.302 en inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento); 36.402.318 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de texto; entrada de audio con ventana exportada TFLite fija de 180 frames (1,8 s) a 16 kHz, y evaluacion con secuencia completa enmascarada |
| Tipos de cuantizacion | Export TFLite fp32 (`model_fp32.tflite`) e int8 (`model_int8.tflite`), solo para el encoder; pesos en float32/nativos de JAX |
| Idiomas soportados | No disponibles en metadatos; el training incluye datos en ingles (VoxCeleb, LibriSpeech) y chino (CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`) y TFLite (`model_fp32.tflite`, `model_int8.tflite`) |

## Arquitectura y entrenamiento

El backbone es ERes2Conformer en variante `large`, una arquitectura que combina bloques convolucionales/recursivos con bloques de atención tipo Conformer sobre características de audio, pensada originalmente para tareas de reconocimiento de hablante y extraccion de embeddings. Sobre las representaciones del encoder se aplica un pooling temporal atencional denominado `catp` (basado en Attentive Temporal Pooling, originalmente propuesto para identificacion de idioma en speech de formato largo) y una cabeza de entrenamiento Sub-Center ArcFace (Deng et al. 2020) con K=3 subcentros por hablante, scale=32 y margin=0,32. La verificacion en inferencia se hace por similitud coseno entre embeddings de 256 dimensiones.

El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino `flaxspeaker.AudioFrontend`: 80 dimensiones Mel en logaritmo natural a 16 kHz, con VAD a nivel de frame por energia y normalizacion CMVN a nivel de utterance. El entrenamiento se realizo durante 162.000 pasos de gradiente con batch de 512 utterances (warmup de 2.500 pasos, semilla 42, aproximadamente 46,74 epocas sobre el pool), con recortes de longitud variable U(140, 200) frames y mascara de validez exacta en el pipeline por defecto. El mismo checkpoint fue entrenado sobre 12.193 hablantes y 1.708.852 enunciados limpios con ampliacion 3-way de perturbacion de velocidad mas MUSAN y RIR, con solapamiento nulo de hablantes frente a los conjuntos de evaluacion.

Los papers de referencia citados por el autor son GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642). El checkpoint se caracteriza por se una reimplementacion desde cero en JAX/Flax con solo papers publicados y sin datos propietarios; la reproduccion en CPU float32 del loss del paso 0 se sitúa a 0,0047 del valor archivado en TPU bfloat16.

## Capacidades

- Extraccion de embeddings de hablante de dimension 256 (feature-extraction sobre audio).
- Verificacion de hablante por similitud coseno entre embeddings.
- Reconocimiento e identificacion de hablante en conjuntos multiclase.
- Entrenado sobre dominios mixtos (audio en sala, telefonia, YouTube y lectura limpia en inglés y chino) para robustez multi-dominio.
- Entrada de audio con VAD por energia a nivel de frame y CMVN, integrados en el frontend `flaxspeaker.AudioFrontend`.
- Exportaciones TFLite fp32 e int8 del encoder para despliegues ligeros con ventana fija de 180 frames (1,8 s).
- No dispone de tool calling, function calling, razonamiento multi-paso ni control por instrucciones: es un modelo puramente de extraccion de caracteristicas de audio.
- Capacidades multilingues: no disponibles oficialmente; el entrenamiento abarca ingles y chino.

## Casos de uso

- Control de acceso por voz en aplicaciones corporativas: se extrae el embedding de la locucion del usuario con el encoder y se compara con el embedding de referencia por similitud coseno; es adecuado porque el modelo esta entrenado sobre corpus multi-dominio con VAD integrado y genera embeddings de 256 dimensiones utilizables como plantilla de verificacion.
- Diarizacion de reuniones: los embeddings por ventana alimentan un paso de clustering (agglomerativo, spectral o similar) para segmentar quien habla en cada tramo; encaja por su robustez a distinta duracion de segmento y por la ventana fija de 1,8 s en la exportacion TFLite.
- Aplicaciones móviles o embebidas: la exportacion `model_int8.tflite` con entrada `[1, 180, 80]` a `[1, 256]` permite ejecutar extraccion de embeddings en dispositivos sin GPU, con pasos de 1,8 s, suficiente para kioscos o autenticacion de voz en local.
- Indexacion y busqueda de audio por hablante: el embedding de 256 dimensiones se indexa en un motor vectorial (FAISS, Qdrant, pgvector) para recuperar apariciones de un mismo hablante en archivos largos, archivosc corporativos o podcasts.
- Antifraude en call centers: comparacion contra una base de hablantes conocidos para detectar reincidencias o comprobar identidad, con umbral de coseno calibrable a partir de los resultados EER y minDCF publicados en `eval_results.json`.
- Investigacion en reproduccion de papers de speaker recognition: el checkpoint sirve como baseline reproducible (Steam 0 fingerprint conocido, semilla 42, evaluacion multi-dominio con bootstrap de 8.000 ensayos) para comparar cambios de arquitectura en FlaxSpeaker.
- Preprocesado para modelos posteriores: los embeddings de hablante pueden alimentar sistemas de traduccion/asistión condicionados por hablante o analisis de agrupamiento para transcripcion por roles (speaker-attributed ASR).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el archivo `eval_results.json` con metricas multi-dominio (1-utt y 3-utt EER, minDCF, ROC-AUC, intervalos bootstrap al 95 % y subconjunto de 10 hablantes de VoxCeleb1-O), pero los valores numericos no aparecen en la informacion suministrada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 145 MB en float32 para los 36,4 millones de parametros, mas overhead de activaciones y buffers de audio; en la practica cabe en cualquier GPU consumer con holgura.
- GPU recomendadas: no requiere GPU dedicada; puede correr en CPU para inferencia offline. Para lotes grandes o entrenamiento/ajuste fino es recomendable A100, H100 o L4, y cualquier GPU consumer (RTX 3060 o superior).
- Cabe en GPU consumer: si, cualquier RTX 20xx o superior, e incluso en iGPU y dispositivos moviles mediante la exportacion TFLite int8.
- Opciones de despliegue: JAX/Flax nativo con la libreria `flaxspeaker` (via PyPI), TFLite Runtime (`model_fp32.tflite` y `model_int8.tflite`) y serializacion SafeTensors para otros frameworks. No hay integracion documentada con vLLM, llama.cpp, Ollama o TGI (no son aplicables a un modelo de embeddings de audio).
- Latencia y throughput estimados: no disponible en la informacion suministrada. Se puede estimar que el encoder procesa ventanas de 1,8 s en decenas de milisegundos en GPU consumer, pero no hay cifras oficiales publicadas en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Objetivo | Licencia | Origen |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_v2_large` | 36,3 M | Evaluacion con secuencia completa; exportacion TFLite fija a 1,8 s | Sub-Center ArcFace, pooling CATP, similitud coseno | Apache 2.0 | Reimplementacion JAX/Flax de ERes2Conformer |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` | No disponible | No disponible | Variante XL adaptada a diarizacion | Apache 2.0 | Familia FlaxSpeaker (flagship) |
| `wq2012/univ_full_eres2conformer_base_diar` | No disponible | No disponible | Variante base adaptada a diarizacion | Apache 2.0 | Familia FlaxSpeaker (flagship) |
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | No disponible | No disponible | Variante XL entrenada con VoxCeleb2 y adaptada a diarizacion | Apache 2.0 | Familia FlaxSpeaker (flagship) |

La informacion suministrada no contiene resultados comparativos contra familias externas como WavLM, ECAPA-TDNN o ERes2Net original de Alibaba, por lo que la comparativa numerica con esas alternativas queda como no disponible.

## Limitaciones y advertencias

- Checkpoint etiquetado por el propio autor como legacy/baseline del Ablation Zoo; para nuevos despliegues en produccion recomienda una de las seis variantes flagship de la coleccion principal FlaxSpeaker.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face: hay que usar `flaxspeaker.AudioFrontend` (Mel de 80 dimensiones en log natural a 16 kHz, VAD por energia y CMVN) o el pipeline equivalente, o los resultados se degradan.
- Las exportaciones TFLite tienen entrada fija y sin mascara de 180 frames (1,8 s); los EER publicados corresponden a la inferencia JAX con secuencia completa enmascarada, no a los TFLite exportados.
- El modelo produce embeddings, no texto ni decisiones finales de aceptacion/rechazo: el umbral de similitud coseno debe calibrarse sobre los datos del despliegue.
- Idiomas soportados no declarados oficialmente; el entrenamiento se ha hecho con datos en ingles y chino, por lo que el rendimiento en otros idiomas no esta garantizado.
- Riesgo de sesgo por composicion del corpus (principalmente VoxCeleb, CN-Celeb y LibriSpeech, con sesgo hacia hablantes adultos y dominios de audio especificos); no hay analisis de equidad demografica en la informacion disponible.
- La ventana de evaluacion de 8.000 ensayos bootstrap da una anchura de intervalo al 95 % de aproximadamente 0,8 % en EER, otros datos de dispersion entre semillas se mueven en 0,08-0,41 % absoluto; las comparaciones de mejoras menores que esas cifras no son significativas.
- Licencia Apache 2.0: uso comercial permitido con atribucion y manteniendo avisos; no incluye patentes ni garantias.
- Aviso del autor: este checkpoint no es un producto oficialmente soportado por Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_v2_large
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Variante flagship recomendada (XL diar): https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Variante flagship recomendada (XL vox2 diar): https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Variante flagship recomendada (base diar): https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
