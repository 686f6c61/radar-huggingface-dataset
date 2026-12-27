# protodotdesign/d1-Omni-2B-Turn-Detection-INT8

## Resumen

d1-Omni-2B-Turn-Detection-INT8 es un modelo de detección de turnos de conversación (turn detection) en audio, derivado por ajuste fino de LiquidAI/d1-Omni-2B y publicado por el usuario protodotdesign en Hugging Face. Su función es identificar en tiempo real los puntos de cambio de turno en diálogos full-duplex, un componente crítico para sistemas de voz conversacionales que necesitan saber cuándo el usuario ha terminado de hablar sin depender de umbrales de silencio (VAD).

El modelo se presenta como una versión cuantizada a INT8 con 1.858.483.008 parámetros, orientada a extracción de características y clasificación de audio, con soporte explícito para streaming y escenarios full-duplex. Se entrenó sobre varios conjuntos de datos de otoearth (otoSpeech-full-duplex-turn-104h, process-141h, task-oriented-20h y task-oriented-v2), lo que sugiere un enfoque específico en diálogos orientados a tareas.

Su relevancia actual radica en que la detección fiable de turnos es el cuello de botella de los asistentes de voz de baja latencia, y este modelo ofrece una alternativa empaquetada en transformers con cuantización INT8 para despliegues con recursos contenidos. El acceso está restringido (gated) y la licencia es d1-turn-research-1.0, lo que condiciona su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de LiquidAI/d1-Omni-2B, código personalizado `d1_turn`) |
| Parámetros totales | 1.858.483.008 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (8-bit) |
| Idiomas soportados | no disponibles |
| Licencia | d1-turn-research-1.0 (`other`, acceso restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LiquidAI/d1-Omni-2B ni del ajuste fino. Los metadatos indican que el modelo es un fine-tune de LiquidAI/d1-Omni-2B, que usa la librería transformers con código personalizado (`custom_code`, tag `d1_turn`) y que se ejecuta como modelo de feature-extraction y audio-classification. No se especifican el tipo de backbone (transformer, híbrido, etc.), el número de tokens de entrenamiento, la composición exacta del dataset, ni si se empleó RLHF o DPO.

Los datasets declarados en los metadatos son otoearth/otoSpeech-full-duplex-task-oriented-20h, otoearth/otoSpeech-full-duplex-processed-141h, otoearth/otoSpeech-full-duplex-task-oriented-v2 y otoearth/otoSpeech-full-duplex-turn-104h. El sufijo de horas sugiere volúmenes de 20 h, 141 h y 104 h de audio full-duplex orientado a tareas, destinados a etiquetar turnos de conversación. Se referencia el paper arxiv:2608.25218. La versión publicada está cuantizada a 8 bits, lo que reduce el tamaño del repositorio a 3,8 GB.

No se ha publicado en la información disponible ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) ni detalles sobre el proceso de cuantización.

## Capacidades

- Detección de turnos de conversación (turn detection) en audio, incluido el modo full-duplex y streaming.
- Clasificación de audio orientada a identificar el final o cambio de turno del hablante.
- Extracción de características del audio para su uso en pipelines de voz.
- Operación en modo streaming, adecuada para sistemas de diálogo en tiempo real.
- Integración con transformers mediante código personalizado (`d1_turn`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Asistentes de voz full-duplex: el modelo detecta el instante en que el usuario termina su turno, permitiendo al asistente responder sin esperar un silencio fijo y reduciendo la latencia percibida.
- Sistemas de atención telefónica automatizada: clasifica turnos en llamadas de soporte para segmentar intervenciones y decidir cuándo debe hablar el bot.
- Pipelines de ASR con endpointing inteligente: sustituye el VAD clásico por un detector aprendido que distingue pausas internas de fin real de turno, mejorando la segmentación antes de transcribir.
- Agentes conversacionales orientados a tareas: al haberse entrenado con datasets task-oriented, encaja en flujos de reserva, soporte o recogida de datos donde el usuario responde en varios turnos cortos.
- Evaluación de calidad de diálogos: uso como clasificador para anotar automáticamente cambios de turno en grabaciones y medir métricas de interacción (solapamientos, tiempos de respuesta).
- Investigación en interacción hablada: el modelo sirve como baseline reproducible (INT8, 3,8 GB) para experimentos de full-duplex y comparación de estrategias de turn-taking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 3,8 GB en pesos INT8 (1.858.483.008 parámetros a 8 bits).
- VRAM estimada para inferencia: aproximadamente 2-3 GB en INT8, más memoria para buffers de audio y activaciones (no disponible con precisión).
- GPU recomendadas: no disponibles en la documentación; por tamaño, cabe en GPUs consumer con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) y en GPUs de datacenter como A100, H100 o L4 sin problema de capacidad.
- Cabe en GPU consumer: sí, previsiblemente en modelos con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers con código personalizado (`trust_remote_code`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-Omni-2B-Turn-Detection-INT8 | 1.858.483.008 | no disponible | Detección de turnos (audio) | d1-turn-research-1.0 (gated) | Hugging Face, acceso restringido |
| LiquidAI/d1-Omni-2B (modelo base) | no disponible en la información | no disponible | Modelo base multimodal/audio | no disponible | Hugging Face |
| Alternativas de VAD/turn-detection clásicas (p. ej. Silero VAD) | no aplica (modelo pequeño) | no disponible | Detección de actividad de voz | no disponible | No comparable directamente: VAD no modela turnos full-duplex |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento con datasets de otoearth orientados a tareas puede limitar la generalización a dominios distintos.
- Riesgo de alucinación: el modelo es un clasificador de audio, no un generador de texto; el riesgo se traslada a falsos positivos/negativos en la detección de turnos.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; no se documenta la longitud de contexto ni la ventana de audio máxima.
- Restricciones de licencia: licencia d1-turn-research-1.0 con acceso gated; el uso comercial no está permitido por defecto y requiere revisar los términos y aceptar condiciones en Hugging Face.
- Caveats para producción: la cuantización INT8 puede degradar la precisión respecto al modelo base en FP; requiere `trust_remote_code` en transformers, lo que implica auditar el código personalizado (`d1_turn`); no se documentan latencias ni throughput para validar despliegues en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/protodotdesign/d1-Omni-2B-Turn-Detection-INT8
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Paper referenciado: arxiv:2608.25218 (enlace no proporcionado en la información; disponible como identificador arXiv)
- Datasets: otoearth/otoSpeech-full-duplex-task-oriented-20h, otoearth/otoSpeech-full-duplex-processed-141h, otoearth/otoSpeech-full-duplex-task-oriented-v2, otoearth/otoSpeech-full-duplex-turn-104h (en Hugging Face)
