# Saystroke/moss-transcribe-diarize-gguf

## Resumen

MOSS Transcribe Diarize es un modelo de reconocimiento automático del habla (ASR) con diarización de hablantes, desarrollado por OpenMOSS-Team. Una model card redistribuida por Saystroke indica 909M de parámetros y soporte para inglés y chino, con marcas de tiempo y separación de interlocutores. La publicación de Saystroke es una conversión a GGUF Q8_0 del modelo original, pensada para ejecución local mediante transcribe.cpp. El problema que resuelve es transcribir audio y atribuir cada segmento a un hablante, una tarea habitual en reuniones, entrevistas y llamadas. Es relevante porque permite ejecutar un sistema ASR con diarización en un equipo local con un archivo de 986,9 MB y licencia Apache 2.0. La información disponible no detalla arquitectura, contexto ni proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 909M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 en GGUF |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tarea | Reconocimiento automatico del habla con diarizacion |
| Modelo base | OpenMOSS-Team/MOSS-Transcribe-Diarize |
| Motor de ejecucion | transcribe.cpp |
| Tamano del archivo | 986,9 MB |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna del modelo, los datos de entrenamiento ni si se aplicaron técnicas como RLHF o DPO. Los metadatos del Hub indican 908.529.760 parámetros y una relación de cuantización respecto a OpenMOSS-Team/MOSS-Transcribe-Diarize.

La versión de Saystroke redistribuye sin cambios la conversión a GGUF Q8_0 de Handy. El modelo incorpora marcas de tiempo y diarización de hablantes, y se ejecuta con transcribe.cpp. La model card no documenta el corpus de audio utilizado, el esquema de entrenamiento ni innovaciones técnicas.

## Capacidades

- Reconocimiento automático del habla en inglés y chino.
- Diarización de hablantes: atribuye segmentos de audio a distintos interlocutores.
- Generación de marcas de tiempo.
- Procesamiento de grabaciones para obtener una transcripción posterior a la grabación.
- Ejecución local mediante transcribe.cpp.
- No se documentan capacidad multilingüe fuera de inglés y chino, tool calling, razonamiento o visión.

## Casos de uso

- Transcripción de reuniones: a partir de una grabación en inglés o chino, el modelo genera texto con marcas de tiempo y separa las intervenciones de cada participante.
- Entrevistas y actas: permite obtener una transcripción local con identificación de interlocutores sin enviar el audio a un servicio externo.
- Atención al cliente grabada: diariza llamadas o conversaciones para distinguir agente y cliente y localizar fragmentos por marca de tiempo.
- Análisis de audio en local: el formato GGUF Q8_0 de 986,9 MB puede integrarse en un flujo de escritorio mediante transcribe.cpp.
- Documentación de sesiones de investigación: transcribe entrevistas en inglés o chino y facilita la revisión por hablante.
- Prototipado de sistemas ASR: sirve como base cuantizada para probar pipelines de transcripción y diarización antes de desplegar el modelo original.

## Benchmarks y rendimiento

La model card cita una medición de error de palabra para esta cuantización. Según indica, Saystroke no ha reproducido de forma independiente los resultados.

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,93% |

No se facilitan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- El archivo GGUF Q8_0 ocupa 986,9 MB en disco; hay que reservar memoria adicional para el motor transcribe.cpp y los búferes de audio.
- El tamaño del modelo, cercano a 1 GB, permite contemplar inferencia en CPU o GPU, pero la información disponible no indica requisitos concretos de VRAM.
- No se especifican GPU recomendadas ni compatibilidad con modelos consumer concretos.
- Opción de despliegue documentada: Saystroke con transcribe.cpp.
- No se proporcionan latencia ni throughput estimados.

## Comparativa con modelos similares

No se dispone de información suficiente sobre alternativas comparables en la documentación facilitada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MOSS Transcribe Diarize GGUF (Saystroke) | 909M | no disponible | Apache 2.0 | GGUF Q8_0, transcribe.cpp |
| OpenMOSS-Team/MOSS-Transcribe-Diarize | no disponible | no disponible | no disponible | Modelo base citado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se documentan inglés y chino; no consta soporte para castellano ni otros idiomas.
- No se dispone de información sobre sesgos del corpus de entrenamiento.
- Los modelos ASR pueden producir transcripciones erróneas o alucinaciones, especialmente con ruido, acentos no representados o audio de baja calidad; no se documenta una evaluación específica de ese riesgo.
- La puntuación de 1,93% en LibriSpeech test-clean figura como medición citada de la cuantización y no ha sido reproducida independientemente por Saystroke.
- La licencia Apache 2.0 se indica en los metadatos y en la model card; la aplicación Saystroke tiene una licencia MIT separada.
- La versión es una redistribución sin cambios de la conversión GGUF de Handy.
- No se documentan requisitos de contexto, limitaciones de duración de audio ni condiciones de producción más allá de la memoria adicional del motor y los búferes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/moss-transcribe-diarize-gguf
- Descarga GGUF: https://huggingface.co/Saystroke/moss-transcribe-diarize-gguf/resolve/main/MOSS-Transcribe-Diarize-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/moss-transcribe-diarize-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moss-transcribe-diarize-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Conversión GGUF de Handy: https://huggingface.co/handy-computer/moss-transcribe-diarize-gguf/blob/6fdfa33aed776bbb0ac11a1a9835634fe6d75dd7/README.md
