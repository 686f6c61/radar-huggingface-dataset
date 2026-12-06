# wq2012/ls_conformer_small_dr_vectors

## Resumen

`ls_conformer_small_dr_vectors` es un extractor de embeddings de locutor (speaker embeddings) implementado en JAX/Flax y publicado dentro del ecosistema FlaxSpeaker por el autor `wq2012`. No es un modelo de lenguaje: su funcion es convertir un fragmento de audio en un vector de 192 dimensiones que representa la identidad vocal del hablante, de modo que dos audios del mismo locutor queden proximos en el espacio de embeddings y dos de locutores distintos queden alejados. Resuelve por tanto tareas de verificacion (1:1) e identificacion (1:N) de locutor, no generacion de texto.

La arquitectura combina un backbone Conformer de tamano `small`, pooling temporal atento (ATP, adaptado de un paper de identificacion de idioma), una funcion de perdida basada en Extended-Set Softmax con variante propia de FlaxSpeaker y una cabeza de scoring Dr-Vector reducida. El modelo es una reimplementacion desde cero, usando solo los papers publicados, de GE2E, Dr-Vectors, ATP y PFAS, sin codigo ni datos propietarios.

Es relevante como referencia reproducible y ligera: 2.088.007 parametros de inferencia, repo de 0,1 GB, licencia Apache 2.0 y entrenamiento completamente abierto sobre LibriSpeech. Conviene subrayar que es un checkpoint de convergencia sobre corpus pequeno (232 locutores, 5.788 utterances, 2.400 pasos), pensado para comparaciones relativas dentro del benchmark FlaxSpeaker, no como modelo de estado del arte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`small`) con pooling temporal atento (ATP) y cabeza de scoring Dr-Vector |
| Parametros totales | 2.088.007 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa crops de 90 a 180 frames en entrenamiento; ventana de inferencia no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (entrenado solo con LibriSpeech, audio en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` y `flax_model.msgpack` |
| Dimension del embedding de salida | 192 |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz + VAD por energia por frame + CMVN |
| Funcion de perdida | Extended-Set Softmax mezclada (0,50 row-softmax + 0,50 extended-set con desplazamiento -log N) |
| Scorer de verificacion | Dr-Vector reducido (hidden (128, 64) ReLU + LayerNorm, peso residual fijo 0,25) |
| Datos de entrenamiento | LibriSpeech (232 locutores, 5.788 utterances) |
| Pasos de entrenamiento | 2.400 pasos x 32 utterances (~13,27 epocas), semilla 42 |
| Libreria | `flaxspeaker` |

## Arquitectura y entrenamiento

El backbone es un Conformer de configuracion `small`, una arquitectura hibrida que combina bloques de auto-atencion con convoluciones, adecuada para modelar dependencias locales y globales en audio. Sobre las representaciones del encoder se aplica un pooling temporal atento (ATP) que agrega la secuencia en un unico vector de 192 dimensiones, ponderando los frames mas informativos para la identidad del locutor. La verificacion se realiza con una variante reducida de Dr-Vector: una red de scoring con capas ocultas (128, 64), activacion ReLU y LayerNorm, y un peso residual fijo de 0,25, sin la separacion entre informacion base y lateral del paper original.

El entrenamiento usa la perdida Extended-Set Softmax en la variante de FlaxSpeaker (mezcla 0,50 row-softmax y 0,50 extended-set con desplazamiento -log N), que no coincide con la ecuacion 2 del paper. Se entreno durante 2.400 pasos con batches de 32 utterances (8 locutores x 4 utterances), lo que equivale a unas 13,27 epocas sobre las 5.788 utterances de LibriSpeech, con warmup de 240 pasos y crops de longitud variable U(90, 180) frames con mascara de validez exacta, en una estacion de trabajo con CPU y semilla 42. El frontend es propio de la libreria (`flaxspeaker.AudioFrontend`), no un `AutoFeatureExtractor` de Hugging Face, lo que condiciona la integracion en pipelines estandar.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de locutor 1:1 mediante puntuacion con la cabeza Dr-Vector.
- Identificacion de locutor 1:N comparando embeddings contra una galeria.
- Scoring alternativo con PFAS (Parameter-Free Attentive Scoring) segun los tags del modelo.
- Evaluacion con metricas EER, minDCF y ROC-AUC.
- Procesamiento por lotes de utterances con VAD y CMVN integrados en el frontend.
- No soporta generacion de texto, tool calling, agentes, vision ni audio-a-texto.
- Capacidades multilingues: no disponibles; el entrenamiento es solo en ingles (LibriSpeech).

## Casos de uso

- Verificacion de identidad en autenticacion telefonica: el modelo genera un embedding del audio entrante y lo compara con el vector de referencia del usuario mediante la cabeza Dr-Vector, con un umbral calibrado sobre EER. Su tamano reducido permite ejecutarlo en CPU.
- Deduplicacion de locutores en archivos de audio: extraer embeddings de cada segmento con VAD y agrupar por similitud coseno para consolidar hablantes en transcripciones de reuniones o podcasts.
- Etiquetado de hablantes en datasets de investigacion: al ser un checkpoint abierto con licencia Apache 2.0 y entrenamiento reproducible, sirve como baseline controlado en experimentos de diarizacion o segmentacion.
- Benchmark de referencia en FlaxSpeaker: el modelo esta disenado explicitamente para comparaciones relativas dentro de la suite, por lo que es util para validar nuevas cabezas de scoring o perdidas contra un punto de convergencia fijado (semilla 42, 2.400 pasos).
- Prototipado en entornos JAX/Flax: al estar serializado en safetensors y msgpack y depender de `flaxspeaker`, se integra en pipelines de investigacion que ya usan JAX sin necesidad de convertir a PyTorch.
- Filtrado de locutor en grabaciones de campo: el frontend incluye VAD por energia y CMVN, lo que permite descartar silencios y normalizar la senal antes de extraer el embedding en escenarios con ruido moderado.
- Control de calidad en centros de contacto: comparar el embedding del agente con el del cliente para separar turnos de habla en grabaciones mono-canal antes de pasarlas a un sistema ASR.

## Benchmarks y rendimiento

Resultados de EER reportados en la model card sobre LibriSpeech (in-domain), con 1 y 3 utterances:

| Punto de entrenamiento | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 23,73 % | 21,50 % |
| Paso 2000 (rodilla) | 13,87 % | 8,50 % |
| Paso 2400 (final) | 13,20 % | 8,90 % |
| Universal Pooled final | 21,40 % | 16,93 % |

La desviacion estandar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %. Como referencia externa citada por el autor, sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O, y sistemas de menos de 1M de parametros ~2 %; estas cifras no son comparables directamente porque el corpus de entrenamiento y evaluacion difiere.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2,09M de parametros en fp32 el peso ronda los 8,4 MB, y el consumo dominante es el buffer de audio y las activaciones del Conformer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; no requiere A100 ni H100. Una RTX 4090 o una T4 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna e incluso en iGPU.
- Ejecucion en CPU: viable; el checkpoint se entreno en CPU y el autor lo evalua en ese entorno.
- Opciones de despliegue: la libreria nativa `flaxspeaker` (JAX/Flax). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_dr_vectors` | 2,09M | crops de 90-180 frames; audio 16 kHz | 13,20 % 1-utt / 8,90 % 3-utt (LibriSpeech) | Apache 2.0 | Hugging Face, JAX/Flax |
| ECAPA-TDNN (referencia del autor) | ~20M (tipico) | no disponible | ~0,9 % en VoxCeleb1-O | variable segun implementacion | multiple |
| EfficientTDNN (Wang et al., 2022) | <1M | no disponible | ~2 % (corpus no detallado) | no disponible | no disponible |

La comparacion no es homogenea: los dos sistemas de referencia se entrenan sobre VoxCeleb2-dev (5.994 locutores, ~1,1M utterances), mientras que este checkpoint usa 232 locutores y 5.788 utterances. Las cifras sirven solo como orientacion de escala.

## Limitaciones y advertencias

- No es un producto oficial de Google; el autor lo declara explicitamente.
- Entrenado con solo 232 locutores y 5.788 utterances: la diversidad de hablantes acota el EER absoluto y el modelo no debe presentarse como estado del arte.
- El EER in-domain de 13,20 % (1-utt) es muy superior al de sistemas industriales; el rendimiento fuera de dominio (otro corpus, otro idioma, ruido) no esta documentado.
- Solo audio en ingles en entrenamiento; el comportamiento con otros idiomas es desconocido.
- La perdida implementada no es la del paper original (variante propia con mezcla 50/50 y desplazamiento -log N), lo que dificulta la comparacion directa con resultados publicados.
- El scorer Dr-Vector esta simplificado: sin separacion base/side-info y con peso residual fijo, no aprendido.
- El frontend no es un `AutoFeatureExtractor` de Hugging Face; requiere usar `flaxspeaker.AudioFrontend`, lo que limita la portabilidad a pipelines estandar de `transformers`.
- Riesgo de falsos positivos en verificacion cuando la duracion del audio es corta; el propio autor reporta una mejora notable al pasar de 1 a 3 utterances.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio objetivo antes de produccion.
- No hay variantes cuantizadas publicadas ni soporte documentado en runtimes de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_dr_vectors
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
