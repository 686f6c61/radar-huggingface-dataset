# zhuomingliu/MaLoW-Qwen3.5-9B

## Resumen

MaLoW-Qwen3.5-9B es un checkpoint de adaptadores publicado por el usuario zhuomingliu (repositorio MaLoW, github.com/dragonlzm/MaLoW) asociado al artículo "Memory as Weights: Internalizing Long-Term History for Streaming Videos". No es un modelo base independiente: se distribuye como un conjunto de módulos de inferencia y metadatos que se cargan junto con Qwen/Qwen3.5-9B, el modelo base de Qwen sobre el que se construye. La propuesta técnica consiste en internalizar el historial de vídeo de larga duración directamente en los pesos del modelo ("memory-as-weights") en lugar de mantenerlo en un contexto explícito, lo que permite procesar flujos de vídeo continuos con un coste de memoria acotado.

El repositorio pesa 1,3 GB y contiene 308.957.760 parámetros en safetensors, coherente con un conjunto de adaptadores y módulos auxiliares sobre un backbone de 9B. La tarea declarada es video-text-to-text y la licencia es Apache-2.0. Es relevante para investigación en comprensión de vídeo en streaming, memoria a largo plazo en modelos multimodales y evaluación en benchmarks como OVO-Bench y StreamingBench, donde el autor reporta resultados de referencia.

El modelo tiene un perfil muy específico: no está pensado como asistente general, sino como artefacto de investigación reproducible que requiere el runtime MaLoW y la descarga separada del modelo base. Su adopción en producción exige validar el pipeline completo de evaluación descrito en `docs/video_evaluation.md`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores y módulos de inferencia sobre Qwen3.5-9B (transformer multimodal con mecanismo de memoria en pesos); detalles internos no disponibles |
| Parámetros totales | 308.957.760 en el repositorio (adaptadores); el modelo base Qwen3.5-9B se descarga aparte |
| Parámetros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y metadatos de inferencia); el modelo base y los activos de benchmark conservan sus términos originales |
| Formato de pesos | safetensors |
| Tarea (pipeline) | video-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamaño del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del backbone (Qwen3.5-9B) ni la composición exacta del dataset de entrenamiento, el número de tokens o si se emplearon etapas de RLHF o DPO. Lo que sí se documenta es el mecanismo central: "Memory as Weights", que internaliza el historial de vídeo de larga duración en los pesos del modelo en lugar de en el contexto. El checkpoint publicado contiene módulos de inferencia y metadatos de configuración (registrados en un JSON que debe cargarse mediante el runtime MaLoW), no un modelo autónomo.

El repositorio incluye el código de inferencia necesario para reproducir la evaluación en OVO-Bench y StreamingBench, descrito en `docs/video_evaluation.md`. Cualquier detalle adicional sobre capas, atención, estrategia de compresión de memoria o datos de entrenamiento debe consultarse en el artículo arXiv:2610.22070 y en el repositorio GitHub del proyecto.

## Capacidades

- Comprensión de vídeo en streaming con historial de larga duración, apoyada en el mecanismo de memoria internalizada en pesos.
- Procesamiento video-text-to-text: entrada conjunta de vídeo y texto para generar respuestas textuales.
- Razonamiento sobre eventos pasados del flujo de vídeo (evaluado en la categoría "backward" de OVO-Bench).
- Respuesta en tiempo real sobre el flujo entrante (categoría "real-time").
- Anticipación y comportamiento proactivo (categoría "proactive" en StreamingBench).
- Respuesta a preguntas de comprensión general de vídeo (SQA, Omni en StreamingBench).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Investigación en memoria a largo plazo para vídeo: usar el checkpoint como referencia reproducible para comparar estrategias de memoria en contexto frente a memoria en pesos, cargando el JSON de configuración mediante el runtime MaLoW.
- Vigilancia y monitorización de flujos de cámara: el modelo puede responder a consultas sobre eventos ocurridos minutos u horas atrás en un stream continuo, aprovechando la memoria internalizada en lugar de un contexto creciente.
- Asistentes sobre retransmisiones en directo: responder preguntas en tiempo real sobre lo que está ocurriendo y sobre lo que ocurrió antes en la emisión, útil en deportes, eventos o formación.
- Análisis de reuniones y clases grabadas en streaming: resumir y responder preguntas sobre el contenido acumulado sin reenviar todo el histórico en cada turno.
- Evaluación comparativa de benchmarks de vídeo: reproducir las métricas de OVO-Bench y StreamingBench siguiendo `docs/video_evaluation.md` para validar pipelines de investigación propios.
- Prototipado de agentes proactivos sobre vídeo: experimentar con respuestas anticipadas y avisos automáticos en dominios donde la latencia y el coste de contexto son críticos.
- Docencia y divulgación técnica: ilustrar cómo se internaliza historial en pesos frente a técnicas de memoria externa o RAG sobre transcripciones y frames.

## Benchmarks y rendimiento

Resultados de referencia reportados por el autor (porcentaje):

| Benchmark | Backward | Real-time | Forward | Average |
|---|---:|---:|---:|---:|
| OVO-Bench | 66,35 | 76,16 | 51,48 | 64,64 |

| Benchmark | Average | Real-time | Omni | Proactive | SQA |
|---|---:|---:|---:|---:|---:|
| StreamingBench | 73,13 | 82,16 | 62,06 | 58,8 | 63,6 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- El repositorio de adaptadores ocupa 1,3 GB, pero la inferencia requiere cargar además el modelo base Qwen3.5-9B, por lo que la VRAM necesaria viene determinada principalmente por el backbone.
- Estimación orientativa para el backbone de 9B: en FP16 en torno a 18-20 GB de VRAM; en cuantizaciones de 8 bits alrededor de 10-12 GB; en 4 bits alrededor de 6-8 GB. Estas cifras son estimaciones generales para un modelo de 9B y no están confirmadas para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; GPUs consumer de 8-12 GB solo con cuantización agresiva, sujeta a validación.
- Despliegue: no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama; el autor indica que debe cargarse mediante el runtime MaLoW.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaLoW-Qwen3.5-9B | 308,9 M en adaptadores sobre Qwen3.5-9B | no disponible | vídeo-texto en streaming | Apache-2.0 | Hugging Face + runtime MaLoW |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | multimodal general | según Qwen | Hugging Face |
| Alternativas específicas de vídeo en streaming | no disponible | no disponible | vídeo-texto | no disponible | no disponible |

No se dispone en la información proporcionada de otros adaptadores de memoria en pesos directamente comparables ni de sus métricas en OVO-Bench o StreamingBench.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar Qwen/Qwen3.5-9B por separado y cargar los módulos mediante el runtime MaLoW; no funcionará con un pipeline transformers estándar sin ese código.
- Los resultados reportados proceden del autor y no se han verificado de forma independiente en la información disponible.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento en dominios fuera de vídeo.
- Idiomas soportados no declarados; el rendimiento multilingüe es incierto.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con requisitos de ventana concretos.
- La licencia Apache-2.0 cubre los pesos y metadatos de inferencia, pero el modelo base Qwen3.5-9B y los activos de benchmark conservan sus términos originales; revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Repositorio con muy poca tracción (42 descargas, 0 likes) y creado recientemente: menor probabilidad de soporte comunitario y de corrección de errores.
- Uso previsto fundamentalmente de investigación; para producción conviene validar estabilidad, latencia y coste del pipeline completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhuomingliu/MaLoW-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Artículo: https://arxiv.org/abs/2610.22070
- Repositorio de código: https://github.com/dragonlzm/MaLoW
- Página del proyecto: https://dragonlzm.github.io/MaLoW/
