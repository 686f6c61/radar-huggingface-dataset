# wq2012/univ_resnet_small_ge2e

## Resumen

`univ_resnet_small_ge2e` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). Su proposito es convertir fragmentos de audio en vectores de 192 dimensiones que permiten verificar o identificar quien habla mediante similitud coseno. La arquitectura es una ResNet de tamano pequeno con pooling temporal atencional (`asp`) y una funcion de perdida GE2E softmax con centroides exactos leave-one-out.

El checkpoint pertenece al "Ablation Zoo" (Tier 1 Controlled Zoo) del proyecto: se entreno sobre un subconjunto pequeno y controlado de 9.447 utterances de 381 hablantes procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, durante 4.600 pasos (~15,58 epocas) con semilla 42. Con 2.239.922 parametros de inferencia, el modelo ocupa apenas 0,1 GB en el repositorio y esta pensado para comparaciones relativas dentro del benchmark de FlaxSpeaker, no como un sistema de produccion ni como un modelo del estado del arte.

Es relevante ahora porque ofrece un baseline reproducible, con codigo y pesos abiertos bajo Apache 2.0, para experimentar en JAX/Flax con tareas de verificacion de hablante, y porque documenta de forma transparente su presupuesto de entrenamiento y las desviaciones respecto a los articulos originales, algo poco habitual en checkpoints ablatados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (variante small) con pooling temporal atencional (`asp`) y perdida GE2E softmax |
| Parametros totales | 2.239.922 (encoder + cabecera de scoring; excluye pesos del clasificador de entrenamiento). Metadatos del Hub: 2.243.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible. Entrada de audio con recortes variables de 90 a 180 frames (entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible (el pipeline depende del idioma del audio; entrenado con datasets multilingues y de ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El backbone es una ResNet de configuracion `small` que procesa caracteristicas de audio Mel de 80 dimensiones a 16 kHz, con logaritmo natural y normalizacion por varianza media (CMVN), tras un frontend propio (`flaxspeaker.AudioFrontend``, que no es un `AutoFeatureExtractor` de Hugging Face). La capa de pooling temporal emplea `asp` (attentive statistics pooling, tomado de una adaptacion del paper de ATP para language identification) y el objetivo de entrenamiento es GE2E softmax con centroides leave-one-out exactos (Wan et al., 2018, Eq. 6). El scoring de verificacion se realiza por similitud coseno sobre embeddings de 192 dimensiones.

El entrenamiento se llevo a cabo en una estacion de trabajo CPU con semilla 42, durante 4.600 pasos con mini-batches de 32 utterances (8 hablantes x 4 utterances), lo que equivale a ~15,58 epocas sobre un pool controlado de 9.447 utterances y 381 hablantes (LibriSpeech, CN-Celeb2 y VoxCeleb1, con <= 25 utterances por hablante), e incluye un margen de seguridad de 2 epocas (`S_safe`) y warmup de 460 pasos. El EER (pooled, 1-utt) evoluciono de 29,20% en el paso 400 a 17,00% en el paso 4000 y 16,79% en el paso final 4600; en 3-utt, de 24,90% a 12,83% y 12,57% en los mismos puntos. La desviacion estandar entre semillas 0-2 es de 0,08-0,41% absoluto en EER pooled 1-utt, y el intervalo de confianza bootstrap del 95% (8.000 pruebas) tiene una semianchura de ~0,8%.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones (`feature-extraction`) para verificacion e identificacion.
- Verificacion de hablante (1:1) mediante similitud coseno, con puntuacion de aceptacion/rechazo configurable.
- Identificacion de hablante (1:N) por comparacion contra una galeria de embeddings.
- Generacion de embeddings para fragmentos de distinta duracion (entrenado con recortes variables de 90 a 180 frames).
- No soporta generacion de texto ni razonamiento linguistico: es un modelo discriminativo de audio.
- No dispone de tool calling, agentes ni modo thinking.
- Capacidad multilingue: entrenado con datos de LibriSpeech (ingles), CN-Celeb2 (chino mandarin) y VoxCeleb1 (ingles), aunque no se publican metricas por idioma.

## Casos de uso

- Verificacion de identidad en llamadas telefonicas o soporte: comparar el embedding del audio entrante con el embedding de enrolamiento del usuario mediante similitud coseno, integrable en un flujo previo a tareas sensibles.
- Deteccion de locutor en grabaciones forenses: segmentar un audio en ventanas de 90-180 frames, extraer embeddings y agruparlos para aislar al hablante de interes frente a una galeria de referencia.
- Diarizacion ligera en pipelines de transcripcion: combinar el modelo con un sistema de segmentacion temporal para asignar etiquetas de hablante a cada fragmento antes de pasar por un ASR.
- Prototipado de sistemas anti-spoofing o control de acceso por voz en entornos controlados: usar el embedding como caracteristica de entrada para un clasificador posterior.
- Investigacion reproducible en JAX/Flax: servir como baseline de referencia (Tier 1 Controlled Zoo) en experimentos de comparacion de arquitecturas (ResNet small, con perdida GE2E).
- Integracion en una galeria de identificacion 1:N en el ambito de un call center o reuniones internas, con bases de decenas o cientos de hablantes (por su presupuesto de entrenamiento limitado).
- Cribado de calidad de datasets de voz: extraer embeddings de todos los clips y detectar duplicados o agrupaciones anomales antes de entrenar modelos propios.

## Benchmarks y rendimiento

Datos reportados por el autor para el EER pooled (universal):

| Metrica | Step 400 | Step 4000 | Step 4600 (final) |
|---|---|---|---|
| EER pooled 1-utt | 29,20% | 17,00% | 16,79% |
| EER pooled 3-utt | 24,90% | 12,83% | 12,57% |

Variabilidad: desviacion estandar entre semillas 0-2 de 0,08-0,41% absoluto en EER pooled 1-utt; semianchura del CI bootstrap 95% (8.000 pruebas) de ~0,8%.

Referencia (no comparable directamente): sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan ~0,9% EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas con menos de 1M de parametros ~2% (Wang et al., EfficientTDNN, 2022). El modelo aqui documentado se entrena sobre 381 hablantes (~9.447 utterances), muy lejos de VoxCeleb2-dev (5.994 hablantes, ~1,1M utterances).

No se han publicado resultados de benchmarks adicionales (EER por dominio, minDCF, ROC-AUC) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado que el modelo tiene 2.24M de parametros (~9 MB en fp32) y los requisitos dominados por el buffer de audio y el frontend Mel.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU; el autor lo entreno en una estacion de trabajo CPU.
- Cabe en consumer GPU: si, en practicamente cualquiera.
- Opciones de despliegue: el proyecto usa `flaxspeaker` (JAX/Flax). El checkpoint esta en safetensors y msgpack nativo de Flax, por lo que no hay soporte anunciado en vLLM, llama.cpp, Ollama ni TGI; su despliegue se realiza con la libreria `flaxspeaker` o mediante exportacion a ONNX/JAX con el pipeline de `feature-extraction`.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferior a decenas de milisegundos por utterance en GPU, aunque no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrenamiento | EER (VoxCeleb1-O) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_resnet_small_ge2e | 2.24M | 381 hablantes, 9.447 utterances (controlado) | 16,79% (1-utt) / 12,57% (3-utt) en su conjunto controlado | Apache 2.0 | Hugging Face + PyPI `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | Decenas de millones (no detallado aqui) | VoxCeleb2-dev (~1,1M utterances) | ~0,9% | No disponible en la informacion | Implementaciones comunitarias (speechbrain, etc.) |
| EfficientTDNN (Wang et al., 2022) | <1M | VoxCeleb2-dev | ~2% | No disponible en la informacion | Paper, no verificado aqui |

La comparativa refleja que las cifras de EER no son directamente comparables por la diferencia de corpora de entrenamiento; el modelo de este articulo esta disenado para comparaciones controladas dentro de FlaxSpeaker, no como estado del arte.

## Limitaciones y advertencias

- El checkpoint es un ablation checkpoint (Tier 1 Controlled Zoo), no un modelo de produccion; el propio autor remite a los seis flagships de FlaxSpeaker para uso real.
- Entrenado con solo 381 hablantes y <= 25 utterances por hablante; la diversidad y cobertura de acentos, edades, generos y condiciones acusticas es muy limitada.
- EER absoluto de ~16,8% (1-utt) y ~12,6% (3-utt) en su propio conjunto; no alcanza el rendimiento de sistemas entrenados en VoxCeleb2-dev.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`) y no un `AutoFeatureExtractor` estandar de Hugging Face; integrarlo en un pipeline Alternativo requiere usar la libreria `flaxspeaker`.
- Riesgo de degradacion con audio muy corto (menos de 90 frames), con ruido o con canales distintos a los de entrenamiento (telefonia, reverberacion).
- No hay datos sobre sesgos demograficos (genero, edad, acento, etnia) en la model card; asumir riesgo de sesgo por el dataset limitado y multilingue mixto.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero el autor declara explicitamente que no es un producto oficialmente soportado de Google y que la reimplementacion se hizo solo con papers publicados.
- No se publican resultados por idioma, dominio ni metrica minDCF/ROC-AUC, pese a que dichas metricas aparecen en los tags.
- Reproducibilidad limitada por la infraestructura CPU del autor: latencias y throughput no estan medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_resnet_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper de referencia citado en el texto (arXiv:2612.45261): no disponible el enlace directo en la informacion proporcionada.
