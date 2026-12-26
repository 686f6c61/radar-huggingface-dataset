# wq2012/ls_ecapa_tdnn_small_ge2e

## Resumen

`ls_ecapa_tdnn_small_ge2e` es un modelo de extraccion de embeddings de hablante (speaker embedding) desarrollado por `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de locutor. Implementa una arquitectura ECAPA-TDNN en su variante `small`, entrenada con una funcion de perdida GE2E softmax y evaluada mediante similitud coseno, y produce vectores de dimension 192 para tareas de verificacion e identificacion de hablante.

El checkpoint es de proposito limitado: se entreno sobre un subconjunto reducido de LibriSpeech (232 hablantes, 5.788 enunciados) durante 2.400 pasos de gradiente (aproximadamente 13,27 epocas), con el objetivo de servir como referencia reproducible dentro de un benchmark controlado, no como sistema de produccion. El propio autor advierte explicitamente de que no es una reproduccion a escala de los resultados de los papers originales, que se entrenaron sobre VoxCeleb2-dev con miles de hablantes.

Su relevancia practica esta en el ecosistema: es una implementacion limpia, licenciada Apache 2.0, con pesos en SafeTensors, serializacion nativa Flax Msgpack y exportaciones TFLite (fp32 e int8) del encoder, lo que permite estudiar y desplegar un pipeline completo de verificacion de locutor en un entorno de recursos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (`small`) con pooling temporal `asp` y cabeza de verificacion coseno |
| Parametros totales | 1.690.176 (metadatos del Hub); 1.684.418 en el encoder mas la cabeza de scoring, excluyendo el clasificador de entrenamiento |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la exportacion TFLite usa ventanas fijas de 180 frames (1,8 s) sin mascara |
| Tipos de cuantizacion | FP32 y INT8 (exportaciones TFLite del encoder); SafeTensors y Msgpack en precision nativa |
| Idiomas soportados | No disponibles; entrenado solo con LibriSpeech (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors`, `flax_model.msgpack`, `model_fp32.tflite`, `model_int8.tflite` |
| Dimension de salida (embedding) | 192 |
| Objetivo de entrenamiento | GE2E softmax (Ecuacion 6 de Wan et al. 2018, centroides exactos leave-one-out) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel de 80 dimensiones con logaritmo natural a 16.000 Hz, VAD por energia a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Datasets de entrenamiento | LibriSpeech ASR (232 hablantes, 5.788 enunciados); CN-Celeb y VoxCeleb aparecen como datasets citados para evaluacion |
| Biblioteca | `flaxspeaker` (JAX/Flax) |

## Arquitectura y entrenamiento

La red es un backbone ECAPA-TDNN en tamano `small` con pooling temporal de tipo `asp` (attentive statistics pooling). La idea central de ECAPA-TDNN es combinar bloques convolucionales 1D con agrupacion jerarquica de caracteristicas, seguida de un pooling estadistico atencional que agrega informacion a lo largo del eje temporal y produce un embedding de 192 dimensiones. Sobre ese embedding se aplica una cabeza de scoring basada en similitud coseno para decidir si dos grabaciones pertenecen al mismo hablante.

El entrenamiento emplea la perdida GE2E softmax (Wan et al., 2018) con centroides exactos leave-one-out, en mini-batches de 32 enunciados con estructura de 8 hablantes x 4 enunciados. Se ejecutaron 2.400 pasos de gradiente con warmup de 240 pasos y un margen de seguridad de 2 epocas sobre `S_safe`, aproximadamente 13,27 epocas sobre las 5.788 utterances de LibriSpeech, en una estacion de trabajo con CPU y semilla 42. Los recortes de audio durante el entrenamiento fueron de longitud variable `U(90, 180)` frames con mascara de validez exacta; el `config.json` publicado (`variable_length_training: true`) describe los pesos liberados.

Hay varias innovaciones heredadas de la literatura que el autor incorpora a la implementacion. El pooling `asp` se inspira en ATP (Attentive Temporal Pooling, articulo de identificacion de idioma basado en Conformer, arXiv:2202.12163), y el scoring PFAS (Parameter-Free Attentive Scoring, arXiv:2203.05642) aparece como cabeza alternativa en los pesos exportados. Los pesos incluyen tambien las cabezas GE2E `w,b`, Dr-Vector y PFAS. El frente de audio no es un extractor generico de Hugging Face: hay que usar `flaxspeaker.AudioFrontend` para reproducir el preprocesado (Mel de 80 dimensiones, log natural, VAD por energia y CMVN).

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio mono a 16.000 Hz.
- Verificacion automatica de hablante (comparacion 1:1) mediante similitud coseno.
- Identificacion de hablante (comparacion 1:N) mediante busqueda del vecino mas cercano sobre los embeddings.
- Evaluacion con metricas EER, minDCF y ROC-AUC.
- Evaluacion multi-dominio: LibriSpeech en dominio, VoxCeleb1-O (subconjunto de 10 hablantes) y CN-Celeb.
- Exportacion a TFLite para despliegue en dispositivos con recursos restringidos (solo encoder).
- No dispone de soporte de tool calling, razonamiento en varios pasos, agentes ni capacidades multilingues.
- No es un modelo generativo: no produce texto ni transcripciones, solo representaciones vectoriales.

## Casos de uso

- Verificacion de identidad en llamadas telefonicas: dado un par de grabaciones, se extraen los embeddings y se compara la similitud coseno frente a un umbral calibrado, cubriendo un caso de control de acceso de bajo coste con un modelo de 1,7 millones de parametros.
- Control de acceso en dispositivos embebidos: las exportaciones TFLite INT8 permiten embarcar el encoder en moviles o placas con acelerador TFLite y realizar la verificacion local sin salir del dispositivo.
- Agrupacion de locutores en grabaciones de reunion: se extraen embeddings por segmento y se agrupan por similitud coseno para construir diarios de hablante y alimentar pipelines de transcripcion etiquetada.
- Referencia academica y reproduccion de experimentos: el modelo sirve para validar implementaciones propias de ECAPA-TDNN y GE2E softmax en JAX/Flax, con huellas de paso 0 y resultados de evaluacion archivados que permiten detectar desviaciones numericas.
- Deteccion de anomalias en atencion al cliente: se comparan embeddings en tiempo real frente a un perfil de hablante del cliente para detectar suplantaciones en canales telefonicos, usando el scorer coseno y un umbral de minDCF ajustado a la tasa de falsos positivos tolerada.
- Preprocesado para sistemas de reconocimiento de voz personalizados: los embeddings de hablante se usan como condicionamiento o caracteristica auxiliar en modelos ASR que necesitan informacion de locutor para adaptacion.
- Benchmarking comparativo de arquitecturas: al ser un checkpoint pequeno y reproducible, permite medir el impacto de cambios de pooling, longitud de recorte o funcion de perdida en un entorno controlado sin depender de VoxCeleb2-dev.

## Benchmarks y rendimiento

Resultados publicados en `eval_results.json` y en la model card, en dominio (LibriSpeech):

| Metrica | Step 400 | Step 2000 | Step 2400 (final) |
|---|---|---|---|
| EER 1-utt | 18,03 % | 11,47 % | 11,37 % |
| EER 3-utt | 13,40 % | 6,70 % | 6,10 % |
| EER pooled 1-utt | No disponible | No disponible | 20,05 % |
| EER pooled 3-utt | No disponible | No disponible | 15,77 % |

Referencias de contexto publicadas por el autor (no obtenidas con este checkpoint):

| Sistema | EER VoxCeleb1-O | Fuente |
|---|---|---|
| ECAPA-TDNN completo (Desplanques et al., 2020) | ~0,9 % | Model card |
| Sistemas sub-1M parametros (Wang et al., EfficientTDNN, 2022) | ~2 % | Model card |
| `ls_ecapa_tdnn_small_ge2e` (este checkpoint) | No disponible en VoxCeleb1-O completo; solo subconjunto de 10 hablantes incluido en `eval_results.json` | Model card |

La desviacion estandar de EER 1-utt pooled entre semillas 0-2 es de 0,08-0,41 puntos absolutos; el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de ~0,8 puntos. Estas cifras deben tenerse en cuenta al interpretar las diferencias.

## Requisitos de hardware

- Inferencia en CPU: el entrenamiento completo (2.400 pasos) se ejecuto en una estacion de trabajo con CPU, lo que indica que la inferencia de un encoder de 1,7 millones de parametros es viable en CPU para audio de 1-2 segundos.
- VRAM estimada: menos de 100 MB en FP32 para el encoder; no disponible una cifra oficial de consumo efectivo.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, dado el tamano de ~0,1 GB del repositorio.
- GPU recomendadas para procesamiento por lotes: A100, H100 o RTX 4090 si se necesita extraer embeddings de corpus completos, aunque el cuello de botella suele ser el frontend de audio y no los parametros de la red.
- Opciones de despliegue: `flaxspeaker` sobre JAX/Flax, TFLite runtime (exportaciones fp32 e int8 del encoder) y cargador de SafeTensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI por no ser modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. La ventana TFLite es fija de 180 frames (1,8 s), lo que acota la latencia al procesar segmentos de esa longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_ecapa_tdnn_small_ge2e` | 1.690.176 | Recortes de 90-180 frames en entrenamiento; TFLite con 180 frames fijos | EER 11,37 % (1-utt) / 6,10 % (3-utt) en LibriSpeech | Apache 2.0 | Hugging Face, PyPI (`flaxspeaker`), GitHub |
| ECAPA-TDNN completo (Desplanques et al., 2020) | No disponible en la informacion | No disponible | ~0,9 % EER en VoxCeleb1-O completo | Paper; pesos comunitarios de diversa licencia | No disponible como paquete oficial |
| EfficientTDNN sub-1M (Wang et al., 2022) | <1 M | No disponible | ~2 % EER en VoxCeleb1-O | No disponible | No disponible |
| Voz de otros tamaños ECAPA-TDNN (`base`, `large`) del proyecto FlaxSpeaker | No disponible en la informacion | No disponible | No disponible | Apache 2.0 | Coleccion FlaxSpeaker en Hugging Face |

Las comparaciones no son estrictamente homogeneas: los modelos publicados se entrenaron sobre VoxCeleb2-dev (5.994 hablantes, ~1,1 millones de enunciados), mientras que este checkpoint se entreno sobre 232 hablantes de LibriSpeech. La comparativa debe leerse como referencia de orden de magnitud, no como comparacion equivalente.

## Limitaciones y advertencias

- Entrenamiento de corpus reducido: solo 232 hablantes y 5.788 enunciados, con al menos 25 utterances por hablante. Los EER absolutos estan acotados por la diversidad de hablantes y no son comparables a sistemas industriales.
- No es una reproduccion a escala: las cifras publicadas por los papers originales no se reproducen y el autor recomienda usar el modelo solo para comparaciones relativas dentro del benchmark FlaxSpeaker.
- Riesgo de sobreajuste al dominio: el modelo se entreno solo con LibriSpeech (ingles), por lo que la generalizacion a otros idiomas, a frecuencias de muestreo distintas o a audio con ruido y reverberacion no esta validada.
- No es el frontend de Hugging Face: `flaxspeaker.AudioFrontend` es obligatorio para reproducir el preprocesado; usar un `AutoFeatureExtractor` estandar dara resultados inconsistentes.
- VAD por energia: el detector de actividad vocal basado en energia es sensible a ruido de fondo y puede fragmentar incorrectamente los enunciados.
- Exportaciones TFLite solo del encoder y con ventana fija de 180 frames sin mascara: no refleja la variabilidad de longitudes que si se maneja en entrenamiento.
- Sesgos no evaluados: no se publican analisis de sesgo por sexo, edad, acento o condicion de grabacion.
- Riesgo de alucinacion en sentido estricto no aplica (modelo no generativo), pero si existe riesgo de asociacion espuria entre hablantes con embeddings cercanos en el espacio coseno.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; la model card insiste en que no es un producto oficialmente soportado por Google.
- Cifras de rendimiento sensibles a la semilla y al muestreo bootstrap, con incertidumbre del orden de 0,8 puntos absolutos en EER.
- No dispone de capacidad multilingue documentada ni de benchmarks fuera de dominio completos.
- La biblioteca `flaxspeaker` es una reimplementacion independiente y no cuenta con soporte oficial mas alla del repositorio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_ecapa_tdnn_small_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E — Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors — Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- ATP — Attentive Temporal Pooling for Conformer-based Streaming Language Identification in Long-form Speech: https://arxiv.org/abs/2202.12163
- PFAS — Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
