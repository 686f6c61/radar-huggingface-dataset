# wq2012/flaxsegment-fbank-conformer-causal

## Resumen

FlaxSegment Fbank-Conformer-Causal es un checkpoint de segmentación de hablante, detección de actividad de voz (VAD), detección de solapamiento de habla (OSD) y detección de cambio de hablante a nivel de trama (SCD). Lo publica el usuario wq2012 dentro del proyecto FlaxSegment y la comunidad `diarizers` v2.0, y está pensado como pieza de segmentación para pipelines de diarización de hablantes en streaming con latencia estrictamente nula (0-lookahead).

El modelo emplea una arquitectura `fbank_conformer_causal` con salida a 50 Hz (500 tramas por cada 10 s) y un contrato de doble cabeza para powerset y SCD. Cuenta con 3,97 millones de parámetros y un tamaño de repositorio cercano a 0,0 GB, con artefactos ONNX en FP32 (16,12 MB) e INT8 (5,02 MB). Su relevancia radica en que es 100 % Apache-2.0, no requiere token de Hugging Face ni modelos con acceso restringido, y se entrenó exclusivamente con datos públicos permisivos (167,8 h, CC-BY-4.0 / CC0 / Apache-2.0).

Al estar optimizado para causalidad estricta y cuantización INT8 con un 99,8 % de acuerdo de argmax respecto a FP32, resulta adecuado para despliegues en CPU y en entornos donde no se puede esperar al final de la grabación para segmentar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `fbank_conformer_causal` (Conformer causal, salida a 50 Hz / 500 tramas por 10 s, contrato de doble cabeza powerset + SCD) |
| Parametros totales | 3.968.264 (aproximadamente 3,97 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa ventanas de 10 s con paso de 1 s en el ejemplo de segmentación) |
| Tipos de cuantizacion | FP32 (`model_fp32.onnx`, 16,12 MB) e INT8 (`model_int8.onnx`, 5,02 MB) |
| Idiomas soportados | No disponible (modelo de audio independiente del idioma; etiqueta de idiomas no informada) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32 e INT8), safetensors, con soporte JAX/Flax y PyTorch |

## Arquitectura y entrenamiento

La arquitectura es un Conformer causal con extractor de características tipo filterbank (fbank) y salida a 50 Hz. El modelo produce 500 tramas por cada ventana de 10 s y expone un contrato de doble cabeza: una cabeza de segmentación powerset (clasificación de hablante por trama con posibles solapamientos) y una cabeza de detección de cambio de hablante (SCD). El diseño es estrictamente 0-lookahead, es decir, cada trama se decide sin mirar al futuro, lo que permite streaming real.

El entrenamiento se realizó sobre el conjunto Tier-1 Permissive, compuesto por 167,8 horas de datasets públicos de habla con licencias CC-BY-4.0, CC0 y Apache-2.0, sin datos privados y sin destilación de modelos con acceso restringido. La función de pérdida es entropía cruzada estándar sobre powerset (Powerset Cross-Entropy). No se informa de fases de RLHF ni DPO, algo esperable en un modelo de segmentación de audio. La cuantización INT8 mantiene un 99,8 % de acuerdo de argmax con la versión FP32.

## Capacidades

- Detección de actividad de voz (VAD) a nivel de trama.
- Segmentación de hablante (speaker segmentation) con salida powerset que admite solapamientos.
- Detección de solapamiento de habla (OSD).
- Detección de cambio de hablante a nivel de trama (SCD), con métrica evaluada a 250 ms.
- Inferencia en streaming causal estricto (0-lookahead) con latencia de emisión configurable (1,0 s o 2,0 s en los ejemplos publicados).
- Ejecución en ONNX sin dependencia de JAX, en PyTorch puro o mediante el pipeline de `diarizers` v2.0.
- Integración con clustering offline (`powerset_ward` con ECAPA-TDNN compartido) y con `StreamingDiarizer` online.
- No se informan capacidades de generación de texto, visión, tool calling ni agentes; el modelo es exclusivamente de audio.

## Casos de uso

- Diarización de reuniones en tiempo real: el modelo actúa como segmentador causal dentro de `StreamingDiarizer` con 1,0–2,0 s de latencia de emisión, permitiendo etiquetar hablantes mientras la reunión sigue en curso sin esperar al final de la grabación.
- Transcripción con atribución de hablante en pipelines ASR: al emitir segmentos RTTM con cambios de hablante y solapamientos, se puede alinear la salida del ASR con cada interlocutor en actas y subtítulos.
- Análisis de llamadas de atención al cliente: el VAD y el SCD permiten medir tiempos de habla por agente y detectar interrupciones (OSD) en grabaciones de centros de contacto.
- Detección de solapamiento en investigación lingüística: la cabeza OSD (F1 de 57,01 % en dev) sirve para cuantificar habla simultánea en corpus de conversación espontánea.
- Segmentación previa a modelos de reconocimiento de hablante: el modelo genera turnos limpios que alimentan a un modelo de embedding (por ejemplo ECAPA-TDNN) para agrupar voces en grabaciones largas.
- Despliegue en dispositivos con recursos limitados: la versión INT8 de 5,02 MB y el RTF de 0,345 en un solo hilo de CPU permiten ejecutar la segmentación en hardware modesto sin GPU.
- Filtrado de audio en grabaciones de campo: el VAD descarta silencio y ruido antes de almacenar o subir audio, reduciendo coste de procesamiento posterior.

## Benchmarks y rendimiento

Métricas publicadas en la model card, evaluadas dentro de `diarizers` v2.0 con `powerset_ward`, ECAPA-TDNN compartido, recuento automático de hablantes y sin oráculo de K:

| Escenario | MLS-8 (DER / ¿?) | AMI IHM (DER / ¿?) | AMI SDM (DER / ¿?) | RTF |
|---|---|---|---|---|
| Clustering offline causal | 26,72 % / 20,61 % | 33,81 % / 20,34 % (MAE 0,31) | 36,84 % / 22,52 % | No disponible |
| `StreamingDiarizer` online (latencia 1,0 s) | 38,32 % / 32,61 % | 59,11 % / 52,15 % | No disponible | MLS-8: 0,584; AMI IHM: 0,721 |
| `StreamingDiarizer` online (latencia 2,0 s) | 39,79 % / 34,80 % | 57,37 % / 49,30 % | No disponible | MLS-8: 0,562; AMI IHM: 0,345 |

Métricas de trama en dev:

| Métrica | Valor |
|---|---|
| PIT Acc | 68,21 % |
| OSD F1 | 57,01 % |
| SCD@250ms | 22,37 % |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es de audio y no de texto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los artefactos (16,12 MB en FP32, 5,02 MB en INT8) la huella en memoria es mínima y apta para CPU.
- GPU recomendadas: ninguna específica en la documentación; el modelo está optimizado para ejecución en CPU (RTF 0,345 en un solo hilo de CPU).
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo e incluso en CPU sin aceleración.
- Opciones de despliegue: ONNX Runtime (mediante `flaxsegment.ONNXSegmenter`), PyTorch puro (`flaxsegment[torch]`), JAX/Flax y el pipeline `diarizers` v2.0. No se mencionan integraciones explícitas con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un segmentador de audio.
- Latencia y throughput: con latencia de emisión de 2,0 s se alcanza un RTF de 0,345 en un hilo de CPU (aproximadamente 2,9× tiempo real); con 1,0 s de latencia el RTF es 0,562–0,721 según el conjunto. El segmentador ONNX cuantizado reporta 24,1× tiempo real.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card no cita alternativas de segmentación de hablante ni de VAD con métricas comparables, por lo que no es posible construir una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FlaxSegment Fbank-Conformer-Causal | 3,97 M | Ventana de 10 s, paso 1 s (ejemplo) | Apache-2.0 | Hugging Face, sin token | Segmentación, VAD, OSD y SCD en un solo checkpoint causal |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No citadas en la documentación |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento con 167,8 h de datasets públicos puede no representar acentos, idiomas o condiciones acústicas poco frecuentes en esos corpus.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y negativos en VAD, OSD y SCD; el F1 de OSD en dev (57,01 %) y el SCD@250ms (22,37 %) indican margen de mejora en detección de solapamientos y cambios de hablante.
- Limitaciones de contexto o idioma: el modelo no tiene etiqueta de idiomas y no se especifica cobertura lingüística; el rendimiento en idiomas distintos de los presentes en los datasets de entrenamiento es desconocido.
- Restricciones de licencia: Apache-2.0 permite uso comercial y no comercial sin token ni gating; se deben cumplir las obligaciones de atribución y aviso de licencia.
- Caveats para producción: el diseño es estrictamente causal, por lo que la precisión es inferior a la de modelos no causales; el recuento de hablantes es automático y puede fallar en grabaciones con muchas voces o solapamientos prolongados. Las métricas de clustering offline asumen un modelo ECAPA-TDNN compartido que no forma parte de este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/flaxsegment-fbank-conformer-causal
- Colección FlaxSegment: https://huggingface.co/collections/wq2012/flaxsegment
- Repositorio FlaxSegment: https://github.com/wq2012/FlaxSegment
- Repositorio `diarizers` v2.0: https://github.com/diarizers-community/diarizers
