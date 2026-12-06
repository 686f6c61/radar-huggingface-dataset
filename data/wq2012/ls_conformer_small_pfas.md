# wq2012/ls_conformer_small_pfas

## Resumen

`ls_conformer_small_pfas` es un modelo de verificación e identificación de hablante (speaker verification) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. No es un modelo de lenguaje: es un extractor de embeddings de hablante que recibe audio y produce representaciones de 640 dimensiones útiles para tareas de reconocimiento biométrico de voz. Está implementado desde cero en JAX/Flax, a partir de las descripciones publicadas en varios papers (GE2E, Dr-Vectors, ATP, PFAS), sin usar código ni datos propietarios.

La arquitectura combina un backbone Conformer de tamaño "small" con pooling temporal PFAS (Parameter-Free Attentive Scoring) y un objetivo de entrenamiento basado en Extended-Set Softmax. El modelo tiene 2.162.187 parámetros de inferencia (encoder más cabeza de scoring), un tamaño de repo de 0,1 GB y se distribuye con licencia Apache 2.0.

Es relevante para quienes necesitan un checkpoint ligero, reproducible y de código abierto para experimentar con verificación de hablante en JAX, o para comparar variantes dentro del benchmark controlado de FlaxSpeaker. Conviene subrayar que se entrenó solo con LibriSpeech (232 hablantes, 5.788 utterances) durante 2.400 pasos, por lo que sus cifras absolutas de EER no son comparables con sistemas industriales entrenados sobre VoxCeleb2.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante "small") con pooling temporal PFAS y scoring PFAS-SN |
| Parametros totales | 2.162.187 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa crops de 90 a 180 frames durante entrenamiento; ventana de inferencia no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (entrenado con LibriSpeech, corpus en inglés; el modelo es agnóstico al contenido lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de configuración "small" (atención y convolución combinadas, típico de ASR y tareas de audio) sobre un frontend de audio propio de FlaxSpeaker: Mel logarítmico natural de 80 dimensiones a 16 kHz, VAD a nivel de frame basado en energía y normalización CMVN. La representación de salida es un embedding de hablante de 640 dimensiones. El pooling temporal es PFAS, y la verificación usa PFAS-SN, una extensión de FlaxSpeaker que combina atención de frames `shared_nonlinear` con un ancla global ATP y 4 claves de (32 + 128) dimensiones.

El entrenamiento emplea un objetivo Extended-Set Softmax en variante propia (0,50 softmax por fila + 0,50 extended-set con desplazamiento de logit −log N, distinto de la ecuación 2 del paper original). Se entrenó durante 2.400 pasos con batches de 32 utterances (8 hablantes × 4 utterances), lo que equivale a unas 13,27 épocas sobre 5.788 utterances de 232 hablantes de LibriSpeech, con semilla 42 y warmup de 240 pasos. Los crops de entrenamiento son de longitud variable U(90, 180) frames con máscara de validez exacta. El checkpoint alcanzó convergencia en este corpus pequeño (EER en dominio de 11,20 % con 1 utterance y 7,80 % con 3 utterances en el paso 2.400).

## Capacidades

- Extracción de embeddings de hablante de 640 dimensiones a partir de audio.
- Verificación de hablante (1:1): comparación de dos utterances mediante el scorer PFAS-SN.
- Identificación de hablante (1:N) mediante comparación contra un conjunto de embeddings de referencia.
- Scoring con atención de frames y ancla global, orientado a robustez frente a duraciones variables.
- Frontend de audio integrado (Mel, VAD, CMVN) que no depende de `AutoFeatureExtractor` de Hugging Face.
- No soporta generación de texto, tool calling, agentes, visión ni audio-a-texto.
- Capacidades multilingües: no documentadas; el modelo aprende características de voz, no contenido lingüístico.

## Casos de uso

- Verificación biométrica en aplicaciones de acceso: comparar el embedding de una utterance de entrada con el embedding de referencia del usuario para aceptar o rechazar el acceso, usando el scorer PFAS-SN y un umbral calibrado sobre el conjunto de validación.
- Identificación de hablante en grabaciones cortas: extraer embeddings de cada segmento y asignar la identidad del hablante de referencia más cercano en espacio coseno, útil en diarización ligera o etiquetado de corpus.
- Prototipado e investigación en JAX/Flax: servir como checkpoint de referencia para comparar variantes de pooling, objetivos de pérdida o backbones dentro del benchmark FlaxSpeaker.
- Pruebas de regresión en pipelines de audio: validar que cambios en el frontend (VAD, CMVN, Mel) no degradan la calidad de los embeddings mediante comparación de EER en un conjunto fijo.
- Detección de cambios de hablante en streaming: procesar ventanas de audio y comparar embeddings consecutivos para segmentar conversaciones, aprovechando el bajo coste computacional del modelo.
- Educación y demostraciones: ejemplo autocontenido de un sistema de verificación de hablante completo (frontend, encoder, scoring) reproducible en CPU, adecuado para docencia o validación de conceptos.
- Baseline para comparativas controladas: punto de partida ligero (2,16 M parámetros) frente al que medir mejoras de modelos más grandes en el mismo corpus de evaluación.

## Benchmarks y rendimiento

Resultados publicados en la model card (EER en dominio LibriSpeech, según la trayectoria de entrenamiento):

| Paso | EER 1-utt | EER 3-utt |
|---|---|---|
| 400 | 21,53 % | 19,50 % |
| 2000 (knee) | 11,80 % | 8,10 % |
| 2400 (final) | 11,20 % | 7,80 % |
| Universal Pooled final | 20,43 % | 16,67 % |

La desviación estándar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto; el intervalo de confianza bootstrap del 95 % con 8.000 ensayos tiene una semi-amplitud de ~0,8 %. No se han publicado resultados de benchmarks estándar (VoxCeleb1-O, CN-Celeb) en la información disponible más allá de las métricas de evaluación del propio repo (`eval_results.json`).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia; el checkpoint pesa 0,1 GB y tiene 2,16 M parámetros.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; funciona también en CPU (el entrenamiento se hizo en una estación de trabajo CPU).
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en Raspberry Pi o entornos embebidos.
- Opciones de despliegue: JAX/Flax con la librería `flaxspeaker` (PyPI); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos por utterance en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | EER (VoxCeleb1-O) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_pfas` | 2,16 M | crops 90-180 frames | no evaluado en VoxCeleb1-O (11,20 % en LibriSpeech 1-utt) | Apache 2.0 | Hugging Face |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (típico) | utterances completas | ~0,9 % | varía según implementación | ampliamente disponible |
| EfficientTDNN (Wang et al., 2022) | <1 M | utterances completas | ~2 % | varía | disponible en repos académicos |

La comparación directa no es equitativa: los sistemas ECAPA-TDNN y EfficientTDNN se entrenaron sobre VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances), mientras que este checkpoint usa 232 hablantes de LibriSpeech. La model card advierte explícitamente que las cifras no son comparables con el estado del arte y que el modelo está pensado para comparaciones relativas dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias

- Entrenado solo con LibriSpeech (232 hablantes, 5.788 utterances): la diversidad de hablantes es muy inferior a la de corpus industriales, lo que limita la generalización a voces fuera de dominio.
- EER absoluto elevado en comparación con sistemas estado del arte (11,20 % 1-utt en dominio frente a ~0,9 % de ECAPA-TDNN en VoxCeleb1-O).
- No es un producto oficial de Google; es una reimplementación independiente basada en papers.
- Riesgo de sobreajuste al dominio de LibriSpeech (lectura de audiolibros en inglés) y posible degradación con ruido, acentos o canales telefónicos.
- No se documentan sesgos demográficos específicos, pero la baja diversidad del corpus de entrenamiento sugiere posibles sesgos de edad, género y acento.
- No es un modelo de lenguaje: no genera texto ni soporta tool calling; no debe evaluarse con benchmarks de razonamiento.
- El frontend de audio es propio (`flaxspeaker.AudioFrontend`), no un `AutoFeatureExtractor` de Hugging Face, lo que complica la integración con pipelines estándar.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación en corpus estándar desaconseja su uso en producción sin validación previa en el dominio objetivo.
- El checkpoint está pensado para comparaciones controladas dentro del benchmark FlaxSpeaker, no como sistema de referencia para aplicaciones reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_pfas
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
