# Saystroke/diar_streaming_sortformer_4spk-v2.1-gguf

## Resumen

Streaming Sortformer 4-Speaker v2.1 es un modelo de diarización de hablantes (speaker diarization) desarrollado originalmente por NVIDIA, redistribuido en formato GGUF por el usuario Saystroke para su uso en pipelines de audio compatibles con transcribe.cpp. Su tarea es determinar en tiempo real que hablante esta hablando en cada momento de una grabacion, con soporte para hasta cuatro hablantes simultaneos en modo streaming.

El modelo original pesa aproximadamente 117,7 millones de parametros y esta orientado a la clasificacion de audio, concretamente a la segmentacion temporal de turnos de palabra. La version publicada aqui es una conversion a cuantizacion Q8_0 que ocupa aproximadamente 139,3 MB, distribuida sin modificaciones respecto a la conversion previa de Handy.

Es relevante ahora porque permite integrar diarizacion de hablantes en aplicaciones locales de transcripcion y analisis de reuniones sin depender de servicios en la nube, siempre que se use un runtime que soporte esta arquitectura como transcribe.cpp. No obstante, la ficha del repositorio en Hugging Face no incluye documentacion tecnica detallada, benchmarks ni informacion sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificacion de audio para diarizacion en streaming, basado en el modelo original de NVIDIA) |
| Parametros totales | 117.711.368 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna en la model card facilitada. El modelo base es `nvidia/diar_streaming_sortformer_4spk-v2.1`, un modelo de NVIDIA orientado a diarizacion en streaming con capacidad para hasta cuatro hablantes. La version publicada en este repositorio es una conversion a GGUF cuantizada en Q8_0, realizada por Handy y redistribuida sin cambios por Saystroke. No hay datos disponibles sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal respecto a la version original es el empaquetado en GGUF, que permite ejecutar la inferencia en runtimes ligeros de C/C++ como transcribe.cpp, facilitando el despliegue local en dispositivos con recursos limitados. El archivo Q8_0 ocupa 139,3 MB y tiene hash SHA-256 `a5dacdc650790266c7a362e54e6bf51952015487edaa606c4e11632bc32442a9`.

## Capacidades

- Diarizacion de hablantes en streaming: identifica cuando habla cada uno de hasta cuatro hablantes en una grabacion en tiempo real.
- Clasificacion de audio orientada a segmentacion temporal de turnos de palabra.
- Integracion en pipelines de transcripcion que necesiten separar intervenciones por hablante.
- No es un modelo de reconocimiento de voz: la model card indica explicitamente que para dictado o transcripcion debe usarse un modelo de speech recognition aparte.
- Soporte multilingue: no disponible (no se especifican idiomas; la diarizacion es independiente del idioma en principio, pero no hay confirmacion en la documentacion).
- Tool calling, agentes, vision, audio generativo: no disponibles.

## Casos de uso

- Transcripcion de reuniones con multiples participantes: el modelo asigna cada segmento de audio al hablante correspondiente, permitiendo generar actas con intervenciones etiquetadas por persona. Es adecuado porque procesa audio en streaming y soporta hasta cuatro voces simultaneas.
- Analisis de llamadas de atencion al cliente: permite medir tiempos de habla de agente y cliente, detectar solapamientos e interrupciones y calcular metricas de calidad por turno.
- Subtitulado o indexacion de contenido audiovisual: en podcasts, entrevistas o videos con varios invitados, identifica quien habla en cada franja temporal para enriquecer los subtitulos o el indice de capitulos.
- Sistemas de toma de notas medicas o legales: en grabaciones de consultas o vistas con varios intervinientes, separa las voces para poder asociar cada transcripcion a la persona correcta.
- Investigacion en ciencias sociales y analisis de entrevistas: permite cuantificar tiempos de participacion, turnos de palabra y patrones de interaccion entre entrevistador y entrevistados sin subir audio a la nube.
- Integracion en aplicaciones de dictado o grabacion local: combinado con un modelo ASR, permite construir un pipeline de transcripcion etiquetada por hablante que se ejecuta integramente en local usando transcribe.cpp u otro runtime compatible con GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de DER (diarization error rate), recomendando remitirse a la documentacion de la conversion original de Handy para detalles de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud, pero el archivo Q8_0 ocupa 139,3 MB, por lo que el consumo de memoria es muy reducido y cabe practicamente en cualquier GPU o incluso en CPU.
- GPU recomendadas: cualquier GPU moderna con unos pocos cientos de MB libres de VRAM es suficiente; no requiere GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, practicamente cualquier tarjeta consumer (GTX, RTX, incluso integradas) puede ejecutarlo.
- Opciones de despliegue: transcribe.cpp es el runtime mencionado en la model card; otros runtimes compatibles con la arquitectura del modelo original podrian funcionar, aunque no se documentan en el repositorio. No se mencionan vLLM, llama.cpp ni Ollama, que estan orientados a modelos de lenguaje, no a diarizacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Saystroke/diar_streaming_sortformer_4spk-v2.1-gguf | 117,7 M | no disponible | nvidia-open-model-license | GGUF, Hub |
| nvidia/diar_streaming_sortformer_4spk-v2.1 | 117,7 M (aprox.) | no disponible | nvidia-open-model-license | Pesos originales, Hub |
| handy-computer/diar_streaming_sortformer_4spk-v2.1-gguf | 117,7 M (aprox.) | no disponible | nvidia-open-model-license | GGUF, Hub |

No se dispone de datos publicados de rendimiento ni de modelos comparables alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la documentacion; al ser un modelo de NVIDIA orientado a diarizacion, podria presentar diferencias de precision segun acento, genero o calidad del audio, pero no se documenta.
- Riesgo de alucinacion: no aplica en sentido estricto al tratarse de un modelo de clasificacion de audio, aunque si puede producir asignaciones erroneas de hablante en audios con solapamiento o ruido.
- Limitaciones de contexto o idioma: el modelo esta disenado para un maximo de cuatro hablantes simultaneos; no se documentan idiomas soportados.
- Restricciones de licencia: la licencia es nvidia-open-model-license, etiquetada como `other` en el Hub; es necesario revisar los terminos y la atribucion (archivo NOTICE) antes de usar el modelo en produccion o en aplicaciones comerciales.
- Caveat importante: este repositorio es una redistribucion sin cambios de la conversion de Handy; la responsabilidad y el soporte dependen del proyecto original. Ademas, este modelo no transcribe voz: debe combinarse con un modelo ASR para obtener texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/diar_streaming_sortformer_4spk-v2.1-gguf
- Descarga del GGUF: https://huggingface.co/Saystroke/diar_streaming_sortformer_4spk-v2.1-gguf/resolve/main/diar_streaming_sortformer_4spk-v2.1-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/diar_streaming_sortformer_4spk-v2.1-gguf/blob/main/LICENSE
- Atribucion: https://huggingface.co/Saystroke/diar_streaming_sortformer_4spk-v2.1-gguf/blob/main/NOTICE
- Modelo original de NVIDIA: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- Conversion original de Handy: https://huggingface.co/handy-computer/diar_streaming_sortformer_4spk-v2.1-gguf/tree/ae4afbb5c3d33b71cf2dbf600022b655ee706dd0
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Perfil de Saystroke: https://huggingface.co/Saystroke
- Modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
