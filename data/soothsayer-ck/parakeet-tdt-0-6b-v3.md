# Soothsayer-CK/parakeet-tdt-0.6b-v3

## Resumen

Parakeet TDT 0.6B v3 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por NVIDIA, publicado aquí en una copia cuantizada y convertida por Soothsayer-CK para su uso en el proyecto Soothsayer Saga. El modelo emplea una arquitectura TDT (Token-and-Duration Transducer), una variante de los transductores de secuencia que predice conjuntamente tokens y duraciones, lo que permite transcripciones más precisas y eficientes que los enfoques CTC o attention-based convencionales.

Con aproximadamente 627 millones de parámetros, el modelo cubre el reconocimiento de voz en 25 idiomas europeos y está pensado para despliegue en entornos con recursos limitados, gracias a las versiones GGUF (Q4_K_M, 0,49 GB) y ONNX (encoder int8 de 0,88 GB) incluidas en el repositorio. Su relevancia radica en ofrecer una alternativa ligera y de licencia permisiva (CC-BY-4.0) para transcripción multilingüe en CPU y GPU consumer, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M; ONNX con encoder int8 (redondeo a 7 bits por canal) |
| Idiomas soportados | 25 idiomas europeos (lista concreta no disponible) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura TDT (Token-and-Duration Transducer) de NVIDIA, que combina un encoder acústico con un predictor y un joiner para emitir tokens junto con su duración. Esta aproximación permite al modelo saltar frames de forma adaptativa, reduciendo el coste computacional frente a transductores clásicos y mejorando la alineación temporal en la transcripción.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La versión publicada en este repositorio es una conversión de la original de NVIDIA: el GGUF Q4_K_M es una cuantización sin modificaciones de handy-computer, y la versión ONNX es la exportación en float de sherpa-onnx con los pesos del encoder redondeados a 7 bits por canal y el preprocesado de audio de NeMo integrado en el frontend, pensada para CPU sin AVX2.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos.
- Transcripción de audio en tiempo real o por lotes, orientada a entornos de producción.
- Ejecución en CPU sin AVX2 mediante la variante ONNX con encoder int8.
- Despliegue en GPU consumer mediante la cuantización GGUF Q4_K_M.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo puede procesar audio multilingüe en 25 idiomas europeos y generar actas o subtítulos con una huella de memoria inferior a 1 GB en su variante ONNX int8, adecuada para servidores CPU sin GPU.
- Subtitulado automático de vídeo: la arquitectura TDT ofrece alineación temporal precisa, útil para generar subtítulos sincronizados en plataformas de contenido o pipelines de postproducción.
- Atención al cliente con voz: integrado en un sistema de telefonía o VoIP, el modelo transcribe llamadas en tiempo real para alimentar sistemas de análisis de sentimiento o bases de conocimiento, con despliegue en CPU mediante ONNX.
- Dictado y accesibilidad: aplicaciones de escritorio o móviles que convierten voz en texto para usuarios con discapacidad motora, aprovechando la cuantización Q4_K_M para ejecución local en equipos modestos.
- Procesamiento de archivos de audio en lote: pipelines de transcripción masiva de podcasts, entrevistas o archivos de archivo histórico, donde la variante GGUF permite procesar horas de audio en GPU consumer con bajo consumo de VRAM.
- Investigación en lingüística computacional: generación de corpus transcritos en múltiples idiomas europeos con licencia CC-BY-4.0, lo que facilita su uso académico y la redistribución de los resultados.
- Integración en asistentes de voz locales: el modelo puede servir como capa ASR en asistentes que operan sin conexión, combinado con un LLM local para la comprensión y respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB con GGUF Q4_K_M; alrededor de 1 GB con ONNX int8 (encoder de 0,88 GB más decoder y joiner).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con 2 GB o más de VRAM, e incluso en CPU sin AVX2 mediante la variante ONNX.
- Opciones de despliegue: sherpa-onnx (para la variante ONNX), llama.cpp u otros runners compatibles con GGUF, y el runtime de NeMo de NVIDIA para la versión original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 (esta copia) | 627 M | no disponible | 25 europeos | CC-BY-4.0 | GGUF, ONNX |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio | ~99 | MIT | safetensors, GGUF, ONNX |
| Whisper small (OpenAI) | 244 M | 30 s de audio | ~99 | MIT | safetensors, GGUF, ONNX |
| Canary-1B (NVIDIA) | 1.000 M | no disponible | europeos | CC-BY-4.0 | NeMo |

La comparativa se basa en datos públicos de los modelos alternativos; no se dispone de resultados de benchmarks de esta copia concreta para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- La model card indica explícitamente que esta copia no es obra de Soothsayer Saga y que NVIDIA no respalda esta redistribución.
- No se documentan sesgos conocidos ni evaluación de robustez frente a acentos, ruido o audio de baja calidad.
- Riesgo de alucinación en transcripciones de audio con ruido o silencios prolongados, comportamiento habitual en modelos ASR.
- La lista concreta de los 25 idiomas europeos soportados no está disponible en la información proporcionada.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial siempre que se atribuya la autoría a NVIDIA y se indique si se realizaron cambios; la copia cuantizada debe mantener la misma licencia.
- La variante ONNX está pensada para CPU sin AVX2 y puede ofrecer menor precisión que la versión original en float.
- El repositorio tiene un tamaño de 1,4 GB y solo 162 descargas, lo que sugiere que es una copia de terceros sin mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Soothsayer-CK/parakeet-tdt-0.6b-v3
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio sherpa-onnx (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Repositorio handy-computer (referenciado en la model card): no disponible como enlace directo en la información proporcionada
