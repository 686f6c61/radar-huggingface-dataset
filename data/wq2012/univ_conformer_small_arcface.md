# wq2012/univ_conformer_small_arcface

## Resumen

`univ_conformer_small_arcface` es un extractor de embeddings de locutor (speaker embeddings) de 2.029.892 parametros, implementado en JAX/Flax mediante la libreria `flaxspeaker` y publicado por el autor `wq2012`. Resuelve el problema de verificación e identificación de locutor: convierte una grabacion de audio en un vector de 192 dimensiones que permite decidir si dos segmentos corresponden a la misma persona. Se enmarca en una reimplementacion desde cero, solo a partir de papers publicados, de las tecnicas GE2E, Dr-Vectors, ATP y PFAS.

El modelo combina un backbone Conformer de tamano "small" con pooling temporal atencional (ATP) y se entrena con una funcion de perdida ArcFace, usando similitud coseno como scorer de verificacion. Es relevante para quien quiera experimentar con reconocimiento de locutor en el ecosistema JAX/Flax sin depender de implementaciones propietarias, y como referencia reproducible de un benchmark controlado multi-dominio.

Conviene subrayar que no es un modelo de produccion ni un estado del arte: se entreno hasta convergencia en un corpus pequeno de 381 locutores y 9.447 utterances (LibriSpeech, CN-Celeb2 y VoxCeleb1), alcanzando un EER agrupado del 14,80 % (1 utterance) y 10,10 % (3 utterances). Esta pensado para comparaciones relativas dentro del benchmark FlaxSpeaker, no para superar sistemas entrenados en VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atencional (ATP) |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio; crops de entrenamiento de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, flax_model.msgpack (Flax Msgpack) |
| Dimension del embedding | 192 |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz + VAD por energia + CMVN |
| Funcion de perdida | ArcFace con margen angular y warmup lineal |
| Scorer de verificacion | Similitud coseno |
| Libreria | flaxspeaker (JAX/Flax) |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer, que combina bloques de auto-atencion con convoluciones para capturar dependencias locales y globales en la secuencia de audio. Sobre la salida del encoder se aplica un pooling temporal atencional (ATP), una cabeza originalmente propuesta en un paper de identificacion de idioma y reutilizada aqui para agregar la informacion temporal en un unico vector de 192 dimensiones. El entrenamiento usa la perdida ArcFace, que anade un margen angular a la similitud coseno para mejorar la separabilidad entre locutores.

El entrenamiento se realizo con 4.600 pasos de gradiente, mini-batches de 64 utterances (8 locutores x 4 utterances) y semilla 42, lo que equivale a unas 31,16 epocas sobre 9.447 utterances de 381 locutores. Se usaron crops de longitud variable U(90, 180) frames con mascara de validez exacta, y el margen angular tiene un warmup lineal durante los primeros 500 pasos. El corpus es multi-dominio (LibriSpeech, CN-Celeb2 y VoxCeleb1), lo que aporta diversidad de condiciones acusticas aunque con un numero de locutores muy limitado frente a corpus industriales.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de locutor (decidir si dos segmentos son de la misma persona) mediante similitud coseno.
- Identificacion de locutor (asignar un segmento a un locutor de un conjunto cerrado) usando los embeddings como caracteristicas.
- Agregacion multi-utterance: el pooling permite combinar varias grabaciones de un mismo locutor para mejorar la decision (evaluado con 1 y 3 utterances).
- Procesamiento multi-dominio, al haberse entrenado con datos de lectura (LibriSpeech), conversacional chino (CN-Celeb2) e internet (VoxCeleb1).
- Integracion con el ecosistema JAX/Flax a traves de la libreria `flaxspeaker`.
- No soporta tool calling, agentes, vision ni audio generativo: es exclusivamente un extractor de caracteristicas de audio.

## Casos de uso

- Verificacion biométrica de voz: comparar el embedding de una grabacion nueva con el del locutor registrado y aplicar un umbral de similitud coseno para autenticar, con la advertencia de que el EER del 14,8 % en 1 utterance limita su uso a entornos de baja exigencia.
- Diarizacion de reuniones: extraer embeddings por segmento y agruparlos por similitud para etiquetar quien habla en cada tramo, aprovechando la capacidad multi-dominio del modelo.
- Control de calidad de datasets de audio: detectar grabaciones duplicadas o mal etiquetadas comparando embeddings entre utterances de un mismo corpus.
- Investigacion en reconocimiento de locutor: servir como linea base reproducible en JAX/Flax para comparar nuevas tecnicas de pooling, perdidas o aumentos de datos dentro del benchmark FlaxSpeaker.
- Filtrado de locutores en pipelines de transcripcion: identificar al hablante de cada intervencion antes de enviar el texto a un sistema ASR o de traduccion.
- Analisis forense de audio: como caracteristica auxiliar para agrupar grabaciones por locutor en un analisis exploratorio, nunca como prueba pericial dado su EER.
- Indexacion de archivos de audio personales: construir un indice de embeddings para buscar grabaciones por voz en un archivo domestico.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion multi-dominio sobre el split controlado de 381 locutores, con intervalos de confianza bootstrap del 95 % de aproximadamente 0,8 % de semiancho en 8.000 ensayos):

| Metrica | 1 utterance | 3 utterances |
|---|---|---|
| EER agrupado (paso 4.600, final) | 14,80 % | 10,10 % |
| EER agrupado (paso 4.000, rodilla) | 14,59 % | 10,00 % |
| EER agrupado (paso 400) | 28,12 % | 24,93 % |

Referencias de orientacion citadas en la model card (no son resultados de este checkpoint): sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan aproximadamente 0,9 % EER en la lista completa VoxCeleb1-O, y sistemas de menos de un millon de parametros alrededor del 2 %. La desviacion estandar entre semillas 0-2 del EER agrupado a 1 utterance es de 0,08 a 0,41 % absoluto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (2,03 M parametros, unos 8 MB), mas el espacio de activaciones, que es despreciable para audios de pocos segundos.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se entreno en una estacion de trabajo con CPU, por lo que la inferencia en CPU es viable.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: la libreria `flaxspeaker` con JAX/Flax es la via nativa; los pesos estan en safetensors y msgpack, por lo que se puede cargar con `safetensors` y ejecutar en JAX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un extractor de audio.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano del modelo, se espera que sean muy bajos por utterance, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_conformer_small_arcface | 2,03 M | audio 16 kHz, crops 90-180 frames | 14,80 % (1 utt), 10,10 % (3 utt) en split propio de 381 locutores | Apache 2.0 | Hugging Face, libreria flaxspeaker |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | audio 16 kHz | ~0,9 % en VoxCeleb1-O completo (VoxCeleb2-dev) | no disponible | implementaciones publicas |
| EfficientTDNN (Wang et al., 2022) | < 1 M | audio 16 kHz | ~2 % en VoxCeleb1-O | no disponible | implementacion publicada |

La comparacion no es directa: los EER de ECAPA-TDNN y EfficientTDNN corresponden a evaluaciones sobre VoxCeleb1-O con entrenamiento en VoxCeleb2-dev (miles de locutores), mientras que este checkpoint se evalua en un split controlado de 381 locutores. No se dispone de datos de otros modelos JAX/Flax comparables en la informacion proporcionada.

## Limitaciones y advertencias

- EER absoluto alto (14,80 % con 1 utterance) por la baja diversidad de locutores del corpus de entrenamiento; no es un modelo de estado del arte ni apto para produccion critica.
- Entrenado con solo 381 locutores y 9.447 utterances, frente a los 5.994 locutores y ~1,1 M utterances de VoxCeleb2-dev; el sesgo hacia esos dominios (lectura, conversacional chino, internet) puede degradar el rendimiento en otras condiciones acusticas.
- Riesgo de falsos positivos y negativos en verificacion: el umbral de similitud coseno debe calibrarse por dominio y no se garantiza su transferencia.
- No hay informacion sobre sesgos demograficos (genero, edad, acento) en la model card; es esperable que el rendimiento varie entre grupos.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino una implementacion propia de `flaxspeaker` (Mel de 80 dimensiones, VAD y CMVN); usar otro frontend invalida los embeddings.
- Los pesos incluyen cabezas de entrenamiento (GE2E w,b, Dr-Vector, PFAS) ademas del encoder; hay que seleccionar correctamente la parte de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara explicitamente que no es un producto oficial de Google y que la reimplementacion se basa solo en papers.
- No hay datos de cuantizacion ni de despliegue en runtimes de inferencia estandar, lo que limita su integracion en stacks fuera de JAX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_arcface
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
