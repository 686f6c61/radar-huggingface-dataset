# Saystroke/moonshine-base-uk-gguf

## Resumen
Moonshine Base Ukrainian es un modelo de reconocimiento automático del habla (ASR) de 62 millones de parámetros desarrollado originalmente por Moonshine AI (UsefulSensors) para transcribir audio en ucraniano. Esta ficha corresponde a la conversión a GGUF en cuantización Q8_0 distribuida por Saystroke para su uso con el motor transcribe.cpp, pensada para transcripción local tras la grabación.

El modelo resuelve el problema de transcripción de voz en ucraniano en dispositivos con recursos limitados: con 77,5 MB en disco y 61,5 millones de pesos, puede ejecutarse en CPU sin GPU dedicada, lo que lo hace adecuado para aplicaciones de escritorio. Su relevancia radica en ser una alternativa ligera y de código abierto (bajo licencia comunitaria) frente a modelos ASR multilingües de mayor tamaño.

La información disponible no detalla la arquitectura interna ni la longitud de contexto del modelo; los datos proceden de los metadatos del Hub y de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de 62M parámetros; tipo transformer encoder-decoder no confirmado en la información) |
| Parametros totales | 61.513.920 (62M) |
| Parametros activos | no disponible (no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única versión publicada en este repo) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Moonshine Community License (licencia "other" en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No se han publicado en la información disponible detalles sobre la arquitectura interna, el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo es una cuantización Q8_0 del modelo base UsefulSensors/moonshine-base-uk, realizada por Handy y redistribuida sin cambios por Saystroke. El runtime previsto es transcribe.cpp, lo que confirma que el formato GGUF se usa para inferencia local de ASR.

La única innovación o característica técnica documentada es el proceso de cuantización a Q8_0, que reduce el tamaño en disco a 77,5 MB manteniendo un rendimiento medido de 14,38% de WER en FLEURS (ucraniano). La model card advierte que Saystroke no ha reproducido de forma independiente estas métricas.

## Capacidades
- Reconocimiento automático del habla (ASR) en ucraniano: transcripción de audio a texto.
- Ejecución local en CPU mediante transcribe.cpp (sin necesidad de GPU).
- Integración en la aplicación Saystroke para transcripción tras la grabación.
- Salida en texto plano; no se documentan otras capacidades.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidades multilingües más allá del ucraniano.
- No se documenta modo thinking, visión ni audio más allá de la transcripción de entrada.

## Casos de uso
- Transcripción local de notas de voz: el modelo convierte grabaciones en ucraniano a texto en el propio ordenador del usuario gracias a su tamaño de 77,5 MB y al runtime transcribe.cpp, sin enviar audio a la nube.
- Aplicaciones de escritorio para periodistas o investigadores: transcripción de entrevistas en ucraniano en equipos sin GPU, aprovechando la inferencia en CPU.
- Subtitulado de contenido en ucraniano: generación de transcripciones base para vídeos o podcasts que luego se revisan manualmente.
- Accesibilidad en herramientas ofimáticas: dictado por voz en ucraniano dentro de editores de texto o procesadores de documentos con integración vía transcribe.cpp.
- Sistemas de actas y reuniones: captura de reuniones en ucraniano para generar borradores deactas en entornos con hardware modesto.
- Prototipado de aplicaciones ASR: uso como modelo de referencia ligero para desarrolladores que quieran validar pipelines ASR en ucraniano antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Evaluación | Word error rate |
|---|---:|
| FLEURS · uk | 14,38% |

Estos valores proceden de las mediciones upstream citadas en la model card (conversión de Handy) y no han sido reproducidos de forma independiente por Saystroke. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no se requiere GPU; el modelo pesa 77,5 MB en disco (Q8_0) y la model card indica que hay que reservar memoria adicional para el motor y los búferes de audio.
- GPU recomendadas: no aplica; el modelo está orientado a ejecución en CPU con transcribe.cpp.
- Cabe en GPU consumer y en CPU: sí, por su tamaño de 62M parámetros.
- Opciones de despliegue: transcribe.cpp (runtime documentado); la información no detalla otros runtimes como llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (ASR en ucraniano de tamaño similar) con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias
- Licencia Moonshine Community License: el uso comercial está sujeto a requisitos de registro y elegibilidad; revisar antes de un despliegue comercial.
- El modelo está entrenado y documentado únicamente para ucraniano; no se garantiza rendimiento en otros idiomas.
- Riesgo de alucinación y errores de transcripción inherentes a ASR; el WER de referencia en FLEURS es 14,38%, con variación según calidad de audio y dominio.
- No se dispone de información sobre sesgos, datos de entrenamiento ni contexto máximo; cualquier evaluación de producción debe validarse con audio representativo del caso de uso.
- Las métricas de la model card no han sido reproducidas de forma independiente por el distribuidor (Saystroke).
- Solo se publica cuantización Q8_0; si se necesita mayor compresión (Q4, Q5) no está disponible en este repositorio.
- La model card advierte de que la licencia del modelo es independiente de la licencia MIT de la aplicación Saystroke.

## Enlaces
- Hugging Face: https://huggingface.co/Saystroke/moonshine-base-uk-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-uk
- Conversión de Handy: https://huggingface.co/handy-computer/moonshine-base-uk-gguf/blob/ab049e2593f5752db27e12d5d560a60082f1be8f/README.md
- Descarga GGUF: https://huggingface.co/Saystroke/moonshine-base-uk-gguf/resolve/main/moonshine-base-uk-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/moonshine-base-uk-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moonshine-base-uk-gguf/blob/main/NOTICE
- Catálogo de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
