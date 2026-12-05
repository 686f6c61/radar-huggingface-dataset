# wq2012/univ_conformer_small_pfas_ge2e

## Resumen

`univ_conformer_small_pfas_ge2e` es un modelo de extracción de embeddings de locutor (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos publicados de reconocimiento de locutor. El modelo combina un backbone Conformer de tamano "small" con una cabeza de pooling atencional PFAS-SN y un objetivo de entrenamiento GE2E softmax, y produce representaciones de 640 dimensiones a partir de audio a 16 kHz.

Su relevancia es doble: por un lado, es un checkpoint reproducible y abierto (licencia Apache 2.0) que permite estudiar y comparar variantes de arquitecturas de speaker verification sin depender de infraestructura propietaria; por otro, sirve como referencia controlada dentro del benchmark de FlaxSpeaker para comparaciones relativas entre backbones, cabezas de pooling y funciones de perdida. No obstante, conviene subrayar que se trata de un checkpoint de convergencia sobre un corpus pequeno (381 locutores, 9.447 enunciados), no de un modelo de estado del arte entrenado sobre VoxCeleb2 completo.

El modelo tiene 2.162.187 parametros de inferencia (encoder mas cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento) y un tamano de repositorio de 0,1 GB. Se distribuye en formato SafeTensors y Msgpack nativo de Flax, y se usa mediante la libreria `flaxspeaker` (disponible en PyPI), no mediante los `AutoModel` de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `small`) con pooling atencional PFAS-SN y cabeza GE2E softmax |
| Parametros totales | 2.162.187 (encoder + cabeza de scoring; excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de longitud variable; crops de entrenamiento de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors y Msgpack; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrenado con LibriSpeech, CN-Celeb2 y VoxCeleb1, multilingue por composicion del corpus) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |
| Dimension del embedding | 640 |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz, VAD a nivel de frame y CMVN |
| Libreria | `flaxspeaker` (JAX/Flax) |
| Pipeline HF | feature-extraction |

## Arquitectura y entrenamiento

El backbone es un Conformer de configuracion `small`, es decir, un transformer que combina bloques de auto-atencion con convoluciones depthwise para capturar dependencias locales y globales en la secuencia de frames. Sobre la salida del encoder se aplica una cabeza de pooling atencional PFAS-SN, una extension de FlaxSpeaker del esquema PFAS (Parameter-Free Attentive Scoring) que usa atencion no lineal compartida sobre frames mas un ancla ATP global, con 4 claves de 32 y 128 dimensiones, siguiendo las ecuaciones 5 a 7 del paper. El resultado se proyecta a un embedding de 640 dimensiones.

El entrenamiento usa el objetivo GE2E softmax sobre una matriz de test contra enrollment con particion par/impar del batch, en lugar de centroides leave-one-out, porque el scoring no es coseno. El corpus de entrenamiento es un pool controlado de tres dominios (LibriSpeech, CN-Celeb2 y VoxCeleb1) con 381 locutores y 9.447 enunciados, durante 4.600 pasos con batches de 32 enunciados (8 locutores x 4 enunciados), lo que equivale a unas 15,58 epocas con semilla 42. El entrenamiento se ejecuto en una estacion de trabajo con CPU, con warmup de 460 pasos y un margen de seguridad de 2 epocas sobre el presupuesto `S_safe`.

La evolucion del EER universal pooled durante el entrenamiento fue de 24,41 % (1 utterance) y 21,37 % (3 utterances) en el paso 400, a 19,20 % y 16,00 % en el paso 4000 (rodilla de convergencia), y a 18,31 % y 15,53 % en el paso 4600 final. La desviacion tipica entre semillas 0 a 2 del EER pooled con 1 utterance es de 0,08 a 0,41 puntos absolutos, mientras que el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semi-amplitud de aproximadamente 0,8 %. El modelo se entreno con crops de longitud variable `U(90, 180)` frames y mascara de validez exacta, y la huella de perdida en el paso 0 (2,0829) coincide con la archivada para esa configuracion.

## Capacidades

- Extraccion de embeddings de locutor de 640 dimensiones a partir de audio en bruto a 16 kHz, aptos para verificacion e identificacion de locutor.
- Verificacion de locutor (1:1) mediante puntuacion PFAS-SN entre embeddings de test y de enrollment.
- Identificacion de locutor (1:N) por comparacion de embeddings contra una galeria.
- Scoring no coseno basado en atencion, con ancla global ATP, que no requiere normalizacion coseno de los embeddings.
- Procesamiento multilingue derivado de la mezcla de corpus (ingles de LibriSpeech y VoxCeleb1, chino de CN-Celeb2).
- Frontend de audio integrado con VAD y CMVN, sin dependencia de `AutoFeatureExtractor` de Hugging Face.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla de la extraccion de embeddings.
- No dispone de modo thinking ni de generacion de texto.

## Casos de uso

- Verificacion biométrica por voz en aplicaciones de autenticacion: el modelo genera embeddings de 640 dimensiones para comparar la muestra de acceso con la plantilla de enrollment del usuario y decidir aceptacion o rechazo segun un umbral de EER calibrado.
- Identificacion de hablantes en grabaciones de reuniones o llamadas: se extraen embeddings por segmento y se agrupan por similitud para atribuir intervenciones a participantes conocidos de una galeria.
- Diarizacion ligera de audio: combinado con un segmentador externo, los embeddings permiten agrupar segmentos del mismo locutor en entornos con pocos participantes y audio limpio.
- Investigacion comparativa de arquitecturas: al ser un checkpoint reproducible con semilla fija y presupuesto de pasos documentado, sirve para comparar de forma controlada backbones Conformer frente a otras variantes dentro del benchmark FlaxSpeaker.
- Prototipado en JAX/Flax: integrable en pipelines de investigacion que ya usan JAX, sin necesidad de salir del ecosistema ni de convertir pesos a PyTorch.
- Filtrado y control de calidad de datasets de voz: deteccion de segmentos con locutor inconsistente o de grabaciones duplicadas por similitud de embedding antes de entrenar otros modelos.
- Educacion y docencia: ejemplo funcional y de codigo abierto de un sistema GE2E con Conformer y pooling atencional para explicar verificacion de locutor de extremo a extremo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de evaluacion del propio checkpoint sobre el pool multi-dominio controlado, no comparaciones contra modelos externos.

| Metrica | 1 utterance | 3 utterances |
|---|---|---|
| EER pooled (paso 400) | 24,41 % | 21,37 % |
| EER pooled (paso 4000, rodilla) | 19,20 % | 16,00 % |
| EER pooled (paso 4600, final) | 18,31 % | 15,53 % |

El autor indica que el EER absoluto esta acotado por la diversidad de locutores del corpus de entrenamiento (381 locutores, maximo 25 enunciados por locutor) y que no debe compararse directamente con sistemas como ECAPA-TDNN entrenado en VoxCeleb2-dev, que alcanza aproximadamente 0,9 % de EER en VoxCeleb1-O, ni con sistemas de menos de un millon de parametros que rondan el 2 % (EfficientTDNN). No se han publicado resultados de benchmarks estandar (VoxCeleb1-O, CN-Celeb EER, minDCF) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32, dado que el modelo tiene 2,16 millones de parametros y el repositorio pesa 0,1 GB; en la practica el cuello de botella es el audio de entrada, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. El autor lo entreno en CPU, lo que sugiere que la inferencia en CPU es viable.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos 1 GB de memoria libre.
- Opciones de despliegue: la libreria `flaxspeaker` (JAX/Flax) es la via documentada; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings de audio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_pfas_ge2e` | 2,16 M | audio variable, 16 kHz, embeddings 640 | 18,31 % (1 utt) / 15,53 % (3 utt) en pool propio de 381 locutores | Apache 2.0 | Hugging Face + PyPI |
| ECAPA-TDNN (referencia del autor) | no disponible en la informacion | audio variable, 16 kHz | ~0,9 % en VoxCeleb1-O (VoxCeleb2-dev) | varía segun implementacion | multiple |
| EfficientTDNN (Wang et al., 2022) | < 1 M | audio variable, 16 kHz | ~2 % (referencia citada por el autor) | varía segun implementacion | multiple |

La comparacion directa no es valida en terminos absolutos: los sistemas de referencia se entrenan sobre VoxCeleb2-dev (5.994 locutores, ~1,1 M enunciados), mientras que este checkpoint se entrena sobre 381 locutores y 9.447 enunciados. La comparacion pertinente es relativa, dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias

- EER absoluto alto (18,31 % con 1 utterance, 15,53 % con 3 utterances) por la baja diversidad de locutores del corpus de entrenamiento; no es un modelo de produccion para verificacion biometrica real.
- El autor advierte explicitamente de que no es un producto oficial de Google y de que es una reimplementacion desde cero basada solo en papers, no una reproduccion a gran escala.
- Riesgo de sobreajuste al dominio y a los locutores del corpus (LibriSpeech, CN-Celeb2, VoxCeleb1); el rendimiento en dominios acusticos distintos (telefonia, audio ruidoso, microfonos lejanos) no esta documentado.
- No se documentan sesgos demograficos, de acento o de genero; al entrenarse con corpus academicos, es probable que herede los sesgos de composicion de esos datasets.
- El modelo no genera texto, por lo que el riesgo de alucinacion no aplica; el riesgo principal es la falsa aceptacion o falsa rejection en verificacion, que debe calibrarse con umbrales propios.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar las licencias de los datasets de entrenamiento subyacentes para usos sensibles.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, lo que complica la integracion con pipelines estandar de transformers.
- La evaluacion se limita al pool interno de 381 locutores; no hay resultados publicados en VoxCeleb1-O ni en CN-Celeb EER, lo que impide comparaciones externas directas.
- El checkpoint se entreno en CPU y con un presupuesto de 4.600 pasos; no se ha validado a mayor escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_pfas_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
