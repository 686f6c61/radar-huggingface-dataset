# wq2012/univ_conformer_small_ext_softmax

## Resumen
`wq2012/univ_conformer_small_ext_softmax` es un checkpoint de extraccion de embeddings de hablante (speaker verification/recognition) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion from-scratch en JAX/Flax de algoritmos publicados de reconocimiento de hablante (GE2E, Dr-Vectors, ATP, PFAS). El modelo emplea un backbone Conformer de tamano `small` con pooling temporal `atp` y un objetivo de entrenamiento Extended-Set Softmax, produciendo embeddings de 192 dimensiones que se comparan mediante similitud coseno.

Con 2.029.894 parametros de inferencia (encoder mas cabeza de scoring, excluyendo el clasificador de entrenamiento), el checkpoint esta disenado como pieza de ablacion controlada (Tier 1 Controlled Zoo) para tablas comparativas del paper de FlaxSpeaker, no como modelo de produccion. Fue entrenado sobre 9.447 utterances de 381 hablantes (LibriSpeech + CN-Celeb2 + VoxCeleb1) durante 4.600 pasos (~15,58 epocas), alcanzando un EER pooled de 18,61% (1 utterance) y 14,93% (3 utterances). Su relevancia radica en su licencia Apache-2.0, su formato safetensors compatible con el ecosistema JAX/Flax y su utilidad como baseline reproducible y de bajo coste computacional para experimentos de verificacion de hablante.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`small`) con pooling temporal ATP y scoring coseno |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio variable; crops de entrenamiento U(90, 180) frames) |
| Tipos de cuantizacion | No disponible (pesos safetensors en formato nativo Flax) |
| Idiomas soportados | No disponible (es un modelo de hablante, no de ASR; entrenado con datos en ingles, chino y multilingue de VoxCeleb) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |
| Dimension de embedding | 192 |
| Frontend de audio | 80-dim natural-log Mel @ 16000 Hz + VAD por energia a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Libreria | flaxspeaker (JAX/Flax) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento
Emplea una arquitectura Conformer (`small`) con pooling temporal mediante Attentive Temporal Pooling (ATP), adaptado del paper de identificacion de idioma arXiv:2202.12163. La verificacion se realiza comparando embeddings de 192 dimensiones con similitud coseno, siguiendo el enfoque Parameter-Free Attentive Scoring (PFAS, arXiv:2203.05642). El objetivo de entrenamiento es un Blended Extended-Set Softmax variante de FlaxSpeaker (0,50 row-softmax + 0,50 extended-set con desplazamiento de logit -log N), que difiere de la Eq. 2 del paper original.

El entrenamiento se realizo sobre un pool multi-dominio de 9.447 utterances y 381 hablantes extraido de LibriSpeech, CN-Celeb2 y VoxCeleb1, con 4.600 pasos de gradiente (warmup de 460 pasos), mini-batches de 32 utterances (8 hablantes x 4 utterances) y ~15,58 epocas, ejecutado en una estacion de trabajo con CPU (seed 42). No se menciona RLHF ni DPO (son tecnicas de LLM, no aplicables a este modelo). El autor documenta que las EER absolutas estan acotadas por la diversidad de hablantes del corpus reducido (<=25 utterances por hablante) y que se trata de un checkpoint de convergencia sobre corpus pequeno, no de una reproduccion a gran escala de los papers fuente.

## Capacidades
- Extraccion de embeddings de hablante de 192 dimensiones mediante `feature-extraction`.
- Verificacion de hablante (comprobacion 1:1) mediante similitud coseno entre embeddings.
- Identificacion/reconocimiento de hablante (comparacion 1:N contra una galeria de embeddings).
- Soporta audio multi-dominio gracias al entrenamiento combinado con LibriSpeech, CN-Celeb2 y VoxCeleb1.
- Metricas reportadas: EER, min-DCF y ROC-AUC.
- No realiza transcripcion ni comprension de contenido linguistico (es un modelo de hablante, no ASR).
- No dispone de tool calling, agentes ni razonamiento multi-paso (no es un LLM).

## Casos de uso
- Verificacion biométrica 1:1 en entornos de acceso controlado: comparar el embedding de una utterance contra el embedding registrado del usuario usando similitud coseno, con umbral configurable derivado de la metrica EER reportada.
- Agrupacion (diarizacion ligera) por hablante en audios cortos: extraer embeddings por segmento con `flaxspeaker.AudioFrontend` y agrupar por cosenosidad para separar voces en grabaciones con pocos participantes.
- Identificacion de hablante contra una galeria pequena (1:N): generar una base de embeddings de referencia y buscar la coincidencia mas cercana para aplicaciones de locutor habitual en colas de atencion o grabaciones archivadas.
- Baseline de investigacion reproducible: usar el checkpoint como referencia controlada en estudios comparativos sobre arquitecturas Conformer y funciones de perdida de hablante, gracias a la ficha con presupuesto de entrenamiento, seed y fingerprint de paso 0.
- Ablaciones academicas en JAX/Flax: integrar el modelo en pipelines JAX para medir el efecto de cambios en pooling (ATP vs otras) o en el objetivo Extended-Set Softmax dentro de los 55 modelos del FlaxSpeaker Ablation Zoo.
- Prototipado de bajo coste en CPU: con ~2M de parametros y formato safetensors Flax, sirve para pruebas rapidas de frontend de audio, VAD por energia y CMVN antes de escalar a checkpoints mayores.
- Extraccion de caracteristicas para pipelines de machine learning descendentes: usar los 192-d embeddings como entrada de clasificadores de genero, estado emocional o deteccion de anomalias acusticas, reentrenando solo la cabeza de decision.

## Benchmarks y rendimiento
Resultados reportados por el autor en el corpus de evaluacion controlado del proyecto FlaxSpeaker (381 hablantes, <=25 utterances por hablante):

| Metrica | Paso 400 | Paso 4000 (knee) | Paso 4600 (final) |
|---|---|---|---|
| EER pooled 1-utterance | 26,10% | 18,84% | 18,61% |
| EER pooled 3-utterance | 23,00% | 15,20% | 14,93% |

Datos de referencia del autor (no corresponden a este checkpoint): sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9% EER en VoxCeleb1-O completa (Desplanques et al., 2020), y sistemas sub-1M de parametros ~2% (Wang et al., EfficientTDNN, 2022). El autor indica que la desviacion estandar entre seeds 0-2 es de 0,08-0,41% absoluto en EER 1-utt, mientras que el intervalo bootstrap del 95% (8.000 trials) tiene semiancho de ~0,8%. No se han publicado resultados comparativos directos adicionales (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; con 2.029.894 parametros en float32 ocupa del orden de 8 MB de pesos, mas overhead del runtime JAX/Flax y del frontend de audio (no disponible como cifra oficial de pico de memoria).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 4090, RTX 3090, RTX 3060) ejecutara el modelo sin cuello de botella; en CPU es totalmente viable, de hecho el autor lo entreno en una estacion de trabajo con CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con soporte JAX/CUDA; tambien en CPU y en dispositivos embebidos.
- Opciones de despliegue: `flaxspeaker` (libreria oficial, basada en JAX/Flax y safetensors); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El frontend no es un `AutoFeatureExtractor` de Hugging Face, por lo que hay que usar `flaxspeaker.AudioFrontend` (80-dim natural-log Mel @ 16000 Hz, VAD por energia y CMVN).
- Latencia y throughput: no disponibles como cifras oficiales; al ser un modelo de ~2M de parametros, el coste dominante sera el calculo del frontend Mel + VAD mas que la inferencia del Conformer.

## Comparativa con modelos similares
| Modelo | Parametros | Objetivo | Contexto / embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_conformer_small_ext_softmax` | 2.029.894 | Extended-Set Softmax + coseno | Embedding 192-dim | Apache-2.0 | Hugging Face, PyPI `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | Orden de millones (no disponible exacto en la informacion) | AAM-Softmax / ECAPA | Embedding 192-dim habitual | No disponible | Referenciado en paper; no se distribuye en esta informacion |
| EfficientTDNN (Wang et al., 2022) | Sub-1M | TDNN eficiente | No disponible | No disponible | Referenciado en paper |
| Otros checkpoints FlaxSpeaker Ablation Zoo | Variable (55 modelos) | Diversas ablaciones | Variable | Apache-2.0 | Coleccion Hugging Face `wq2012/flaxspeaker-ablation-zoo` |

Los sistemas de referencia publicados alcanzan EER mucho mas bajas (~0,9% y ~2%) porque se entrenan sobre VoxCeleb2-dev (5.994 hablantes, ~1,1M utterances), frente a los 381 hablantes y 9.447 utterances de este checkpoint. La comparacion directa de EER no es significativa; el autor enfatiza que el modelo solo es valido para comparaciones relativas dentro del banco FlaxSpeaker.

## Limitaciones y advertencias
- Checkpoint de ablacion, no de produccion: el propio autor recomienda usar los 6 flagships de datos completos de la coleccion principal de FlaxSpeaker para uso real.
- EER absoluta elevada (18,61% en 1-utterance, 14,93% en 3-utterance) por el corpus de entrenamiento reducido (381 hablantes, <=25 utterances por hablante).
- Sesgos potenciales derivados de la composicion de LibriSpeech, CN-Celeb2 y VoxCeleb1 (dominios, acentos y distribuciones de hablantes limitados); no hay analisis de sesgo publicado.
- Riesgo de falsos positivos/negativos en verificacion: al operar con umbral de similitud coseno, el rendimiento dependera criticamente de la calibracion del umbral segun el dominio acustico.
- El frontend no es compatible directamente con `AutoFeatureExtractor` de Hugging Face; hay que usar `flaxspeaker.AudioFrontend` para reproducir los resultados.
- No es un producto oficial de Google, aunque reimplementa algoritmos de papers asociados a Google; el autor lo aclara explicitamente.
- Diferencia respecto al paper: la funcion de perdida es una variante de FlaxSpeaker (0,50 row-softmax + 0,50 extended-set con -log N), no la Eq. 2 original.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo no esta pensado ni validado para despliegues de biometria en produccion sin validacion adicional.
- No dispone de datos de idiomas soportados ni de benchmarking multiidioma especifico.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_ext_softmax
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion FlaxSpeaker principal: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP / language identification (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
