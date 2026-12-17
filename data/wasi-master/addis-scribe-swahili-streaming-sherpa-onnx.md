# wasi-master/addis-scribe-swahili-streaming-sherpa-onnx

## Resumen

`addis-scribe-swahili-streaming-sherpa-onnx` es una exportación al formato sherpa-onnx del modelo de reconocimiento automático del habla (ASR) `addisai/addis-scribe-swahili-streaming`, desarrollado por Addis AI y convertido por el usuario wasi-master. El modelo está especializado en transcripción de voz en suajili en modo streaming, con un tamaño de chunk de 320 ms y cuantización int8, pensado para ejecutarse en entornos sin conexión (offline) como WM Keyboard.

La relevancia de esta ficha radica en que se trata de un artefacto listo para desplegar en aplicaciones de teclado o asistentes de voz en dispositivos con recursos limitados, ya que el repositorio ocupa 0,7 GB y emplea el runtime sherpa-onnx, orientado a inferencia eficiente en CPU y dispositivos móviles. No obstante, la información pública disponible es muy escasa: no se detallan parámetros, arquitectura interna ni idiomas soportados más allá de lo indicado en el nombre del modelo.

El modelo se publica bajo licencia OpenMDW 1.1 (etiquetada como "other" en Hugging Face) y no registra descargas ni interacciones en el momento de redactar esta ficha, lo que sugiere un artefacto reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo ASR streaming; el exportador menciona "Nemotron 3.5", sin más detalle) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (streaming con chunk de 320 ms) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Suajili (según el nombre del modelo; no se detalla lista oficial) |
| Licencia | OpenMDW 1.1 (etiqueta "other" en Hugging Face) |
| Formato de pesos | ONNX (runtime sherpa-onnx) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `addisai/addis-scribe-swahili-streaming`. La model card indica que fue exportado con el exportador "Nemotron 3.5" de sherpa-onnx a un chunk de 320 ms y cuantización int8, lo que sugiere una arquitectura de tipo encoder-decoder o transducer orientada a ASR en streaming, pero no se confirma el tipo exacto (Conformer, Transformer, RNN-T, etc.).

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card únicamente atribuye todo el entrenamiento a Addis AI y señala que el prompt propio del modelo (índice 48) actúa como `auto_prompt_id` del encoder, de modo que no es necesario configurar el idioma en cada stream.

## Capacidades

- Reconocimiento automático del habla en suajili en modo streaming, con chunks de 320 ms.
- Transcripción offline, sin necesidad de conexión a red.
- Inferencia cuantizada en int8 para reducir huella de memoria y latencia.
- Gestión automática del idioma mediante el prompt interno del encoder (`auto_prompt_id` = índice 48), sin configuración manual por stream.
- Integración con el runtime sherpa-onnx, orientado a CPU y dispositivos móviles.
- No se documentan capacidades de traducción, diarización, puntuación, tool calling ni razonamiento multi-paso.

## Casos de uso

- Teclado de voz offline en dispositivos móviles: el modelo está pensado explícitamente para WM Keyboard con Sherpa Offline, de modo que permite dictado en suajili sin conexión y con un consumo de memoria reducido gracias a la cuantización int8.
- Transcripción en tiempo real de reuniones o llamadas en suajili: el modo streaming con chunks de 320 ms facilita la generación de subtítulos o actas conforme se habla, sin esperar al final del audio.
- Asistentes de voz locales en entornos con conectividad limitada: al ejecutarse sobre sherpa-onnx en CPU, puede integrarse en dispositivos de bajo consumo (Raspberry Pi, móviles de gama media) para comandos de voz en suajili.
- Aplicaciones de atención al ciudadano en regiones de África Oriental: permite transcribir consultas o formularios hablados en suajili sin depender de servicios en la nube, lo que ayuda con la privacidad y la disponibilidad.
- Accesibilidad para personas con discapacidad motriz: dictado por voz en suajili en aplicaciones de escritura, aprovechando la integración con teclados personalizados.
- Pipelines de documentación o archivado de audio en suajili: transcripción por lotes de grabaciones (entrevistas, llamadas) usando el runtime sherpa-onnx en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,7 GB en disco con pesos int8, por lo que la huella en memoria debería ser del orden de cientos de MB, aunque no se confirma.
- GPU recomendadas: no se especifican; sherpa-onnx está orientado a inferencia en CPU, por lo que no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: no aplica de forma prioritaria; el runtime está diseñado para CPU y dispositivos móviles.
- Opciones de despliegue: sherpa-onnx (runtime nativo para el que está exportado el modelo); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este formato ASR.
- Latencia y throughput: no disponibles; el chunk de 320 ms sugiere latencia de streaming del orden de ese intervalo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este modelo con alternativas concretas (parámetros, contexto, rendimiento y licencia de los modelos comparables no están disponibles en la información proporcionada). Como referencia cualitativa, podría compararse con otros modelos ASR en suajili exportados a sherpa-onnx o con modelos multilingües como Whisper, pero no se aportan cifras que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| addis-scribe-swahili-streaming-sherpa-onnx | No disponible | Streaming, chunk 320 ms | No disponible | OpenMDW 1.1 | Hugging Face (0 descargas) |
| Alternativas ASR en suajili | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Información pública muy limitada: no se detallan parámetros, arquitectura exacta ni idiomas oficiales, lo que dificulta evaluar su idoneidad en producción.
- Especialización en suajili: el nombre indica un único idioma; no se documenta soporte multilingüe.
- Riesgo de alucinación en ASR: como todo modelo de reconocimiento de voz, puede producir transcripciones incorrectas en audio ruidoso o con acentos no vistos en entrenamiento; no se aportan métricas (WER) para acotar este riesgo.
- Licencia OpenMDW 1.1: es necesario revisar el archivo LICENSE del repositorio para confirmar las condiciones de uso comercial, ya que la etiqueta "other" en Hugging Face no detalla restricciones.
- Dependencia del runtime sherpa-onnx: el modelo está exportado específicamente para este runtime, por lo que no es directamente usable en frameworks como PyTorch o vLLM sin conversión adicional.
- Estado del repositorio: sin descargas ni interacciones registradas, lo que sugiere que no ha sido validado por la comunidad.
- No se documentan mecanismos de puntuación, diarización ni detección de fin de turno, relevantes en aplicaciones de transcripción de conversaciones.

## Enlaces

- Hugging Face: https://huggingface.co/wasi-master/addis-scribe-swahili-streaming-sherpa-onnx
- Modelo base: https://huggingface.co/addisai/addis-scribe-swahili-streaming
- Repositorio sherpa-onnx (runtime): no disponible en la información proporcionada
