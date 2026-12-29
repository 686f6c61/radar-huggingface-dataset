# wq2012/univ_ecapa_tdnn_tiny_ge2e

## Resumen

`univ_ecapa_tdnn_tiny_ge2e` es un modelo de extraccion de embeddings de hablante (speaker verification/recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos publicados de reconocimiento de hablante. El modelo emplea una arquitectura ECAPA-TDNN en su variante `tiny` con pooling temporal `asp` y un objetivo de entrenamiento GE2E softmax, y produce vectores de 128 dimensiones que se comparan mediante similitud coseno para verificar si dos fragmentos de audio pertenecen al mismo hablante.

Se trata de un checkpoint de ablacion experimental ("Tier 1 Controlled Zoo") entrenado sobre un subconjunto controlado de 9.447 enunciados de 381 hablantes procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, con 4.600 pasos de entrenamiento (~15,58 epocas) y 626.722 parametros de inferencia. Su relevancia es metodologica: sirve como referencia reproducible para comparaciones relativas dentro del benchmark FlaxSpeaker, no como modelo de produccion. El autor advierte explicitamente que los EER absolutos estan limitados por la diversidad de hablantes del corpus de entrenamiento y que no debe compararse con sistemas industriales entrenados sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (`tiny`) con pooling temporal ASP |
| Parametros totales | 629.600 (metadatos Hub); 626.722 de inferencia (encoder + cabeza de scoring, excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrenamiento variable entre 90 y 180 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de hablante independiente del idioma; entrenado con datos en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, flax_model.msgpack |
| Dimension de salida (embedding) | 128 |
| Frontend de audio | Mel de 80 dimensiones en logaritmo natural a 16.000 Hz, VAD por energia a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Objetivo de entrenamiento | GE2E softmax (Wan et al. 2018, Eq. 6, centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Biblioteca | flaxspeaker (JAX/Flax) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation in Time Delay Neural Network), una red TDNN con modulos de atencion por canal y agregacion multi-escala, adaptada aqui en configuracion `tiny`. Sobre las representaciones del encoder se aplica un pooling temporal atencional (`asp`, repurposed de un paper de identificacion de idioma, arXiv:2202.12163) que agrega la secuencia temporal en un unico vector de 128 dimensiones. El entrenamiento utiliza la funcion de perdida GE2E softmax con centroides leave-one-out exactos, y la verificacion en inferencia se realiza por similitud coseno entre embeddings.

El entrenamiento se llevo a cabo durante 4.600 pasos de gradiente con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a ~15,58 epocas sobre un pool controlado de 9.447 enunciados de 381 hablantes extraidos de LibriSpeech, CN-Celeb2 y VoxCeleb1, con semilla 42 y sobre una estacion de trabajo CPU. Se aplico un margen de seguridad `S_safe = X + 2 epocas` con warmup de 460 pasos. Los recortes de entrenamiento fueron de longitud variable `U(90, 180)` frames con mascara de validez exacta. La progresion del EER universal agrupado fue: paso 400 con 27,24% (1-utt) / 23,37% (3-utt); paso 4.000 (rodilla) con 18,48% / 14,37%; paso 4.600 (final) con 17,80% / 14,20%. La desviacion estandar entre semillas 0-2 del EER agrupado 1-utt es de 0,08-0,41% absoluto, y el intervalo de confianza bootstrap al 95% con 8.000 ensayos tiene una semi-amplitud de ~0,8%.

## Capacidades

- Extraccion de embeddings de hablante de 128 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante (speaker verification): comparacion de dos embeddings mediante similitud coseno para determinar si pertenecen al mismo hablante.
- Identificacion de hablante (speaker recognition): comparacion contra una galeria de embeddings registrados.
- Funciona sobre audio de longitud variable gracias al pooling temporal atencional y al VAD por energia integrado en el frontend.
- Independiente del idioma a nivel de arquitectura (el modelo de hablante no depende del contenido linguistico), aunque entrenado solo con datos en ingles y chino.
- No soporta generacion de texto, tool calling, agentes, vision ni capacidades multimodales: es un modelo exclusivamente de extraccion de caracteristicas de audio.

## Casos de uso

- Verificacion de identidad en llamadas telefonicas o atencion al cliente: el modelo genera un embedding del audio entrante y lo compara por similitud coseno con el embedding de referencia del cliente registrado; su tamano reducido (626.722 parametros) permite ejecutarlo en CPU con baja latencia.
- Control de acceso por voz en dispositivos embebidos: al ocupar menos de 1 MB en pesos safetensors, puede desplegarse en Raspberry Pi o microcontroladores con JAX/Flax o convertido a otro runtime, realizando la verificacion local sin enviar audio a la nube.
- Diarizacion de reuniones y transcripciones: extraer embeddings por segmento de hablante y agrupar por similitud coseno para etiquetar quien habla en cada tramo de una grabacion multi-participante.
- Analisis forense de audio: comparar muestras de voz de una grabacion con muestras de referencia para apoyar tareas de atribucion de hablante, siempre con las cautelas de precision del modelo.
- Deteccion de fraude en banca telefonica: verificar que la voz del interlocutor coincide con la del titular registrado antes de autorizar operaciones sensibles, usando el scorer de coseno como primera capa de filtrado.
- Benchmarking y reproduccion academica: el checkpoint sirve como referencia controlada para comparar variantes de arquitectura ECAPA-TDNN, funciones de perdida (GE2E, Dr-Vectors, PFAS) y estrategias de pooling dentro del zoo de ablaciones de FlaxSpeaker.
- Investigacion en representaciones de hablante: extraer los vectores de 128 dimensiones para estudiar la estructura del espacio de embeddings o entrenar clasificadores ligeros aguas abajo.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los EER del propio entrenamiento sobre el pool controlado de 381 hablantes:

| Metrica | Paso 400 | Paso 4.000 | Paso 4.600 (final) |
|---|---|---|---|
| EER universal agrupado, 1-utt | 27,24% | 18,48% | 17,80% |
| EER universal agrupado, 3-utt | 23,37% | 14,37% | 14,20% |

El autor indica como referencia orientativa que sistemas ECAPA-TDNN publicados entrenados sobre VoxCeleb2-dev alcanzan ~0,9% EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020) y sistemas de menos de 1M de parametros ~2% (Wang et al., EfficientTDNN, 2022). No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan ~2,5 MB en float32 (626.722 parametros) y el frontend de audio requiere buffers pequenos para espectrogramas Mel de 80 dimensiones.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 4090, A100, H100 o incluso GPUs integradas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, etc.) y tambien en CPU.
- Opciones de despliegue: JAX/Flax mediante la libreria `flaxspeaker` (unica via documentada); no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor menciona entrenamiento en CPU sin cuantificar tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_ecapa_tdnn_tiny_ge2e` | 626.722 (inferencia) | no disponible (audio variable) | 17,80% (1-utt) / 14,20% (3-utt) en pool de 381 hablantes | Apache 2.0 | Hugging Face, JAX/Flax |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20M (referencia) | no disponible | ~0,9% en VoxCeleb1-O | no disponible | no disponible |
| EfficientTDNN (Wang et al., 2022) | <1M | no disponible | ~2% en VoxCeleb1-O | no disponible | no disponible |

La comparativa debe interpretarse con cautela: los EER no son directamente comparables porque el modelo de FlaxSpeaker se entrena sobre un corpus de 381 hablantes frente a los 5.994 hablantes y ~1,1M enunciados de VoxCeleb2-dev de los modelos de referencia. No se dispone de datos comparativos adicionales.

## Limitaciones y advertencias

- Checkpoint de ablacion experimental: el autor lo declara explicitamente como no apto para produccion; para uso productivo recomienda los seis modelos "flagship" de la coleccion principal de FlaxSpeaker.
- EER absoluto alto (17,80% 1-utt, 14,20% 3-utt) debido al corpus de entrenamiento reducido (381 hablantes, <=25 enunciados por hablante), muy inferior a los sistemas industriales.
- No es un producto oficialmente soportado de Google; es una reimplementacion independiente en JAX/Flax a partir de papers publicados.
- El frontend de audio (`flaxspeaker.AudioFrontend`) no es un `AutoFeatureExtractor` de Hugging Face, por lo que no se puede usar directamente con la API estandar de `transformers`.
- El modelo no genera texto ni realiza otras tareas; cualquier uso fuera de extraccion de embeddings de hablante requiere cabezas o pipelines adicionales.
- Sensibilidad a condiciones acusticas: al entrenarse con datos limitados de LibriSpeech, CN-Celeb2 y VoxCeleb1, puede degradarse en dominios no representados (ruido, canales telefonicos, edades o acentos atipicos).
- Riesgo de falsos positivos/negativos en verificacion: con EER ~14-18%, es inadecuado como unico factor de autenticacion en escenarios de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias de rendimiento.
- No se han publicado datos sobre sesgos demograficos (genero, edad, acento) ni sobre el rendimiento por subgrupos.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_ecapa_tdnn_tiny_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (pooling atencional): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
