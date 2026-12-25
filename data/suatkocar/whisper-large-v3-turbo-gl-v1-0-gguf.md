# suatkocar/whisper-large-v3-turbo-gl-v1.0-GGUF

## Resumen

Este repositorio distribuye una conversión a GGUF del modelo `proxectonos/whisper-large-v3-turbo-gl-v1.0`, un Whisper large-v3-turbo afinado para transcripción de gallego por el Proxecto Nós de la Universidade de Santiago de Compostela. El autor de la conversión es suatkocar, que publica el archivo empaquetado en un único `.gguf` de 486 MB para su uso con la librería transcribe.cpp (versión 0.6.0), pensada para ejecutarse en local, incluso en un Mac y sin conexión a internet.

La relevancia radica en que permite desplegar un sistema de ASR (reconocimiento automático del habla) específico para gallego en entornos sin GPU y sin dependencias pesadas, reduciendo el peso del modelo original de 808,9 millones de parámetros mediante cuantización a 4 bits de las matrices grandes (Q4_K). No se ha realizado ningún entrenamiento adicional: es una cuantización pura del checkpoint en safetensors del modelo base.

El pipeline declarado es `automatic-speech-recognition`, el idioma soportado es exclusivamente gallego (`gl`) y la licencia es Apache 2.0. El repo ocupa aproximadamente 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) |
| Parametros totales | 808.904.208 (metadatos del Hub para los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper; no detallada en la información) |
| Tipos de cuantizacion | Q4_K (único archivo publicado, 486 MB) |
| Idiomas soportados | Gallego (`gl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo) |

## Arquitectura y entrenamiento

El modelo base es `proxectonos/whisper-large-v3-turbo-gl-v1.0`, derivado de Whisper large-v3-turbo de OpenAI (licencia MIT) y afinado por el Proxecto Nós (Universidade de Santiago de Compostela) para transcripción de gallego. La arquitectura corresponde a la de Whisper large-v3-turbo, un transformer encoder-decoder de 808.904.208 parámetros según los metadatos del Hub.

La conversión realizada por suatkocar toma los pesos de `model.safetensors` (commit `9395c7fc` del modelo base) y los escribe en formato GGUF, redondeando las matrices grandes a 4 bits. El autor indica explícitamente que no se ha entrenado nada adicional ("Nothing was trained further"). El programa de conversión está publicado en el repositorio Talkzz-models del autor. No se dispone en la información proporcionada de detalles sobre el conjunto de datos de afinado, número de tokens, ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en gallego.
- Generación de transcripciones a partir de audio en formato WAV, 16 kHz, mono, según las instrucciones de uso.
- Ejecución local sin conexión a internet.
- Uso mediante línea de comandos con `transcribe-cli`.
- No se documentan en la información disponible capacidades adicionales como traducción, identificación de idioma, punctuación, marcas de tiempo, ni tool calling.

## Casos de uso

- Dictado en escritorio: la integración en Talkzz (aplicación de dictado) muestra el uso previsto; el modelo convierte voz en texto gallego en local en un Mac sin conexión.
- Transcripción de reuniones y entrevistas en gallego: al ejecutarse sin GPU y con un archivo de 486 MB, se puede procesar audio grabado en entornos administrativos o educativos gallegos sin enviar datos a servicios en la nube.
- Subtitulado de contenido en gallego: generación de transcripciones de vídeos o pódcast para su posterior edición y publicación.
- Accesibilidad y documentación institucional: transcripción de sesiones plenarias, clases o actos públicos en gallego para archivo y búsqueda.
- Procesamiento por lotes en servidores modestos: el tamaño reducido del GGUF (486 MB) permite procesar colas de audio en máquinas sin GPU dedicada.
- Aplicaciones de línea de comandos y scripts: el uso documentado con `transcribe-cli` facilita integrar la transcripción en pipelines de automatización sobre ficheros WAV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor remite a la página del modelo original (`proxectonos/whisper-large-v3-turbo-gl-v1.0`) para conocer su calidad, y no se incluyen métricas de WER ni comparativas en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo cuantizado ocupa 486 MB, por lo que el consumo de memoria es reducido y compatible con CPU.
- GPU recomendadas: no disponible; la model card destaca su ejecución en un Mac sin conexión.
- Cabe en GPU de consumo: previsiblemente sí dado el tamaño del archivo Q4_K (486 MB), aunque no se documentan pruebas concretas en la información disponible.
- Opciones de despliegue: transcribe.cpp 0.6.0 (librería indicada por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este GGUF (Q4_K) | 808,9 M | No disponible | No disponible | Apache 2.0 | GGUF, transcribe.cpp |
| proxectonos/whisper-large-v3-turbo-gl-v1.0 | 808,9 M | No disponible | No disponible | Apache 2.0 | safetensors (modelo base) |
| Whisper large-v3-turbo (OpenAI) | ~809 M | 30 s de audio (Whisper) | No disponible | MIT | Múltiples formatos |

No se dispone de datos de rendimiento ni de contexto detallado en la información proporcionada para realizar una comparativa numérica.

## Limitaciones y advertencias

- El idioma soportado es únicamente gallego; no se documenta multilingüismo en esta variante.
- La cuantización a 4 bits puede introducir degradación de precisión frente al modelo en safetensors; no se ofrecen métricas comparativas.
- El tamaño del repo (0,5 GB) y la licencia permiten uso comercial bajo Apache 2.0, pero el autor pide mantener las atribuciones (Proxecto Nós, OpenAI y suatkocar).
- Riesgo de alucinaciones propias de los modelos Whisper en audio ruidoso o silencios; no se documenta mitigación.
- Para incidencias del archivo GGUF, el autor remite a su repositorio de issues; las preguntas sobre el modelo base corresponden a su creador.
- No se especifica el soporte de punctuación, mayúsculas, marcas de tiempo ni longitudes de audio superiores a las del fragmento estándar de Whisper.

## Enlaces

- Repositorio GGUF: https://huggingface.co/suatkocar/whisper-large-v3-turbo-gl-v1.0-GGUF
- Modelo base: https://huggingface.co/proxectonos/whisper-large-v3-turbo-gl-v1.0
- Proxecto Nós (Universidade de Santiago de Compostela): https://huggingface.co/proxectonos
- Aplicación Talkzz: https://talkzz.app
- Scripts de conversión: https://github.com/suatkocar/Talkzz-models/tree/main/make
- Issues del archivo GGUF: https://github.com/suatkocar/Talkzz-models/issues
- Librería transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
