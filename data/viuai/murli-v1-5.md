# ViuAI/Murli-V1.5

## Resumen

Murli V1.5 es un modelo de síntesis de voz (text-to-speech) en hindi desarrollado por ViuAI, diseñado específicamente para inferencia en dispositivos Android mediante ONNX Runtime. Se trata de un modelo acústico compacto de 25,70 millones de parámetros que combina un frontend de tokenización unificado hindi G2P/IPA con un backbone ConvNeXt-V2 de 12 bloques y dimensión 384, entrenado con flow matching (OT-CFM) y acoplado a un vocoder Vocos a 24 kHz. El modelo se distribuye como tres grafos ONNX separados (frontend, paso CFM y vocoder) con formas dinámicas y opset 17, lo que permite ejecución en el propio dispositivo sin dependencia de servidores.

La propuesta diferencial es la expresividad controlable: incorpora un prior melódico basado en ConvNeXt, predictores explícitos de pitch (Log-F0) y energía, y un identificador de emoción como entrada del frontend, además de un parámetro de velocidad. La tokenización unificada cubre 256 tokens IPA junto con tablas de búsqueda de consonantes, matras y nasales específicas del hindi, lo que evita depender de un G2P externo en tiempo de inferencia.

Es relevante ahora porque ocupa un nicho poco cubierto: TTS hindi expresivo, ligero (repo de 0,2 GB) y empaquetado para despliegue móvil con licencia Apache 2.0, lo que facilita su integración en aplicaciones de accesibilidad, asistentes de voz o lectura de contenido sin infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ConvNeXt-V2 (12 bloques, dim 384) con OT-CFM (flow matching); frontend con ConvNeXt Mel Prior y predictores de pitch (Log-F0) y energía; vocoder Vocos 24 kHz |
| Parametros totales | 25,70 M (parámetros acústicos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud de secuencia de texto/mel dinámica, sin límite publicado) |
| Tipos de cuantizacion | No disponible (se distribuyen grafos ONNX en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, formas dinámicas): frontend, cfm_step y vocoder; tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo se estructura en tres etapas. El frontend (`murli_v15_frontend.onnx`, 48,82 MiB) recibe `token_ids`, `emotion_id` y `speed`, y produce una condición de 320 canales junto con un mel prior de 100 bandas. El backbone generativo es un modelo de flow matching condicional (OT-CFM) implementado sobre 12 bloques ConvNeXt-V2 de dimensión 384, que integra iterativamente el campo de velocidades (`murli_v15_cfm_step.onnx`, 49,32 MiB) partiendo del mel prior. Finalmente, el vocoder Vocos a 24 kHz (`vocos_24khz.onnx`, 55,66 MiB) convierte el mel de 100 bandas en audio. La tokenización unificada emplea 256 tokens IPA con tablas G2P específicas del hindi, y la normalización mel usa `mel_mean = -6.0` y `mel_std = 2.5`.

La model card no detalla el volumen de datos de entrenamiento, la composición del corpus, ni si se aplicaron etapas de RLHF o DPO. Sí se documentan como innovaciones técnicas el prior melódico ConvNeXt, los predictores explícitos de pitch y energía (que permiten control prosódico) y el control de emoción y velocidad como entradas del frontend. El empaquetado en tres grafos ONNX con formas dinámicas está orientado explícitamente a Android ONNX Runtime.

## Capacidades

- Síntesis de voz en hindi a partir de texto, con tokenización G2P/IPA integrada (256 tokens IPA, tablas de consonantes, matras y nasales).
- Control de expresividad mediante `emotion_id` (identificador de emoción como entrada del frontend).
- Control de velocidad de habla mediante el parámetro `speed` (float32).
- Modelado explícito de prosodia: predictores de pitch (Log-F0) y energía.
- Generación de audio a 24 kHz mediante vocoder Vocos.
- Inferencia en dispositivo (Android) vía ONNX Runtime, con grafos de formas dinámicas.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura por voz en aplicaciones Android: integración de los tres grafos ONNX en una app nativa para convertir texto hindi en audio sin conexión, aprovechando el tamaño reducido (0,2 GB de repo) y la ejecución local.
- Accesibilidad para personas con discapacidad visual: narración de contenido en hindi en el propio dispositivo, con control de velocidad para ajustar la cadencia de lectura.
- Asistentes de voz embebidos: respuestas habladas en hindi en dispositivos de gama media, usando `emotion_id` para modular el tono según el contexto conversacional.
- Audiolibros y contenido educativo: generación por lotes de narraciones en hindi con control de prosodia (pitch y energía) para evitar una entonación monótona.
- Sistemas de anuncios y notificaciones: síntesis dinámica de mensajes cortos en hindi en aplicaciones móviles, con latencia baja al ejecutarse localmente.
- Prototipado de investigación en TTS: al ser Apache 2.0 y estar empaquetado en ONNX, sirve como base reproducible para experimentar con flow matching y control prosódico en hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los grafos (48,82 + 49,32 + 55,66 MiB) el modelo es apto para ejecución en CPU y en GPUs de gama baja.
- GPU recomendadas: no se documentan; el diseño objetivo es Android ONNX Runtime, por lo que la inferencia típica sería en CPU/NPU móvil.
- Cabe en GPU de consumo: sí, con amplio margen, dado el reducido número de parámetros (25,70 M) y el tamaño de los ficheros ONNX.
- Opciones de despliegue: ONNX Runtime (objetivo principal, Android), con posibilidad de usar otros runtimes compatibles con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Murli V1.5 | 25,70 M | No disponible | Hindi | Apache 2.0 | ONNX |
| Alternativas TTS hindi | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta hindi; no se documenta cobertura multilingüe.
- No se han publicado benchmarks objetivos de calidad (MOS, WER, similitud de hablante), por lo que la calidad percibida no está cuantificada.
- El control de emoción depende de un `emotion_id` cuyo conjunto de valores no se detalla en la model card.
- Riesgo de alucinación o artefactos de audio en entradas fuera de distribución (texto con code-switching, números, siglas o nombres propios no cubiertos por el G2P).
- No se documentan sesgos de género, dialecto o registro; el corpus de entrenamiento es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de las dependencias (Vocos, ConvNeXt-V2) antes de producción.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.
- No se documentan variantes cuantizadas ni límites de longitud de texto; conviene validar el comportamiento con secuencias largas en el dispositivo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/ViuAI/Murli-V1.5
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
