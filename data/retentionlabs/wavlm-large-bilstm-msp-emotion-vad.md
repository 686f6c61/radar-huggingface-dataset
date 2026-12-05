# RetentionLabs/wavlm-large-bilstm-msp-emotion-vad

## Resumen

wavlm-large-bilstm-msp-emotion-vad es un modelo de reconocimiento de emociones en habla (SER) que predice valencia, activación (arousal) y dominancia de forma continua en el tiempo a 10 Hz, es decir, diez predicciones por segundo sobre la señal de audio. Lo desarrolla RetentionLabs como reproducción del baseline dinámico del corpus MSP-Conversation, con una cabeza LSTM bidireccional sobre un codificador WavLM-large congelado. El modelo parte del encoder de `3loi/SER-Odyssey-Baseline-WavLM-Multi-Attributes`, afinado originalmente sobre MSP-Podcast 1.11.

La relevancia del modelo está en que aborda la emoción como una trayectoria continua en lugar de una etiqueta discreta por clip: entrega trazas temporales de VAD (valencia, activación, dominancia) en el rango [-1, 1] y con una latencia de salida de unos 2 segundos respecto al audio. Esto lo hace útil para análisis de conversaciones, moderación de contenido hablado o investigación en psicología computacional, donde la evolución de la emoción importa tanto como su valor medio.

Técnicamente combina un encoder WavLM-large con pooling de media en ventanas de 120 ms cada 100 ms, tres capas lineales de 512 unidades, dos capas BiLSTM de 256 ocultas y una salida lineal que produce los tres atributos simultáneamente. El repositorio ocupa 2,6 GB y contiene 319.657.667 parámetros en safetensors, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-large congelado + pooling de media (ventana 120 ms, paso 100 ms) + 3 capas lineales de 512 + 2 capas BiLSTM de 256 ocultas + salida lineal |
| Parametros totales | 319.657.667 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio procesado en trozos consecutivos de 60 s (`encoder_chunk_seconds`); sin límite de duración declarado por llamada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (el modelo opera sobre acústica; no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo es un sistema en cascada con el encoder completamente congelado. WavLM-large procesa la forma de onda mono a 16 kHz en trozos consecutivos de 60 segundos; los estados resultantes se agregan con pooling de media en ventanas de 120 ms con paso de 100 ms, lo que fija la tasa de salida en 10 Hz. Sobre esa secuencia actúan tres capas lineales de 512 unidades y dos capas BiLSTM bidireccionales de 256 ocultas, y una capa lineal final emite los tres atributos en una única cabeza.

El entrenamiento (`train.py`) usa el encoder congelado y entrena solo la cabeza en el espacio estándar VAD con pérdidas calculadas sobre ventanas de 12 segundos: nivel, magnitud del cambio, forma y sincronización, más un término `1 - CCC` agrupado de la lectura retardada frente a las etiquetas de traza. El optimizador es AdamW con tasa 1e-4 y schedule one-cycle, batch 64, media móvil exponencial de pesos y selección de la mejor época en Development. Posteriormente se ajusta sobre Train un mapa afín del espacio estándar a la escala de traza (matriz 3x3 y sesgo) que se pliega en la capa de salida. Dos detalles no presentes en la receta del paper: ese mapa afín y un `output_delay_frames = 20`, que hace que la salida en el fotograma t corresponda a la salida de la cabeza en t-20 (las primeras 20 tramas repiten la primera salida), compensando el retardo de unas 2 s de las trazas procesadas.

## Capacidades

- Predicción continua de valencia, activación y dominancia a 10 Hz sobre audio de habla mono a 16 kHz.
- Salida conjunta de los tres atributos con una sola cabeza, en el rango [-1, 1] de la escala de traza procesada de MSP-Conversation.
- Procesamiento de grabaciones completas en una sola llamada, con lectura interna del encoder en trozos de 60 s y concatenación de estados.
- Cálculo de pérdida CCC durante el entrenamiento o el ajuste fino mediante el argumento `labels` de `forward`.
- Lectura de tiempos por fotograma con `model.frame_times(n)` para alinear las predicciones con el audio.
- Ajuste opcional del retardo de salida (`output_delay_frames = 0`) para leer la predicción en el instante del audio.
- No incluye tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento; es un extractor de características emocionales.

## Casos de uso

- Análisis de conversaciones de atención al cliente: procesar la grabación completa en una llamada y obtener trazas de VAD para detectar picos de activación negativa o caídas de valencia, útiles para priorizar revisiones de calidad o alertar a supervisores.
- Investigación en psicología y ciencias del comportamiento: extraer series temporales de emoción a 10 Hz alineadas con transcripciones para estudios de dinámica afectiva, gracias a la salida por fotograma y a `frame_times`.
- Moderación de contenido hablado: puntuar llamadas, pódcast o notas de voz y marcar segmentos con dominancia o activación extrema para revisión humana, aprovechando el procesamiento de grabaciones largas en trozos de 60 s.
- Evaluación de agentes conversacionales de voz: medir la trayectoria emocional del usuario durante interacciones sintéticas y comparar configuraciones de diálogo por su efecto en valencia y activación.
- Indexación emocional de archivos de audio: generar metadatos temporales de VAD para buscadores o sistemas de recomendación que filtren por tono afectivo de fragmentos concretos.
- Investigación en reconocimiento de emociones en habla: servir de reproducción reproducible del baseline LSTM de MSP-Conversation para comparar cabezas, encoders o estrategias de pooling con métricas CCC por partición.
- Análisis de sesiones clínicas o de teleasistencia: obtener trazas afectivas continuas de entrevistas largas para su revisión posterior por especialistas, con la cautela de que no es una herramienta diagnóstica.

## Benchmarks y rendimiento

Resultados CCC en Test1 (168 partes de conversación, una pasada por parte desde la forma de onda, pesos BF16):

| Modelo | Valencia | Activacion | Dominancia |
|---|---|---|---|
| Paper, LSTM single task (Test1) | 0.676 | 0.669 | 0.517 |
| Paper, LSTM multi task (Test1) | 0.675 | 0.634 | 0.525 |
| Este modelo, una cabeza (Test1) | 0.676 | 0.636 | 0.529 |
| Release anterior, una cabeza por atributo (Test1) | 0.659 | 0.655 | 0.509 |
| Paper, LSTM single task (Test2) | 0.589 | 0.488 | 0.379 |
| Paper, LSTM multi task (Test2) | 0.518 | 0.450 | 0.397 |

Test2 no se reproduce porque sus etiquetas no están publicadas. Las mismas predicciones leídas por parte de conversación dan 0.347 / 0.475 / 0.386 y por ventana de 12 s 0.110 / 0.220 / 0.170 (V / A / D); el release anterior daba 0.311 / 0.470 / 0.328 y 0.082 / 0.193 / 0.116 respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 319,7 M de parámetros, en BF16 los pesos ocupan unos 0,64 GB; en FP32, unos 1,28 GB. A ello hay que sumar activaciones del encoder WavLM-large, que crecen con la duración del audio procesado en trozos de 60 s.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para audio de duración moderada; A100, H100 o L40S para procesamiento por lotes de grabaciones largas.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 y superiores; en tarjetas de 8 GB conviene limitar la duración por llamada o procesar en fragmentos.
- Opciones de despliegue: transformers con `trust_remote_code=True` (única vía documentada por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y su naturaleza de extracción de características con código personalizado complica esos despliegues.
- Latencia y throughput: no disponible; el autor no publica cifras. El modelo introduce además un retardo de salida de 20 fotogramas (unos 2 s) respecto al audio, configurable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tasa de salida | Test1 V / A / D (CCC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetentionLabs/wavlm-large-bilstm-msp-emotion-vad | 319,7 M | audio en trozos de 60 s; 10 Hz | 0.676 / 0.636 / 0.529 | Apache 2.0 | Hugging Face, transformers |
| Baseline LSTM del paper MSP-Conversation (multi task) | no disponible | 10 Hz | 0.675 / 0.634 / 0.525 | no disponible | resultados en paper |
| 3loi/SER-Odyssey-Baseline-WavLM-Multi-Attributes (encoder base) | no disponible | por clip, atributos múltiples | no disponible | no disponible | Hugging Face |
| Release anterior de RetentionLabs (una cabeza por atributo) | no disponible | 10 Hz | 0.659 / 0.655 / 0.509 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Las etiquetas son las medias de traza procesadas de MSP-Conversation en [-1, 1], no el espacio estándar VAD; comparaciones directas con modelos que emiten el espacio estándar requieren tener en cuenta el mapa afín plegado.
- La cabeza se eligió entre cabezas reentrenadas con los valores de Test1 a la vista, por lo que sus cifras en Test1 son optimistas; la mejor cabeza por Development dio 0.664 / 0.642 / 0.526, y los reentrenamientos variaron entre 0.01 y 0.02 por eje.
- La activación queda 0.033 por debajo de la fila single task del paper y 0.019 por debajo del release anterior con una cabeza por atributo.
- El retardo de salida de 2 s y el mapa afín a la escala de traza no forman parte de la receta del paper; son añadidos del autor.
- El encoder se afinó sobre MSP-Podcast 1.11, mientras que el paper usó MSP-Podcast 2.0, lo que limita la comparabilidad exacta.
- El rendimiento por ventana de 12 s es bajo (0.110 / 0.220 / 0.170), de modo que las predicciones son fiables a nivel de parte de conversación o de grabación, no de fragmentos cortos.
- No se declaran idiomas soportados; el comportamiento en lenguas distintas de las del corpus de entrenamiento (inglés conversacional) no está documentado.
- Riesgo de alucinación en el sentido de predicciones afectivas sin base acústica clara en audio ruidoso, solapado o con habla no natural; no se documentan sesgos demográficos ni culturales específicos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True` y ejecuta código del repositorio, lo que implica revisar dicho código antes de desplegarlo en producción.
- No es una herramienta clínica ni diagnóstica; sus salidas son estimaciones afectivas continuas y no deben usarse como única base para decisiones sobre personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RetentionLabs/wavlm-large-bilstm-msp-emotion-vad
- Release con espacio estándar VAD: https://huggingface.co/RetentionLabs/wavlm-large-bilstm-msp-emotion-vad-standard
- Encoder base: https://huggingface.co/3loi/SER-Odyssey-Baseline-WavLM-Multi-Attributes
- Paper audEERING (Dawn of the Transformer Era in SER): https://arxiv.org/abs/2203.07378
- Paper MSP-Conversation: https://arxiv.org/abs/2603.22536
