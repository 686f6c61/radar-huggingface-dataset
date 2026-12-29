# wq2012/cn_ecapa_tdnn_small_arcface

## Resumen

`cn_ecapa_tdnn_small_arcface` es un modelo de extraccion de embeddings de voz (speaker embeddings) implementado en JAX/Flax y publicado por el autor wq2012 dentro del proyecto FlaxSpeaker. Se trata de un checkpoint de ablacion de la "Tier 1 Controlled Zoo": una reimplementacion desde cero, basada unicamente en papers publicados, de arquitecturas y funciones de perdida clasicas de reconocimiento de hablante (ECAPA-TDNN, GE2E, Dr-Vectors, ATP y PFAS). El modelo no es un producto oficial de Google ni una reproduccion a gran escala de los resultados de esos papers.

Con 1.690.176 parametros totales en el Hub (1.684.416 de inferencia, excluyendo el clasificador de entrenamiento) y una salida de embeddings de 192 dimensiones, el modelo resuelve la tarea de verificacion e identificacion de hablante mediante similitud coseno. Su relevancia es acotada pero clara: sirve como punto de referencia reproducible y controlado para comparar variantes de arquitectura, pooling y funcion de perdida dentro del benchmark de FlaxSpeaker, no como modelo de produccion.

Fue entrenado hasta convergencia sobre un subconjunto pequeno y controlado (119 hablantes, 2.909 enunciados de CN-Celeb2, ~39,60 epocas) en una estacion de trabajo con CPU, con semilla 42. Por ello sus tasas de error son ordenes de magnitud superiores a las de sistemas industriales entrenados con miles de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante small) con pooling temporal ASP (Attentive Statistics Pooling) |
| Parametros totales | 1.690.176 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrenado con recortes variables de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (datos de entrenamiento en CN-Celeb2, corpus de hablantes chinos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria flaxspeaker, JAX/Flax) |
| Dimension de salida (embedding) | 192 |
| Funcion de perdida | ArcFace |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz + VAD por energia a nivel de frame + CMVN |
| Pasos de entrenamiento | 1.800 pasos x 64 enunciados (~39,60 epocas), semilla 42 |
| Datos de entrenamiento | CN-Celeb2 (119 hablantes, 2.909 enunciados) |

## Arquitectura y entrenamiento

El backbone es una ECAPA-TDNN en su variante `small`, con pooling temporal `asp` (Attentive Statistics Pooling) y una cabeza de embedding de 192 dimensiones. La funcion de perdida es ArcFace con un calentamiento lineal del margen angular durante los primeros 250 pasos, tras lo cual el margen se mantiene fijo. La verificacion se realiza comparando embeddings mediante similitud coseno. La implementacion es una reimplementacion en JAX/Flax escrita a partir de cuatro papers: GE2E (arXiv:1710.10467), Dr-Vectors (arXiv:2104.01989), ATP (arXiv:2202.12163, con la cabeza de pooling reutilizada de un trabajo de identificacion de idioma) y PFAS (arXiv:2203.05642).

El entrenamiento se ejecuto durante 1.800 pasos de gradiente con mini-batches de 64 enunciados (8 hablantes x 4 enunciados) sobre los 2.909 enunciados del subconjunto de entrenamiento de CN-Celeb2 con 119 hablantes, en una estacion de trabajo con CPU y con semilla 42. El presupuesto incluye un margen de seguridad de `S_safe = X + 2 epocas` y un calentamiento de 180 pasos. Se usaron recortes de longitud variable `U(90, 180)` frames con mascara de validez exacta. La EER en dominio sobre CN-Celeb2 evoluciono desde el paso 400 (20,60 % con 1 enunciado / 15,20 % con 3 enunciados) hasta el paso 1.800 (17,63 % / 13,00 %; con pooling universal 17,32 % / 12,83 %). La desviacion estandar entre semillas 0-2 en EER 1-utterance agrupada es de 0,08-0,41 puntos porcentuales absolutos, y el intervalo de confianza bootstrap al 95 % (8.000 ensayos) tiene una semianchura de ~0,8 %.

## Capacidades

- Extraccion de embeddings de voz de 192 dimensiones a partir de audio de 16.000 Hz (pipeline `feature-extraction`).
- Verificacion de hablante (comparacion de pares de embeddings mediante similitud coseno).
- Identificacion de hablante sobre un conjunto cerrado de hablantes mediante comparacion coseno contra una galeria.
- Funcionamiento con recortes de audio de longitud variable (90-180 frames) y mascara de validez.
- Deteccion de actividad de voz (VAD) integrada a nivel de frame en el frontend de audio.
- Entrenado con objetivos de margen angular (ArcFace) para mejorar la separacion de clases de hablante.
- No soporta generacion de texto, razonamiento, codigo, vision, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Validacion de arquitecturas en investigacion: el checkpoint actua como miembro de un zoo de ablacion controlado, de modo que otros investigadores pueden reproducir comparativas relativas entre variantes de backbone, pooling y perdida bajo un presupuesto de computo identico y una semilla fijada.
- Pruebas de regresion en una libreria de reconocimiento de hablante: al reproducir exactamente las metricas archivadas con el codigo actual, sirve como referencia para detectar cambios no deseados en el pipeline de datos o en el modelo durante el desarrollo de FlaxSpeaker.
- Prototipado de un sistema de verificacion de hablante en un dominio de hablantes chinos: con la EER de dominio reportada (17,32 % con 1 utterance) ofrece un punto de partida medible antes de sustituirlo por un checkpoint entrenado a gran escala.
- Docencia y formacion en JAX/Flax: al ser una reimplementacion autocontenida de ECAPA-TDNN y ArcFace desde los papers, es util para explicar el flujo completo frontend de audio, pooling atencional, cabeza de embedding y verificacion coseno.
- Analisis de sensibilidad a la diversidad de hablantes: el repo documenta explicitamente el recorrido de EER entre pasos (paso 400 frente a paso 1.600 y 1.800) y las desviaciones entre semillas, lo que permite estudiar el efecto del tamano del corpus en modelos de menos de 2 millones de parametros.
- Generacion de embeddings para tareas auxiliares de agrupamiento (clustering) de audio en conjuntos pequenos: los recortes de 90-180 frames producen vectores de 192 dimensiones con coste compute minimo, adecuados para agrupar unas pocas horas de audio antes de adoptar un modelo mayor.

## Benchmarks y rendimiento

Resultados de EER reportados en la model card para el dominio CN-Celeb2 de la particion abierta de 119 hablantes:

| Punto de control | EER 1-utterance | EER 3-utterance |
|---|---|---|
| Paso 400 | 20,60 % | 15,20 % |
| Paso 1.600 (rodilla) | 17,87 % | 13,60 % |
| Paso 1.800 (final) | 17,63 % | 13,00 % |
| Paso 1.800, pooling universal | 17,32 % | 12,83 % |

La model card cita como orientacion cifras publicadas de ECAPA-TDNN entrenadas en VoxCeleb2-dev (~0,9 % EER en VoxCeleb1-O, Desplanques et al., 2020) y de sistemas de menos de 1 millon de parametros (~2 %, EfficientTDNN, Wang et al., 2022). Estas cifras corresponden a sistem as externos y no son comparables directamente con este checkpoint, cuyo corpus es de 119 hablantes frente a los 5.994 hablantes del conjunto de VoxCeleb2-dev. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (1,69 millones de parametros, ~6,8 MB de pesos) mas el coste de los buffers del frontend de audio.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer, incluida una RTX 3050 de 4 GB o una integrada; no requiere A100, H100 ni RTX 4090. El checkpoint fue entrenado en una estacion de trabajo con CPU, lo que demuestra que la inferencia en CPU es viable.
- Opciones de despliegue: la libreria `flaxspeaker` (JAX/Flax) es el camino documentado; el formato de pesos es `safetensors`. No se documentan conversiones a GGUF, ONNX ni integracion con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cn_ecapa_tdnn_small_arcface` | 1.690.176 | Recortes de 90-180 frames a 16 kHz | 17,32 % (1 utt, dominio CN-Celeb2) | apache-2.0 | Hugging Face, GitHub, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20,8 M (no disponible en detalle) | no disponible | ~0,9 % (VoxCeleb1-O) | no disponible | Referencia en paper |
| EfficientTDNN (Wang et al., 2022) | Menos de 1 M | no disponible | ~2 % | no disponible | Referencia en paper |

La comparativa es solo orientativa: el checkpoint aqui descrito esta entrenado con 119 hablantes frente a los 5.994 de VoxCeleb2-dev, por lo que las cifras de EER no son equiparables.

## Limitaciones y advertencias

- Checkpoint de ablacion: la model card advierte de que es un punto de control dentro de un zoo de ablacion y no un modelo de produccion; recomienda usar las seis variantes de datos completos de la coleccion principal para ese fin.
- No es un producto oficial de Google y la implementacion es una reimplementacion desde papers, no un codigo o dato propietario.
- Diversidad de hablantes muy limitada: 119 hablantes y 2.909 enunciados, con un maximo de 25 utterances por hablante. La EER absoluta esta acotada por la diversidad del corpus; se conoce un recorrido alto de EER de dominio (17,32 % con 1 planteamiento de reproductor).
- Entrenamiento en CPU con un presupuesto de 1.800 pasos y semilla unica (42), lo que limita la generalizacion fuera del corpus de entrenamiento.
- Discrepancias documentadas en la procedencia: el checkpoint se entreno con recortes `U(90, 180)` y mascara exacta, mientras que la huella de perdida en el paso 0 se compara con codigo actual (7,871 con recortes fijos de 180 frames, 8,6025 con recortes variables); la evaluacion con el codigo actual reproduce las metricas archivadas.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino `flaxspeaker.AudioFrontend`, por lo que no se integra directamente con pipelines estandar de Hugging Face.
- Riesgo de alucinacion: no aplica, el modelo no genera texto.
- Idioma y dominio: no se documentan idiomas soportados; el entrenamiento se apoya exclusivamente en CN-Celeb2, corpus de hablantes chinos.
- Licencia apache-2.0: permite uso comercial y redistribucion, pero conviene revisar las obligaciones de atribucion del proyecto FlaxSpeaker.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/cn_ecapa_tdnn_small_arcface
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
