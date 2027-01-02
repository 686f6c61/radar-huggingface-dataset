# Saystroke/smart-turn-v3.2-gguf

## Resumen

Smart Turn v3.2 es un modelo de clasificación de audio para la detección de fin de turno (end-of-turn detection) en conversaciones habladas: estima si quien habla ha terminado su intervención o solo está haciendo una pausa a mitad de turno. El modelo original procede de pipecat-ai (proyecto Smart Turn v3) y esta ficha corresponde a una redistribución en formato GGUF de la conversión elaborada por handy-computer, publicada por el usuario Saystroke bajo el identificador `Saystroke/smart-turn-v3.2-gguf`.

La relevancia de este tipo de modelo reside en los sistemas de voz conversacionales: los turn-taking basados en silencios fijos producen cortes prematuros o esperas artificiales, mientras que un clasificador de audio como este decide basándose en la señal acústica real. Con 8.016.866 parámetros en los metadatos del Hub y un fichero cuantizado Q8_0 de 10,7 MB, está pensado para ejecutarse en tiempo real en el propio dispositivo, dentro de pipelines de transcripción o de agentes de voz, no para dictado (donde corresponde usar un modelo de reconocimiento del habla).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio; el modelo base es Smart Turn v3 de pipecat-ai) |
| Parametros totales | 8.016.866 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (fichero GGUF de 10,7 MB) |
| Idiomas soportados | no disponible |
| Licencia | BSD-2-Clause |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La ficha únicamente documenta que se trata de una cuantización Q8_0, en formato GGUF, del modelo `pipecat-ai/smart-turn-v3`, ejecutable en runtimes compatibles con la arquitectura del modelo original, como transcribe.cpp. No se especifican en la información disponible capas, mecanismo de atención, ventana de entrada en segundos ni si existe un encoder multimodal o de audio concreto.

Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO. La model card indica que Saystroke redistribuye sin cambios la conversión GGUF de handy-computer y remite a la documentación de esa conversión para los detalles de evaluación. La tarea entrenada es binaria: distinguir fin de turno de pausa intermedia.

## Capacidades

- Detección de fin de turno en audio: clasifica si el hablante ha concluido o está pausando a mitad de intervención.
- Clasificación de audio en tiempo real con un modelo de ~8 M de parámetros y 10,7 MB en Q8_0.
- Integración en pipelines de voz existentes mediante un runtime compatible con GGUF orientado a audio (transcribe.cpp).
- Ejecución local sin dependencias de API, apta para dispositivos con recursos limitados.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es un clasificador, no un modelo generativo.
- No hay información sobre capacidades multilingües específicas ni sobre etiquetas think u otros modos especiales.

## Casos de uso

- Agentes de voz conversacionales: usar la salida del clasificador como señal para cerrar el turno del usuario y lanzar la respuesta del asistente, en lugar de esperar un silencio fijo que introduce latencia artificial.
- Sistemas de atención al cliente con ASR en streaming: segmentar la transcripción en intervenciones reales del cliente y evitar cortes en mitad de una frase cuando el usuario duda.
- Asistentes de dictado con interlocución bidireccional: desactivar el micrófono solo cuando el modelo confirme fin de turno, reduciendo falsos positivos por pausas de respiración o puntuación oral.
- Telefonía y call centers: construir métricas de duración de turnos y solapamientos a partir de decisiones de fin de turno en audio ya grabado o en directo.
- Dispositivos embebidos y periféricos de voz: el fichero Q8_0 de 10,7 MB cabe en memoria de un microcontrolador con suficiente RAM o en un dispositivo sin GPU, permitiendo detección local sin nube.
- Herramientas de accesibilidad: control por voz para usuarios con habla pausada, donde los umbrales fijos de silencio fallan con frecuencia y un clasificador acústico mejora la tasa de aceptación.
- Investigación en diálogo hablado: generar etiquetas de fin de turno para corpus de conversación y evaluar modelos de turn-taking con un baseline ligero y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la documentación de la conversión de handy-computer para los detalles de evaluación, pero no se incluyen métricas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: 10,7 MB para el fichero Q8_0; la memoria total en inferencia depende del runtime y del búfer de audio, pero el modelo en sí es inferior a 20 MB en la práctica.
- GPU recomendadas: no disponible; por tamaño, el modelo no requiere GPU dedicada y funciona en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) e incluso en dispositivos sin GPU; la limitación real será el búfer de audio, no los pesos.
- Opciones de despliegue: transcribe.cpp (runtime citado por el autor); otros runtimes GGUF genéricos solo si soportan la arquitectura de clasificación de audio del modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/smart-turn-v3.2-gguf | 8.016.866 | no disponible | no disponible | BSD-2-Clause | GGUF en Hugging Face |
| pipecat-ai/smart-turn-v3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| handy-computer/smart-turn-v3.2-gguf | no disponible | no disponible | no disponible | no disponible | Rama `c298dfe` en Hugging Face |
| Otras alternativas de detección de fin de turno | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de reconocimiento del habla: para dictado debe usarse un modelo ASR, tal como indica la propia model card.
- La decisión es binaria (fin de turno o pausa); no ofrece probabilidades calibradas documentadas ni explicaciones.
- No hay información sobre sesgos, acento, idioma o dominio de entrenamiento; el comportamiento fuera del dominio esperado no está documentado.
- Riesgo de error en entornos ruidosos o con habla solapada no está cuantificado en la información disponible.
- Licencia BSD-2-Clause: permisiva para uso comercial, con obligación de conservar el aviso de copyright y la cláusula de responsabilidad; revisar el fichero NOTICE de atribución.
- El repositorio procede de una redistribución de terceros (Saystroke) de una conversión de handy-computer sobre un modelo de pipecat-ai; conviene fijar el SHA-256 del fichero para reproducibilidad.
- Licencia y soporte del modelo base `pipecat-ai/smart-turn-v3` no aparecen en la información suministrada; verificar antes de producción.
- El modelo solo funciona en runtimes que soporten su arquitectura; un runtime GGUF genérico de texto puede no cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Saystroke/smart-turn-v3.2-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/smart-turn-v3.2-gguf/resolve/main/smart-turn-v3.2-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/smart-turn-v3.2-gguf/blob/main/LICENSE
- Atribución: https://huggingface.co/Saystroke/smart-turn-v3.2-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/pipecat-ai/smart-turn-v3
- Conversión de handy-computer: https://huggingface.co/handy-computer/smart-turn-v3.2-gguf/tree/c298dfe77553dc2f15a2b2ffee6d256abf96e82a
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelos de reconocimiento del habla del autor: https://huggingface.co/Saystroke/speech-models
