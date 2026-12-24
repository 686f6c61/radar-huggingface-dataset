# qualcomm/Pyannote-Speaker-Diarization

## Resumen
Pyannote-Speaker-Diarization (empaquetado por Qualcomm) es una exportación optimizada para dispositivos Qualcomm de un sistema de diarización de hablantes: detecta qué persona habla en cada tramo de una grabación ("quién habla y cuándo") y asigna etiquetas de identidad a cada actividad de voz. Está orientado a pipelines de audio en movilidad y no a generación de texto.

Es relevante para desarrolladores que necesitan ejecutar diarización de forma local y con baja latencia en hardware heterogéneo: Snapdragon 8 Elite, series X, plataformas Dragonwing/Snapdragon para automoción y módulos IoT, con artefactos precompilados mediante Qualcomm AI Hub (QAIRT 2.51). La licencia es MIT y los artefactos están disponibles como pesos PyTorch/exportaciones para el runtime de Qualcomm.

El modelo no es un LLM: es un modelo de clasificación de audio secuencial que produce segmentos por hablante. Para uso en servidor sin aceleración Qualcomm, conviene recurrir a la implementación original de pyannote-audio en vez de las exportaciones de este repositorio.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentación de audio para diarización (modelo de pyannote-audio); detalles exactos de capas no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio por segmento; valor en segundos no disponible) |
| Tipos de cuantización | `mixed_with_float` (artefactos Qualcomm AI Hub); cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible; el modelo opera sobre audio y su salida es tiempo/hablante, no texto |
| Licencia | MIT |
| Formato de pesos | PyTorch (biblioteca `pytorch`); exportaciones Qualcomm VOICE_AI para chipsets concretos (ZIP por chipset y compilados QAIRT) |

## Arquitectura y entrenamiento
No hay información adicional en la model card sobre el número de capas, dimensión de embeddings, tipo de encoder (por ejemplo, SincNet o variantes de pyannote) ni detalles de datos de entrenamiento, tokens o dataset de audio. El modelo procede del proyecto `pyannote-audio` y en este repositorio se distribuyen artefactos ya exportados y compilados por Qualcomm para el ecosistema QAIRT (Qualcomm AI Runtime) y el runtime VOICE_AI.

La innovación práctica está en el pipeline de despliegue: exportación con Qualcomm AI Hub Models v0.70.0, compilación por chipset y precisión mixta (`mixed_with_float`), lo que permite ejecutar la inferencia en Hexagon NPU y DSP dentro de SoC Qualcomm. No se documentan técnicas de decodificación especulativa ni atención lineal en la información disponible.

## Capacidades
- Diarización de hablantes: identificación de "quién habla y cuándo" por tramos en grabaciones de audio.
- Detección de actividad de voz y segmentación temporal con atribución de identidad de hablante.
- Clasificación de audio (`pipeline_tag: audio-classification`).
- Adecuado para conversaciones multipartícipes: reuniones, entrevistas, paneles y llamadas.
- No incluye generación de texto, transcripción ASR, tool calling, agentes, razonamiento multi-paso ni visión.
- Ejecución en dispositivos Qualcomm mediante exportaciones VOICE_AI; soporte `android` en las etiquetas del repositorio.
- Capacidades multilingües sobre contenido de audio no documentadas; la salida es independiente del idioma del texto.

## Casos de uso
- Reuniones corporativas en dispositivos: grabar y atribuir turnos de intervención en un smartphone o PC Snapdragon, usando los artefactos VOICE_AI para procesar en local sin enviar audio a la nube.
- Anonimización de entrevistas: etiquetar quién habla para luego silenciar, sustituir o separar voces antes de publicar material periodístico o clínico.
- Transcripción diarizada en pipelines ASR: emitir segmentos por hablante y combinarlos con un modelo de reconocimiento de voz para obtener transcriptos del estilo "Hablante 1: ...".
- Automoción: en plataformas SA8295P, SA8775P o SA7255P, segmentar audio de cabina para control por voz, detectar quién realiza una petición y mejorar sistemas de asistente multiusuario.
- Análisis de calidad en centros de contacto: medir tiempos de habla, interrupciones y distribución de turnos en llamadas grabadas, en servidores de borde con chipsets Dragonwing IQ-8275 o IQ-9075.
- Herramientas de accesibilidad en Android: resaltar el hablante activo en tiempo real durante una conversación para personas con discapacidad auditiva.
- Investigación en ciencias sociales y análisis de focus groups: generar anotaciones temporales reproducibles de hablantes sin subir audio confidencial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica que las métricas de rendimiento por dispositivo están disponibles en Qualcomm AI Hub (sección de performance summary), pero no se incluyen valores concretos (latencia, throughput, DER) en la información proporcionada.

## Requisitos de hardware
- VRAM o memoria de dispositivo: no disponible en la información proporcionada.
- GPU recomendadas: no está orientado a GPU CUDA; los artefactos distribuidos apuntan a chipsets Qualcomm Snapdragon 8 Elite Gen 5, 8 Elite, X2 Elite, X Elite, X Plus (8 núcleos), 8 Gen 1, Dragonwing IQ-8275, QCS8550 (proxy), SA8775P, IQ-9075, SA7255P, SA8295P, 8 Elite Extreme Gen 6 y 8 Elite Gen 6, además de Dragonwing IQ-8275.
- Cabe en consumer devices: sí, en smartphones y PC con Snapdragon compatibles con QAIRT 2.51; no hay artefactos GPU NVIDIA en este repositorio.
- Opciones de despliegue: Qualcomm AI Hub Models 0.70.0, Qualcomm AI Hub Workbench, runtime VOICE_AI y QAIRT 2.51. Para Linux/Windows con CUDA o CPU, usar la implementación original de pyannote-audio.
- Latencia y throughput: no disponibles en la información proporcionada (consultar la página del modelo en Qualcomm AI Hub).

## Comparativa con modelos similares
| Modelo | Tipo | Licencia | Contexto / ventana | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Pyannote-Speaker-Diarization (Qualcomm) | Diarización de audio, exportación Qualcomm | MIT | No disponible | No disponible en la ficha | Artefactos por chipset para QAIRT 2.51 |
| pyannote-audio original | Modelo de investigación | Licencia no disponible en la información | No disponible | No disponible | Repositorio GitHub y modelo base |
| Otros modelos de diarización de código abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables (por ejemplo, variantes de NeMo o modelos de segmentación de hablante de código abierto) en la información proporcionada, por lo que no se comparan resultados.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, no hace tool calling ni razonamiento; solo produce segmentos etiquetados por hablante.
- Riesgo de confusión con hablantes con timbres vocales similares y de deriva en grabaciones largas; al no haber métricas publicadas en la ficha, el error real no puede evaluarse.
- Contexto de ventana en segundos no publicado; grabaciones muy largas requieren procesamiento por tramos y unir etiquetas, con riesgo de inconsistencia entre segmentos.
- Sesgos y robustez ante ruido, reverberación, micrófonos lejanos o mezcla musical: no documentados.
- Licencia MIT permite uso comercial, pero las exportaciones dependen de QAIRT 2.51 y del runtime VOICE_AI; el uso en otros entornos exige reexportar con AI Hub Models.
- El repositorio no incluye los pesos originales del modelo de pyannote; para reentrenar o ajustar finamente hay que acudir a la fuente.
- No se documentan límites de número de hablantes simultáneos ni umbral recomendado para la agrupación de etiquetas.

## Enlaces
- Hugging Face: https://huggingface.co/qualcomm/Pyannote-Speaker-Diarization
- Implementación original de pyannote-audio: https://github.com/pyannote/pyannote-audio
- Qualcomm AI Hub Models (código del modelo): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/pyannote_speaker_diarization
- Qualcomm AI Hub: https://aihub.qualcomm.com/models/pyannote_speaker_diarization
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Documentación QAIRT: no disponible en la información proporcionada
