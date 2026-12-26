# wq2012/univ_full_eres2conformer_large

## Resumen

`univ_full_eres2conformer_large` es un modelo de extraccion de embeddings de locutor (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Implementa en JAX/Flax, y desde cero, la arquitectura ERes2Conformer en su variante grande, pensada para tareas de verificacion e identificacion de locutor (speaker verification y speaker recognition). No es un producto oficial de Google, sino una reimplementacion abierta basada en articulos publicados (GE2E, Dr-Vectors, ATP y PFAS).

El problema que resuelve es la generacion de representaciones de 256 dimensiones que permitan comparar dos grabaciones de audio y decidir si pertenecen al mismo hablante mediante similitud coseno. Con 31,8 millones de parametros de inferencia (32,2 M en total incluyendo cabezas de entrenamiento) y un entrenamiento sobre 12.193 locutores y 972.254 enunciados limpios, se posiciona como un modelo universal multilingue y multi-dominio, cubriendo VoxCeleb, CN-Celeb y LibriSpeech.

Es relevante ahora porque combina pesos en SafeTensors y Flax Msgpack con exportaciones a TensorFlow Lite en FP32 e INT8, ademas de un cohorte de calibracion AS-Norm y un calibrador QMF incluidos en el repositorio. Esto permite desplegar verificacion de locutor calibrada tanto en JAX como en entornos reducidos, sin necesidad de reentrenamiento ni de datos propietarios de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (large), backbone tipo Conformer con pooling temporal catp |
| Parametros totales | 31.906.992 (metadatos Hub); 31.834.352 de inferencia segun la model card (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 3000 frames (30 s) en inferencia JAX con mascara; exportaciones TFLite con ventana fija de 180 frames (1,8 s) |
| Tipos de cuantizacion | FP32 y INT8 (exportaciones TFLite); pesos nativos en FP32 (safetensors y msgpack) |
| Idiomas soportados | no disponible (datos de entrenamiento en ingles y chino: LibriSpeech, VoxCeleb, CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Flax msgpack, TFLite (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ERes2Conformer de tamano grande con pooling temporal atencional de tipo catp (attentive temporal pooling, repurposed de un articulo de identificacion de idioma) que colapsa la secuencia en un embedding de 256 dimensiones. La parte de verificacion usa similitud coseno, y el objetivo de entrenamiento es Sub-Center ArcFace (K=3, escala 32, margen 0,3). El frontend de audio es Mel de 80 dimensiones en escala logaritmica natural a 16 kHz, con VAD a nivel de frame por energia y CMVN, implementado en `flaxspeaker.AudioFrontend` y no como un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo durante 93.000 pasos con batch de 512 y warmup de 2000, lo que equivale a unas 46,87 epocas sobre un pool de 12.193 locutores y 972.254 enunciados limpios provenientes de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con aumento por perturbacion de velocidad triple, MUSAN y RIR, y sin solapamiento de locutores con los conjuntos de evaluacion. El checkpoint se entreno con recortes variables U(140, 200) frames y mascara de validez exacta (`variable_length_training: true`), con semilla 42. La evaluacion con el codigo actual reproduce las metricas archivadas en `eval_results.json`, y la desviacion estandar entre semillas 0-2 de EER agrupada por locutor es de 0,08-0,41 % absoluto (con un intervalo bootstrap del 95 % de +/-0,8 % en 8000 ensayos), lo que da una idea de la estabilidad del resultado.

## Capacidades

- Extraccion de embeddings de locutor de 256 dimensiones para verificacion (1-a-1) e identificacion (1-a-N).
- Verificacion por similitud coseno con modelo de scoring PFAS.
- Calibracion de puntuaciones fuera de la caja mediante cohorte AS-Norm zero-VoxCeleb1 y calibrador QMF en NumPy.
- Entrada de audio de hasta 30 s en JAX con mascara de validez; entrada fija de 1,8 s en TFLite.
- VAD integrado basado en energia por frame y normalizacion CMVN.
- No soporta vision, audio general ni generacion de texto: la tarea es exclusivamente de extraccion de features.
- No hay informacion sobre tool calling, agentes, modo thinking ni otro tipo de capacidades adicionales.

## Casos de uso

- Verificacion biometrica de locutor en atencion telefonica: con hasta 30 s de audio en JAX, se comparan grabaciones entrantes contra embeddings de referencia y se aplica el calibrador QMF para obtener una puntuacion con umbral calibrado.
- Control de acceso por voz en aplicaciones privadas: el modelo produce embeddings de 256 dimensiones que se almacenan y comparan con similitud coseno en un sistema 1-a-1, reduciendo el coste frente a modelos de reconocimiento de habla generales.
- Identificacion de hablantes en grabaciones multi-participante: usando una segmentacion previa (diarizacion), el modelo genera un embedding por segmento y agrupa por similitud.
- Deteccion de fraude por suplantacion en call centers: comparar en pocos segundos si dos llamadas provienen del mismo locutor, con las exportaciones INT8 a 1,8 s como alternativa de baja latencia.
- Indexado y busqueda de archivos de audio por voz: el modelo actua como codificador para construir un indice vectorial de 256 dimensiones que permita recuperar todas las grabaciones de un hablante.
- Despliegue en dispositivos embebidos o moviles: las exportaciones TFLite FP32 e INT8 con ventana de 180 frames permiten integrar la verificacion en apps locales sin servidor (EER de 2,38 % / 2,41 % en VoxCeleb1-O con recorte central de 180 frames).
- Evaluacion comparativa en investigacion sobre reconocimiento de locutor: el repositorio incluye resultados de EER, minDCF y ROC-AUC con intervalos bootstrap, util para reproducir y comparar con otros sistemas.

## Benchmarks y rendimiento

La model card reporta, para VoxCeleb1-O con recorte central de 180 frames y exportaciones TFLite, los siguientes valores de EER a 1-utt:

| Modelo / formato | EER 1-utt (VoxCeleb1-O, 180-frame) | Similitud coseno media vs JAX |
|---|---|---|
| JAX, secuencia completa con mascara | 0,84 % | referencia |
| TFLite FP32 | 2,38 % | >= 0,9999 (medido en 180 frames) |
| TFLite INT8 | 2,41 % | 0,999707 frente a FP32 |

Los datos completos de EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos bootstrap del 95 % y subconjunto de 10 locutores de VoxCeleb1-O estan en `eval_results.json` del repositorio, pero no se han trasladado a esta ficha. No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.), puesto que el modelo no es de texto.

## Requisitos de hardware

- VRAM para inferencia en JAX/Flax (FP32): aproximadamente 0,13 GB solo en pesos (31,8 M parametros), mas activaciones y buffers; con un batch pequeno y secuencias de hasta 30 s cabria en cualquier GPU consumer a partir de 8 GB.
- Exportaciones TFLite FP32 e INT8: dimensionadas para entrada `[1, 180, 80]` y salida `[1, 256]`, aptas para CPU, moviles y dispositivos embebidos.
- GPU recomendadas: no hay requisitos especificos documentados; para entrenamiento se menciona TPU y bfloat16 en la model card, pero no se publican detalles de inferencia.
- Opciones de despliegue: `flaxspeaker >= 0.9.0` con `load_pretrained` (JAX/Flax), TensorFlow Lite mediante `jax2tf`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos alternativos de verificacion de locutor (por ejemplo, ECAPA-TDNN, WavLM-based o los propios ERes2Conformer originales) con los que comparar parametros, contexto o EER. Los articulos citados en la model card (GE2E, Dr-Vectors, ATP, PFAS) son referencias metodologicas, no modelos comparables con metricas publicadas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| univ_full_eres2conformer_large | 31,8 M de inferencia | hasta 30 s en JAX; 1,8 s en TFLite | Apache 2.0 | Hugging Face + GitHub + PyPI |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementacion en JAX/Flax escrita a partir de articulos publicados.
- Las metricas de las tablas principales provienen de inferencia JAX con secuencia completa y mascara (hasta 3000 frames); las exportaciones TFLite solo ven un recorte central de 180 frames, lo que degrada el EER de 0,84 % a 2,38 % (FP32) y 2,41 % (INT8) en VoxCeleb1-O.
- El frontend de audio es `flaxspeaker.AudioFrontend`; no es compatible por defecto con `AutoFeatureExtractor` de Hugging Face y requiere el paquete `flaxspeaker >= 0.9.0`.
- El cohorte AS-Norm y el calibrador QMF estan disenados como zero-VoxCeleb1; su comportamiento fuera de los dominios de entrenamiento (ingles, chino, condiciones de studio vs. telefonicas) no esta documentado.
- No se especifican los idiomas soportados en los metadatos del Hub, aunque los datos de entrenamiento son principalmente en ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- Existe riesgo de alucinacion en el sentido de falsos positivos en verificacion cuando los umbrales no estan calibrados; por eso el repositorio incluye el calibrador QMF.
- Licencia Apache 2.0: uso comercial permitido con atribucion y cumplimiento de la licencia; sin embargo, no se documentan restricciones adicionales ni datos de sesgo demografico (edad, genero, acento).

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_large
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Articulo GE2E: https://arxiv.org/abs/1710.10467
- Articulo Dr-Vectors: https://arxiv.org/abs/2104.01989
- Articulo ATP: https://arxiv.org/abs/2202.12163
- Articulo PFAS: https://arxiv.org/abs/2203.05642
