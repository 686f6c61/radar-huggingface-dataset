# wq2012/univ_conformer_small_sphereface

## Resumen

`univ_conformer_small_sphereface` es un modelo de extraccion de embeddings de hablante (speaker verification/recognition) desarrollado por wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone Conformer de tamano "small" con pooling temporal atencional (ATP), un objetivo de entrenamiento SphereFace y scoring por similitud coseno, produciendo embeddings de 192 dimensiones a partir de audio de 16 kHz.

Con 2.029.892 parametros de inferencia (encoder mas cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento), el checkpoint se presenta como una pieza de ablacion de Tier 1 del FlaxSpeaker Ablation Zoo: se entreno hasta convergencia sobre un subconjunto controlado de 9.447 utterances y 381 hablantes procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, con 4.600 pasos de gradiente y semilla 42.

Es relevante ahora porque ofrece un punto de comparacion reproducible —con codigo, configuracion y huellas de step-0 publicadas— para estudiar el efecto de arquitecturas, pooling y funciones de perdida en reconocimiento de hablante en un entorno puramente JAX/Flax. No obstante, el propio autor advierte de que no es un modelo de produccion ni una reproduccion a gran escala de los resultados de los papers originales, ya que su diversidad de hablantes de entrenamiento es muy limitada frente a corpus industriales como VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atencional (ATP) y cabeza de scoring coseno |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; el frontend usa crops variables de 90 a 180 frames y ventana de 80-dim Mel a 16 kHz |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors y msgpack; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible (el tag de idiomas del Hub no esta informado) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack nativo (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer en version "small" como backbone de extraccion de caracteristicas acusticas, a la que se anade un pooling temporal atencional (ATP) que resume la secuencia de frames en un vector de 192 dimensiones. Sobre ese embedding se aplica un objetivo SphereFace durante el entrenamiento y similitud coseno en la verificacion. El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino que usa el componente `flaxspeaker.AudioFrontend`: 80 coeficientes Mel en escala logaritmica natural a 16 kHz, VAD por energia a nivel de frame y normalizacion CMVN.

El entrenamiento se realizo en una estacion de trabajo con CPU (semilla 42), con mini-batches de 64 utterances (8 hablantes x 4 utterances) durante 4.600 pasos de gradiente, equivalentes a unas 31,16 epocas sobre el pool controlado de 3 dominios (LibriSpeech + CN-Celeb2 + VoxCeleb1; 381 hablantes, 9.447 utterances), con un margen de seguridad de 2 epocas y warmup de 460 pasos. El autor documenta una curva de EER universal pooled que pasa de 26,93 % (1 utterance) / 24,17 % (3 utterances) en el paso 400 a 14,59 % / 10,90 % en el paso 4000, y termina en 14,20 % / 11,07 % en el paso final. La desviacion estandar entre semillas 0-2 del EER pooled a 1 utterance es de 0,08-0,41 puntos absolutos, con un intervalo bootstrap al 95 % de ~0,8 % (8.000 ensayos).

## Capacidades

- Extraccion de embeddings de hablante: produce vectores de 192 dimensiones a partir de audio a 16 kHz mediante la pipeline `feature-extraction`.
- Verificacion de hablante (speaker verification): compara embeddings con similitud coseno para decidir si dos locuciones pertenecen al mismo hablante.
- Identificacion y reconocimiento de hablante (speaker recognition): permite clasificar locuciones frente a una galeria de embeddings de referencia.
- Scoring multimodal de arquitectura configurable: la cabeza SphereFace puede intercambiarse por otras variantes del zoo FlaxSpeaker (GE2E, Dr-Vector, PFAS) segun la configuracion del modelo.
- Entrenamiento e inferencia en JAX/Flax, lo que facilita integrarlo en pipelines nativos del ecosistema JAX sin dependencias de PyTorch.
- Capacidades multilingues: no disponibles (el modelo se entreno sobre LibriSpeech, CN-Celeb2 y VoxCeleb1 sin documentarse evaluacion por idioma).
- Tool calling, function calling y agentes: no disponibles (el modelo no es un LLM).
- Modo de razonamiento o thinking: no disponible.
- Vision y audio general (transcripcion, clasificacion de eventos): no disponibles en esta ficha; el modelo esta especializado en identidad de hablante.

## Casos de uso

- Investigacion reproducible en reconocimiento de hablante: servir como checkpoint de referencia en el FlaxSpeaker Ablation Zoo para comparar variantes de pooling (ATP frente a GE2E), funciones de perdida (SphereFace frente a Softmax) y tamano de backbone (small frente a medium/large). Su bajo coste computacional y sus 4.600 pasos documentados hacen viable repetir los experimentos en una sola CPU.
- Prototipado de pipelines de verificacion en un entorno JAX: integrar el modelo dentro de un motor de biometrica de voz de prototipo para validar que el pipeline completo —extraccion de features, CMVN, VAD, embedding y scoring coseno— funciona de extremo a extremo antes de escalar a un modelo entrenado con miles de hablantes.
- Control calidad de datasets de voz: usar los embeddings para detectar anomalias o duplicados en corpus de audio propietarios comparando la similitud coseno entre locuciones y agrupando por identidad de hablante en un proceso de limpieza previo al entrenamiento.
- Benchmark interno de hardware: al tener solo 2,03 millones de parametros, funciona como carga ligera para medir latencia y throughput del stack JAX/Flax en distintas CPU y GPU antes de pasar a modelos mayores.
- Sistema de agrupacion (clustering) de grabaciones no etiquetadas: aplicar el modelo a un lote de audio sin metadatos para inferir quien habla en cada archivo y organizar una biblioteca de efectivos de audio por locutor.
- Evaluacion de seguridad y sesgos: emplear el eje de similitud coseno para medir hasta que punto el modelo confunde hablantes de distintos dominios (lectura, conversacion telefonica, YouTube) y documentar las limitaciones de generalizacion de un modelo entrenado con 381 hablantes.
- Docencia y experimentacion educativa: sirve como ejemplo compacto y legible para ensenar como se construye un sistema de speaker verification con un backbone Conformer en JAX, dado su tamano reducido y la ausencia de pesos propietarios.

## Benchmarks y rendimiento

El autor reporta EER universal pooled a lo largo del entrenamiento en su pool de evaluacion controlado de 381 hablantes (<= 25 utterances por hablante):

| Metrica | Paso 400 | Paso 4000 (codo) | Paso 4600 (final) |
|---|---|---|---|
| EER pooled, 1 utterance | 26,93 % | 14,59 % | 14,20 % |
| EER pooled, 3 utterances | 24,17 % | 10,90 % | 11,07 % |

Variabilidad documentada: desviacion estandar entre semillas 0-2 de 0,08-0,41 puntos absolutos en el EER pooled a 1 utterance; intervalo bootstrap al 95 % de ~0,8 % (8.000 ensayos).

Referencias publicadas por el autor para contextualizar (no son resultados de este modelo): ECAPA-TDNN entrenado sobre VoxCeleb2-dev alcanza en torno a 0,9 % EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020), y sistemas de menos de 1M de parametros en torno al 2 % (Wang et al., EfficientTDNN, 2022). El autor senala explicitamente que estos checkpoints no son modelos de estado del arte, sino referencias de comparacion controlada dentro del zoo FlaxSpeaker. No se han publicado resultados de benchmarks comparativos de este checkpoint sobre VoxCeleb1-O, CN-Celeb ni LibriSpeech contra modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 2.029.892 parametros (en torno a 8 MB en FP32), la huella en memoria de los pesos es de unos pocos megabytes; el espacio restante depende del tamano del batch y de la longitud del audio procesado.
- GPU recomendadas: no disponibles como recomendacion oficial; cualquier GPU moderna sirve, y el propio autor entrenó el checkpoint en una estacion de trabajo con CPU, lo que indica que la inferencia es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo; las formas mas habituales de ejecutarlo son sobre CPU o sobre GPUs como RTX 4090, A100 o H100, aunque ninguna es necesaria.
- Opciones de despliegue: la libreria `flaxspeaker` (PyPI) con modelos en JAX/Flax; tambien puede cargarse `model.safetensors` desde un runtime que soporte SafeTensors. No se documentan soporte directo en vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de embeddings de hablante).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_conformer_small_sphereface` | 2.029.892 | no disponible (crops de 90-180 frames) | EER pooled 14,20 % (1 utt) / 11,07 % (3 utt) sobre 381 hablantes propios | Apache 2.0 | Hugging Face |
| ECAPA-TDNN sobre VoxCeleb2-dev (Desplanques et al., 2020) | no disponible en la informacion | no disponible | ~0,9 % EER en VoxCeleb1-O (referencia citada por el autor) | no disponible | referencia bibliografica |
| EfficientTDNN (<1M parametros, Wang et al., 2022) | <1M | no disponible | ~2 % EER (referencia citada por el autor) | no disponible | referencia bibliografica |

La comparacion directa no es posible porque los numeros del modelo propio se miden sobre un pool de 381 hablantes mientras que las referencias usan VoxCeleb1-O. La diferencia de condiciones hace que las cifras no sean directamente comparables.

## Limitaciones y advertencias

- Entrenamiento sobre un corpus pequeno: 9.447 utterances y 381 hablantes frente a los 5.994 hablantes y ~1,1M utterances de VoxCeleb2-dev, lo que limita la generalizacion a dominios no cubiertos.
- El propio autor indica que es un checkpoint de ablacion de Tier 1 del paper, no un modelo de produccion; para uso productivo remite a los 6 flagships de la coleccion FlaxSpeaker.
- No es un producto oficial de Google; se trata de una reimplementacion desde cero de algoritmos publicados.
- Sesgos de los datos: depende de LibriSpeech, CN-Celeb2 y VoxCeleb1, con su distribucion de acentos, idiomas y calidades de grabacion sin corregir.
- Riesgo de alucinacion, tool calling y otros comportamientos de LLM: no aplica; es un modelo de embeddings, no un generador.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no se documentan terminos adicionales ni garantia de precision biometrica.
- Idiomas soportados no documentados: el tag de idiomas en el Hub no esta informado.
- Frontend propietario (`flaxspeaker.AudioFrontend`) no compatible con `AutoFeatureExtractor` de Hugging Face, lo que obliga a usar la libreria del autor o a replicar el pipeline (80-dim Mel con log natural a 16 kHz, VAD por energia y CMVN) para resultados reproducibles.
- Huella de step-0 y metodo de recorte de audio documentados en el repo del autor: la reproducibilidad exacta depende de usar el mismo preprocesado (`variable_length_training: true`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_sphereface
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete en PyPI: https://pypi.org/project/flaxspeaker/
- GE2E: https://arxiv.org/abs/1710.10467
- Dr-Vectors: https://arxiv.org/abs/2104.01989
- ATP (pooling temporal atencional): https://arxiv.org/abs/2202.12163
- PFAS (Parameter-Free Attentive Scoring): https://arxiv.org/abs/2203.05642
