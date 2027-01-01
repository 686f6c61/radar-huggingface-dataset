# wq2012/cn_conformer_small_pfas

## Resumen

`cn_conformer_small_pfas` es un checkpoint de extraccion de embeddings de hablante desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone Conformer de tamano pequeno con pooling temporal PFAS y un objetivo de entrenamiento basado en Extended-Set Softmax, y produce representaciones de 640 dimensiones destinadas a tareas de verificacion e identificacion de hablante.

Con 2.162.187 parametros de inferencia (encoder mas cabeza de scoring) y un repositorio de 0,1 GB, es un modelo muy ligero pensado para ejecucion en CPU o GPUs de gama baja. Su relevancia es metodologica: forma parte del FlaxSpeaker Ablation Zoo, un conjunto de 55 checkpoints entrenados sobre subconjuntos controlados para tablas de ablacion de un articulo, no como modelo de produccion.

El entrenamiento se realizo exclusivamente sobre CN-Celeb2 (119 hablantes, 2.909 enunciados) durante 1.600 pasos, equivalentes a unas 17,60 epocas. Los resultados absolutos de EER (22,20 % en 1-utt y 20,70 % en 3-utt) reflejan la diversidad limitada de hablantes del corpus y lo hacen adecuado para comparaciones relativas dentro del benchmark, no para igualar sistemas entrenados sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (backbone `conformer` variante `small`) con pooling temporal PFAS |
| Parametros totales | 2.162.187 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio con recortes variables de 90 a 180 frames en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (entrenado sobre CN-Celeb2, corpus de habla china) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Flax/JAX; factorizacion `flaxspeaker`, pipeline `feature-extraction`) |
| Dimension de salida | 640 |
| Objetivo de entrenamiento | Blended Extended-Set Softmax (0,50 row-softmax + 0,50 extended-set con desplazamiento `-log N`) |
| Scorer de verificacion | PFAS-SN (`shared_nonlinear` frame attention + anclaje ATP global; 4 claves x (32 + 128)) |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz + VAD por energia a nivel de frame + CMVN |
| Datos de entrenamiento | CN-Celeb2 unicamente (119 hablantes, 2.909 enunciados) |
| Presupuesto de entrenamiento | 1.600 pasos x 32 enunciados (~17,60 epocas), semilla 42 |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de variante `small` como extractor de caracteristicas de audio, sobre el que se aplica una capa de pooling temporal PFAS (Parameter-Free Attentive Scoring). La cabeza de scoring es una extension propia denominada PFAS-SN, con atencion de frames `shared_nonlinear` y un anclaje ATP global; segun la model card, emplea 4 claves de 32 y 128 dimensiones. El resultado es un vector de embedding de hablante de 640 dimensiones.

El entrenamiento emplea el objetivo Blended Extended-Set Softmax, una variante de FlaxSpeaker que mezcla al 50 % row-softmax y al 50 % extended-set con un desplazamiento de logit `-log N`; no es la ecuacion 2 del articulo original. Se entreno con recortes de longitud variable `U(90, 180)` frames y mascara de validez exacta, 1.600 pasos con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), sobre 2.909 enunciados de 119 hablantes de CN-Celeb2, con semilla 42 y una workstation de CPU. La model card indica que no se realizo reproduccion a gran escala de los articulos originales, que se ejecutaron en infraestructura y datos internos de Google.

## Capacidades

- Extraccion de embeddings de hablante de 640 dimensiones a partir de audio.
- Verificacion de hablante (comparacion de pares de embeddings) con scorer PFAS-SN.
- Identificacion de hablante frente a un conjunto de referencia.
- Scoring atendido a nivel de frame mediante atencion `shared_nonlinear` mas anclaje ATP global.
- Entrada de audio con recortes de longitud variable de 90 a 180 frames.
- Preprocesado integrado: Mel de 80 dimensiones a 16 kHz, VAD por energia y CMVN.
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni razonamiento multi-paso (es un modelo `feature-extraction`).
- Capacidades multilingues: no disponibles; el entrenamiento se limita a CN-Celeb2.

## Casos de uso

- Verificacion de identidad en control de acceso: comparar el embedding del audio de entrada con el embedding de referencia del usuario mediante el scorer PFAS-SN, con un modelo de 2,16 M de parametros que cabe en CPU y permite inferencia en dispositivos de bajo coste.
- Identificacion de hablante en grabaciones de reunion: extraer embeddings por segmento y asignar cada segmento al hablante de referencia con menor distancia, usando ventanas de 90 a 180 frames.
- Diarizacion auxiliar: agrupar segmentos de audio por similitud de embeddings para separar intervenciones en grabaciones con pocos hablantes.
- Deteccion de anomalias en locucion: comparar embeddings frente a una huella de hablante registrada para marcar segmentos que se desvian del perfil esperado.
- Benchmarking academico controlado: utilizar el checkpoint como referencia en tablas de ablacion del FlaxSpeaker Ablation Zoo para comparar variantes de backbone, pooling y objetivo bajo el mismo presupuesto de entrenamiento.
- Investigacion en JAX/Flax: servir como ejemplo ejecutable de un pipeline completo de reconocimiento de hablante (frontend, Conformer, pooling y scorer) reimplementado desde articulos publicados.
- Prototipado de pipelines de audio en CPU: con 0,1 GB de repositorio, permite validar extractores de embeddings en un portatil antes de escalar a modelos entrenados sobre corpora mayores.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre CN-Celeb2 in-domain (EER, 1-utt y 3-utt) a lo largo del entrenamiento:

| Paso | EER 1-utt | EER 3-utt |
|---|---|---|
| 400 | 25,10 % | 23,50 % |
| 1400 (rodilla) | 23,43 % | 22,40 % |
| 1600 (final) | 22,20 % | 20,70 % |
| Universal Pooled final | 27,65 % | 25,47 % |

Datos complementarios de la model card: la desviacion estandar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto y el intervalo de confianza bootstrap del 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %. Para orientacion, la model card cita ~0,9 % EER en VoxCeleb1-O para sistemas ECAPA-TDNN entrenados sobre VoxCeleb2-dev y ~2 % para sistemas de menos de 1 M de parametros (EfficientTDNN). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto; las metricas `eer`, `min_dcf` y `roc_auc` estan declaradas como metricas del modelo pero solo se reportan valores de EER en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo tiene 2,16 M de parametros (~8,6 MB en fp32) y el repositorio completo ocupa 0,1 GB, por lo que la inferencia puede realizarse con menos de 1 GB de memoria una vez cargado el runtime de JAX.
- GPU recomendadas: no se especifica ninguna; cualquier GPU con soporte CUDA/JAX es suficiente. Por tamano, funciona en A100, H100, RTX 4090, RTX 3090 o GPUs integradas, pero no se documentan requisitos minimos.
- Cabe en GPU consumer: si; por su tamano, cualquier GPU consumer con soporte JAX, e incluso CPU.
- Opciones de despliegue: la libreria oficial es `flaxspeaker` (JAX/Flax) y el formato de pesos es safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de extraccion de caracteristicas de audio, no un LLM.
- Latencia y throughput estimados: no disponibles. El autor indica que el entrenamiento se ejecuto en una workstation de CPU, pero no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (EER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cn_conformer_small_pfas` | 2,16 M (inferencia) | No disponible (crops 90-180 frames) | 22,20 % 1-utt / 20,70 % 3-utt (CN-Celeb2, 119 hablantes) | Apache 2.0 | Hugging Face (FlaxSpeaker Ablation Zoo) |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion | No disponible | ~0,9 % (VoxCeleb1-O, VoxCeleb2-dev) | No disponible | No disponible |
| EfficientTDNN (Wang et al., 2022) | < 1 M | No disponible | ~2 % (segun cita de la model card) | No disponible | No disponible |

La comparacion directa no es equivalente: los resultados citados de ECAPA-TDNN y EfficientTDNN se obtuvieron entrenando sobre VoxCeleb2-dev (5.994 hablantes, ~1,1 M de enunciados), mientras que este checkpoint se entreno sobre 119 hablantes y 2.909 enunciados. Las diferencias de EER reflejan principalmente la diversidad de hablantes del corpus, no solo la arquitectura.

## Limitaciones y advertencias

- Checkpoint de ablacion: la model card advierte explicitamente de que es un checkpoint para tablas de ablacion de un articulo y recomienda los 6 modelos full-data para uso en produccion.
- Diversidad de entrenamiento muy limitada: 119 hablantes y 2.909 enunciados, con <= 25 enunciados por hablante; los EER absolutos estan acotados por esta limitacion.
- No es una reproduccion de los articulos originales: el autor declara que los experimentos originales se ejecutaron en infraestructura y datos internos de Google.
- Riesgo de sobreajuste al dominio: entrenado solo con CN-Celeb2, por lo que el rendimiento fuera de ese dominio (otro idioma, condiciones acusticas distintas) no esta documentado.
- No apto para tareas de generacion o razonamiento: es un modelo de extraccion de caracteristicas; no tiene capacidades de texto, codigo ni agentes.
- Idiomas soportados no disponibles: aunque el corpus es de habla china, no se documenta el comportamiento multilingue.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card indica que no es un producto oficialmente soportado por Google y que el codigo se reimplemento desde articulos publicados.
- Incertidumbre de metricas: la semianchura del intervalo bootstrap del 95 % es ~0,8 % absoluto, relevante al comparar diferencias pequenas de EER.
- Frontend especifico: requiere el preprocesado exacto descrito (Mel de 80 dimensiones a 16 kHz, VAD por energia, CMVN) para reproducir las metricas reportadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wq2012/cn_conformer_small_pfas
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Articulo GE2E: https://arxiv.org/abs/1710.10467
- Articulo Dr-Vectors: https://arxiv.org/abs/2104.01989
- Articulo ATP: https://arxiv.org/abs/2202.12163
- Articulo PFAS: https://arxiv.org/abs/2203.05642
- Articulo del checkpoint: https://arxiv.org/abs/2612.45261
