# wq2012/univ_ecapa_tdnn_base_ge2e

## Resumen

`univ_ecapa_tdnn_base_ge2e` es un modelo de extraccion de embeddings de locutor (speaker embeddings) distribuido por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura. Su backbone es una red ECAPA-TDNN en configuracion base con pooling temporal atencional (`asp`), entrenada con la funcion de perdida GE2E softmax (centroides leave-one-out exactos) y con similitud coseno como puntuador de verificacion. Produce vectores de 256 dimensiones a partir de audio de 16 kHz.

El modelo resuelve el problema de verificar o identificar la identidad de un hablante a partir de su voz: dada una utterance, devuelve un embedding comparable mediante similitud coseno, lo que permite tareas de speaker verification (uno-a-uno) y speaker recognition (uno-muchos). Es relevante ahora porque permite reproducir y comparar experimentos de prueba de locutor en un stack abierto (JAX + Flax + safetensors) sin depender de implementaciones propietarias.

Conviene ser explicito sobre su alcance: se trata de un checkpoint de ablacion de "Tier 1 Controlled Zoo", entrenado a convergencia sobre un corpus controlado pequeno de 381 locutores y 9.447 utterances, no sobre VoxCeleb2-dev. Con 3.190.626 parametros de inferencia y un repositorio de 0,1 GB, esta pensado para comparaciones relativas dentro del benchmark FlaxSpeaker, no como modelo de produccion de estado del arte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (backbone `ecapa_tdnn`, variante `base`), pooling temporal atencional (`asp`) |
| Parametros totales | 3.190.626 (encoder + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento); el Hub reporta 3.199.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en el sentido de ventana de contexto de LLM; el frontend usa crops variables de 90 a 180 frames durante entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible segun metadatos del Hub; el entrenamiento usa datos de LibriSpeech, CN-Celeb2 y VoxCeleb1 |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y `flax_model.*` (pesos Flax) |
| Dimension del embedding | 256 |
| Frontend de audio | 80-dim Mel log-natural a 16.000 Hz + VAD por energia a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`) |
| Funcion de perdida | GE2E softmax (Wan et al., 2018, Eq. 6; centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno (`cosine`) |
| Libreria | flaxspeaker (PyPI) |
| Pipeline | feature-extraction |
| Repositorio | 0,1 GB; 100 descargas; 0 likes |

## Arquitectura y entrenamiento

La arquitectura es una ECAPA-TDNN: red convolucional time-delay con agregacion estadistica multi-escala, seguida de un pooling temporal atencional (`asp`) que resume la secuencia en un vector de 256 dimensiones. La verificacion se realiza con similitud coseno sobre esos embeddings. El frontend no es un `AutoFeatureExtractor` de Hugging Face, sino el componente `flaxspeaker.AudioFrontend`, que aplica Mel de 80 dimensiones con logaritmo natural a 16 kHz, un VAD de energia por frame y normalizacion CMVN.

El entrenamiento se llevo a cabo con la perdida GE2E softmax (centroides exactos leave-one-out) sobre un pool controlado de tres dominios (LibriSpeech + CN-Celeb2 + VoxCeleb1) con 381 locutores y 9.447 utterances. Se ejecutaron 4.600 pasos de gradiente con lotes de 32 utterances (8 locutores x 4 utterances), con warmup de 460 pasos y semilla 42, equivalentes a aproximadamente 15,58 epocas, con un margen de seguridad `S_safe = X + 2 epochs`. El entrenamiento se realizo en una estacion de trabajo con CPU. Los recortes de audio durante el entrenamiento fueron de longitud variable `U(90, 180)` frames con mascara de validez exacta.

Las tecnicas reproducidas proceden de GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP para pooling temporal atencional (arXiv:2202.12163, originalmente de identificacion de idioma) y PFAS para scoring atencional sin parametros (arXiv:2203.05642). El autor advierte que el checkpoint es un reimplementacion desde cero basada solo en papers publicados, sin codigo ni datos propietarios, y que no es un producto oficialmente soportado por Google.

## Capacidades

- Extraccion de embeddings de locutor de 256 dimensiones para audio a 16 kHz.
- Verificacion de locutor (speaker verification) por similitud coseno entre pares de utterances.
- Identificacion de locutor (speaker recognition) comparando contra una galeria de embeddings.
- Procesamiento de audio con VAD por energia y normalizacion CMVN integrados en el frontend.
- Soporte de audios de duracion variable (entrenado con recortes de 90 a 180 frames).
- Reproduccion y comparacion de ablaciones controladas dentro del ecosistema FlaxSpeaker (JAX/Flax).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, capacidades de agente ni modo thinking.

## Casos de uso

- Verificacion biomedica de acceso por voz: calcular embeddings de una utterance de referencia y de una utterance de prueba, comparar con similitud coseno y umbralizar. El modelo es adecuado para este escenario dentro de entornos controlados con locutores del mismo dominio que el corpus de entrenamiento (381 locutores), no para despliegues abiertos.
- Ablaciones y reproduccion de papers: el checkpoint se entrega con semilla fijada, fingerprints de paso 0 y resultados de evaluacion (`eval_results.json`), lo que permite reproducir comparaciones controladas frente a otras configuraciones del zoo de FlaxSpeaker en JAX.
- Deteccion de segmentos de hablante en audio corto: extraer embeddings por ventana y agrupar por similitud coseno para tareas sencillas de diaryzacion de dos o tres locutores sobre audios limpios y de duracion corta.
- Prototipado de sistemas de identificacion en entornos de investigacion: usar los embeddings como entrada de un clasificador ligero o de una galeria k-NN para estudiar el comportamiento del pipeline ECAPA-TDNN con frontend Mel explícito.
- Evaluacion comparativa de librerias JAX/Flax: servir de referencia para medir EER, minDCF y ROC-AUC de implementaciones propias del mismo backbone bajo el mismo protocolo (`flaxspeaker` en PyPI).
- Validacion de pipelines de preprocesado de audio: comprobar el efecto de cambios en VAD, CMVN o tasa de muestreo sobre el EER de verificacion usando los scripts del repositorio.
- Tests de integracion en un stack JAX/safetensors: verificar carga de pesos en formato safetensors y Flax nativo dentro de un flujo de CI para la propia libreria.

## Benchmarks y rendimiento

Los resultados reportados por el autor corresponden al EER universal agrupado en el conjunto de validacion durante el entrenamiento (no hay tabla de benchmarks publicada con MMLU u otras metricas, por ser un modelo de audio).

| Metrica | Step 400 | Step 4000 (knee) | Step 4600 (final) |
|---|---|---|---|
| Universal Pooled EER 1-utt | 27.94 % | 17.57 % | 17.25 % |
| Universal Pooled EER 3-utt | 24.50 % | 14.50 % | 14.00 % |

Datos adicionales de reproducibilidad: la desviacion estandar entre semillas 0-2 del pooled 1-utt EER es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semi-amplitud de ~0,8 %. Metricas declaradas por el autor: `eer`, `min_dcf`, `roc_auc`. Fingerprint de perdida en el paso 0 con la semilla publicada: 2,1458 (crops variables `U(90, 180)`), frente a 2,0685 con crops fijos de 180 frames.

Para poner en contexto, el autor cita sistemas ECAPA-TDNN entrenados sobre VoxCeleb2-dev que alcanzan ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020) y sistemas con menos de 1M de parametros ~2 % (Wang et al., EfficientTDNN, 2022). Estas cifras son de referencia, no de este checkpoint.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 3,19M de parametros (~12,8 MB en fp32, ~6,4 MB en fp16). La inferencia por utterance es minima; la memoria dominada por los buffers de audio Mel y los lotes.
- GPU recomendadas: ninguna especifica, dado el tamano; el entrenamiento se realizo en CPU. Para inferencia, cualquier GPU consumer es sobrada, y el modelo tambien cabe holgadamente en CPU.
- GPU consumer: cabe practicamente en cualquier GPU consumer, e incluso en CPU; no requiere aceleracion para inferencia puntual.
- Opciones de despliegue: `flaxspeaker` (JAX/Flax) como libreria nativa para carga de safetensors y `flax_model`; safe tensors exportables a otros runtimes si se reimplementa el frontend `AudioFrontend`. No consta integracion oficial con vLLM, Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Embedding | Licencia | Datos de entrenamiento | EER reportado |
|---|---|---|---|---|---|---|
| `univ_ecapa_tdnn_base_ge2e` (este) | ECAPA-TDNN + ASP + GE2E softmax | 3,19M | 256 | Apache-2.0 | 381 locutores, 9.447 utterances (LibriSpeech + CN-Celeb2 + VoxCeleb1) | 17,25 % (1-utt) / 14,00 % (3-utt) en validacion propia |
| ECAPA-TDNN (Desplanques et al., 2020) | ECAPA-TDNN + AAM softmax | ~20M (no confirmado en la informacion) | 192 | no disponible | VoxCeleb2-dev (5.994 locutores, ~1,1M utterances) | ~0,9 % en VoxCeleb1-O |
| EfficientTDNN (Wang et al., 2022) | TDNN compacta | <1M | no disponible | no disponible | no disponible | ~2 % |

La comparacion debe hacerse con cautela: el checkpoint de este repositorio esta entrenado a proposito sobre un corpus controlado de 381 locutores para permitir comparaciones relativas dentro del zoo de ablaciones de FlaxSpeaker. Los modelos industriales citados se entrenan sobre miles de locutores y no son comparables en terminos absolutos de EER, aunque sirvan de referencia del techo que alcanza la arquitectura ECAPA-TDNN.

## Limitaciones y advertencias

- Alcance de entrenamiento: 381 locutores y 9.447 utterances; el EER absoluto esta acotado por la diversidad de locutores, segun el propio autor. Los resultados publicados de ~0,9 % EER en VoxCeleb1-O corresponden a modelos entrenados sobre VoxCeleb2-dev y no son reproducibles con este checkpoint.
- Uso previsto: checkpoint de ablacion para tablas comparativas del paper y del zoo; el autor indica que para produccion se usen los seis modelos full-data de la coleccion principal de FlaxSpeaker.
- Frontend no estandar: el pipeline no usa `AutoFeatureExtractor` de Hugging Face; requiere `flaxspeaker.AudioFrontend` (Mel 80-dim log-natural, VAD de energia, CMVN) para obtener los resultados publicados.
- Idiomas: los metadatos de idioma no estan disponibles; las caracteristicas de embeddings de locutor no son dependientes del idioma en sentido estricto, pero los datos de entrenamiento incluyen voces de LibriSpeech (ingles), CN-Celeb2 (chino) y VoxCeleb1 (mayoritariamente ingles y otros).
- Riesgo de sesgo: los embeddings pueden degradarse fuera de los dominios y condiciones acusticas del corpus de entrenamiento (tamano reducido de 381 locutores).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declara explicitamente que no es un producto oficialmente soportado por Google.
- Estabilidad: el entrenamiento se realizo con un margen de seguridad `S_safe = X + 2 epochs`; reproducir con otras configuraciones de crops (fijos de 180 frames frente a variables `U(90, 180)`) altera los fingerprints de perdida, segun los datos del autor.
- Umbrales de decision y protocolos de evaluacion: no se detallan en la informacion disponible; minDCF y ROC-AUC se declaran como metricas pero sin valores publicados en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_ecapa_tdnn_base_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
