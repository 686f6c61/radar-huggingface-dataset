# Yakimask/kirime

## Resumen

Kirime (切り目) es un detector de fin de turno (end-of-turn) en streaming para diálogo hablado en japonés, desarrollado por el usuario Yakimask. No procesa audio en bruto: consume la salida por fotograma de un modelo de reconocimiento de voz en hiragana (kikimimi-hiragana-9m) junto con la energía de la señal, y emite cada 40 ms la probabilidad de que el interlocutor haya terminado su turno. Con aproximadamente 463 000 parámetros y un fichero de pesos de unos 1,8 MB, está diseñado como componente de decisión en sistemas de conversación full-duplex.

El problema que resuelve es concreto: en un sistema de voz conversacional hay que decidir cuándo empezar a responder. La heurística clásica de "esperar N segundos de silencio" impone un compromiso fijo entre latencia y falsos positivos. Kirime sustituye esa regla por una estimación probabilística incremental, con un umbral ajustable que permite elegir el punto de equilibrio entre rapidez de respuesta y tasa de interrupciones prematuras.

Es relevante por su planteamiento minimalista: un modelo causal (sin mirar al futuro), entrenado de forma automática sobre 308 horas de YODAS2 en japonés, que demuestra que una señal auxiliar muy ligera puede mejorar sustancialmente la latencia de respuesta frente a la detección por silencio, con un coste computacional despreciable. La licencia CC BY 4.0 facilita su integración en productos comerciales con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo secuencial causal en streaming, paso de 40 ms) |
| Parámetros totales | 463 233 (aprox. 0,46 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (estado recurrente por paso de 40 ms; sin ventana fija documentada) |
| Tipos de cuantización | no disponible (pesos safetensors; el tamaño de 1,8 MB hace innecesaria la cuantización) |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (más código Python de inferencia) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (capas, dimensiones ocultas, tipo de celda recurrente o atención). Lo que sí especifica es su comportamiento funcional: un modelo causal que procesa un paso cada 40 ms, arrastrando el estado de los cálculos anteriores y emitiendo en cada paso una probabilidad entre 0 y 1 de que el hablante haya concluido su turno. Las entradas por paso son dos: el identificador del carácter hiragana recién emitido por kikimimi (0 si no hay carácter nuevo) y el RMS de energía de audio de esa ventana de 40 ms.

El entrenamiento se construyó de forma automática, sin anotación humana ni distinción de hablantes, a partir de las 308 horas de japonés (ja100, 1 940 vídeos) del corpus YODAS2, pasadas por el ASR kikimimi. El reparto fue de aproximadamente 279 horas para entrenamiento y 30 horas para validación, separadas por vídeo. Se aplicó parada temprana tras 10 épocas sin mejora en validación y se promediaron los 5 mejores checkpoints. No se documenta uso de RLHF ni DPO.

## Capacidades

- Detección de fin de turno en tiempo real: emite una probabilidad cada 40 ms sobre si el interlocutor ha terminado de hablar.
- Procesamiento causal en streaming: no requiere look-ahead ni buffering de audio futuro.
- Umbral configurable (por ejemplo 0,6 o 0,7) para ajustar el compromiso entre latencia y falsos positivos.
- Integración con ASR en hiragana: consume directamente la salida de kikimimi-hiragana-9m.
- Uso de energía de señal como señal auxiliar complementaria al texto reconocido.
- Fusión de caracteres tardíos: el script de referencia agrupa los caracteres que llegan hasta ~0,5 s después de una detección como continuación de la misma emisión.
- Modo micrófono y modo fichero en el script de ejemplo (`--mic`, ruta a WAV).
- API programática mínima (`KirimeStream`, `load`, `step(tok, rms)`).
- No soporta tool calling, agentes, visión, audio en bruto ni generación de texto.

## Casos de uso

- Atención al cliente por voz: el detector decide cuándo el cliente ha terminado de formular su consulta, permitiendo al agente virtual responder con una mediana de 0,28 s en lugar de esperar 0,52 s de silencio, sin disparar la tasa de interrupciones prematuras por encima del 3 %.
- Asistentes de voz full-duplex: integrado en un bucle de conversación continua, permite alternar turnos de forma natural al estimar el final de cada intervención con granularidad de 40 ms.
- Subtitulado y transcripción en directo con segmentación de intervenciones: la probabilidad de fin de turno sirve para cerrar segmentos de transcripción de forma semántica, no solo por pausas acústicas.
- Sistemas de toma de notas automáticas en reuniones: al detectar el final de cada intervención se pueden marcar límites de habla y estructurar el acta sin depender de umbrales de silencio rígidos.
- Interfaces de voz para personas con movilidad reducida: reduce la latencia percibida en la respuesta y evita cortes cuando el usuario hace pausas de duda a mitad de frase.
- Telefonía IVR con detección de habla: sustituye la espera fija de silencio por una decisión probabilística, mejorando el tiempo medio de atención y reduciendo la sensación de que el sistema "no escucha".
- Investigación en diálogo hablado: componente ligero y reproducible para experimentar con políticas de turn-taking en pipelines de ASR + LLM + TTS.

## Benchmarks y rendimiento

Evaluación sobre unas 30 horas de vídeo no vistas en entrenamiento, con aproximadamente 320 000 pausas, de las cuales unas 15 000 son finales de turno reales. La comparación es contra la regla de "responder tras N segundos de silencio".

| Método | Tasa de adelantamiento (falso fin de turno) | Mediana hasta decidir tras el fin real |
|---|---|---|
| Silencio 0,52 s | 4,1 % | 0,52 s |
| Silencio 0,80 s | 1,2 % | 0,80 s |
| Kirime (umbral 0,6) | 2,9 % | 0,28 s |
| Kirime (umbral 0,7) | 1,5 % | 0,72 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no es de propósito general y no aplica esa batería.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; los pesos ocupan aproximadamente 1,8 MB en safetensors.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problema por su tamaño (0,46 M de parámetros).
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos; no necesita aceleración dedicada.
- Opciones de despliegue: el repositorio incluye código Python de inferencia (`run_with_kikimimi.py`, clase `KirimeStream`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el coste por paso es mínimo; la latencia dominante del sistema vendrá del ASR kikimimi, no de kirime. La decisión se emite cada 40 ms.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de detección de fin de turno con los que establecer una comparación cuantitativa. La referencia más directa en el propio ecosistema es la heurística de silencio fijo, ya recogida en la tabla de benchmarks.

| Modelo | Parámetros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kirime | 0,46 M | Caracteres ASR + RMS | Estado por paso de 40 ms | CC BY 4.0 | Hugging Face |
| Heurística de silencio | 0 | Audio | No aplica | No aplica | Cualquiera |
| kikimimi-hiragana-9m | no disponible | Audio | no disponible | CC BY 4.0 | Hugging Face |

## Limitaciones y advertencias

- No distingue hablantes: no diferencia entre "la misma persona hace una pausa larga" y "el turno pasa al interlocutor", lo que puede generar falsos positivos en conversaciones con pausas deliberadas.
- Dependencia total del ASR kikimimi: los errores de reconocimiento y los sonidos que kikimimi maneja mal (ruido, música) degradan la detección.
- Retraso del último carácter: kikimimi puede emitir el último carácter de un segmento con cierto retardo; el script de referencia lo mitiga agrupando caracteres hasta ~0,5 s después de la detección, pero es un parche heurístico.
- Entrenado mayoritariamente con vídeos de una sola persona hablando (YouTube), no con diálogos reales de dos interlocutores; el rendimiento en conversación natural puede diferir del reportado.
- Solo japonés: no hay soporte multilingüe.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y negativos en la clasificación de fin de turno.
- Licencia CC BY 4.0: permite uso comercial con atribución; hay que citar al autor y respetar la atribución de YODAS2 (CC BY 3.0) y de kikimimi (CC BY 4.0).
- Para producción conviene calibrar el umbral sobre el dominio concreto (call center, asistente doméstico, etc.), ya que el 0,6 y el 0,7 documentados se obtuvieron sobre YODAS2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yakimask/kirime
- ASR de entrada kikimimi-hiragana-9m: https://huggingface.co/yakimask/kikimimi-hiragana-9m
- Dataset YODAS2: https://huggingface.co/datasets/espnet/yodas2
- Paper de YODAS (Li et al., ASRU 2023): no disponible como enlace directo en la información proporcionada.
