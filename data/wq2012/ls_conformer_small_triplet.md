# wq2012/ls_conformer_small_triplet

## Resumen

`ls_conformer_small_triplet` es un modelo de extracción de embeddings de hablante (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Se trata de una reimplementación desde cero en JAX/Flax de algoritmos clásicos de reconocimiento de hablante descritos en la literatura (GE2E, Dr-Vectors, ATP, PFAS), sin uso de código ni datos propietarios de Google. El modelo produce representaciones de 192 dimensiones por utterance, pensadas para compararse mediante similitud coseno y decidir si dos fragmentos de audio pertenecen al mismo hablante.

Con solo 2.029.892 parámetros de inferencia (encoder más cabeza de scoring), es un checkpoint extremadamente compacto orientado a benchmarks controlados de corpus pequeño, no a producción a gran escala. Se entrenó únicamente con LibriSpeech (232 hablantes, 5.788 utterances) durante 2.400 pasos (~13,27 épocas) con semilla 42 sobre una estación de trabajo CPU. Su relevancia actual es más metodológica que de rendimiento absoluto: ofrece un punto de referencia reproducible, con licencia Apache 2.0, para comparar variantes de arquitectura y funciones de pérdida en verificación de hablante dentro del ecosistema JAX.

La arquitectura combina un backbone Conformer de tamaño "small" con pooling temporal atento (ATP) y un objetivo de entrenamiento basado en triplet loss, con scoring coseno en inferencia. El frontend de audio es un Mel logarítmico natural de 80 dimensiones a 16 kHz con VAD por energía de trama y CMVN, implementado en la propia librería `flaxspeaker` y no como un `AutoFeatureExtractor` estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (tamaño small) con pooling temporal ATP |
| Parametros totales | 2.029.892 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa utterances de audio; entrenado con recortes variables de 90 a 180 tramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado solo con LibriSpeech, audio en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |
| Dimension de embedding | 192 |
| Funcion de perdida | triplet |
| Scorer de verificacion | similitud coseno |
| Frontend de audio | Mel log natural de 80 dims a 16 kHz + VAD por energia de trama + CMVN |
| Datos de entrenamiento | LibriSpeech (232 hablantes, 5.788 utterances) |
| Pasos de entrenamiento | 2.400 pasos x 32 utterances (~13,27 epocas), semilla 42 |
| Libreria | flaxspeaker >= 0.8.0 |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer de configuracion "small", una arquitectura que combina convoluciones y auto-atencion para modelar secuencias de audio, sobre el que se aplica un pooling temporal atento (ATP, Attentive Temporal Pooling), originalmente propuesto en un trabajo de identificacion de idioma y reutilizado aqui para agregar las representaciones a nivel de trama en un unico vector de utterance. La cabeza de entrenamiento es una triplet loss, y en inferencia el scoring se realiza por similitud coseno entre embeddings de 192 dimensiones. El frontend procesa audio a 16 kHz generando 80 coeficientes Mel logaritmicos naturales, con deteccion de actividad de voz por energia y normalizacion CMVN.

El entrenamiento se realizo desde cero, sin pesos preentrenados, sobre el split de entrenamiento de LibriSpeech con 232 hablantes y 5.788 utterances, durante 2.400 pasos con mini-batches de 32 utterances (8 hablantes x 4 utterances), lo que equivale a aproximadamente 13,27 epocas, con un calentamiento de 240 pasos y semilla 42. Se usaron recortes de longitud variable U(90, 180) tramas con mascara de validez exacta. El autor documenta explicitamente que se trata de un checkpoint de convergencia sobre corpus pequeno y no de una reproduccion a gran escala de los resultados de los papers originales, que se ejecutaron sobre infraestructura y datos internos de Google.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante (speaker verification): determinar si dos fragmentos de audio corresponden al mismo hablante mediante similitud coseno.
- Reconocimiento de hablante (speaker recognition): identificar hablantes comparando embeddings contra un conjunto de referencia.
- Scoring multi-utterance: el autor reporta evaluacion con 1 y 3 utterances por hablante, agregando evidencia de multiples muestras.
- Funcionamiento como extractor de caracteristicas dentro de pipelines de audio (pipeline_tag: feature-extraction).
- Integracion nativa con JAX/Flax y la libreria `flaxspeaker`.
- No soporta tool calling, function calling, agentes, vision ni audio generativo: es un modelo discriminativo de embeddings, no un LLM.
- Capacidades multilingues no documentadas; el entrenamiento se limita a LibriSpeech (ingles).

## Casos de uso

- Verificacion de identidad por voz en prototipos: comparar el embedding de una utterance entrante con el de referencia del usuario mediante similitud coseno, aprovechando que el modelo esta entrenado especificamente con triplet loss para discriminar hablantes.
- Segmentacion y diarizacion de reuniones: extraer embeddings por segmento de audio y agruparlos por similitud para separar intervenciones de distintos participantes en grabaciones cortas.
- Benchmark reproducible de arquitecturas en JAX: servir como linea base de 2M parametros para comparar variantes de Conformer, pooling o funciones de perdida dentro del proyecto FlaxSpeaker, con metricas EER y minDCF ya publicadas.
- Filtrado de locutor en datasets de audio: detectar utterances que no corresponden al hablante esperado en un corpus, usando el scoring coseno como criterio de descarte.
- Educacion e investigacion: material didactico para estudiar el pipeline completo de speaker verification (frontend Mel, VAD, CMVN, encoder, pooling, scoring) en un modelo que cabe y se ejecuta en CPU.
- Pruebas de integracion en pipelines de audio: validar extremo a extremo un sistema de extraccion de caracteristicas con `flaxspeaker` antes de escalar a checkpoints mayores del mismo framework.
- Experimentos de autenticacion de voz de bajo coste: al tener solo 2M parametros y formato safetensors, puede desplegarse en entornos con recursos muy limitados para pruebas de concepto.

## Benchmarks y rendimiento

El autor publica metricas de EER (Equal Error Rate) sobre el corpus de entrenamiento LibriSpeech a lo largo de la trayectoria de entrenamiento, con evaluacion a 1 y 3 utterances por hablante:

| Punto de entrenamiento | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 23,47 % | 20,70 % |
| Paso 2000 (rodilla) | 18,93 % | 14,80 % |
| Paso 2400 (final) | 17,87 % | 14,20 % |
| Universal Pooled final | 24,15 % | 20,50 % |

El archivo `eval_results.json` del repositorio incluye ademas minDCF, ROC-AUC, intervalos de confianza bootstrap al 95 % y una evaluacion sobre un subconjunto de 10 hablantes de VoxCeleb1-O. La desviacion estandar entre semillas 0-2 del EER pooled a 1 utterance es de 0,08-0,41 % absoluto, y la semianchura del intervalo bootstrap al 95 % con 8.000 ensayos es de ~0,8 %. Como referencia contextual, el autor cita sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev con ~0,9 % EER en VoxCeleb1-O completo y sistemas de menos de 1M de parametros con ~2 %; estas cifras no son comparables directamente con este checkpoint por la diferencia de corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2.029.892 parametros en float32 el peso de los pesos ronda los 8 MB, y el consumo dominante es el buffer de audio y las activaciones intermedias.
- GPU recomendadas: cualquier GPU moderna es sobrada; el autor entreno en una estacion de trabajo CPU, por lo que la inferencia en CPU es perfectamente viable.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), e incluso en CPU y en dispositivos embebidos con JAX.
- Opciones de despliegue: la via soportada es la libreria `flaxspeaker` (>= 0.8.0) sobre JAX/Flax; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLMs.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia muy baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_triplet` (este) | 2.029.892 | Audio 16 kHz, recortes 90-180 tramas | 17,87 % (1-utt) / 14,20 % (3-utt) en LibriSpeech | Apache 2.0 | Hugging Face + PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible | Audio | ~0,9 % en VoxCeleb1-O completo (VoxCeleb2-dev) | no disponible | Referencia bibliografica |
| EfficientTDNN (Wang et al., 2022) | <1M | Audio | ~2 % (VoxCeleb1-O) | no disponible | Referencia bibliografica |

La comparacion con ECAPA-TDNN y EfficientTDNN es solo orientativa: aquellos se entrenaron sobre VoxCeleb2-dev (5.994 hablantes, ~1,1M utterances), mientras que este checkpoint usa 232 hablantes y 5.788 utterances, por lo que las cifras de EER no son directamente equiparables. No se dispone de otros checkpoints de la coleccion FlaxSpeaker en la informacion proporcionada para una comparacion interna.

## Limitaciones y advertencias

- Checkpoint de benchmark de corpus pequeno: entrenado con solo 232 hablantes y ~13,27 epocas; el autor advierte explicitamente que no es una reproduccion a gran escala de los papers ni un modelo estado del arte.
- EER absoluto alto en terminos industriales (17,87 % a 1 utterance en el propio dominio de entrenamiento), muy lejos de sistemas entrenados con miles de hablantes.
- Entrenado solo con LibriSpeech (ingles); el rendimiento en otros idiomas o en audio con ruido, telefonia o dominios distintos no esta documentado.
- Riesgo de sobreajuste al dominio LibriSpeech y de degradacion fuera de dominio (VoxCeleb, CN-Celeb figuran como datasets en las etiquetas pero el entrenamiento reportado es solo LibriSpeech).
- No es un LLM: no genera texto, no soporta tool calling ni razonamiento multi-paso; usarlo para esas tareas seria un error de aplicacion.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino parte de `flaxspeaker`; integrarlo en pipelines estandar de transformers requiere trabajo adicional.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que no es un producto oficialmente soportado por Google y no ofrece garantias.
- Posibles sesgos derivados de la composicion de LibriSpeech (lectura de audiolibros, acentos y condiciones de grabacion acotadas).
- El repositorio tiene 0 likes y 89 descargas, sin validacion externa de la comunidad; conviene tratarlo como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_triplet
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
