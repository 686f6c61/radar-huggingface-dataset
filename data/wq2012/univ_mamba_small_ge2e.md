# wq2012/univ_mamba_small_ge2e

## Resumen

`univ_mamba_small_ge2e` es un extractor de embeddings de hablante (speaker embeddings) de 1.028.674 parámetros desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de hablante basada exclusivamente en artículos publicados. El modelo resuelve la tarea de verificación e identificación de hablante: dada una muestra de audio, produce un vector de 192 dimensiones que representa la identidad vocal, comparable mediante similitud coseno.

La arquitectura combina un backbone Mamba de tamaño "small" con pooling temporal de tipo ASP (attentive statistical pooling) y se entrena con la función de pérdida GE2E softmax. Está pensado como checkpoint de referencia dentro de un benchmark controlado de corpus pequeño, no como un sistema de producción a gran escala.

Es relevante ahora porque ejemplifica la aplicación de arquitecturas de espacio de estados (SSM) al dominio del audio, ofrece una implementación íntegra en JAX/Flax con pesos en safetensors y msgpack, y publica métricas de evaluación reproducibles con intervalos de confianza bootstrap, algo poco habitual en checkpoints de este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mamba (backbone SSM) con pooling temporal ASP y cabeza GE2E softmax |
| Parámetros totales | 1.028.674 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; crops de entrenamiento de U(90, 180) frames) |
| Tipos de cuantización | no disponible (pesos en safetensors y msgpack en precisión nativa) |
| Idiomas soportados | no disponible (multidominio: inglés de LibriSpeech, chino de CN-Celeb2, multilingüe de VoxCeleb1) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Flax msgpack |
| Dimensión de embedding | 192 |
| Frontend de audio | Mel logarítmico natural de 80 dimensiones a 16 kHz, VAD por energía a nivel de frame, CMVN |
| Scorer de verificación | Similitud coseno |
| Datos de entrenamiento | LibriSpeech + CN-Celeb2 + VoxCeleb1 (381 hablantes, 9.447 utterances) |
| Pasos de entrenamiento | 4.600 pasos, batch de 32 utterances (8 hablantes x 4), semilla 42 |

## Arquitectura y entrenamiento

El modelo emplea un backbone Mamba, una arquitectura de espacio de estados selectiva que sustituye la atención cuadrática por recurrencias lineales con parámetros dependientes de la entrada, lo que permite procesar secuencias de audio largas con coste lineal. Sobre las representaciones del backbone se aplica un pooling temporal atencional (ASP) que agrega la información a lo largo del eje temporal en un único vector de 192 dimensiones. La cabeza de entrenamiento es GE2E softmax con centroides leave-one-out exactos, y la verificación en inferencia se realiza por similitud coseno, siguiendo el esquema PFAS (parameter-free attentive scoring).

El entrenamiento se ejecutó durante 4.600 pasos de gradiente (aproximadamente 15,58 épocas) sobre un pool controlado de 9.447 utterances y 381 hablantes, con crops de longitud variable U(90, 180) frames y máscara de validez exacta, en una estación de trabajo CPU con semilla 42. El EER universal pooled evolucionó de 26,36 % (1 utterance) en el paso 400 a 19,57 % (1 utterance) y 16,57 % (3 utterances) en el paso final 4.600. La desviación estándar entre semillas 0-2 del EER pooled a 1 utterance es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de aproximadamente 0,8 %. El autor advierte explícitamente que se trata de un checkpoint de convergencia sobre corpus pequeño, no de una reproducción a gran escala de los resultados de los artículos originales.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificación de hablante (1:N) por comparación contra un conjunto de embeddings de referencia.
- Procesamiento multidominio: entrenado con datos de inglés (LibriSpeech), chino (CN-Celeb2) y multilingüe (VoxCeleb1).
- Manejo de audio de longitud variable gracias a los crops variables y la máscara de validez.
- Integración con la librería `flaxspeaker` (versión >= 0.8.0) y ejecución en JAX/Flax.
- No soporta tool calling, function calling, agentes, visión ni audio generativo: es un modelo exclusivamente discriminativo de embeddings.

## Casos de uso

- Verificación biométrica de locutor en aplicaciones de control de acceso: el modelo genera un embedding de 192 dimensiones por muestra y se compara por similitud coseno contra el vector de referencia del usuario registrado, con un coste computacional mínimo (1M de parámetros) que permite ejecución en CPU.
- Identificación de participantes en reuniones y transcripciones: segmentando el audio por turnos y extrayendo un embedding por segmento, se puede agrupar y etiquetar a los hablantes de una reunión multilingüe, aprovechando el entrenamiento multidominio del modelo.
- Diarización de audio en pipelines de transcripción: los embeddings sirven como característica de agrupamiento (clustering) para separar voces en grabaciones largas, con la ventaja de que el backbone Mamba procesa secuencias largas con coste lineal.
- Detección de suplantación o reutilización de audio en moderación de contenido: comparando el embedding de un clip sospechoso contra el de una voz conocida se puede señalar reutilización de material vocal.
- Benchmark y validación de algoritmos de reconocimiento de hablante: al ser un checkpoint de referencia con métricas reproducibles (EER, minDCF, ROC-AUC e intervalos bootstrap), sirve como línea base controlada para comparar variantes de arquitectura o de pooling dentro del ecosistema FlaxSpeaker.
- Investigación en arquitecturas SSM para audio: el modelo permite estudiar el comportamiento de Mamba frente a TDNN o Conformer en tareas de speaker verification con un presupuesto de cómputo reducido.
- Preprocesado de datasets de voz: extracción masiva de embeddings para indexar y buscar por similitud de voz en archivos de audio, gracias al reducido tamaño del modelo y a la serialización en safetensors.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden exclusivamente a la evaluación interna del benchmark FlaxSpeaker (EER universal pooled, 1 y 3 utterances):

| Métrica | Paso 400 | Paso 4000 | Paso 4600 (final) |
|---|---|---|---|
| EER 1-utt | 26,36 % | 19,94 % | 19,57 % |
| EER 3-utt | 23,50 % | 16,33 % | 16,57 % |

No se han publicado resultados de benchmarks estándar (VoxCeleb1-O completo, MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible. El autor incluye una evaluación sobre un subconjunto de 10 hablantes de VoxCeleb1-O en `eval_results.json`, pero no se detallan sus valores en la información proporcionada. Como referencia externa citada por el propio autor: sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo, y sistemas de menos de 1M de parámetros ~2 % (EfficientTDNN, 2022); estas cifras no son comparables directamente con este checkpoint por la diferencia de corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 1.028.674 parámetros, los pesos ocupan aproximadamente 4 MB en fp32 y 2 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo se entrenó en CPU, por lo que la inferencia en CPU es plenamente viable.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en dispositivos embebidos o Raspberry Pi.
- Opciones de despliegue: JAX/Flax mediante la librería `flaxspeaker` (>= 0.8.0); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera que sean muy reducidos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_mamba_small_ge2e | 1.028.674 | Audio 16 kHz, crops variables | 19,57 % (1-utt, benchmark interno 381 hablantes) | Apache 2.0 | Hugging Face |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20M (típico) | Audio 16 kHz | ~0,9 % en VoxCeleb1-O completo | No disponible en la información | Referencia bibliográfica |
| EfficientTDNN (Wang et al., 2022) | <1M | Audio 16 kHz | ~2 % en VoxCeleb1-O completo | No disponible en la información | Referencia bibliográfica |

La comparación directa no es posible porque los EER de ECAPA-TDNN y EfficientTDNN se miden sobre VoxCeleb1-O completo con entrenamiento en VoxCeleb2-dev (5.994 hablantes, ~1,1M utterances), mientras que este checkpoint se entrena y evalúa sobre un pool controlado de 381 hablantes. No se dispone de otros checkpoints Mamba para speaker verification en la información proporcionada.

## Limitaciones y advertencias

- El EER absoluto (19,57 % a 1 utterance) está limitado por la diversidad de hablantes del corpus de entrenamiento (381 hablantes, <= 25 utterances por hablante), muy inferior a los corpus industriales; no debe interpretarse como un sistema de producción.
- No es un producto oficialmente soportado por Google; es una reimplementación independiente basada solo en artículos publicados.
- Riesgo de sesgo demográfico y de dominio: el entrenamiento con LibriSpeech, CN-Celeb2 y VoxCeleb1 puede no generalizar a otras lenguas, acentos, condiciones de grabación o canales telefónicos.
- Sensibilidad a la calidad del audio: el frontend incluye VAD por energía y CMVN, por lo que audio con ruido, solapamiento de voces o niveles inconsistentes puede degradar los embeddings.
- No es un modelo generativo: no soporta tool calling, agentes, visión ni generación de texto; su uso está restringido a extracción de características.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de rendimiento ni de exactitud biométrica.
- El uso en verificación biométrica conlleva implicaciones legales y éticas (RGPD, consentimiento, protección de datos biométricos) que deben evaluarse antes de cualquier despliegue.
- Las métricas publicadas tienen una semianchura de intervalo bootstrap de ~0,8 % absoluto, por lo que diferencias menores entre variantes pueden no ser significativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_mamba_small_ge2e
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI flaxspeaker: https://pypi.org/project/flaxspeaker/
- GE2E, Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors, Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- Attentive Temporal Pooling for Conformer-based Streaming Language Identification in Long-form Speech: https://arxiv.org/abs/2202.12163
- PFAS, Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
