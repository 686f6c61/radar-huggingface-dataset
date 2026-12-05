# RetentionLabs/wavlm-large-bilstm-msp-emotion-vad-standard

## Resumen

wavlm-large-bilstm-msp-emotion-vad-standard es un modelo de reconocimiento de emociones en habla (SER) que predice valencia, activación y dominancia (VAD) de forma continua en el tiempo a 10 Hz. Lo desarrolla RetentionLabs y se construye sobre un codificador WavLM-large congelado, concretamente el encoder afinado sobre MSP-Podcast publicado en `3loi/SER-Odyssey-Baseline-WavLM-Multi-Attributes`, al que se añade una cabeza BiLSTM entrenada específicamente para producir trazas temporales continuas.

El modelo resuelve un problema práctico: la mayoría de regresores VAD devuelven un único valor por enunciado, lo que impide seguir la evolución emocional dentro de una grabación. Aquí la salida es una secuencia de fotogramas (valencia, activación, dominancia) cada 100 ms, calibrada en un espacio estándar común ("VAD standard space", `legacy4`) que armoniza escalas de distintos corpus y anotadores.

Con 319,6 millones de parámetros y un repositorio de 2,6 GB, es un modelo de tamaño medio pensado para extracción de características y análisis offline de audio. Su relevancia actual radica en la creciente demanda de señales emocionales temporales para investigación en interacción humano-máquina, análisis de llamadas y estudios conductuales, donde una resolución de 10 Hz aporta información que un único valor por frase no captura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-large congelado (encoder) + cabeza BiLSTM (3 x Linear 512, 2 capas BiLSTM de 256 ocultas, salida lineal) |
| Parametros totales | 319.657.667 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana fija; procesa grabaciones completas en trozos consecutivos de 60 s (`encoder_chunk_seconds`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, uso previsto en bfloat16/float32) |
| Idiomas soportados | no disponible (el modelo es acústico; el entrenamiento se basa en corpus en inglés, MSP-Podcast y MSP-Conversation) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador WavLM-large congelado con un pooling de media en ventanas de 120 ms cada 100 ms, lo que produce estados a 10 Hz. Sobre esos estados se aplica una cabeza compuesta por tres capas lineales de 512, dos capas BiLSTM bidireccionales de 256 unidades ocultas y una capa lineal de salida que emite los tres ejes VAD. El encoder se lee en trozos consecutivos de 60 s y la cabeza consume los estados concatenados, replicando el esquema de entrenamiento.

El entrenamiento se realizó únicamente sobre la cabeza (encoder congelado) usando trazas de MSP-Conversation calibradas al espacio estándar. La función de pérdida opera sobre ventanas de 12 s e incluye términos de nivel, tamaño del cambio, forma, temporización y un término de CCC agrupado con retardo de 2 s respecto a las trazas procesadas. Se usó AdamW con tasa 1e-4, schedule one-cycle, batch 64, media móvil exponencial de pesos y 30 épocas, seleccionando la mejor época de desarrollo. Una cuarta parte de las secuencias son empalmes de 2 a 4 segmentos de 3 a 20 s con etiquetas empalmadas en los mismos fotogramas.

## Capacidades

- Predicción continua de valencia, activación y dominancia a 10 Hz (un fotograma cada 100 ms).
- Extracción de características de audio (`feature-extraction`) y clasificación de audio (`audio-classification`).
- Salida calibrada en el espacio VAD estándar `legacy4`, comparable entre corpus y anotadores.
- Procesamiento de grabaciones completas en una sola llamada, con lectura interna del encoder en bloques de 60 s.
- Cálculo de pérdida CCC durante el forward si se pasan `labels` (frames, 3).
- API basada solo en `transformers` y `torch`, con `trust_remote_code=True` y soporte de bfloat16.
- Seguimiento de la dinámica emocional intra-ventana (cambio de tamaño, forma y temporización en ventanas de 12 s).
- No soporta tool calling, agentes, visión ni audio-texto; es un regresor acústico puro.

## Casos de uso

- Análisis de llamadas de atención al cliente: el modelo produce trazas VAD a 10 Hz sobre la grabación completa, lo que permite localizar picos de activación o caídas de valencia y correlacionarlos con eventos de la conversación (quejas, resoluciones) sin segmentar manualmente el audio.
- Investigación en ciencias del comportamiento: estudios que necesitan series temporales emocionales alineadas con otras señales (fMRI, eye-tracking) se benefician de la resolución de 100 ms y de la calibración al espacio estándar, que facilita comparaciones entre sujetos y corpus.
- Monitorización de bienestar en entornos sanitarios o de teleasistencia: el modelo puede ejecutarse offline sobre grabaciones de sesiones para generar indicadores de evolución emocional, dado que el encoder congelado y la cabeza ligera permiten procesar audio en lote sin GPU de gran capacidad.
- Anotación asistida de corpus emocionales: las trazas VAD continuas sirven como preanotación para revisores humanos en datasets de habla, reduciendo el coste de etiquetar fotograma a fotograma; el soporte de `labels` en el forward permite calcular métricas de concordancia directamente.
- Análisis de contenido audiovisual y podcasts: al aceptar grabaciones largas en bloques de 60 s, puede generar curvas de valencia y activación por episodio para indexación, resumen o búsqueda por tono emocional.
- Evaluación de sistemas de síntesis de voz: comparar las trazas VAD del audio sintetizado frente a las del audio natural permite medir si un TTS preserva la expresividad emocional a lo largo del tiempo, no solo en promedio.
- Detección de cambios de estado en interacciones humano-máquina: en prototipos de agentes conversacionales, la señal de activación continua puede disparar estrategias de respuesta (por ejemplo, ralentizar o reformular) cuando se detecta un ascenso sostenido.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren a la dinámica de la salida, no a métricas clásicas de clasificación:

| Metrica | Resultado |
|---|---|
| Tamaño de cambio en ventanas de 12 s (V / A / D), MSP-Conversation Test1 | 0.89 / 1.01 / 0.99 |
| Tamaño de cambio con cabeza entrenada con 1 - CCC (referencia) | 0.57 / 0.58 / 0.57 |
| CCC agrupado de valencia en ESD actuado (conjunto) | 0.101 |
| Temporización en ESD actuado | en el nivel nulo |
| Diferencia máxima frente a la mejor cabeza de desarrollo en Test1 | 0.02 en CCC agrupado, 0.01 en dirección de ventana de 12 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en bfloat16 para los 319,6 M de parámetros, más activaciones del encoder WavLM-large durante el procesamiento de bloques de 60 s; en la práctica, entre 3 y 6 GB según longitud del audio y batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para audio de duración moderada; A100 o H100 para procesamiento por lotes de grabaciones largas.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares; también en GPUs de 8 GB con batch pequeño.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía soportada; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo acústico con código personalizado.
- Latencia y throughput: no disponible en la información proporcionada; el procesamiento en bloques de 60 s sugiere que la latencia escala con la duración del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wavlm-large-bilstm-msp-emotion-vad-standard | 319,6 M | VAD a 10 Hz, espacio estándar | Grabación completa (bloques de 60 s) | apache-2.0 | Hugging Face |
| audeering/wav2vec2-large-robust-12-ft-emotion-msp-dim | no disponible | Un valor VAD por enunciado | Un enunciado | no disponible | Hugging Face |
| RetentionLabs/wavlm-large-bilstm-msp-emotion-vad | misma arquitectura | VAD a 10 Hz con retardo de 2 s y escala MSP-Conversation | Grabación completa | apache-2.0 | Hugging Face |
| Variante TCN (misma familia) | no disponible | VAD a 25 Hz, espacio estándar | Ventanas cortas | apache-2.0 | Hugging Face |

La diferencia clave frente al regresor de audEERING es la resolución temporal: aquel devuelve un valor por frase, mientras que este produce trazas continuas. Frente a la variante TCN de la misma familia, este modelo ofrece 10 Hz con BiLSTM y calibración al espacio estándar, mientras que la TCN alcanza 25 Hz con menor resolución temporal en la cabeza.

## Limitaciones y advertencias

- Los valores de Test1 publicados son optimistas: la cabeza se eligió entre varias reentrenadas con esos valores a la vista, aunque la mejor cabeza de desarrollo difiere como máximo 0,02 en CCC agrupado.
- En habla actuada (ESD) la valencia sigue débilmente al objetivo (CCC 0,101) y la temporización está en el nivel nulo; el modelo está entrenado sobre habla conversacional y no generaliza bien a actuación.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de sobreinterpretación: las trazas pueden reflejar dinámica espuria en dominios alejados del entrenamiento.
- El modelo es acústico y no procesa texto; los idiomas soportados no están documentados y el entrenamiento se basa en corpus en inglés, por lo que el rendimiento en otras lenguas es incierto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar antes de desplegar en producción.
- Licencia apache-2.0 permite uso comercial, pero la licencia del modelo base (`3loi/SER-Odyssey-Baseline-WavLM-Multi-Attributes`) y de los corpus de entrenamiento debe verificarse por separado.
- La salida está calibrada al espacio `legacy4`; interpretar los valores fuera de ese espacio requiere aplicar la transformación documentada.
- No hay soporte documentado para cuantización ni para motores de inferencia de alto rendimiento; el despliegue en producción a gran escala exige trabajo de integración adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RetentionLabs/wavlm-large-bilstm-msp-emotion-vad-standard
- Variante con retardo y escala MSP-Conversation: https://huggingface.co/RetentionLabs/wavlm-large-bilstm-msp-emotion-vad
- Encoder base (WavLM-large multi-atributos): https://huggingface.co/3loi/SER-Odyssey-Baseline-WavLM-Multi-Attributes
- Regresor VAD de referencia de audEERING: https://huggingface.co/audeering/wav2vec2-large-robust-12-ft-emotion-msp-dim
- Paper referenciado (arXiv:2203.07378): https://arxiv.org/abs/2203.07378
- Paper referenciado (arXiv:2603.22536): https://arxiv.org/abs/2603.22536
