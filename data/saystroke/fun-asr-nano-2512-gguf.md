# Saystroke/fun-asr-nano-2512-gguf

## Resumen

Fun-ASR Nano 2512 es un modelo de reconocimiento automático del habla (ASR) de 830 millones de parámetros, desarrollado originalmente por FunAudioLLM y redistribuido por Saystroke en formato GGUF cuantizado a Q8_0 para su uso con el runtime transcribe.cpp. Resuelve la transcripción de audio a texto en local, sin depender de servicios en la nube, con soporte para chino, inglés y japonés.

Esta ficha corresponde a la conversión de Saystroke, que no modifica los pesos respecto a la conversión previa de handy-computer del modelo base FunAudioLLM/Fun-ASR-Nano-2512. El repositorio ocupa aproximadamente 0,9 GB y está orientado a la aplicación Saystroke, que integra el modelo para transcribir grabaciones al finalizar la captura de audio.

Su relevancia actual radica en que ofrece un ASR especializado, pequeño (830M) y ejecutable en CPU o GPU de consumo mediante GGUF, con una tasa de error de palabra del 1,79 % en LibriSpeech test-clean según mediciones upstream no reproducidas de forma independiente por Saystroke.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; arquitectura concreta no detallada en la información disponible) |
| Parametros totales | 829.791.840 (aprox. 830M) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | chino (zh), ingles (en), japones (ja) |
| Licencia | model-specific (licencia propia del modelo, enlazada en el repo; no es la MIT de la app Saystroke) |
| Formato de pesos | GGUF (archivo Fun-ASR-Nano-2512-Q8_0.gguf, 891,3 MB) |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna del modelo (tipo de encoder/decoder, mecanismo de atención ni composición del dataset de entrenamiento). La model card solo identifica el modelo como un sistema de reconocimiento automático del habla con 830M de parámetros, orientado a la tarea `automatic-speech-recognition` y derivado de FunAudioLLM/Fun-ASR-Nano-2512.

Tampoco se documentan en la información proporcionada detalles sobre el número de tokens o horas de audio de entrenamiento, el uso de RLHF o DPO, ni innovaciones técnicas específicas. La conversión a GGUF Q8_0 procede de handy-computer y Saystroke la redistribuye sin cambios; el runtime de inferencia es transcribe.cpp.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en chino, inglés y japonés.
- Ejecución local en el equipo del usuario mediante transcribe.cpp, sin envío de audio a servidores externos.
- Flujo de transcripción tras la grabación: en la app Saystroke, al detener la grabación se genera la transcripción.
- Integración con la aplicación Saystroke (descarga del modelo desde la sección Models).
- No se documentan capacidades de traducción, diarización de hablantes, timestamps, tool calling, agentes ni otras tareas multimodales.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo convierte grabaciones en texto sin salir del equipo, adecuado para entornos con requisitos de privacidad.
- Subtitulado de contenido en inglés, chino o japonés: al soportar los tres idiomas, sirve para generar transcripciones base de vídeos o podcasts antes de su revisión humana.
- Aplicaciones de productividad personal: integración en la app Saystroke para dictado y captura de notas al finalizar cada grabación.
- Procesamiento por lotes de archivos de audio en servidores sin GPU dedicada: al ser un GGUF Q8_0 de menos de 1 GB, puede ejecutarse en CPU con transcribe.cpp.
- Investigación en ASR de bajo coste: punto de partida cuantizado y ligero para experimentos de transcripción multilingüe (zh/en/ja) en equipos modestos.
- Componente de pipelines de accesibilidad: generación de texto a partir de audio para personas con dificultades auditivas, con despliegue local y sin coste por petición.

## Benchmarks y rendimiento

Los únicos datos disponibles son mediciones upstream citadas por Saystroke, que indica que no las ha reproducido de forma independiente:

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,79 % |

No se han publicado en la información disponible resultados adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q8_0 ocupa 891,3 MB en disco y la model card advierte de que hay que reservar memoria adicional para el motor y los búferes de audio.
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: por el tamaño del archivo (menos de 1 GB), es plausible su ejecución en GPU de consumo, pero no se especifica ningún modelo concreto.
- Opciones de despliegue: transcribe.cpp (runtime indicado) y la aplicación Saystroke; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada; no disponible.

## Limitaciones y advertencias

- Solo cubre tres idiomas (zh, en, ja); el rendimiento fuera de ellos no está documentado.
- La tasa de error de 1,79 % en LibriSpeech test-clean corresponde a mediciones upstream y no ha sido reproducida por Saystroke; el WER real puede variar según el conjunto de prueba y el idioma.
- La licencia es "model-specific" y distinta de la licencia MIT de la aplicación Saystroke; es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- No se documenta la arquitectura, el contexto ni el proceso de entrenamiento, lo que dificulta evaluar su robustez en audio ruidoso, con acentos o con solapamiento de hablantes.
- El modelo está orientado a la transcripción tras la grabación en Saystroke; el soporte de streaming no está documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Saystroke/fun-asr-nano-2512-gguf
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Conversión GGUF de handy-computer: https://huggingface.co/handy-computer/Fun-ASR-Nano-2512-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/fun-asr-nano-2512-gguf/resolve/main/Fun-ASR-Nano-2512-Q8_0.gguf
- Licencia: https://huggingface.co/Saystroke/fun-asr-nano-2512-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/fun-asr-nano-2512-gguf/blob/main/NOTICE
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
