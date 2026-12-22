# quangdung/diarization-2-speaker-221226

## Resumen

`quangdung/diarization-2-speaker-221226` es un pipeline de diarización de hablantes (speaker diarization) para conversaciones telefónicas en vietnamita entre dos interlocutores, desarrollado por el usuario de Hugging Face quangdung. Se trata de un fine-tune de `pyannote/speaker-diarization-community-1` en el que únicamente se ha reentrenado la red de segmentación, manteniendo sin cambios el modelo de embeddings, el PLDA y los parámetros de clustering del modelo original.

El problema que resuelve es específico: en llamadas telefónicas en vietnamita, el modelo base tiende a interpretar voces de fondo o ruido ambiental como un hablante adicional, lo que dispara la tasa de error de diarización (DER). El fine-tune reduce drásticamente esa confusión, pasando de un DER del 52,7 % en el modelo original a un 19,6 % en la evaluación interna del autor (16,2 % si se fuerza `num_speakers=2`).

Es relevante porque demuestra que un ajuste acotado de una sola etapa del pipeline (la segmentación) puede mejorar de forma sustancial el rendimiento en un dominio concreto (telefonía, dos hablantes, vietnamita) sin necesidad de reentrenar todo el sistema. El repositorio está publicado con licencia CC-BY-4.0 y la librería `pyannote.audio` (>= 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline pyannote-audio (segmentación + embeddings + PLDA + clustering); solo se reentrena la red de segmentación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por ventanas según el pipeline pyannote) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos de `pyannote.audio` (cargables con `Pipeline.from_pretrained`); no se indica formato explícito en la ficha |
| Modelo base | `pyannote/speaker-diarization-community-1` (relación: finetune) |
| Tarea (pipeline tag) | voice-activity-detection / speaker-diarization |
| Dominio | telefonía, conversaciones de 2 hablantes |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura completa de `pyannote/speaker-diarization-community-1`: un pipeline de diarización compuesto por una red de segmentación (detección de actividad de voz y cambios de turno), un modelo de embeddings de hablante, un clasificador PLDA y un paso de clustering. Según la model card, el fine-tune afecta exclusivamente a la red de segmentación; los embeddings, el PLDA y los parámetros de clustering permanecen idénticos a los del modelo base.

No se especifican en la información disponible el número de tokens de audio, la composición del dataset de entrenamiento ni si se emplearon técnicas de refinamiento adicionales. La principal diferencia funcional declarada respecto al modelo original es que el fine-tune reduce la tendencia a tratar voces de fondo (hablantes ambientales) como un hablante distinto.

## Capacidades

- Diarización de hablantes en audio telefónico en vietnamita, orientada a conversaciones de dos interlocutores.
- Detección de actividad de voz (VAD) y segmentación de turnos de palabra.
- Manejo de solapamiento de habla (la evaluación interna incluye segmentos solapados).
- Soporte de la restricción `num_speakers=2` para forzar el número de hablantes conocidos, lo que mejora el DER en la evaluación del autor.
- Integración con la librería `pyannote.audio` (>= 4.0) mediante `Pipeline.from_pretrained`.
- No se declaran capacidades de generación de texto, tool calling, agentes, visión ni audio más allá de la diarización.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el pipeline asigna cada segmento de audio a un hablante, lo que permite etiquetar las transcripciones (agente/cliente) en conversaciones telefónicas en vietnamita de dos participantes.
- Análisis de calidad de call centers: al separar los turnos de cada interlocutor, se pueden medir tiempos de habla, interrupciones y solapamientos por agente.
- Generación de datos etiquetados para entrenamiento de ASR: el modelo produce anotaciones de hablante que sirven para preparar corpus de reconocimiento de voz con separación de interlocutores.
- Indexación y búsqueda de grabaciones: la diarización permite segmentar archivos de audio largos por hablante para búsqueda posterior o resumen por participante.
- Sistemas de verificación de identidad en llamadas: la separación de hablantes facilita aislar la voz del cliente para análisis biométrico posterior.
- Pipelines de subtitulado o actas de reuniones telefónicas: con `num_speakers=2` se obtienen turnos etiquetados que alimentan la generación de transcripciones con hablante identificado.

## Benchmarks y rendimiento

Evaluación interna del autor, etiquetada manualmente, con collar de 0,25 s e incluyendo segmentos solapados. Unidades en %, menor es mejor.

| Modelo | DER | Falsa alarma | Omisión | Confusión de hablante |
|---|---:|---:|---:|---:|
| community-1 original | 52,7 | 35,5 | 2,6 | 14,5 |
| community-1 original, `num_speakers=2` | 52,6 | 35,5 | 2,6 | 14,4 |
| Este modelo | 19,6 | 1,5 | 3,7 | 14,4 |
| Este modelo, `num_speakers=2` | 16,2 | 1,5 | 3,7 | 11,0 |
| Gemini | 14,2 | 0,7 | 5,8 | 7,8 |

El autor advierte que estos resultados solo reflejan el tipo de datos evaluado y recomienda reevaluar sobre datos propios antes de usar el modelo en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el pipeline pyannote-audio completo suele ejecutarse en GPU de consumo, pero no hay cifras publicadas para este modelo.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `pipeline.to(torch.device("cuda"))`.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el modelo base pyannote-community-1 está pensado para ejecutarse en GPU estándar, pero no hay datos específicos.
- Opciones de despliegue: `pyannote.audio` >= 4.0 mediante `Pipeline.from_pretrained`, con token de Hugging Face (`token="hf_..."`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de pipeline).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma/dominio | DER (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `quangdung/diarization-2-speaker-221226` | Fine-tune de segmentación | Vietnamita, telefonía, 2 hablantes | 19,6 (16,2 con `num_speakers=2`) | CC-BY-4.0 | Hugging Face |
| `pyannote/speaker-diarization-community-1` | Pipeline base | Multilingüe general | 52,7 (52,6 con `num_speakers=2`) | CC-BY-4.0 (según la card) | Hugging Face |
| Gemini | Modelo comercial | General | 14,2 | Propietaria | API comercial |

La comparación con Gemini procede de la evaluación interna del autor y no de un benchmark público independiente. No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de DER proceden de una evaluación interna del autor sobre datos propios; no hay validación independiente y el autor recomienda reevaluar sobre datos propios.
- El modelo está especializado en vietnamita y en conversaciones telefónicas de dos hablantes; su rendimiento fuera de ese dominio no está documentado.
- La confusión de hablante (14,4 % sin `num_speakers=2`, 11,0 % con él) sigue siendo el componente de error dominante.
- El repositorio figura con tamaño 0,0 GB y 0 descargas / 0 likes en la información disponible; conviene verificar la integridad de los pesos antes de usarlo.
- La licencia CC-BY-4.0 exige atribución; el autor indica que la atribución de los componentes de embedding y PLDA debe mantenerse según sus carpetas correspondientes.
- No se especifican sesgos conocidos ni riesgos de alucinación (no es un modelo generativo de texto).
- El pipeline requiere un token de Hugging Face para cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/quangdung/diarization-2-speaker-221226
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
- Librería pyannote.audio: https://github.com/pyannote/pyannote-audio
