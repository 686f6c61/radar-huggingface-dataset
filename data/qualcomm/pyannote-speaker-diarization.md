# qualcomm/Pyannote-Speaker-Diarization

## Resumen

Pyannote-Speaker-Diarization es un modelo de diarizacion de hablantes (identificacion de "quien habla y cuando" en una grabacion de audio) publicado por Qualcomm en Hugging Face como parte de su catalogo Qualcomm AI Hub Models. El modelo detecta la actividad de hablante por fotograma y codifica la identidad del hablante, lo que permite atribuir correctamente intervenciones en conversaciones con multiples participantes, como reuniones, entrevistas o llamadas.

Este repositorio no contiene los pesos originales en formato generico, sino artefactos pre-exportados y optimizados para ejecutarse en dispositivos con chipsets Qualcomm (Snapdragon y Dragonwing) mediante el runtime VOICE_AI y el SDK QAIRT. La implementacion de referencia procede del proyecto open source pyannote-audio, y la licencia declarada es MIT.

Su relevancia actual radica en que permite desplegar diarizacion de hablantes en el propio dispositivo (on-device) en moviles, PC con Snapdragon X y plataformas embebidas, sin depender de servicios en la nube, lo que resulta util para aplicaciones de transcripcion, actas automaticas y analisis de audio con requisitos de privacidad y latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de diarizacion basado en la implementacion de pyannote-audio; detalles de capas no especificados en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta con float (mixed_with_float) en los artefactos exportados para VOICE_AI |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Artefactos pre-exportados para Qualcomm AI Hub (runtime VOICE_AI, SDK QAIRT); el repositorio declara libreria pytorch |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo ni el proceso de entrenamiento. Se indica que el modelo se basa en la implementacion de Pyannote-Speaker-Diarization disponible en el repositorio pyannote-audio de GitHub, y que su funcion es detectar actividad de hablante por fotograma y codificar la identidad del hablante para permitir la atribucion multi-hablante.

El repositorio de Qualcomm contiene ficheros pre-exportados optimizados para distintos chipsets Qualcomm, generados con la libreria Qualcomm AI Hub Models y compilados, perfilados y evaluados mediante Qualcomm AI Hub Workbench. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni tecnicas de ajuste como RLHF o DPO, ya que el modelo no es un modelo de lenguaje.

## Capacidades

- Diarizacion de hablantes: identifica "quien habla y cuando" en grabaciones de audio.
- Deteccion de actividad de hablante por fotograma.
- Codificacion de identidad de hablante para atribucion en conversaciones multi-participante.
- Adecuado para audio de reuniones, entrevistas y conversaciones con multiples interlocutores.
- Ejecucion on-device en chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, X Plus 8-Core, Dragonwing IQ-8275, IQ-9075, QCS8550, SA8775P, SA7255P, SA8295P, entre otros).
- No se documentan capacidades de generacion de texto, vision, tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo de clasificacion de audio.

## Casos de uso

- Transcripcion de reuniones con atribucion de hablante: el modelo segmenta el audio y asigna cada intervencion a un hablante, lo que permite generar actas con nombres o etiquetas de participante en lugar de texto plano sin atribucion.
- Actas automaticas en aplicaciones de productividad: integrado en una app de notas de voz en movil o PC con Snapdragon, permite separar intervenciones en el propio dispositivo sin enviar audio a la nube, reduciendo latencia y cumpliendo requisitos de privacidad.
- Entrevistas y periodismo: permite identificar turnos de pregunta y respuesta en grabaciones de entrevistas, facilitando la edicion posterior y la generacion de transcripciones estructuradas.
- Analisis de llamadas de atencion al cliente: separa la voz del agente y la del cliente para medir tiempos de habla, solapamientos e interrupciones, metricas utiles en control de calidad.
- Sistemas de videoconferencia: permite resaltar visualmente al hablante activo o etiquetar subtitulos en tiempo real en dispositivos con chipsets Qualcomm.
- Investigacion en procesamiento de audio: sirve como componente de diarizacion en pipelines de analisis acustico, por ejemplo para estudiar dinamicas de conversacion o generar datasets etiquetados por hablante.
- Dispositivos embebidos y automocion: los artefactos para plataformas como SA8295P o Dragonwing IQ-9075 permiten incorporar diarizacion en sistemas de infoentretenimiento o dispositivos IoT con capacidad de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que Qualcomm AI Hub Workbench compila, perfila y evalua el modelo, y que hay detalles de rendimiento por dispositivo en la seccion "Performance Summary", pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamano del modelo ni el consumo de memoria).
- GPU recomendadas: no aplica en el sentido habitual; el modelo esta optimizado para chipsets Qualcomm con runtime VOICE_AI y SDK QAIRT.
- Cabe en consumer GPU: no se documenta soporte para GPU de consumo (NVIDIA/AMD); los artefactos publicados son para chipsets Qualcomm.
- Chipsets soportados segun los artefactos publicados: Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 3, Snapdragon 8 Gen 1, Dragonwing IQ-8275, QCS8550 (proxy), SA8775P, Dragonwing IQ-9075, SA7255P, SA8295P, Snapdragon 8 Elite Extreme Gen 6 y Snapdragon 8 Elite Gen 6.
- Opciones de despliegue: runtime VOICE_AI con SDK QAIRT (versiones 2.50 y 2.51 en los artefactos listados); exportacion personalizada mediante Qualcomm AI Hub Models (version v0.68.0 referenciada). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Pyannote-Speaker-Diarization (Qualcomm) | Diarizacion de hablantes optimizada para chipsets Qualcomm | MIT | Artefactos pre-exportados en Hugging Face para runtime VOICE_AI | Orientado a despliegue on-device en Snapdragon y Dragonwing |
| pyannote-audio (implementacion original) | Diarizacion de hablantes | No disponible en la informacion proporcionada | Repositorio GitHub pyannote/pyannote-audio | Implementacion de referencia en la que se basa el modelo de Qualcomm |
| Otras alternativas de diarizacion | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa se limita a la relacion con la implementacion original de pyannote-audio.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo.
- No se dispone de informacion sobre tasas de error de diarizacion (DER) ni sobre el riesgo de atribucion incorrecta de hablantes.
- No se especifican los idiomas soportados ni el rendimiento en audio no ingles.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones de los artefactos exportados y del SDK QAIRT de Qualcomm, que pueden tener terminos adicionales.
- Los artefactos publicados estan ligados a chipsets y versiones de SDK concretas (QAIRT 2.50 y 2.51); el despliegue en otros dispositivos requiere exportacion personalizada con Qualcomm AI Hub Models.
- El repositorio no contiene pesos en formato generico (safetensors, GGUF); para uso fuera de chipsets Qualcomm habria que acudir a la implementacion original de pyannote-audio.
- No se documenta el numero de hablantes maximo soportado ni la duracion maxima de audio procesable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/Pyannote-Speaker-Diarization
- Implementacion original de pyannote-audio: https://github.com/pyannote/pyannote-audio
- Libreria Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/pyannote_speaker_diarization
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm AI Hub: https://myaccount.qualcomm.com/signup
- Paper de referencia (arXiv:1911.01255): https://arxiv.org/abs/1911.01255
- Web de Qualcomm: https://www.qualcomm.com/
