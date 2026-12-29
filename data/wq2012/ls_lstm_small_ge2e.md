# wq2012/ls_lstm_small_ge2e

## Resumen

`ls_lstm_small_ge2e` es un modelo de extraccion de embeddings de hablante (feature-extraction) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo recibe audio a 16 kHz con un frontend de 80 dimensiones Mel y produce un vector de 192 dimensiones que representa la identidad del hablante para tareas de verificacion e identificacion por similitud coseno.

Con 1.710.914 parametros de inferencia, es un checkpoint de ablacion del "Tier 1 Controlled Zoo": se ha entrenado hasta convergencia en un subconjunto controlado de LibriSpeech (232 hablantes, 5.788 enunciados, 2.400 pasos, ~13,27 epocas) con el objetivo de servir como referencia para comparativas relativas controladas dentro del benchmark del proyecto, no como un modelo de estado del arte en produccion. Su relevancia actual radica en ofrecer una implementacion reproducible, con licencia Apache 2.0 y pesos en SafeTensors, util para investigacion comparativa y para validar pipelines de reconocimiento de hablante en entornos con recursos limitados.

El checkpoint esta archivado en la coleccion FlaxSpeaker Ablation Zoo (55 modelos), junto a seis modelos "flagship" entrenados con datos completos en la coleccion principal de FlaxSpeaker, que el autor recomienda para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (`lstm`, variante `small`) con pooling temporal ASP (`asp`) y cabeza de puntuacion coseno |
| Parametros totales | 1.710.914 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (operacion por utterance; entrenamiento con recortes variables U(90, 180) frames) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo agnostico al idioma para representacion de hablante) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite |
| Dimension del vector de salida | 192 |
| Funcion de entrenamiento | GE2E softmax con centroides exactos leave-one-out |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz + VAD por energia a nivel de frame + CMVN |
| Libreria | flaxspeaker (JAX/Flax) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es una red LSTM `small` que procesa caracteristicas Mel de 80 dimensiones (log-natural, 16 kHz) extraidas con el `AudioFrontend` de FlaxSpeaker, que aplica VAD por energia a nivel de frame y normalizacion CMVN. Sobre la secuencia se aplica un pooling temporal ASP (attentive statistical pooling, repurposed del articulo de identificacion de idioma ATP, arXiv:2202.12163) que agrega la secuencia en un vector de 192 dimensiones. El entrenamiento utiliza la perdida GE2E softmax (Wan et al., 2018, ecuacion 6) con centroides exactos leave-one-out, y la verificacion se realiza con similitud coseno.

El entrenamiento se llevo a cabo solo con LibriSpeech (232 hablantes, 5.788 enunciados, hasta 25 enunciados por hablante) durante 2.400 pasos con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a ~13,27 epocas, con warmup de 240 pasos, seed 42 y un margen de seguridad de +2 epocas (`S_safe`). Los recortes variables U(90, 180) frames con mascara de validez exacta reproducen el fingerprint de perdida en paso 0 (2,1498). No se reporta RLHF ni DPO; el objetivo es puramente de metric learning con perdida GE2E.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante (comparacion 1:1 mediante similitud coseno).
- Identificacion de hablante (comparacion 1:N contra una galeria de embeddings).
- Puntuacion con cabeza coseno y, segun los ficheros incluidos, soporte de cabezas GE2E (`w,b`), Dr-Vector y PFAS.
- Frontend integrado con VAD por energia y CMVN.
- Exportacion a TFLite, SafeTensors y Flax Msgpack para distintos entornos de despliegue.
- No soporta generacion de texto, tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Control de acceso por voz en dispositivos de baja potencia: el modelo genera un embedding de 192 dimensiones con solo 1,7M de parametros, suficiente para comparar contra una plantilla enrolada mediante coseno en microcontroladores o CPUs, y su exportacion TFLite facilita el despliegue embebido.
- Validacion de pipelines de biometria de voz en investigacion: al ser un checkpoint de ablacion con presupuesto de entrenamiento documentado (2.400 pasos, ~13,27 epocas), sirve como referencia reproducible para comparar variantes de backbone, pooling o funcion de perdida dentro del banco de pruebas de FlaxSpeaker.
- Segmentacion y diarizacion de reuniones en un entorno controlado: los embeddings por segmento permiten agrupar intervenciones de un mismo hablante comparando distancias coseno, siempre que el dominio de los hablantes sea cercano al corpus de entrenamiento.
- Enrolamiento y verificacion en aplicaciones de telefonia o call centers de investigacion: el frontend integrado con VAD elimina silencios antes de la extraccion, reduciendo el impacto de pausas en grabaciones reales.
- Reproduccion de resultados academicos: permite repetir los experimentos de GE2E y comprobar el progreso de EER a lo largo de la trayectoria de entrenamiento (por ejemplo, de 20,00% a 14,00% en EER de 1 utterance en el dominio LibriSpeech).
- Clasificacion auxiliar de hablantes en corpus pequeños de investigacion: con 232 hablantes en entrenamiento, es adecuado para experimentos academicos con decenas o cientos de hablantes, no para galerias grandes.

## Benchmarks y rendimiento

El autor publica resultados de EER en dominio LibriSpeech a lo largo del entrenamiento para este checkpoint:

| Metrica | 1 utterance | 3 utterances |
|---|---|---|
| EER en paso 400 | 20,00% | 16,40% |
| EER en paso 2000 (rodilla) | 14,67% | 10,80% |
| EER en paso 2400 (final) | 14,00% | 10,20% |
| Universal Pooled final | 21,73% | 18,27% |

El autor indica una desviacion estandar entre semillas de 0,08-0,41% absoluto en EER pooled 1-utt (semillas 0-2) y un intervalo de confianza bootstrap al 95% (8.000 ensayos) de ~0,8%. No se publican resultados en VoxCeleb1-O, CN-Celeb ni otros benchmarks externos para este checkpoint.

## Requisitos de hardware

- VRAM para inferencia: al tener 1,71M de parametros, los pesos ocupan unos pocos MB en precision completa (fp32 ~6,8 MB), por lo que caben holgadamente en cualquier GPU, CPU o incluso en memoria de un dispositivo embebido.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Funciona igualmente en GPUs consumer como RTX 3060, RTX 4090, T4 o superiores, y en aceleradores tipo TPU por su implementacion JAX.
- Si cabe en GPU consumer: si, en cualquier GPU consumer y en muchas CPUs.
- Opciones de despliegue: la libreria `flaxspeaker` en JAX/Flax es la via principal; se incluyen pesos en SafeTensors, Flax Msgpack y TFLite, lo que permite despliegue en entornos ligeros. No se documenta soporte con vLLM, llama.cpp, Ollama o TGI, que no contemplan este tipo de modelo.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_lstm_small_ge2e` (este) | 1.710.914 | Embeddings de 192 dim, audio 16 kHz | EER 14,00% 1-utt / 10,20% 3-utt en LibriSpeech (232 hablantes) | Apache 2.0 | Hugging Face, FlaxSpeaker Zoo, TFLite |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20M | Embeddings de 192 dim, VoxCeleb2-dev | ~0,9% EER en VoxCeleb1-O | No disponible en la informacion | Referencia publicada; implementaciones en distintas librerias |
| EfficientTDNN (Wang et al., 2022) | <1M | Embeddings de hablante | ~2% EER en VoxCeleb1-O | No disponible en la informacion | Referencia publicada |

La comparacion directa no es transparente: este checkpoint se entrena con 232 hablantes mientras que las referencias industriales usan miles de hablantes (VoxCeleb2-dev: 5.994 hablantes, ~1,1M de enunciados). El propio autor advierte que las cifras no son comparables a las de sistemas de nivel industrial.

## Limitaciones y advertencias

- Checkpoint de ablacion: entrenado sobre 232 hablantes y 5.788 enunciados, por lo que su EER (14,00% en 1-utt) es muy superior al de sistemas como ECAPA-TDNN (~0,9%), y no debe usarse como sustituto en produccion.
- El autor recomienda emplear los seis modelos flagship de la coleccion principal de FlaxSpeaker para uso en produccion.
- Sesgos derivados del corpus de entrenamiento (LibriSpeech): dominado por lecturas de audiolibros en ingles, con posible sesgo hacia acentos, generos, edades y condiciones acusticas de studio.
- Riesgo de degradacion con audio de dominio distinto (telefonia, ruido, multiples hablantes simultaneos).
- No se documentan pruebas en idiomas distintos del ingles en LibriSpeech.
- Licencia Apache 2.0: uso comercial permitido, con atribucion y sin garantia; el autor declara que no es un producto oficialmente soportado por Google.
- El frontend de audio es propio de FlaxSpeaker y no un `AutoFeatureExtractor` de Hugging Face, por lo que usar el modelo con librerias estandar requiere reproducir el preprocesado manualmente.
- La variabilidad entre semillas y el CI bootstrap (~0,8%) indican que las diferencias pequenas en EER no deben interpretarse como significativas.
- No se dispone de informacion sobre cuantizacion ni sobre rendimiento fuera del dominio LibriSpeech.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_lstm_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal de FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (Wan et al., 2018): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (2021): https://arxiv.org/abs/2104.01989
- Paper ATP (2022): https://arxiv.org/abs/2202.12163
- Paper PFAS (2022): https://arxiv.org/abs/2203.05642
