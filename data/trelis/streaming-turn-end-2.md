# Trelis/streaming-turn-end-2

## Resumen

Trelis/streaming-turn-end-2 es una cabeza de predicción semántica de fin de turno (end-of-turn) publicada por Trelis bajo licencia Apache 2.0. Con solo 526.855 parámetros y 2,1 MB de pesos en FP32 estricto, se acopla a los estados del encoder de audio de Trelis/streaming-transcription-2 (1024 dimensiones, 12,5 Hz, es decir, un frame cada 80 ms) antes de la proyección, de modo que un agente de voz en streaming puede estimar la probabilidad de que el usuario haya terminado de hablar sin ejecutar un backbone acústico adicional.

El modelo convierte esa probabilidad en una política de espera continua: `p_done = softmax(logits / 1.2031)[:, -1]` y `wait_s(p_done) = 0.25 + 1.75 * (1.0 - p_done)`, con un rango de 0,25 s a 2,0 s. Se distribuye para su uso junto a la transcripción en streaming de Trelis y está pensado para ASR en tiempo real, endpointing y detección de turno en 14 idiomas.

Es relevante ahora porque la detección fiable de fin de turno es el cuello de botella de latencia en agentes de voz: un clasificador de este tamaño se puede ejecutar en CPU junto al decoder y evita depender de umbrales de VAD o de modelos de lenguaje para decidir cuándo responder. Trelis ofrece además generaciones más recientes (Streaming Transcription 2.5 con Turn-End 2.5) a través de su API alojada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas (4100 -> 128 -> 7 clases de hazard) con RMSNorm(1024) y GELU; se alimenta de estados pre-proyección del encoder de audio de streaming-transcription-2 |
| Parametros totales | 526.855 (2,1 MB en FP32 estricto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; opera sobre frames de 80 ms (12,5 Hz) del encoder, con pooling de la cola (6 y 25 frames) y de todos los frames válidos |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP32 estricto) |
| Idiomas soportados | 14: árabe, alemán, inglés, español, francés, hindi, indonesio, italiano, japonés, coreano, neerlandés, portugués, turco y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (turn_end_head.safetensors) con configuración JSON (turn_end_config.json, config.json) y SHA256SUMS.txt |

## Arquitectura y entrenamiento

La cabeza toma los estados del encoder de audio de Trelis/streaming-transcription-2 (commit `e0a950dc0d2434163a6ea8578bf8b61e6a93d0af`) antes de la proyección: 1024 dimensiones a 12,5 Hz. Normaliza con RMSNorm(1024) sobre los frames válidos y construye un vector de 4.100 dimensiones concatenando `[last_frame, tail_mean(6), tail_mean(25), mean_all, extras(4)]`, donde `extras = [log1p(window_s), speech_ratio, phase_in_chunk, last_vad_prob]`. Sobre ese vector aplica una MLP de 2 capas con dropout, GELU y 7 clases de hazard; las probabilidades se calibran con temperatura T = 1.2031 y `p_done` se lee de la última clase.

La salida se traduce en una política de espera continua (`wait_s` entre 0,25 s y 2,0 s con gamma = 1.0). No se detalla en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO; la evaluación se realizó sobre `livekit/eot-bench` v1.1 con 7.342 turnos en 14 idiomas emparejados con `Trelis/streaming-transcription-2`.

## Capacidades

- Predicción semántica de fin de turno (end-of-turn) en streaming de audio, con salida continua `p_done` y política de espera adaptativa.
- Integración directa sobre estados de encoder ASR en streaming sin backbone acústico adicional.
- Funcionamiento multilingüe en 14 idiomas.
- Cálculo de end-of-turn a 12,5 Hz (cada 80 ms) a partir de frames del encoder.
- Uso de características auxiliares: duración de ventana (log1p), ratio de habla, fase dentro del chunk y probabilidad de VAD del último frame.
- Entrada calibrada por temperatura (T = 1.2031) para que `p_done` sea utilizable con umbrales fijos.
- No dispone de generación de texto, visión, tool calling ni capacidades de agente; es un componente especializado de endpointing.

## Casos de uso

- Endpointing en agentes de voz en tiempo real: insertada sobre los estados de `streaming-transcription-2`, decide cuándo el usuario ha terminado de hablar y fija `wait_s` entre 0,25 s y 2,0 s para enviar el turno al LLM; su tamaño (0,5 M de parámetros) permite ejecutarla en CPU junto al pipeline ASR.
- Transcripción en streaming con cortes de turno controlados: en un pipeline de ASR en directo, usar `p_done` para finalizar segmentos y evitar cortes prematuros o esperas excesivas.
- Gestión de la barge-in en asistentes de voz: las métricas de latencia (886 ms al 5 % de cutoff y 648 ms al 10 %) permiten calibrar el compromiso entre interrupciones falsas y latencia percibida.
- Evaluación y ajuste de umbrales por producto: usar la política de espera continua y las etiquetas de hazard para elegir cutoffs según el idioma o el dominio sin reentrenar.
- Telefonía y centros de contacto multilingües: cubre 14 idiomas (incluidos español, portugués, hindi, árabe y japonés) en un único clasificador ligero, apto para despliegue por instancia.
- Monitorización y análisis de conversaciones grabadas: aplicar la cabeza sobre frames pre-proyección de encoder guardados para etiquetar turnos y medir latencias de endpointing en producción.
- Prototipado de pipelines ASR con `livekit/eot-bench`: usar el checkpoint para reproducir la evaluación publicada (ROC AUC macro de 0,8530 a 0,2 s y 0,8436 en streaming) como línea base.

## Benchmarks y rendimiento

Evaluación sobre `livekit/eot-bench` v1.1 (14 idiomas, 7.342 turnos) emparejada con `Trelis/streaming-transcription-2`:

| Metrica | Valor |
|---|---|
| ROC AUC macro (14 idiomas, punto de score 0,2 s) | 0,8530 |
| ROC AUC macro (14 idiomas, streaming en directo) | 0,8436 |
| Mejor cutoff con 0,6 s de latencia | 11,6 % |
| Mejor latencia media con cutoff del 5 % | 886 ms |
| Mejor latencia media con cutoff del 10 % | 648 ms |

No hay datos publicados de MMLU, HumanEval, GSM8K ni benchmarks generalistas, que no aplican a una cabeza de endpointing; tampoco se proporcionan comparaciones numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: despreciable; los pesos ocupan 2,1 MB en FP32 (526.855 parámetros) y la cabeza se ejecuta en CPU sin problema.
- GPU recomendadas: no se requieren; cualquier GPU consumer (incluidas RTX 4090 o inferiores) o GPU de datacenter (A100, H100) sirve, aunque la carga de trabajo real recae en el modelo backbone `streaming-transcription-2`.
- Cabe en GPU consumer: sí, con margen amplio; también en CPU y en entornos embebidos si el backbone ASR se aloja aparte.
- Opciones de despliegue: PyTorch con safetensors (ejemplo oficial en la model card); no se documentan integraciones de vLLM, llama.cpp, Ollama o TGI, que no son aplicables a una cabeza de clasificación. La alternativa gestionada es la API de Trelis (trelis.com/api/streaming-asr/, con Zero Data Retention).
- Latencia y throughput estimados: no disponibles de forma aislada; la política de espera está acotada entre 0,25 s y 2,0 s y las latencias de evaluación son de 886 ms (cutoff del 5 %) y 648 ms (cutoff del 10 %).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / frecuencia | Licencia | Rendimiento EOT | Disponibilidad |
|---|---|---|---|---|---|---|
| Trelis/streaming-turn-end-2 | Cabeza de end-of-turn sobre encoder ASR en streaming | 526.855 | Frames de 80 ms (12,5 Hz), pooling de cola a 6 y 25 frames | Apache 2.0 | ROC AUC macro 0,8530 (0,2 s) / 0,8436 (streaming) en eot-bench v1.1, 14 idiomas | Hugging Face; API alojada de Trelis |
| Trelis Turn-End 2.5 (vía API de Trelis) | Cabeza de end-of-turn de generación posterior | No disponible | No disponible | No disponible (servicio gestionado) | No disponible | Solo API en trelis.com/api/streaming-asr/ |
| LIVEKIT/eot-bench v1.1 | Conjunto de evaluación de end-of-turn | No aplica | 14 idiomas, 7.342 turnos | No disponible | Benchmark de referencia, no modelo | Usado como referencia de evaluación |
| Otros clasificadores de end-of-turn de la comunidad | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información proporcionada modelos comparables adicionales con datos de rendimiento.

## Limitaciones y advertencias

- El modelo no funciona de forma autónoma: requiere los estados pre-proyección del encoder de `Trelis/streaming-transcription-2` en el commit indicado; cambios en el backbone pueden invalidar la calibración.
- Es un clasificador de 7 clases de hazard: no genera texto ni razona; no debe emplearse para tareas fuera del endpointing.
- Riesgo de falsos positivos y negativos en los bordes: la tasa de cutoff mejor lograda con 0,6 s de latencia es del 11,6 %, lo que implica un porcentaje no trivial de turnos cortados o alargados.
- El rendimiento está medido únicamente sobre `livekit/eot-bench` v1.1; en dominios con ruido, solapamiento de hablantes o acentos fuera de distribución no hay evidencia publicada.
- Sesgos conocidos: no se documentan análisis de sesgo por idioma, género o variedad dialectal; los 14 idiomas declarados pueden tener rendimientos desiguales dentro de la media macro.
- Licencia Apache 2.0: permite uso comercial sin restricciones especiales, pero el aviso y los checksums (SHA256SUMS.txt) deben verificarse al desplegar.
- La información sobre el entrenamiento (datos, proceso de ajuste, calibrating) es escasa; no se indica si existe una versión más reciente que la 2.0 del modelo en Hugging Face frente a la 2.5 ofrecida por API.
- El repositorio indica un tamaño de 0,0 GB y muy pocas descargas (4) en la fecha consultada; a efectos prácticos, conviene considerar el soporte de la comunidad como limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/streaming-turn-end-2
- Backbone ASR del modelo: https://huggingface.co/Trelis/streaming-transcription-2
- API de streaming ASR de Trelis (Turn-End 2.5, Zero Data Retention): https://trelis.com/api/streaming-asr/
- SHA-256 de los artefactos: SHA256SUMS.txt en el mismo repositorio de Hugging Face
- Licencia: LICENSE en el mismo repositorio de Hugging Face
- Enlace web sin relación con el modelo: https://www.france.tv/france-2/n-oubliez-pas-les-paroles/toutes-les-videos/ (descartado por no ser relevante)
