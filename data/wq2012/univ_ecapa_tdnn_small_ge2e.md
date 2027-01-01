# wq2012/univ_ecapa_tdnn_small_ge2e

## Resumen
`univ_ecapa_tdnn_small_ge2e` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP, PFAS). Su funcion es convertir un fragmento de audio de voz en un vector de 192 dimensiones que puede compararse mediante similitud coseno para verificar o identificar hablantes.

El modelo emplea una arquitectura ECAPA-TDNN en su variante `small`, con pooling temporal atencional (`asp`) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos. Tiene 1.684.418 parametros de inferencia (encoder mas cabeza de scoring; se excluyen los pesos del clasificador que solo se usan en entrenamiento) y fue entrenado con 4.600 pasos sobre un corpus controlado de 381 hablantes y 9.447 enunciados procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1.

Es relevante ahora como checkpoint de ablacion reproducible y ligero: forma parte del FlaxSpeaker Ablation Zoo (55 modelos) y esta pensado para tablas comparativas controladas en investigacion, no como modelo de produccion. Su tamano reducido y su compatibilidad con SafeTensors, JAX y TFLite lo hacen util para prototipos y experimentos de bajo coste, aunque su rendimiento absoluto queda acotado por la diversidad de hablantes del corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (`small`) con pooling temporal atencional (`asp`) |
| Parametros totales | 1.684.418 de inferencia (encoder + cabeza de scoring); el metadato del Hub indica 1.690.176 pesos completos |
| Parametros activos | no disponible (no es Mixture of Experts) |
| Longitud de contexto | no aplica: entrada de audio con recortes variables de 90 a 180 frames |
| Tipos de cuantizacion | no disponible (se distribuye en SafeTensors; la libreria soporta Flax, JAX y TFLite) |
| Idiomas soportados | no disponible en la informacion del modelo; datos de entrenamiento en ingles/chino de LibriSpeech, CN-Celeb2 y VoxCeleb1 |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`); exportaciones JAX/Flax y TFLite en la libreria |
| Dimension de embedding | 192 |
| Funcion de perdida | GE2E softmax (Wan et al. 2018, Eq. 6, centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | 80 mel-log-natural @ 16 kHz + VAD por energia a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`) |
| Datasets de entrenamiento | LibriSpeech + CN-Celeb2 + VoxCeleb1 (381 hablantes, 9.447 enunciados) |
| Presupuesto de entrenamiento | 4.600 pasos x 32 enunciados (8 hablantes x 4), ~15,58 epocas, semilla 42 |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura ECAPA-TDNN en configuracion `small`, con pooling temporal atencional estadistico (`asp`) en lugar de los pooling statisticos basicos de la version original. El frontend convierte el audio a 80 dimensiones de mel logaritmico natural a 16 kHz, aplica deteccion de actividad de voz (VAD) por energia a nivel de frame y normaliza con CMVN antes de alimentar la red. El entrenamiento utiliza un objetivo GE2E softmax con centroides leave-one-out exactos y mini-batches de 32 enunciados (8 hablantes x 4 enunciados), con recortes de longitud variable entre 90 y 180 frames y mascara de validez exacta.

El checkpoint se entreno hasta convergencia (con un margen de seguridad de 2 epocas sobre el punto de codo) sobre un subconjunto controlado de 381 hablantes y 9.447 enunciados, no sobre el corpus completo. La progresion del EER pooled universal fue de 28,32 % (1-utt) y 25,27 % (3-utt) en el paso 400, a 18,35 % y 14,80 % en el paso 4000, y 17,62 % y 14,07 % en el paso 4600. La desviacion estandar entre semillas 0-2 es de 0,08-0,41 % absoluto y el intervalo de confianza bootstrap al 95 % (8.000 ensayos) es de aproximadamente 0,8 %. La libreria FlaxSpeaker es una reimplementacion desde cero en JAX/Flax basada en los papers GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163) y PFAS (arXiv:2203.05642).

## Capacidades
- Extraccion de embeddings de hablante de 192 dimensiones para verificacion e identificacion.
- Puntuacion por similitud coseno para tareas de speaker verification.
- Soporte de metricas de evaluacion EER, minDCF y ROC-AUC, segun los metadatos del modelo.
- Compatibilidad con JAX, Flax, SafeTensors y TFLite para despliegue en distintos entornos.
- Entrenamiento multiespacio (ingles y chino) gracias a la combinacion de LibriSpeech, CN-Celeb2 y VoxCeleb1.
- Capacidades de clustering y comparativa de embeddings derivadas del scorer coseno.
- No soporta generacion de texto, razonamiento, vision ni tool calling.

## Casos de uso
- Verificacion de locutor en sistemas de acceso: el modelo genera un embedding del audio entrante y se compara por similitud coseno con el embedding de referencia; su tamano reducido (1,68 M parametros) permite ejecucion en CPU o dispositivos embebidos.
- Identificacion de hablante en llamadas: segmentar la grabacion con el VAD integrado, extraer embeddings por segmento y agrupar por similitud coseno para asignar voces.
- Diarizacion basica de reuniones: extraer embeddings cada pocos segundos y aplicar clustering (por ejemplo, k-means) para separar participantes en una transcripcion.
- Control de alta de voz en aplicaciones de autenticacion: comprobar que la voz registrada coincide con la declarada antes de activar servicios sensibles.
- Investigacion comparativa en ablaciones: su condicion de checkpoint de ablacion permite comparar variantes de arquitectura, pooling y perdida bajo un corpus y protocolo controlados.
- Portabilidad a dispositivos con TFLite: su pequeno tamano y la exportacion a TFLite facilitan el despliegue en movil o IoT para tareas de hablante en local.
- Analisis forense preliminar de audios: uso de embeddings para medir la probabilidad de que dos fragmentos correspondan al mismo hablante en una fase exploratoria.

## Benchmarks y rendimiento
Los datos disponibles son los del propio proceso de entrenamiento y evaluacion reportado por el autor:

| Metrica | Paso 400 | Paso 4000 | Paso 4600 (final) |
|---|---|---|---|
| EER pooled, 1-utt | 28,32 % | 18,35 % | 17,62 % |
| EER pooled, 3-utt | 25,27 % | 14,80 % | 14,07 % |

Referencias externas citadas por el autor (no comparables directamente): sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O (Desplanques et al., 2020) y sistemas de menos de 1 M de parametros ~2 % (Wang et al., EfficientTDNN, 2022). El autor advierte que estos modelos usan corpus mucho mayores (5.994 hablantes, ~1,1 M de enunciados) y que este checkpoint esta entrenado sobre 381 hablantes (<=25 enunciados por hablante). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja, inferior a 100 MB con 1,68 M de parametros en FP32; el tamano del repositorio es de 0,1 GB.
- GPU recomendadas: cualquier GPU moderna; el modelo se entreno en CPU, por lo que se ejecuta sin problemas en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, entre otras) y en dispositivos sin GPU.
- Opciones de despliegue: JAX/Flax nativo, exportacion a TFLite, integracion con la libreria FlaxSpeaker; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de audio, no de texto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano reducido del modelo, la latencia sera dominada por el preprocesado de audio y no por la red.

## Comparativa con modelos similares

| Modelo | Parametros | Representacion | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_ecapa_tdnn_small_ge2e` (wq2012) | 1,68 M (inferencia) | 192 dim, coseno | 381 hablantes, 9.447 enunciados | Apache 2.0 | Hugging Face, GitHub, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20,8 M (version original) | 192 dim | VoxCeleb2-dev (~1,1 M enunciados) | no disponible | paper / implementaciones de terceros |
| EfficientTDNN (Wang et al., 2022) | <1 M | no disponible | VoxCeleb2-dev | no disponible | paper |
| Otros modelos del FlaxSpeaker Ablation Zoo | variable, ~1,7 M en la familia small | 192 dim | mismo corpus controlado | Apache 2.0 | Hugging Face |

La comparativa directa con los modelos de la literatura no es homogenea: los modelos citados se entrenaron sobre VoxCeleb2-dev con miles de hablantes, mientras que este checkpoint lo hizo sobre 381 hablantes y esta destinado a comparaciones relativas dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias
- No es un producto oficialmente soportado por Google; es una reimplementacion desde cero en JAX/Flax.
- El EER absoluto (17,62 % a 1-utt y 14,07 % a 3-utt) es muy superior al de sistemas industriales (~0,9-2 %) porque el corpus de entrenamiento tiene pocos hablantes (381) y pocos enunciados por hablante (<=25).
- Sesgos conocidos no disponibles; no obstante, los datos de entrenamiento combinados de LibriSpeech, CN-Celeb2 y VoxCeleb1 pueden introducir sesgos de dominio, genero y acento que no se han analizado en la informacion disponible.
- Riesgo de confusion de hablantes desconocido a priori; el modelo no esta calibrado para umbrales de decision en produccion.
- No es un modelo de proposito general: no genera texto ni realiza tareas fuera del reconocimiento y extraccion de hablante.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el autor recomienda usar los seis modelos full-data de la coleccion principal de FlaxSpeaker para produccion.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, por lo que la integracion exige usar `flaxspeaker.AudioFrontend` y respetar la configuracion de VAD y CMVN.
- La reproducibilidad depende de la configuracion de recortes variables (`U(90, 180)`), tal como documenta el autor; evaluar con recortes fijos de 180 frames altera el fingerprint de perdida en el paso 0.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_ecapa_tdnn_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Paper citado en los tags arXiv:2612.45261: https://arxiv.org/abs/2612.45261
