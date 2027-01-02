# Saystroke/whisper-base.en-gguf

## Resumen

Whisper Base English (GGUF) es una redistribución en formato GGUF del modelo openai/whisper-base.en, preparada por Saystroke para su uso con el runtime transcribe.cpp dentro de su aplicación de transcripción local. Se trata de un modelo de reconocimiento automático del habla (ASR) especializado exclusivamente en inglés, con 72,6 millones de parámetros y pensado para transcribir grabaciones una vez finalizadas, ejecutando la inferencia en el propio ordenador del usuario.

El modelo resuelve la transcripción de audio en inglés con una huella de disco muy reducida (84,9 MB en cuantización Q8_0) y generación de marcas de tiempo. Es relevante ahora porque permite integrar ASR local sin depender de servicios en la nube, en un formato (GGUF) consumible por runtimes ligeros como transcribe.cpp. La información disponible no detalla la arquitectura interna más allá de ser una cuantización del modelo base de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: openai/whisper-base.en) |
| Parametros totales | 72.609.888 (73M segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; únicamente indica que es una conversión a GGUF de openai/whisper-base.en realizada por Handy y redistribuida sin cambios por Saystroke. El modelo base pertenece a la familia Whisper de OpenAI, orientada a reconocimiento automático del habla, pero en la información proporcionada no se detallan capas, mecanismos de atención ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO, etc.).

Tampoco se documentan innovaciones técnicas específicas de esta versión. El único dato técnico destacable es la cuantización Q8_0, que reduce el tamaño en disco a 84,9 MB y está pensada para ejecutarse mediante el runtime transcribe.cpp con generación de marcas de tiempo.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés.
- Transcripción de audio tras la grabación ("transcription after recording").
- Generación de marcas de tiempo.
- Inferencia local en el equipo del usuario mediante transcribe.cpp.
- Integración dentro de la aplicación Saystroke (flujo Models > Download > Use).
- No se documentan capacidades de traducción, tool calling, agentes, visión ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones en inglés: el modelo convierte grabaciones de voz en texto con marcas de tiempo, ejecutándose en local sin enviar audio a servicios externos.
- Notas de voz personales: integrar el GGUF en una app de escritorio que transcriba dictados en inglés al finalizar la grabación, aprovechando el tamaño reducido (84,9 MB).
- Subtitulado básico de vídeos en inglés: las marcas de tiempo permiten alinear el texto transcripto con la línea temporal del audio.
- Procesamiento por lotes de archivos de audio: usar transcribe.cpp para transcribir colecciones de grabaciones en inglés en un servidor o estación de trabajo sin dependencia de APIs.
- Prototipado de pipelines ASR: servir como modelo de referencia ligero para validar flujos de transcripción antes de escalar a modelos mayores.
- Herramientas de accesibilidad offline: transcribir audio en inglés en entornos sin conexión o con requisitos de privacidad estrictos, dado que todo el procesamiento es local.

## Benchmarks y rendimiento

La model card incluye una medición de calidad procedente de la conversión upstream de Handy, no reproducida independientemente por Saystroke:

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 4,16% |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo pesa 84,9 MB en disco (Q8_0) y la model card indica que hay que reservar memoria adicional para el motor y los búferes de audio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por su tamaño reducido es plausible su ejecución en equipos modestos, pero no se confirma en la información.
- Opciones de despliegue: transcribe.cpp como runtime documentado; integración en la aplicación Saystroke. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Saystroke/whisper-base.en-gguf | 73M | no disponible | WER 4,16% en LibriSpeech test-clean (dato upstream) | apache-2.0 | GGUF (Q8_0) |
| openai/whisper-base.en | 73M | no disponible | no disponible en la informacion | apache-2.0 | pesos originales |
| handy-computer/whisper-base.en-gguf | 73M | no disponible | WER 4,16% en LibriSpeech test-clean (origen de la medicion) | no disponible en la informacion | GGUF |

La comparativa se limita a variantes de la misma familia y conversión; no hay datos en la información proporcionada sobre otros modelos ASR alternativos.

## Limitaciones y advertencias

- Solo soporta inglés; no está pensado para otros idiomas.
- Es una redistribución sin cambios de la conversión GGUF de Handy: cualquier limitación del modelo base openai/whisper-base.en aplica igualmente.
- Las métricas de calidad (WER 4,16%) no han sido reproducidas de forma independiente por Saystroke.
- Riesgo de alucinación en transcripciones de audio ambiguo o con ruido: no se documenta en la información, pero los sistemas ASR pueden generar texto no presente en el audio.
- Sesgos conocidos: no disponible.
- La licencia del modelo (apache-2.0) es independiente de la licencia MIT de la aplicación Saystroke; hay que respetar la licencia del modelo en usos derivados.
- La longitud de contexto y los límites de duración de audio no están documentados en la información disponible.
- Requiere memoria adicional más allá del tamaño en disco para el motor y los búferes de audio.

## Enlaces

- Hugging Face: https://huggingface.co/Saystroke/whisper-base.en-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/whisper-base.en-gguf/resolve/main/whisper-base.en-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/whisper-base.en-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/whisper-base.en-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/openai/whisper-base.en
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Conversión GGUF original de Handy: https://huggingface.co/handy-computer/whisper-base.en-gguf/blob/cf0804db15fb341d00c9274b90da9cbb4fe2e5c6/README.md
