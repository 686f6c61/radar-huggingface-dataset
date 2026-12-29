# wq2012/univ_full_conformer_large_arcface

## Resumen

`univ_full_conformer_large_arcface` es un modelo de extraccion de embeddings de voz (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos publicados de reconocimiento de hablante. El modelo toma audio a 16 kHz, aplica un frontend de 80 dimensiones Mel en escala logaritmica natural con VAD a nivel de trama y CMVN, y devuelve un vector de 256 dimensiones que representa la identidad del hablante; la verificacion se realiza por similitud coseno entre embeddings.

La arquitectura es un backbone Conformer de tamano "large" con pooling temporal atencional (ATP) y objetivo de entrenamiento ArcFace. El checkpoint tiene 22.005.636 parametros de inferencia (encoder mas cabeza de scoring) y fue entrenado sobre 12.193 hablantes y 464.557 enunciados limpios procedentes de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con aumento de datos MUSAN/RIR y perturbacion de velocidad. Se publica bajo licencia Apache 2.0.

Es relevante ahora porque el propio autor lo archiva como checkpoint legacy o baseline dentro del "FlaxSpeaker Ablation Zoo" (55 modelos) para comparaciones de paper y compatibilidad con codigo existente; para despliegues nuevos recomienda los seis modelos flagship de la coleccion principal de FlaxSpeaker (por ejemplo, variantes ERes2Conformer XL con adaptacion a diarizacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (backbone "large") con pooling temporal atencional (ATP) y cabeza de scoring coseno |
| Parametros totales | 22.005.636 (encoder + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento). Metadatos del Hub: 22.007.684 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No es un LLM. Entrada de audio con inferencia JAX enmascarada de hasta 3000 tramas (30 s); exportaciones TFLite con ventana fija sin mascara de 180 tramas (1,8 s) |
| Tipos de cuantizacion | Exportacion TFLite int8 (`model_int8.tflite`) y float32 (`model_fp32.tflite`) solo del encoder; pesos en SafeTensors y Flax Msgpack |
| Idiomas soportados | no disponible (el modelo opera sobre caracteristicas acusticas, no sobre texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite (`model_fp32.tflite`, `model_int8.tflite`) |

## Arquitectura y entrenamiento

El modelo es un encoder Conformer (convolucion + atencion) de tamano large que procesa tramas de audio de 80 dimensiones Mel a 16 kHz tras un frontend propio de `flaxspeaker.AudioFrontend` con VAD basado en energia por trama y normalizacion CMVN (no es un `AutoFeatureExtractor` de Hugging Face). Sobre las representaciones del encoder se aplica un pooling temporal atencional (ATP, repurposed del paper de identificacion de idioma arXiv:2202.12163) que produce un embedding de 256 dimensiones, y la supervision de entrenamiento usa ArcFace. La verificacion se realiza por similitud coseno, siguiendo el esquema PFAS (arXiv:2203.05642); el diseño tambien se apoya en GE2E (arXiv:1710.10467) y Dr-Vectors (arXiv:2104.01989).

El entrenamiento se realizo durante 81.000 pasos de gradiente con batch de 512 enunciados (unos 85,97 epocas), warmup de 3000 pasos y semilla 42, sobre el pool universal multi-corpus de 12.193 hablantes y 464.557 enunciados limpios (VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h), sin solapamiento de hablantes con los conjuntos de evaluacion retenidos. Se aplico aumento con perturbacion de velocidad de 3 vias y MUSAN/RIR. Los recortes de entrenamiento fueron variables `U(140, 200)` tramas con mascara de validez exacta; el fingerprint de perdida en paso 0 con el codigo actual (recortes variables) es 12,5421 frente a 12,5414 archivado, mientras que con recortes fijos de 200 tramas es 12,6062, lo que confirma la procedencia del entrenamiento. La desviacion tipica entre semillas del EER agrupado por 1 enunciado es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % con 8000 ensayos tiene una semianchura de unos 0,8 %.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones para verificacion e identificacion (pipeline `feature-extraction`).
- Verificacion de hablante por similitud coseno entre embeddings, con metricas EER, minDCF y ROC-AUC reportadas en `eval_results.json`.
- Evaluacion multi-dominio: incluye metricas con 1 y 3 enunciados y subconjunto de 10 hablantes de VoxCeleb1-O.
- Funcionamiento con audio de hasta 30 segundos (3000 tramas) en inferencia JAX enmascarada.
- Exportacion a TFLite (float32 e int8) del encoder para despliegue en dispositivos con ventana fija de 1,8 segundos.
- Sin capacidad de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un extractor de caracteristicas de audio.

## Casos de uso

- Verificacion biomedica de voz en control de acceso: comparar el embedding de una muestra contra el enrollamiento del usuario mediante similitud coseno, usando audio de hasta 30 s para reducir falsos positivos.
- Deteccion de fraude telefonico o suplantacion: puntuar la similitud entre la voz entrante y la del titular registrado; las metricas EER/minDCF orientadas a decisiones permiten fijar umbrales.
- Diarizacion y segmentacion de reuniones: generar embeddings por segmento y agruparlos por similitud coseno para etiquetar quien habla en cada tramo.
- Transcripcion atribuida a hablante en pipelines ASR: usar el modelo como modulo independiente que etiqueta los segmentos generados por un sistema de reconocimiento de voz.
- Investigacion y reproduccion de resultados: el checkpoint esta archivado como baseline en el Ablation Zoo para comparar ablaciones de arquitectura, pooling y funcion de perdida bajo las mismas condiciones.
- Despliegue en dispositivos con `model_int8.tflite`: inferencia de embeddings sobre ventanas de 1,8 s en entornos con recursos limitados, aceptando la perdida de fidelidad respecto a la inferencia JAX completa.
- Indexacion de archivos de audio por identidad: generar un embedding por fragmento de 1,8-30 s y almacenarlo en una base vectorial para busqueda por voz.

## Benchmarks y rendimiento

La model card indica que el archivo `eval_results.json` contiene las metricas de evaluacion multi-dominio (EER para 1 y 3 enunciados, minDCF, ROC-AUC, intervalos de confianza bootstrap al 95 % y subconjunto de 10 hablantes de VoxCeleb1-O), pero los valores numericos de las tablas no estan reproducidos en la informacion proporcionada. Ademas, los EER de las tablas principales provienen de inferencia JAX enmascarada de secuencia completa (hasta 3000 tramas), mientras que los modelos TFLite usan un recorte central de 180 tramas.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 22 millones de parametros, en float32 los pesos ocupan aproximadamente 88 MB, mas activaciones; la inferencia JAX puede ejecutarse en CPU en float32 segun la sonda de paso 0 descrita por el autor.
- GPU recomendadas: no disponible; el entrenamiento se realizo en TPU en bfloat16 segun la model card.
- Cabe en GPU de consumo: si, dado el tamano de 22 millones de parametros, en cualquier GPU moderna (no hay listado oficial de modelos recomendados).
- Opciones de despliegue: libreria propia `flaxspeaker` (PyPI) sobre JAX/Flax; exportaciones TFLite float32 e int8 mediante `jax2tf` para movil o edge. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La desviacion entre semillas del EER vario entre 0,08 y 0,41 % absoluto y la semianchura del CI bootstrap al 95 % con 8000 ensayos es de unos 0,8 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| `univ_full_conformer_large_arcface` | 22.005.636 | hasta 3000 tramas (30 s) en JAX; 180 tramas (1,8 s) en TFLite | Conformer large + ATP + ArcFace | Apache 2.0 | Legacy/baseline en Ablation Zoo |
| `univ_full_eres2conformer_xl_diar_adapt` | no disponible | no disponible | ERes2Conformer XL con adaptacion a diarizacion | Apache 2.0 (por confirmar) | Flagship recomendado |
| `univ_full_eres2conformer_xl_vox2_diar` | no disponible | no disponible | ERes2Conformer XL adaptado a VoxCeleb2 y diarizacion | Apache 2.0 (por confirmar) | Flagship recomendado |
| `univ_full_eres2conformer_base_diar` | no disponible | no disponible | ERes2Conformer base con adaptacion a diarizacion | Apache 2.0 (por confirmar) | Flagship recomendado |

Los datos concretos de rendimiento de estos modelos comparables no estan en la informacion disponible.

## Limitaciones y advertencias

- El autor lo marca explicitamente como checkpoint legacy/baseline: para despliegues nuevos recomienda los seis modelos flagship de la coleccion principal de FlaxSpeaker.
- No es un producto soportado oficialmente por Google; es una reimplementacion independiente basada solo en papers publicados, sin codigo ni datos propietarios.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face (`flaxspeaker.AudioFrontend`), lo que puede romper flujos estandar del Hub.
- Las exportaciones TFLite imponen una ventana fija sin mascara de 180 tramas (1,8 s) con recorte central, lo que reduce la fidelidad de los embeddings respecto a la inferencia JAX enmascarada sobre secuencias completas.
- Riesgo de degradacion fuera de dominio: el entrenamiento se realizo sobre VoxCeleb, CN-Celeb y LibriSpeech, por lo que el rendimiento con audio de far-field, microfonos de baja calidad o condiciones no representadas no esta documentado.
- La evaluacion publicada tiene incertidumbre de ~0,8 % en EER por bootstrap; las diferencias menores deben interpretarse con cautela.
- No apto para generacion de texto ni tareas multimodales distintas de audio; es solo un extractor de embeddings.
- Licencia Apache 2.0: uso comercial permitido, conservando el aviso de licencia y la atribucion; conviene revisar la licencia de los datasets usados en el entrenamiento para casos sensibles.
- Dado que se trata de biometria de voz, el desarrollo en produccion debe cumplir la normativa de proteccion de datos aplicable (RGPD) y contar con consentimiento de los sujetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_conformer_large_arcface
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
