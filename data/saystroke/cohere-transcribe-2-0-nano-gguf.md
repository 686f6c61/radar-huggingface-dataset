# Saystroke/cohere-transcribe-2.0-nano-gguf

## Resumen

Saystroke/cohere-transcribe-2.0-nano-gguf es una redistribucion en formato GGUF del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario Saystroke para su uso con el runtime transcribe.cpp dentro de la aplicacion de transcripcion local Saystroke. El modelo base lo desarrolla CohereLabs (Cohere) y esta especializado en transcripcion de audio a texto en 14 idiomas, con deteccion automatica de idioma y marcas de tiempo.

El paquete contiene 456 millones de parametros cuantizados en Q8_0 (527,8 MB en disco) y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que permite ejecutar transcripcion multilingue de forma totalmente local en un equipo de escritorio, sin depender de APIs en la nube, con una huella de memoria reducida.

Segun la model card, la conversion GGUF procede de Handy (handy-computer/cohere-transcribe-2.0-nano-gguf) y Saystroke la redistribuye sin cambios; los datos tecnicos de arquitectura y entrenamiento del modelo original no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automatico del habla, base CohereLabs/cohere-transcribe-2.0-nano) |
| Parametros totales | 456.018.823 (456M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | 14: en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo cohere-transcribe-2.0-nano-Q8_0.gguf, 527,8 MB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de encoder/decoder, atencion, capas) ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Se conoce unicamente que el modelo original es CohereLabs/cohere-transcribe-2.0-nano, con 456M de parametros, orientado a automatic-speech-recognition, y que esta version es una cuantizacion Q8_0 en GGUF generada por Handy mediante un proceso de conversion no documentado en la model card.

Como innovaciones practicas, la model card destaca la deteccion automatica de idioma y la generacion de marcas de tiempo, asi como la ejecucion local mediante transcribe.cpp. El SHA-256 del archivo Q8_0 es 2afb16bce03e75f2c25aefc3dbc0eaba8734a98a6ddb3bba50147d6b6fcbcd89, lo que permite verificar la integridad de la descarga.

## Capacidades

- Transcripcion de audio a texto (speech-to-text) tras la grabacion, con inferencia local en el equipo del usuario.
- Deteccion automatica del idioma del audio.
- Generacion de marcas de tiempo en la transcripcion.
- Cobertura multilingue en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, chino, japones, coreano, vietnamita y arabe.
- Integracion con el runtime transcribe.cpp y la aplicacion Saystroke (flujo: Models, buscar Cohere Transcribe 2 Nano, Download, Use).
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling ni agentes.

## Casos de uso

- Subtitulado local de videos y podcasts: el modelo genera transcripciones con marcas de tiempo en 14 idiomas ejecutandose en el propio equipo, lo que permite construir subtitulos sin enviar audio a servicios externos.
- Actas de reuniones y notas de voz: transcribir grabaciones de reunion en espanol o ingles con deteccion automatica de idioma, procesando el audio en local para mantener la confidencialidad.
- Investigacion cualitativa: transcripcion masiva de entrevistas en varios idiomas (por ejemplo, FLEURS-like con WER de 3,31% en espanol y 4,05% en ingles) como paso previo al analisis de texto.
- Accesibilidad: generacion de transcripciones para contenido audiovisual en chino, japones, coreano, arabe o vietnamita, idiomas donde la cobertura de herramientas locales es menor; conviene revisar los WER mas altos (10,42% en arabe).
- Asistentes de voz offline: alimentar pipelines de comandos o busqueda sobre audio grabado en escritorio, gracias a la huella reducida (527,8 MB) y a la ejecucion con transcribe.cpp.
- Archivado de audio historico: transcripcion por lotes de grabaciones antiguas en varios idiomas con deteccion automatica de idioma, usando el SHA-256 para verificar la integridad del modelo en despliegues reproducibles.
- Prototipado rapido en aplicaciones de escritorio: integracion del GGUF Q8_0 en herramientas locales que necesitan transcripcion tras la grabacion sin GPU dedicada, con estimacion de memoria de aproximadamente 0,5 GB para los pesos mas buffers de audio y motor.

## Benchmarks y rendimiento

Los datos proceden de las mediciones upstream citadas en la model card (conversion de Handy); Saystroke indica que no las ha reproducido de forma independiente. Menor WER es mejor.

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,59% |
| FLEURS · en | 4,05% |
| FLEURS · fr | 4,86% |
| FLEURS · de | 4,40% |
| FLEURS · it | 2,25% |
| FLEURS · es | 3,31% |
| FLEURS · pt | 4,16% |
| FLEURS · el | 8,07% |
| FLEURS · nl | 5,38% |
| FLEURS · pl | 6,34% |
| FLEURS · vi | 6,71% |
| FLEURS · ar | 10,42% |

No se publican resultados de FLEURS para zh, ja y ko en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0,5 GB para el archivo Q8_0 de 527,8 MB, mas memoria adicional para el motor transcribe.cpp y los buffers de audio (la model card advierte de este margen extra).
- Cabe en cualquier GPU de consumo, e incluso en equipos sin GPU dedicada, al ser un modelo de 456M parametros en Q8_0.
- GPU recomendadas: no disponible (no se especifican requisitos de GPU concretos).
- Opciones de despliegue: transcribe.cpp como runtime indicado; la model card describe el uso dentro de la aplicacion Saystroke. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este paquete.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Saystroke/cohere-transcribe-2.0-nano-gguf | 456M | GGUF Q8_0 | 14 | Apache 2.0 | Redistribucion de la conversion de Handy para transcribe.cpp |
| handy-computer/cohere-transcribe-2.0-nano-gguf | 456M | GGUF | 14 | Apache 2.0 (modelo base) | Fuente directa de la conversion, sin cambios |
| CohereLabs/cohere-transcribe-2.0-nano | 456M | Pesos originales | 14 | Apache 2.0 | Modelo base upstream de CohereLabs |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | No se proporcionan alternativas en la informacion disponible |

## Limitaciones y advertencias

- El rendimiento en arabe (WER 10,42%), griego (8,07%) y vietnamita (6,71%) es notablemente peor que en ingles o italiano; conviene validar sobre el dominio real antes de produccion.
- No hay metricas publicadas para chino, japones ni coreano en la informacion disponible, pese a estar listados como idiomas soportados.
- Riesgo de alucinacion y errores propios de ASR en audio con ruido, acentos o habla solapada; los WER citados corresponden a conjuntos de evaluacion estandar, no a audio real de produccion.
- Los resultados de benchmarks son mediciones upstream no reproducidas independientemente por Saystroke.
- La model card no documenta sesgos conocidos ni limitaciones de contexto o duracion de audio.
- Licencia Apache 2.0 del modelo, separada de la licencia MIT de la aplicacion Saystroke; se debe consultar el archivo NOTICE para las atribuciones.
- El paquete solo ofrece cuantizacion Q8_0; no hay variantes Q4 u otras para reducir aun mas la memoria.
- Sin datos de arquitectura ni entrenamiento, no es posible evaluar el origen de los datos y sus posibles sesgos por idioma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/cohere-transcribe-2.0-nano-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/cohere-transcribe-2.0-nano-gguf/resolve/main/cohere-transcribe-2.0-nano-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/cohere-transcribe-2.0-nano-gguf/blob/main/LICENSE
- Credits/NOTICE: https://huggingface.co/Saystroke/cohere-transcribe-2.0-nano-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversion original de Handy: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
