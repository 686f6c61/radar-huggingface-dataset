# pawellenartowicz/cohere-transcribe-2-int8

## Resumen

`pawellenartowicz/cohere-transcribe-2-int8` es una versión cuantizada en int8 del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2.0, publicado por CohereLabs. El artefacto lo ha subido el usuario pawellenartowicz y se ha convertido al formato de fichero de la herramienta y2t, por lo que, según la propia model card, funciona únicamente con el motor de voz de y2t.

El modelo resuelve la tarea de transcripción de audio a texto y se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de 2,2 GB. Al tratarse de una conversión a un formato propietario de un motor concreto, su utilidad no radica en la portabilidad (no hay pesos en safetensors, GGUF ni ONNX publicados en este repositorio), sino en el ahorro de memoria frente al modelo base en el entorno de y2t.

La relevancia de esta ficha es acotada: es una cuantización de terceros con cero descargas y cero likes en el momento de la consulta, dirigida exclusivamente a quienes ya usan el motor y2t. Para integraciones estándar en pipelines ASR conviene partir del modelo original de CohereLabs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento automático del habla; arquitectura interna no detallada en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 |
| Idiomas soportados | no disponible (el campo de idiomas de la model card no está informado) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato de fichero propietario de y2t (no safetensors, no GGUF, no ONNX) |

Datos adicionales del repositorio: ID `pawellenartowicz/cohere-transcribe-2-int8`, pipeline `automatic-speech-recognition`, modelo base `CohereLabs/cohere-transcribe-2.0`, relación con el modelo base `quantized`, tamaño del repo 2,2 GB, 0 descargas y 0 likes, creado y actualizado el 26 de diciembre de 2026.

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del modelo base en la documentación proporcionada: no se especifica tipo de transformer, número de capas, dimensión del modelo ni mecanismo de atención. Tampoco se detallan los datos de entrenamiento (número de tokens de audio, horas de habla, composición del dataset, idiomas) ni si hubo ajuste con RLHF o DPO.

La única información técnica concreta de este artefacto es el proceso de conversión: se ha tomado el checkpoint `CohereLabs/cohere-transcribe-2.0` y se ha cuantizado a int8 para adaptarlo al formato de fichero de y2t. No se indica el método de cuantización (per-tensor, per-channel, calibración estática o dinámica) ni el impacto medido en calidad (WER) frente al modelo original. La model card advierte explícitamente de que solo funciona con el motor de voz de y2t.

## Capacidades

- Transcripción de audio a texto (ASR), tarea declarada en el pipeline del repositorio.
- Ejecución en int8 para reducir el consumo de memoria frente al modelo base.
- Compatibilidad restringida al motor de voz de y2t: no se documenta soporte para transformers, vLLM, llama.cpp, Ollama ni TGI.
- Soporte multilingüe: no disponible en la información.
- Tool calling, function calling, agentes, modo razonamiento, visión o audio más allá del ASR: no disponible.
- No se documentan capacidades de diarización, marcas de tiempo, detección de idioma ni puntuación.

## Casos de uso

- Transcripción por lotes dentro de y2t: es el único escenario directamente soportado, ya que la model card indica que el artefacto solo funciona con el motor de voz de y2t; se usaría para procesar ficheros de audio y obtener texto con un consumo de memoria menor que el modelo base.
- Despliegue en máquinas con recursos limitados que ya ejecutan y2t: la cuantización a int8 reduce la huella de memoria de un repositorio de 2,2 GB, lo que permite ejecutar transcripción en equipos donde la versión original no cabría.
- Archivado de reuniones y notas de voz: al ser un modelo ASR, puede recibir grabaciones de voz y devolver el texto para su almacenamiento y búsqueda posterior, siempre que el flujo pase por y2t.
- Subtitulado o transcripción de material audiovisual interno: utilizable como paso previo a la generación de subtítulos, con la advertencia de que la cuantización a int8 puede degradar la precisión respecto al modelo base y no se han publicado métricas de WER.
- Evaluación comparativa de cuantizaciones: el artefacto sirve para medir en y2t la diferencia de calidad y velocidad entre el checkpoint original y su versión int8.
- Prototipado de terceros sobre el modelo base: como referencia para quien quiera replicar el proceso de cuantización a int8 de Cohere Transcribe 2.0, siempre que disponga del formato de fichero de y2t.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No constan métricas de WER (LibriSpeech, Common Voice u otros), ni comparaciones con el modelo base sin cuantizar, ni mediciones de latencia o throughput.

## Requisitos de hardware

- El repositorio ocupa 2,2 GB en disco, lo que da una cota aproximada de la memoria necesaria para cargar los pesos en int8 (unos 2 GB más overhead del runtime).
- VRAM estimada: no disponible de forma oficial; por el tamaño del repo, el modelo cabe en GPUs de consumo con 8 GB o más de VRAM, aunque la huella real no está documentada.
- GPUs recomendadas: no disponible. No se indica compatibilidad con A100, H100, RTX 4090 ni otras.
- Opciones de despliegue: únicamente el motor de voz de y2t, según la model card. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantización | Formato de pesos | Licencia | Disponibilidad en el repo |
|---|---|---|---|---|
| `pawellenartowicz/cohere-transcribe-2-int8` | int8 | formato propietario de y2t | Apache 2.0 | 0 descargas, 0 likes |
| `CohereLabs/cohere-transcribe-2.0` | sin cuantizar (checkpoint original) | no disponible en la información | apache (según el campo `base_model` del repo) | modelo base de esta conversión |
| Otros modelos ASR de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de otros modelos ASR comparables (parámetros, contexto, benchmarks o licencia), por lo que la comparativa se limita al modelo base y a esta cuantización.

## Limitaciones y advertencias

- Dependencia total de y2t: la model card indica que la versión int8 solo funciona con el motor de voz de y2t; no es portable a librerías estándar sin reconvertir los pesos.
- Formato propietario: no se publican safetensors, GGUF ni ONNX en este repositorio, lo que impide su uso directo en transformers, llama.cpp, vLLM u Ollama.
- Riesgo de degradación por cuantización: no se han publicado métricas de WER que comparen esta versión int8 con el modelo original, por lo que la pérdida de precisión es desconocida.
- Idiomas no informados: el campo de idiomas está vacío, por lo que no se puede garantizar cobertura de una lengua concreta sin consultar la documentación del modelo base.
- Sesgos: no disponible; no se documentan sesgos conocidos ni evaluación sobre acentos, ruido o habla solapada.
- Alucinación: no se documenta comportamiento del modelo ante audio ininteligible, silencios o ruido; en ASR este es un riesgo habitual que debe validarse en producción.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios, aunque conviene verificar los términos del modelo base `CohereLabs/cohere-transcribe-2.0`, cuyo licenciamiento no se detalla en la información disponible.
- Reputación del artefacto: 0 descargas y 0 likes, sin validación comunitaria ni evaluación publicada; no es adecuado como dependencia crítica de producción sin una evaluación propia.
- Enlaces: la única URL en inglés/portugués de la model card apunta al sitio de y2t; no hay enlaces a paper, repo ni demo del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/pawellenartowicz/cohere-transcribe-2-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Herramienta y2t: https://y2t.pawlenartowicz.pl
