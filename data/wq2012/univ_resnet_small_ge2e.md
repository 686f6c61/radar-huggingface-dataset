# wq2012/univ_resnet_small_ge2e

## Resumen

`univ_resnet_small_ge2e` es un modelo de extracción de embeddings de locutor (speaker embeddings) desarrollado por el usuario wq2012 como parte del proyecto FlaxSpeaker. No es un modelo de lenguaje: es un encoder acústico que convierte fragmentos de audio en vectores de 192 dimensiones que representan la identidad del hablante, pensado para tareas de verificación e identificación de locutor. La arquitectura es una ResNet de tamaño "small" con pooling temporal atencional (ASP) y una cabeza de clasificación GE2E softmax, implementada desde cero en JAX/Flax a partir de los papers publicados.

El modelo es relevante por su carácter didáctico y reproducible: reimplementa en código abierto (Apache 2.0) técnicas como GE2E, Dr-Vectors, ATP y PFAS usando exclusivamente papers públicos, sin código ni datos propietarios. Con tan solo 2.243.904 parámetros de inferencia (encoder más cabeza de scoring), es un checkpoint extremadamente ligero que cabe en cualquier hardware, incluido CPU.

Es importante subrayar que se trata de un checkpoint de benchmark entrenado sobre un corpus controlado de 381 hablantes y 9.447 utterances (LibriSpeech + CN-Celeb2 + VoxCeleb1), con 4.600 pasos y ~15,58 épocas. El propio autor advierte que no es una reproducción a gran escala de los resultados de los papers, sino una referencia para comparaciones relativas controladas dentro del ecosistema FlaxSpeaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (variante `small`) con pooling temporal atencional (ASP) |
| Parametros totales | 2.243.904 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de duracion variable; entrenado con recortes de 90-180 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (multidominio: ingles en LibriSpeech/VoxCeleb1, chino en CN-Celeb2) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, flax_model.msgpack (Flax nativo) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ResNet de tamano "small" que procesa caracteristicas Mel de 80 dimensiones en escala logaritmica natural a 16 kHz, con VAD a nivel de frame y normalizacion CMVN. Sobre las representaciones del encoder se aplica un pooling temporal atencional (ASP) que agrega la secuencia en un vector de 192 dimensiones. La funcion de perdida es GE2E softmax (Wan et al. 2018, Eq. 6) con centroides leave-one-out exactos, y la verificacion se realiza por similitud coseno. Ademas, el checkpoint incluye cabezas Dr-Vector y PFAS.

El entrenamiento se realizo desde cero en una estacion de trabajo CPU con semilla 42, durante 4.600 pasos de gradiente (warmup de 460 pasos) con mini-batches de 32 utterances (8 hablantes x 4 utterances), lo que equivale a ~15,58 epocas sobre 9.447 utterances de 381 hablantes. Se usaron recortes de longitud variable U(90, 180) frames con mascara de validez exacta. No se menciona RLHF ni DPO (no aplica a este tipo de modelo). La innovacion tecnica principal es la reimplementacion fiel y reproducible en JAX/Flax de cuatro tecnicas publicadas, con verificacion de huellas de perdida en el paso 0 y evaluacion reproducible de los pesos liberados.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio.
- Verificacion de locutor (misma persona o no) mediante similitud coseno.
- Identificacion de locutor (reconocimiento entre un conjunto cerrado de hablantes).
- Scoring con multiples cabezas: GE2E softmax, Dr-Vector y PFAS.
- Procesamiento multidominio: entrenado con datos de tres corpus distintos (LibriSpeech, CN-Celeb2, VoxCeleb1).
- Manejo de audio de duracion variable mediante recortes y mascara de validez.
- No soporta tool calling, function calling, agentes ni generacion de texto: es un modelo de feature extraction de audio.
- Capacidades multilingues limitadas a los idiomas presentes en los corpus de entrenamiento (no se declaran idiomas oficiales).

## Casos de uso

- Verificacion biométrica de voz: comparar el embedding de una muestra de audio con el de un usuario registrado mediante similitud coseno para autenticacion en aplicaciones de acceso.
- Benchmarking de pipelines de reconocimiento de locutor: servir como referencia ligera y reproducible para comparar variantes de arquitectura, pooling o funcion de perdida dentro de FlaxSpeaker.
- Prototipado en CPU: al tener solo ~2,24 M de parametros, permite experimentar con extraccion de embeddings en equipos sin GPU.
- Investigacion academica: base para estudiar el efecto de GE2E, Dr-Vectors, ATP y PFAS en sistemas de tamano reducido con corpus controlados.
- Segmentacion y diarizacion de audio: usar los embeddings por segmento para agrupar fragmentos de una grabacion por hablante en etapas posteriores.
- Educacion y docencia: ejemplo completo de reimplementacion en JAX/Flax de un sistema de speaker recognition con evaluacion reproducible (EER, minDCF, ROC-AUC).
- Pruebas de integracion en pipelines de audio: validar el frontend (Mel, VAD, CMVN) y el formato de pesos safetensors/msgpack antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card reporta la evolucion del EER agrupado (Universal Pooled EER) durante el entrenamiento:

| Paso | EER 1-utt | EER 3-utt |
|---|---|---|
| 400 | 29,20 % | 24,90 % |
| 4000 (rodilla) | 17,00 % | 12,83 % |
| 4600 (final) | 16,79 % | 12,57 % |

Datos adicionales reportados: desviacion estandar entre semillas 0-2 de 0,08-0,41 % absoluto en EER 1-utt agrupado; intervalo de confianza bootstrap del 95 % (8.000 ensayos) de ~0,8 %. Para orientacion, el autor cita ECAPA-TDNN en VoxCeleb2-dev con ~0,9 % EER en VoxCeleb1-O y sistemas sub-1M con ~2 % (EfficientTDNN), subrayando que este checkpoint no es comparable por diferencias de corpus. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) por no ser aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con ~2,24 M de parametros, los pesos en fp32 ocupan unos 9 MB.
- GPU recomendadas: ninguna en particular; funciona en cualquier GPU moderna e incluso en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) y en Raspberry Pi o portatiles convencionales.
- Opciones de despliegue: JAX/Flax con la libreria `flaxspeaker >= 0.8.0`; el frontend de audio es propio (`flaxspeaker.AudioFrontend`), no un `AutoFeatureExtractor` de Hugging Face.
- Latencia y throughput estimados: no disponibles; el autor entreno en una estacion de trabajo CPU, lo que sugiere inferencia viable en CPU aunque sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_resnet_small_ge2e` | 2,24 M | audio variable (90-180 frames) | 16,79 % 1-utt / 12,57 % 3-utt (corpus propio 381 hablantes) | Apache 2.0 | Hugging Face + PyPI |
| ECAPA-TDNN (Desplanques et al. 2020) | ~20 M (tipico) | audio variable | ~0,9 % en VoxCeleb1-O | codigo publicado | referencia de paper |
| EfficientTDNN (Wang et al. 2022) | sub-1 M | audio variable | ~2 % en VoxCeleb1-O | referencia de paper | referencia de paper |

La comparacion directa no es valida en terminos absolutos porque los corpus de entrenamiento y evaluacion difieren sustancialmente (381 hablantes frente a 5.994 en VoxCeleb2-dev). El modelo esta pensado para comparaciones relativas dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias

- Checkpoint de benchmark de corpus pequeno (381 hablantes, 9.447 utterances): los EER absolutos estan acotados por la diversidad de hablantes y no representan el estado del arte.
- No es un producto oficialmente soportado por Google, pese a reimplementar tecnicas de papers de Google.
- No se declaran idiomas soportados oficialmente; el rendimiento fuera de los dominios de entrenamiento (LibriSpeech, CN-Celeb2, VoxCeleb1) es incierto.
- Riesgo de degradacion ante ruido, canales o condiciones acusticas no vistas en entrenamiento.
- No apto para autenticacion biometrica en produccion sin evaluacion adicional y consideraciones de privacidad y consentimiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El frontend de audio es propio y no compatible con `AutoFeatureExtractor`; requiere la libreria `flaxspeaker`.
- No dispone de cuantizaciones publicadas ni de integracion con vLLM, llama.cpp u Ollama (no aplica a este tipo de modelo).

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_resnet_small_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
