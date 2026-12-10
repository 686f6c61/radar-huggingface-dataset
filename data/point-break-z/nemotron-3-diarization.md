# Point-Break-Z/Nemotron-3-Diarization

## Resumen

Nemotron 3 Diarization es un modelo de diarización de hablantes (identificación de "quién habla y cuándo") publicado por NVIDIA bajo el identificador Point-Break-Z en Hugging Face. Está diseñado para audio del mundo real y soporta tanto inferencia en streaming como en modo offline, gestionando hasta ocho hablantes simultáneos. El modelo sigue la estela de Sortformer, resolviendo la permutación de hablantes ordenando los canales de salida según la primera aparición de cada voz en el audio.

La arquitectura es un streaming Sortformer con mecanismos específicos para streaming: una caché de hablantes por orden de llegada (AOSC) que preserva la identidad de cada hablante entre fragmentos y una cola FIFO que aporta contexto de frames recientes en cada paso de procesamiento. El checkpoint único permite latencias de búfer de entrada tan bajas como 80 ms, con una configuración recomendada mínima de 0,32 s y una configuración offline de 30,4 s de búfer. La resolución de salida es configurable en múltiplos de 10 ms.

Con 99,2 millones de parámetros y un tamaño de repositorio de 0,7 GB, es un modelo compacto y especializado, no un LLM generativo. Su relevancia radica en que combina streaming de baja latencia y diarización offline en un solo checkpoint con licencia permisiva para uso comercial, algo poco habitual en el ecosistema de diarización open weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (transformer con AOSC y cola FIFO) |
| Parametros totales | 99.226.504 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; búfer de entrada configurable (80 ms a 30,4 s); duración ilimitada con inferencia por chunks |
| Tipos de cuantizacion | No disponible (repo incluye safetensors y GGUF) |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma en teoría) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors, GGUF, .nemo |

## Arquitectura y entrenamiento

El modelo es un sistema de clasificación de frames de audio orientado a diarización, basado en la familia Sortformer. La innovación principal es el uso de la Arrival-Order Speaker Cache (AOSC), que retiene información de hablantes de fragmentos anteriores para mantener la identidad a lo largo del tiempo, combinada con una cola FIFO que proporciona contexto de frames recientes en cada paso. La resolución de salida es configurable en múltiplos de 10 ms y la latencia de búfer de entrada puede ajustarse desde 80 ms hasta 30,4 s según el caso de uso.

El modelo se distribuye como un checkpoint único que cubre tanto streaming como offline. La model card referencia varios papers (arXiv:2611.12246, 2409.06656, 2507.18446, 2605.15442, 2507.09226, 2408.13106) para detalles de arquitectura, entrenamiento y evaluación, pero no se especifican en la información disponible el número de tokens de audio, la composición del dataset ni si hubo etapas de RLHF o DPO (poco habituales en diarización). La fecha de release indicada es el 23 de septiembre de 2026.

## Capacidades

- Diarización de hablantes ("quién habla y cuándo") con hasta ocho hablantes simultáneos.
- Inferencia en streaming con latencias de búfer configurables desde 80 ms (recomendado mínimo 0,32 s).
- Inferencia offline con búfer de entrada de 30,4 s.
- Duración de audio ilimitada mediante inferencia por chunks.
- Resolución temporal de salida configurable en múltiplos de 10 ms.
- Detección de actividad de voz (voice activity detection) como pipeline declarado.
- Etiquetado de hablantes a nivel de palabra cuando se combina con transcripción (speaker tagging).
- Integración con ASR en streaming mediante la demo de Hugging Face Spaces.
- No es un modelo generativo: no produce texto ni razonamiento; su salida son segmentos de hablante.

## Casos de uso

- Transcripción de reuniones con etiquetado de hablantes: combinado con un ASR, el modelo añade etiquetas de hablante a nivel de palabra (`nemo-speech transcribe meeting.wav --diarize --json`), permitiendo actas con atribución correcta de intervenciones en reuniones de hasta ocho participantes.
- Atención al cliente y call centers: la diarización en streaming con latencia de 0,32 s permite separar agente y cliente en tiempo real para análisis de sentimiento, cumplimiento y métricas por interlocutor.
- Subtitulado y accesibilidad en directo: la configuración de baja latencia (80 ms a 0,32 s) hace viable etiquetar quién habla en emisiones en vivo, podcasts o clases online.
- Análisis forense y de compliance de grabaciones largas: con inferencia por chunks y duración ilimitada, se pueden procesar horas de audio offline (búfer de 30,4 s) para generar transcripciones atribuidas.
- Investigación en lingüística y ciencias sociales: segmentación automática de corpus conversacionales multi-hablante para estudios de turnos de palabra, solapamientos e interrupciones.
- Sistemas de reunión inteligente (room systems): integración en dispositivos de videoconferencia que necesitan identificar al hablante activo en tiempo real para cámaras dirigidas o resaltado de intervenciones.
- Preprocesado para pipelines de ASR multi-hablante: separar y etiquetar flujos antes de la transcripción para mejorar la precisión en entornos con solapamiento de voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 99,2 M de parámetros en FP32 el peso ronda los 0,4 GB, por lo que la VRAM necesaria es muy reducida (del orden de 1-2 GB incluyendo activaciones y búfer de audio).
- GPU recomendadas: cualquier GPU NVIDIA moderna; el modelo es lo bastante pequeño para ejecutarse en GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.), aunque no se detallan requisitos oficiales.
- Opciones de despliegue: NVIDIA NeMo Speech (Python, `nemo-toolkit[asr]`), NeMo-Speech.cpp (runtime nativo C++ para uso local), y pesos GGUF para runtimes compatibles.
- Latencia y throughput: latencia de búfer de entrada desde 80 ms, recomendado mínimo 0,32 s; offline con búfer de 30,4 s. No se proporcionan cifras de throughput (RTF) ni de uso de memoria en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / latencia | Max hablantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3 Diarization | 99,2 M | Búfer 80 ms a 30,4 s; duración ilimitada | 8 | openmdw-1.1 | Hugging Face (safetensors, GGUF, .nemo) |
| pyannote/speaker-diarization-3.1 | No disponible en la información | Offline por defecto | No disponible | No disponible en la información | Hugging Face |
| NVIDIA Sortformer (versiones previas) | No disponible en la información | Streaming/offline | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Límite máximo de ocho hablantes simultáneos; por encima de ese número la atribución puede degradarse.
- No es un modelo generativo: no transcribe ni comprende contenido semántico, solo segmenta hablantes.
- Riesgo de confusión entre hablantes con voces similares o en condiciones de solapamiento intenso; no se documentan métricas de error (DER) en la información disponible.
- La configuración de streaming requiere ajustar parámetros (chunk_len, right_context, fifo_len, spkcache_update_period) y llamar a `_check_streaming_parameters()`; una mala configuración puede afectar a la latencia o a la estabilidad de la identidad de hablante.
- La licencia openmdw-1.1 permite uso comercial según la model card, pero conviene revisar los términos completos de la licencia antes de desplegar en producción.
- No se especifican sesgos conocidos ni limitaciones por idioma, aunque al ser un modelo acústico su rendimiento puede variar según la calidad del audio, el ruido de fondo y el canal de grabación.
- El modelo está alojado bajo el identificador Point-Break-Z, no bajo la organización oficial de NVIDIA, aunque la model card referencia el modelo `nvidia/Nemotron-3-Diarization`; conviene verificar la procedencia y los pesos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Point-Break-Z/Nemotron-3-Diarization
- Blog de NVIDIA en Hugging Face: https://huggingface.co/blog/nvidia/nemotron-diarization
- Paper de investigación: https://arxiv.org/abs/2611.12246
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nvidia/nemotron-diarization
- NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Guía de diarización de NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp/blob/main/docs/cli.md#diarize-audio
- NVIDIA NeMo Speech: https://github.com/NVIDIA-NeMo/Speech
- Papers adicionales referenciados: https://arxiv.org/abs/2409.06656, https://arxiv.org/abs/2507.18446, https://arxiv.org/abs/2605.15442, https://arxiv.org/abs/2507.09226, https://arxiv.org/abs/2408.13106
