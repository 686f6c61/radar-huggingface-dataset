# PatrykT/Nemotron-3-Diarization-GGUF-mirror

## Resumen

Nemotron-3-Diarization es un modelo de diarización de hablantes (identificación de quién habla en cada momento de un audio) desarrollado por NVIDIA. El repositorio aquí descrito, `PatrykT/Nemotron-3-Diarization-GGUF-mirror`, no es un modelo nuevo ni una modificación: es un espejo byte a byte del fichero GGUF en cuantización Q8_0 publicado por NVIDIA en `nvidia/Nemotron-3-Diarization`, subido por un tercero para que la aplicación Android Local Scribe pueda descargar su modelo opcional de etiquetado de hablantes.

El modelo base cuenta con aproximadamente 99,26 millones de parámetros (según los datos de safetensors del modelo original) y una licencia OpenMDW 1.1. Su tarea no es la generación de texto, sino el procesamiento de audio orientado a la segmentación y atribución de hablantes, con la etiqueta de pipeline `voice-activity-detection`. Es relevante para quien necesite ejecutar diarización en local, incluido en dispositivos móviles, sin depender de servicios en la nube.

Conviene subrayar que este repositorio es únicamente un espejo: no incluye el resto de formatos del modelo original (`.nemo`, safetensors), y su documentación, resultados de evaluación y limitaciones deben consultarse en la model card de NVIDIA. Todo el crédito y la responsabilidad sobre el modelo corresponden a NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio para diarización de hablantes; la model card del espejo no detalla la arquitectura interna) |
| Parametros totales | 99.260.363 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); el modelo original ofrece otros formatos (`.nemo`, safetensors) no incluidos en este espejo |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement, version 1.1 |
| Formato de pesos | GGUF (`Nemotron-3-Diarization.q8_0.gguf`, 107.012.128 bytes) |

## Arquitectura y entrenamiento

La información disponible en este repositorio no describe la arquitectura interna del modelo, los datos de entrenamiento, el número de tokens de audio utilizados ni si hubo etapas de ajuste fino supervisado o RLHF. La model card del espejo remite explícitamente a la documentación de NVIDIA en `nvidia/Nemotron-3-Diarization` para esos detalles, y advierte de que los enlaces relativos de la model card original apuntan a ficheros del repositorio fuente que este espejo no copia.

Lo único verificable técnicamente es que el fichero GGUF es una copia byte a byte del original en cuantización Q8_0: su SHA-256 (`08456d9e22cd9a323c0364d98375f3746d6e68507ebb705cd46438c534c7a3a1`) coincide con el identificador de objeto Git LFS del repositorio fuente en la revisión `f667ed73aee57d40cc39428eb768b4fd87a0a29e`, y los metadatos internos del GGUF no se han alterado. Con unos 99,26 millones de parámetros y un fichero de 107 MB, el modelo está claramente dimensionado para inferencia ligera en local.

## Capacidades

- Diarización de hablantes: segmentación de audio y atribución de cada fragmento a un hablante.
- Detección de actividad de voz (etiqueta de pipeline `voice-activity-detection`).
- Ejecución en local mediante formato GGUF, apta para integrarse en aplicaciones de escritorio o móviles (el caso de uso declarado es la app Android Local Scribe).
- No se documentan en este repositorio capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo es específico de audio.
- Soporte multilingüe: no disponible.
- Capacidades especiales (modo thinking, audio, visión): no disponibles más allá del procesamiento de audio propio de la tarea.

## Casos de uso

- Transcripción con etiquetado de hablantes en aplicaciones móviles: Local Scribe lo descarga como modelo opcional para marcar quién habla en cada tramo de una grabación, gracias a su tamaño reducido (107 MB en Q8_0) que permite ejecutarlo en un teléfono.
- Actas de reuniones: segmentar una grabación de una reunión y asignar cada intervención a su participante antes de generar el resumen o la transcripción final.
- Subtitulado de entrevistas y podcasts: identificar los turnos de cada interlocutor para producir subtítulos con etiquetas de hablante.
- Análisis de llamadas de atención al cliente: separar la voz del agente y la del cliente para auditar conversaciones o calcular tiempos de habla por rol.
- Investigación cualitativa: procesar entrevistas semiestructuradas y obtener automáticamente la estructura de turnos para el análisis posterior.
- Documentación clínica o legal con grabaciones: atribuir intervenciones en entornos donde es necesario distinguir a los participantes, siempre con las cautelas de privacidad y validación oportunas.
- Preprocesado para pipelines de ASR: usar la diarización como paso previo que enriquece la salida de un sistema de reconocimiento de voz con información de hablante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo remite a la documentación y resultados de evaluación de NVIDIA en el repositorio fuente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 99,26 millones de parámetros y un fichero Q8_0 de 107 MB, la huella de pesos es de aproximadamente 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo y en memoria de un teléfono.
- GPU recomendadas: no disponibles en la documentación del espejo; por tamaño, cualquier GPU moderna (incluidas RTX de gama media) debería ser suficiente, pero no hay datos oficiales de rendimiento.
- GPU de consumo: previsiblemente sí, dado el tamaño del modelo; sin cifras oficiales de latencia ni throughput.
- Opciones de despliegue: al ser GGUF, es compatible con runtimes de inferencia GGUF (por ejemplo llama.cpp u Ollama, sujeto a que el runtime soporte la arquitectura concreta del modelo); la aplicación de referencia es Local Scribe en Android.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de diarización ni resultados comparativos que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no está hecho ni respaldado por NVIDIA, y no incluye los formatos `.nemo` ni safetensors del modelo original.
- La documentación completa (uso previsto, limitaciones, evaluación) está en la model card de NVIDIA; la copia incluida (`NVIDIA-MODEL-CARD.md`) tiene enlaces relativos que no resuelven en este repositorio.
- No hay información disponible sobre sesgos, tasas de error de diarización ni comportamiento en condiciones acústicas adversas; deben consultarse en la fuente original.
- Riesgo de alucinación o de atribución errónea de hablantes: inherente a la tarea; no hay métricas publicadas aquí para cuantificarlo.
- Idiomas soportados: no disponible.
- Licencia: OpenMDW 1.1; antes de un uso comercial es imprescindible revisar el texto completo del acuerdo en `openmdw.ai/license/1-1/` y las condiciones que NVIDIA establece en su model card.
- Para producción, conviene verificar la integridad del fichero con el SHA-256 indicado y confirmar que el runtime GGUF elegido soporta esta arquitectura.

## Enlaces

- Repositorio del espejo: https://huggingface.co/PatrykT/Nemotron-3-Diarization-GGUF-mirror
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Revisión fuente del modelo original: https://huggingface.co/nvidia/Nemotron-3-Diarization/tree/f667ed73aee57d40cc39428eb768b4fd87a0a29e
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
