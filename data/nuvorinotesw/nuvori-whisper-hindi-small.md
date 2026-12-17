# nuvorinotesw/nuvori-whisper-hindi-small

## Resumen

Nuvori Whisper Hindi small es una conversión a ONNX en 8 bits del modelo vasista22/whisper-hindi-small, realizada por el usuario nuvorinotesw para su uso en el navegador mediante Transformers.js. El modelo original, desarrollado por el Speech Lab del IIT Madras, es un ajuste fino de Whisper small de OpenAI orientado al reconocimiento automático de voz en hindi. La conversión mantiene la licencia Apache 2.0 del original.

El modelo resuelve la necesidad de transcripción de voz en hindi en entornos donde no se dispone de GPU ni de infraestructura de servidor, ya que al estar en formato ONNX cuantizado en 8 bits puede ejecutarse en el cliente (navegador) con Transformers.js. El repositorio tiene un tamaño de 0,7 GB, coherente con un Whisper small cuantizado.

La relevancia actual radica en la combinación de un modelo especializado en un idioma con baja cobertura relativa en los Whisper oficiales (hindi) y un formato de despliegue ligero para aplicaciones web, aunque el modelo tiene 0 descargas y 0 likes en el momento de la consulta y no dispone de una model card detallada más allá de la nota de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | no disponible (el modelo base es Whisper small, ~244M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper small usa ventanas de audio de 30 s, dato no confirmado en la información proporcionada) |
| Tipos de cuantizacion | 8-bit (ONNX cuantizado) |
| Idiomas soportados | hindi (el modelo base está especializado en hindi; no se detallan otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo es una conversión a ONNX en 8 bits de vasista22/whisper-hindi-small, que a su vez es un ajuste fino de Whisper small de OpenAI. Whisper es una arquitectura transformer encoder-decoder entrenada para tareas de reconocimiento automático de voz y traducción de voz. La conversión no modifica la arquitectura, solo el formato de pesos y la precisión (8 bits) para permitir la inferencia en navegador con Transformers.js.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se aplicaron técnicas de RLHF o DPO. El autor original reporta una tasa de error del 9,02 % en Google FLEURS y del 14,12 % en Common Voice 11 para el modelo base, datos autodeclarados por los autores del modelo original.

## Capacidades

- Reconocimiento automático de voz (ASR) en hindi.
- Transcripción de audio a texto en entornos de navegador mediante Transformers.js.
- Ejecución en el cliente sin necesidad de servidor ni GPU dedicada (gracias al formato ONNX en 8 bits).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- No se documenta soporte multilingüe más allá del hindi.

## Casos de uso

- Transcripción de notas de voz en aplicaciones web: el modelo puede ejecutarse directamente en el navegador del usuario con Transformers.js, permitiendo transcribir grabaciones en hindi sin enviar el audio a un servidor, lo que reduce costes y mejora la privacidad.
- Subtitulado de vídeos en hindi: al ser un modelo de ASR ligero (0,7 GB en ONNX 8-bit), puede integrarse en herramientas de edición o plataformas web para generar subtítulos automáticos en hindi.
- Asistentes de voz en hindi para aplicaciones web: el modelo puede alimentar interfaces de voz en el navegador para dictado o comandos por voz en hindi, aprovechando la inferencia local.
- Accesibilidad para usuarios hindi: transcripción en tiempo real o diferida de audio para personas con discapacidad auditiva en aplicaciones web dirigidas a hablantes de hindi.
- Procesamiento de audio en entornos con conectividad limitada: al ejecutarse en el cliente, el modelo permite transcribir audio sin depender de servicios en la nube, útil en aplicaciones offline o de bajo ancho de banda.
- Prototipado rápido de pipelines de ASR en hindi: el formato ONNX y la integración con Transformers.js facilitan pruebas en entornos de desarrollo web sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta conversión concreta. El autor del modelo original reporta, de forma autodeclarada, una tasa de error del 9,02 % en Google FLEURS y del 14,12 % en Common Voice 11 para el modelo base vasista22/whisper-hindi-small.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,7 GB en ONNX 8-bit, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no se especifican; al ser un modelo para navegador con Transformers.js, está pensado para ejecutarse en CPU o en GPU integrada del cliente.
- Cabe en GPU consumer: sí, por tamaño (0,7 GB en 8-bit), aunque no se documentan requisitos mínimos.
- Opciones de despliegue: Transformers.js (navegador); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuvori-whisper-hindi-small (esta ficha) | no disponible (base Whisper small) | no disponible | no disponible (original: 9,02 % FLEURS, 14,12 % Common Voice 11) | Apache 2.0 | Hugging Face, ONNX 8-bit |
| vasista22/whisper-hindi-small | no disponible (base Whisper small) | no disponible | 9,02 % FLEURS, 14,12 % Common Voice 11 (autodeclarado) | Apache 2.0 | Hugging Face |
| Whisper small (OpenAI) | ~244M (dato no confirmado en la información proporcionada) | no disponible | no disponible | MIT (no confirmado en la información proporcionada) | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa más detallada con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado en hindi; no se documenta soporte para otros idiomas.
- La cuantización a 8 bits puede degradar la precisión respecto al modelo original en fp32/fp16, aunque no se aportan métricas de la conversión.
- Riesgo de alucinación en transcripciones de audio con ruido o acentos no representados en el entrenamiento; no se documentan evaluaciones en condiciones adversas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las obligaciones de atribución y las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y la model card es mínima; no hay evidencia de validación comunitaria de la conversión.
- No se documentan requisitos de hardware ni latencia, lo que dificulta estimar el rendimiento en producción.
- Al ejecutarse en navegador, el rendimiento depende del dispositivo del cliente y puede ser limitado en equipos de gama baja.

## Enlaces

- Hugging Face: https://huggingface.co/nuvorinotesw/nuvori-whisper-hindi-small
- Modelo base: https://huggingface.co/vasista22/whisper-hindi-small
