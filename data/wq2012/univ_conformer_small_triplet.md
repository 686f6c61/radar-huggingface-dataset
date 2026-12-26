# wq2012/univ_conformer_small_triplet

## Resumen

`univ_conformer_small_triplet` es un modelo de extraccion de embeddings de hablante (speaker embeddings) de 2.029.892 parametros, desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Su proposito es resolver tareas de verificacion y reconocimiento de hablante: dado un audio, produce un vector de 192 dimensiones que permite decidir si dos segmentos pertenecen a la misma persona mediante similitud coseno. El modelo combina un backbone Conformer de tamano "small", pooling temporal atento (ATP) y un objetivo de entrenamiento triplet con puntuacion coseno.

Tecnicamente es relevante porque reimplementa desde cero, en JAX/Flax y a partir unicamente de papers publicados, tecnicas de reconocimiento de hablante como GE2E, Dr-Vectors, ATP y PFAS. Esto lo convierte en una referencia reproducible y ligera (menos de 2,1 millones de parametros, formato safetensors) para experimentar con pipelines de speaker verification en CPU o GPU de gama baja.

Ahora bien, el propio autor advierte de que se trata de un checkpoint de convergencia sobre un corpus pequeno de benchmark (381 hablantes, 9.447 utterances, ~15,58 epocas, 4.600 pasos), no una reproduccion a gran escala de los resultados de los papers. Sus EER absolutos (23,23 % en 1 utterance y 19,57 % en 3 utterances) estan lejos del estado del arte industrial y solo son comparables de forma relativa dentro del benchmark FlaxSpeaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal ATP (Attentive Temporal Pooling) |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio; entrenado con crops variables de 90-180 frames) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y msgpack; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No disponible (modelo de audio independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de tamano small seguido de una cabeza de pooling temporal ATP (Attentive Temporal Pooling, adaptada de un paper de identificacion de idioma) que resume la secuencia en un embedding de 192 dimensiones. Se entrena con un objetivo triplet y se evalua con similitud coseno. El frontend de audio es propio de `flaxspeaker.AudioFrontend` —80 bandas Mel en escala logaritmica natural a 16 kHz, VAD por energia a nivel de frame y CMVN— y no un `AutoFeatureExtractor` estandar de Hugging Face.

El entrenamiento se realizo en una estacion de trabajo CPU con semilla 42, durante 4.600 pasos de gradiente en mini-batches de 32 utterances (8 hablantes x 4 utterances), equivalentes a unas 15,58 epocas sobre un pool controlado de 9.447 utterances y 381 hablantes provenientes de LibriSpeech, CN-Celeb2 y VoxCeleb1. El presupuesto `S_safe` incluye margen de seguridad de +2 epocas y warmup de 460 pasos. La evolucion del EER pooled 1-utterance fue 28,89 % en el paso 400, 23,79 % en el paso 4000 y 23,23 % en el paso 4600; en 3 utterances, de 25,97 % a 20,13 % y 19,57 % respectivamente. La desviacion estandar entre semillas 0-2 en EER 1-utterance es de 0,08-0,41 % absoluto, mientras que el intervalo de confianza bootstrap al 95 % (8.000 ensayos) tiene una semianchura de ~0,8 %.

## Capacidades

- Extraccion de speaker embeddings de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante (comprobar si dos audios son de la misma persona) mediante similitud coseno.
- Reconocimiento de hablante (identificar a que hablante registrado corresponde un audio) comparando contra un conjunto de embeddings de referencia.
- Pooling temporal atento (ATP) para agregar informacion a lo largo del tiempo, pensado para audio de duracion variable.
- Soporte multilingue implicito: el modelo atiende caracteristicas acusticas y no depende de un idioma concreto, aunque el corpus de entrenamiento combina ingles (LibriSpeech, VoxCeleb) y chino (CN-Celeb2).
- No incluye capacidades de generacion de texto, razonamiento, codigo, tool calling, vision ni agentes: es un extractor de caracteristicas de audio.

## Casos de uso

- Control de acceso por voz de baja exigencia: verificar que un usuario enrolado coincide con su grabacion previa usando similitud coseno sobre embeddings de 192 dimensiones. Adecuado para demos y pruebas piloto, no para entornos de seguridad critica dado el EER del checkpoint.
- Agrupacion y segmentacion de hablantes en grabaciones de reuniones: extraer embeddings por ventana y agruparlos por distancia coseno para separar intervenciones de distintos hablantes en post-procesado.
- Prototipado de pipelines de speaker verification en JAX/Flax: gracias a sus ~2 millones de parametros y a su naturaleza de benchmark reproducible, sirve para validar cambios de frontend, pooling o funcion de perdida en CPU.
- Investigacion academica sobre funciones de perdida (triplet frente a GE2E, Dr-Vectors o PFAS): el propio autor lo publica como punto de comparacion controlado dentro de la coleccion FlaxSpeaker.
- Sistemas de analisis de contenidos de audio (podcasts, entrevistas): etiquetar segmentos por hablante antes de pasar a transcripcion o indexacion, siempre con revision manual por la tasa de error.
- Filtrado de datos de entrenamiento ASR: detectar grabaciones que contienen un mismo hablante repetido o duplicados aproximados mediante comparacion de embeddings.
- Pruebas de integracion en entornos de recursos limitados: con 2 millones de parametros cabe holgadamente en CPU, lo que permite verificar pipelines de descarga y carga de pesos sin depender de GPU.

## Benchmarks y rendimiento

El autor publica metricas de evaluacion en `eval_results.json` sobre su corpus multi-dominio. Los valores reportados en la model card son:

| Metrica | 1 utterance | 3 utterances |
|---|---|---|
| Pooled EER | 23,23 % | 19,57 % |

El EER pooled 1-utterance era 28,89 % en el paso 400 y 23,79 % en el paso 4000. La model card menciona tambien una evaluacion sobre un subconjunto de 10 hablantes de VoxCeleb1-O y metricas de minDCF, ROC-AUC e intervalos bootstrap al 95 %, pero no incluye sus valores numericos en la informacion disponible. La desviacion estandar entre semillas 0-2 es de 0,08-0,41 % absoluto en EER 1-utterance; la semianchura del CI bootstrap al 95 % es de ~0,8 %. Como referencia externa, la model card cita ~0,9 % EER en VoxCeleb1-O para ECAPA-TDNN (Desplanques et al., 2020) y ~2 % para sistemas EfficientTDNN con menos de 1 millon de parametros (Wang et al., 2022), aunque estos se entrenaron sobre VoxCeleb2-dev.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 2.029.892 parametros, por lo que la inferencia ocupa pocos MB (aprox. 8 MB en FP32 para los pesos) mas el estado del frontend Mel/VAD.
- GPU recomendadas: no requiere GPU; se entreno y evalua en CPU. Cualquier GPU moderna (A100, H100, RTX 4090, RTX 3060 y similares) es sobrada y probablemente desaprovechada.
- Cabe en cualquier GPU consumer e incluso en CPU de gama media.
- Opciones de despliegue: la libreria prevista es `flaxspeaker >= 0.9.0` (JAX/Flax). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de generacion de texto.
- Latencia y throughput estimados: no disponibles. El autor no publica cifras de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_triplet` | 2.029.892 | Embeddings de hablante, 192 dim, corpus 381 hablantes | 23,23 % (1-utt) / 19,57 % (3-utt) en benchmark propio | Apache 2.0 | Hugging Face (`wq2012/univ_conformer_small_triplet`) |
| EfficientTDNN (Wang et al., 2022) | <1M | Speaker verification, VoxCeleb2-dev | ~2 % en VoxCeleb1-O | No disponible | Referencia bibliografica, no se indica descarga |
| ECAPA-TDNN (Desplanques et al., 2020) | No especificado en la informacion disponible | Speaker verification, VoxCeleb2-dev | ~0,9 % en VoxCeleb1-O | No disponible | Referencia bibliografica, no se indica descarga |
| Otros checkpoints FlaxSpeaker | No disponible | Coleccion de modelos speaker recognition | Variados | Apache 2.0 (los publicados en la coleccion) | Coleccion de Hugging Face de `wq2012` |

La comparacion directa de EER no es equitativa: el checkpoint de este articulo se entrena con 381 hablantes y el resto con miles o cientos de miles. Su uso previsto es la comparacion relativa dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias

- Aviso del autor: el modelo es un checkpoint de convergencia sobre un corpus pequeno (381 hablantes, 9.447 utterances, ~15,58 epocas), no una reproduccion a gran escala de los resultados de los papers. Sus EER absolutos no son representativos de sistemas entrenados con miles de hablantes.
- Sesgos potenciales derivados del dataset de entrenamiento (LibriSpeech, CN-Celeb2, VoxCeleb1): la distribucion de acentos, idiomas, edades y generos del corpus condiciona el rendimiento fuera de ese dominio, en particular con audio de calidad pobre o con acento poco representado.
- Riesgo de degradacion por ruido: el frontend usa VAD por energia y CMVN, sensible a condiciones acusticas adversas que no aparecen en el corpus de entrenamiento.
- No es apto para seguridad critica ni verificacion biometrica productiva: las tasas de error publicadas (19-23 % EER) son demasiado altas paras aplicaciones serias.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no cuenta con respaldo oficial de Google ("This is not an officially supported Google product"); conviene no presentarlo como componente oficial de ninguna plataforma.
- Requiere la libreria `flaxspeaker >= 0.9.0` para cargar el checkpoint; no es compatible directamente con los pipelines estandar de `transformers` ni con `AutoFeatureExtractor`.
- Idiomas soportados no documentados: no hay garantia de comportamiento con idiomas distintos de los presentes en el corpus de entrenamiento.
- El batch de entrenamiento y el presupuesto de pasos son fijos (seed 42); variaciones de reproducibilidad entre semillas de 0,08 a 0,41 % en EER implican que las comparativas finas deben usar la misma semilla.
- La model card cite etiquetas de formato y avisos de uso, incluida la advertencia sobre la procedencia del training-crop (`U(90, 180)` frente a crops fijos de 180 frames); evaluar los pesos con la version actual de la libreria reproduce las metricas archivadas, pero versiones antiguas del codigo pueden dar valores distintos.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_triplet
- Coleccion FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/librispeech_asr
- Dataset CN-Celeb: https://huggingface.co/datasets/cnceleb
- Dataset VoxCeleb: https://huggingface.co/datasets/voxceleb
