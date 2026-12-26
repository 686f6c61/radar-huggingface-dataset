# wq2012/vox_conformer_small_ge2e

## Resumen

`vox_conformer_small_ge2e` es un extractor de embeddings de hablante (speaker embeddings) de 2.029.894 parametros de inferencia, desarrollado por el usuario `wq2012` como parte de la libreria `FlaxSpeaker`. Implementa en JAX/Flax, desde cero y a partir de articulos publicados, un backbone Conformer de tamano "small" con pooling temporal atento (ATP) y un objetivo de entrenamiento GE2E softmax, con puntuacion por similitud coseno. Su funcion es convertir un fragmento de audio en un vector de 192 dimensiones que representa la identidad del hablante, util para verificacion y reconocimiento de locutor.

El modelo es relevante como referencia reproducible y ligera: no es un sistema de vanguardia entrenado a gran escala, sino un punto de control convergido sobre un corpus pequeno (30 hablantes, 750 enunciados de VoxCeleb1) que sirve para comparaciones relativas controladas dentro del benchmark FlaxSpeaker. Con menos de 2,1 millones de parametros y licencia Apache 2.0, es un candidato adecuado para experimentacion en CPU, pipelines embebidos y validacion de metodologia.

La ficha refleja las advertencias del autor: los resultados absolutos estan limitados por la diversidad de hablantes del entrenamiento y no deben interpretarse como estado del arte de reconocimiento de locutor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atento (ATP) |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; frontend con recortes variables de 90 a 180 frames durante entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea independiente del idioma; datos en ingles de VoxCeleb1) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |

Detalles adicionales de configuracion:

| Parametro | Valor |
|---|---|
| Dimension del embedding de salida | 192 |
| Objetivo de entrenamiento | GE2E softmax (Wan et al. 2018, Eq. 6; centroides leave-one-out exactos) |
| Funcion de scoring | similitud coseno |
| Frontend de audio | 80 dimensiones de Mel log-natural a 16000 Hz + VAD por energia a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Datos de entrenamiento | VoxCeleb1, 30 hablantes, 750 enunciados (particion de test) |
| Pasos de entrenamiento | 1000 pasos x 32 enunciados (~42,67 epocas), semilla 42 |
| Libreria | flaxspeaker (>= 0.9), JAX/Flax |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El encoder es un Conformer de tamano "small" implementado en JAX/Flax, que combina bloques de atencion y convolucion para modelar secuencias de audio. Sobre la salida del encoder se aplica una cabeza de pooling temporal atento (ATP, adaptada de un articulo de identificacion de idioma en streaming, arXiv:2202.12163) que produce el vector de 192 dimensiones. El entrenamiento emplea la perdida GE2E softmax con centroides leave-one-out exactos, siguiendo la formulacion de Wan et al. (arXiv:1710.10467), e incorpora elementos de los articulos Dr-Vectors (arXiv:2104.01989) y PFAS (arXiv:2203.05642) en las cabezas de scoring. La verificacion se realiza mediante similitud coseno entre embeddings.

El entrenamiento es deliberadamente de presupuesto reducido: 1000 pasos de gradiente con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a unas 42,67 epocas sobre 750 enunciados de 30 hablantes de VoxCeleb1, con warmup de 100 pasos y margen de seguridad de 2 epocas, ejecutado en una estacion de trabajo CPU con semilla 42. Los recortes de audio son de longitud variable entre 90 y 180 frames con mascara de validez exacta. No se menciona RLHF ni DPO; el entrenamiento es puramente supervisado con la perdida de embedding descrita. El autor declara que es una reimplementacion independiente a partir de los articulos, sin codigo ni datos propietarios.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de locutor (speaker verification) mediante similitud coseno entre embeddings.
- Reconocimiento de locutor (speaker recognition) comparando contra un conjunto de embeddings de referencia.
- Puntuacion con variantes GE2E (`w,b`), Dr-Vector y PFAS segun las cabezas incluidas en los pesos.
- Funcionamiento en escenarios de 1 enunciado y 3 enunciados (multi-utterance enrollment/evaluation).
- Frontend integrado de extraccion de caracteristicas: Mel de 80 dimensiones con VAD por energia y CMVN.
- Ejecucion sobre CPU con JAX/Flax; el checkpoint se cargo y evaluo en una estacion de trabajo CPU.
- No se documentan capacidades de generacion de texto, vision, tool calling, agentes ni razonamiento multi-paso: el modelo es un extractor de caracteristicas de audio.

## Casos de uso

- Verificacion de identidad por voz en aplicaciones de acceso: se compara el embedding del audio entrante con el embedding de referencia del usuario mediante similitud coseno, con un umbral calibrado sobre EER. El modelo es ligero (2,03 M de parametros) y puede ejecutarse en CPU.
- Control de acceso telefonico o de call center: enrolar al cliente con 1 a 3 enunciados y verificar llamadas posteriores comparando embeddings, usando la variante de 3 enunciados que reduce el EER de 20,50 % a 16,00 % en el conjunto de evaluacion del autor.
- Segmentacion y agrupacion de grabaciones (diarizacion basica): extraer embeddings por ventana y agrupar por similitud coseno para separar interlocutores en reuniones o entrevistas con pocos hablantes.
- Prototipado de investigacion en biometria de voz: servir como linea base reproducible en JAX/Flax para comparar frontal, pooling y funciones de perdida dentro del benchmark FlaxSpeaker, con resultados de referencia publicados (EER, minDCF, ROC-AUC e intervalos bootstrap).
- Filtrado de datos de audio: detectar y eliminar grabaciones duplicadas o con el mismo locutor en un corpus mediante comparacion de embeddings, reduciendo fugas entre particiones de entrenamiento y test.
- Deteccion de locutor en dispositivos embebidos o sin GPU: al caber holgadamente en memoria y ejecutarse en CPU, es adecuado para pruebas de concepto en Raspberry Pi o estaciones modestas antes de migrar a modelos mayores.
- Validacion de pipelines de ingestión: comprobar automaticamente que un audio coincide con el hablante declarado en metadatos antes de almacenarlo en un archivo de voz.

## Benchmarks y rendimiento

Metricas publicadas por el autor en la model card y en `eval_results.json` (EER en tanto por ciento). Los datos corresponden a evaluacion sobre un corpus pequeno de 30 hablantes de VoxCeleb1, no al listado completo VoxCeleb1-O.

| Checkpoint / punto de entrenamiento | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 22,50 % | 20,20 % |
| Paso 900 (rodilla de convergencia) | 20,25 % | 16,60 % |
| Paso 1000 (final, pesos publicados) | 20,50 % | 16,00 % |
| Universal Pooled final | 23,64 % | 20,70 % |

Otras metricas calculadas y disponibles en `eval_results.json`: minDCF, ROC-AUC, intervalos de confianza bootstrap al 95 % (semi-anchura ~0,8 % con 8000 ensayos) y subconjunto VoxCeleb1-O de 10 hablantes. La desviacion estandar entre semillas 0-2 del EER pooled 1-utt es de 0,08 a 0,41 % absoluto.

Como referencia orientativa citada por el autor, sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo, y sistemas de menos de 1 millon de parametros ~2 %. Esta comparacion no es directa: los presentes checkpoints se entrenaron en 30 hablantes frente a 5.994 hablantes de VoxCeleb2-dev.

## Requisitos de hardware

- VRAM estimada: minimo; el modelo tiene 2.029.894 parametros de inferencia, lo que supone unos 8 MB en float32 y aproximadamente 4 MB en float16. Con buffers de activacion y frontend, la huella total es del orden de decenas de MB.
- GPU recomendadas: no requiere GPU. El autor lo entreno y evaluo en CPU; cualquier GPU moderna (A100, H100, RTX 4090, RTX 3090, incluso integradas) puede ejecutarlo sin problema, aunque no aporta ventaja significativa frente a CPU para lotes pequenos.
- Compatibilidad con GPU de consumo: si, en cualquier GPU de consumo actual y en la mayoria de iGPU, dado el tamano del modelo.
- Opciones de despliegue: la libreria nativa es `flaxspeaker` (JAX/Flax) con pesos en `model.safetensors` y `flax_model.msgpack`. No se documentan exportaciones a GGUF, ONNX, vLLM, Ollama o TGI. El frontend no es un `AutoFeatureExtractor` de Hugging Face, por lo que hay que usar el frontend propio de `flaxspeaker`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/vox_conformer_small_ge2e` | 2,03 M (inferencia) | Recortes de 90-180 frames (variable) | 20,50 % EER 1-utt / 16,00 % 3-utt en corpus propio de 30 hablantes | Apache 2.0 | Hugging Face, libreria `flaxspeaker` |
| ECAPA-TDNN (referencia citada, Desplanques et al. 2020) | mayor (segun configuracion; no disponible en la informacion) | VoxCeleb2-dev | ~0,9 % EER en VoxCeleb1-O completo | no disponible | no disponible |
| EfficientTDNN <1M (Wang et al. 2022, referencia citada) | <1 M | VoxCeleb2-dev | ~2 % EER (según model card) | no disponible | no disponible |
| Modelos de reconocimiento de locutor de Hugging Face (categoria general) | no disponible | no disponible | no disponible | variable | no disponible |

La comparacion con ECAPA-TDNN y EfficientTDNN es orientativa y no homogenea: los entrenamientos difieren en numero de hablantes (30 frente a ~6.000) y clases de evaluacion.

## Limitaciones y advertencias

- El checkpoint esta entrenado a convergencia sobre solo 30 hablantes y 750 enunciados (VoxCeleb1, particion de test), no sobre VoxCeleb2-dev ni sobre corpus de miles de hablantes; los EER absolutos (16-23 %) son muy superiores a los de sistemas industriales.
- No es un producto oficial de Google; la libreria y los pesos son una reimplementacion independiente a partir de articulos publicados.
- El modelo esta orientado a comparaciones relativas controladas dentro del benchmark FlaxSpeaker, no a despliegue en produccion biometrica.
- Riesgo de sesgo: la diversidad de hablantes, acentos, generos y condiciones acusticas del conjunto de entrenamiento es minima, por lo que la generalizacion fuera de dominio no esta caracterizada.
- El paquete de distribucion (`flaxspeaker >= 0.9`) y el frontend propio de audio implican dependencias no estandar; no hay extractor de caracteristicas de Hugging Face compatible.
- La ventana de entrada se define en frames (90-180 durante entrenamiento) y la evaluacion se hace en registros de 1 o 3 enunciados; no se documenta el comportamiento en audios de duracion muy distinta.
- La estimacion de incertidumbre del EER tiene una semi-anchura bootstrap al 95 % de ~0,8 %, lo que debe considerarse al comparar diferencias pequenas entre configuraciones.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; no se documentan restricciones adicionales sobre los datos de VoxCeleb1 usados en el entrenamiento.
- Riesgo de confundir el embedding con una identificacion positiva de una persona: es una representacion estadistica, no un sistema de autenticacion seguro por si solo.
- Alucinacion: no aplica en el sentido de modelos generativos, aunque si puede producirse una verificacion falsa positiva por ejemplos de similitud coseno elevada en hablantes parecidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/vox_conformer_small_ge2e
- Coleccion FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS (Parameter-Free Attentive Scoring): https://arxiv.org/abs/2203.05642
