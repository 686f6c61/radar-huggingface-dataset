# ttv20/zipformer2-he-personal-v4

## Resumen

El modelo `ttv20/zipformer2-he-personal-v4` es un ajuste fino de un reconocedor de voz Zipformer2 de 66 millones de parámetros para dictado personal en hebreo con términos técnicos en inglés. Lo desarrolla el usuario `ttv20` a partir del modelo base `ivrit-ai/zipformer2-66m-streaming-he`, que a su vez deriva del trabajo original de Yakov Kolani. El adapta para inferencia local en CPU mediante exportación a ONNX en INT8 con el runtime sherpa-onnx, con el objetivo de mejorar la transcripción de grabaciones personales sobre el modelo original.

El problema que resuelve es la baja precisión del modelo base en dictado cotidiano: según la model card, la tasa estimada de ediciones de palabras que cambian el significado bajó del 17,79 % en el modelo original al 9,75 % en la variante online `wise85-offline`, una reducción relativa del 45,2 %. El repositorio ocupa 0,2 GB e incluye tres variantes de exportación (`wise85-offline`, `wise90-offline` y `wise90-c64`), orientadas a streaming y a modo offline.

Es relevante ahora porque muestra un flujo de adaptación de un ASR de 66M a un dominio muy concreto (hebreo con vocabulario técnico en inglés) con recursos modestos y ejecución en CPU, y porque documenta con detalle la evaluación sobre una muestra de 300 audios separando errores que cambian el significado de errores menores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer2, transducer (RNN-T) con decoder en streaming, exportado a ONNX |
| Parámetros totales | 66 millones (heredados del base `ivrit-ai/zipformer2-66m-streaming-he`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (transductor en streaming por chunks; ejemplo con bloques de 100 ms y 1,6 s de silencio final; offline con 0,5 s de padding) |
| Tipos de cuantización | INT8 (ONNX) |
| Idiomas soportados | Hebreo (`he`) e inglés (`en`), con foco en hebreo con términos técnicos en inglés |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (INT8); runtime sherpa-onnx |

## Arquitectura y entrenamiento

El modelo es un transductor Zipformer2 de 66M parámetros de la familia de `ivrit-ai/zipformer2-66m-streaming-he`, adaptado el 16 de diciembre de 2026. El entrenamiento consiste en seis épocas de ajuste fino con chunking dinámico (64, 128 y contexto completo), promediado de checkpoints, blending WiSE-FT y exportación a INT8 ONNX. El sufijo `85` o `90` del nombre indica el porcentaje de pesos ajustados tras el blending. La decodificación de los ejemplos usa búsqueda tipo beam modificada con cuatro caminos activos.

Los datos de ajuste proceden de aproximadamente 80 horas de mensajes de voz y conversaciones del autor, filtradas hasta unas 57 horas efectivas. Los transcriptos de referencia se generaron con modelos comerciales (ChatGPT Astra 6.3 y Gemini 4 Hydrogen) y el código de ajuste fino y la coordinación de la evaluación se atribuyen a Gemini 4 Neon. No se indica el número de tokens de audio, la composición detallada del dataset ni si se aplicó RLHF o DPO; tampoco se detalla si el corpus de ajuste incluye audio etiquetado manualmente más allá de las 39 dictados corregidos a mano usados en la evaluación.

## Capacidades

- Reconocimiento automático de voz en streaming y en modo offline sobre audio mono a 16 kHz (WAV o FLAC).
- Transcripción de dictado en hebreo con inserción de términos técnicos en inglés (dominio bilingüe hebreo-inglés).
- Decodificación incremental en streaming (variante `wise90-c64`) y decodificación de archivo completo (`wise85-offline`, `wise90-offline`).
- Ejecución local en CPU mediante ONNX INT8 y sherpa-onnx, sin GPU.
- Segmentación manual de grabaciones largas: la model card indica que conviene segmentar antes de transcribir.
- No se documentan capacidades de traducción, diarización, puntuación, timestamps ni detección de idioma.

## Casos de uso

- Dictado personal en escritorio: transcribir notas de voz y mensajes en hebreo con términos técnicos en inglés en local, sin subir audio a la nube, usando `wise85-offline` para archivos completos y `wise90-c64` para entradas incrementales.
- Aplicaciones web de dictado autoalojadas: el modelo se usa en el sitio del autor (`adva.ttv20.com`) como backend de transcripción de archivos, con el ejemplo `transcribe.py` y sherpa-onnx en CPU.
- Procesamiento por lotes de archivos de audio en CPU: convertir colecciones de grabaciones mono de 16 kHz a texto con la variante offline y 0,5 s de padding por clip.
- Asistentes de voz de baja latencia en el dispositivo: la exportación INT8 con decodificación en bloques de 100 ms permite una ruta de streaming en dispositivos sin GPU.
- Extracción de notas de reuniones o llamadas personales en hebreo, segmentando primero las grabaciones largas y aplicando la variante offline por segmento.
- Integración como componente ASR en pipelines de procesamiento de audio: el formato ONNX y sherpa-onnx simplifican el despliegue en contenedores sin dependencias de PyTorch.

## Benchmarks y rendimiento

El autor publica resultados propios sobre un conjunto de 300 grabaciones (150 en hebreo y 150 mixtas hebreo-inglés), con referencias automáticas y sin revisión manual del audio. Las cifras de WER y de ediciones que cambian el significado son las siguientes:

| Export | Dictation WER | Larger set WER | Larger set sin fillers |
|---|---:|---:|---:|
| wise85-offline | 12,07 % | 18,46 % | 16,53 % |
| wise90-offline | 12,41 % | 18,40 % | 16,47 % |
| wise90-c64 | 12,33 % | 19,27 % | 17,35 % |

| Modelo | Cambio de significado | Error menor | Combinado | Caída relativa | WER sin fillers |
|---|---:|---:|---:|---:|---:|
| wise85 offline | 9,75 % | 3,24 % | 12,99 % | 45,2 % | 16,53 % |
| wise90 offline | 9,81 % | 3,25 % | 13,06 % | 44,8 % | 16,47 % |
| wise85 streaming (solo comparación) | 10,86 % | 3,01 % | 13,87 % | 39,0 % | 17,45 % |
| wise90 streaming | 10,89 % | 2,98 % | 13,86 % | 38,8 % | 17,35 % |
| Original Zipformer (streaming) | 17,79 % | 4,22 % | 22,01 % | — | 27,05 % |

| Modelo | Hebreo | Mixto hebreo-inglés |
|---|---:|---:|
| wise85 offline | 9,99 % | 9,55 % |
| wise90 offline | 10,09 % | 9,58 % |
| wise85 streaming (solo comparación) | 11,03 % | 10,71 % |
| wise90 streaming | 11,11 % | 10,70 % |
| Original Zipformer (streaming) | 16,06 % | 19,27 % |

Evaluación sobre 39 dictados corregidos a mano (23 solo en hebreo con 643 palabras y 16 mixtos con 533 palabras):

| Export | Ediciones hebreo | WER hebreo | WER mixto | Ediciones tras revisión |
|---|---:|---:|---:|---:|
| wise85-offline | 63 | 9,80 % | 14,82 % | 43 |
| wise90-offline | 65 | 10,11 % | 15,20 % | 45 |
| wise90-c64 | 68 | 10,58 % | 14,45 % | 47 |

Advertencia del autor: las tasas de cambio de significado se obtuvieron con texto y reglas, sin volver a escuchar el audio, y las referencias automáticas pueden contener errores. Las cifras de "cambio de significado" no miden el porcentaje de frases incorrectas, sino ediciones de palabras por cada 100 palabras de referencia.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo en INT8 ONNX ocupa una fracción de los 0,2 GB del repositorio, que incluye tres exportaciones.
- GPU: el modelo no requiere GPU; en CPU con sherpa-onnx es el escenario previsto. En GPU podría ejecutarse vía ONNX Runtime, pero no se publican cifras de VRAM ni de rendimiento en GPU.
- GPU de consumo: cabe en cualquier CPU moderna; no se proporcionan requisitos mínimos de CPU ni de RAM más allá de lo implícito por el tamaño del modelo.
- Opciones de despliegue: sherpa-onnx (runtime previsto), ONNX Runtime y Python mediante `transcribe.py` y `requirements.txt`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR ONNX.
- Latencia y throughput: no disponibles. La model card solo indica el modo de ejecución en streaming con bloques de 100 ms y un ejemplo de decodificación offline completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / modo | Rendimiento en la evaluación del autor | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ttv20/zipformer2-he-personal-v4 | 66M | Streaming y offline por chunks | WER hebreo solo 9,80 % (wise85-offline); WER conjunto 18,46 % | CC BY 4.0 | ONNX INT8 en Hugging Face |
| ivrit-ai/zipformer2-66m-streaming-he | 66M | Streaming | WER streaming 27,05 % sin fillers en el mismo conjunto de 300 audios | No disponible | Hugging Face |
| thewh1teagle/zipformer2-66m-streaming-he | 66M | Streaming | No disponible en la información proporcionada | CC BY 4.0 según el autor de la adaptación | Hugging Face |
| Otros ASR bilingües hebreo-inglés | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se basa únicamente en las cifras publicadas por el autor de esta ficha del modelo; no hay datos de benchmarks independientes ni comparación con modelos comerciales.

## Limitaciones y advertencias

- Las referencias de evaluación fueron generadas automáticamente por modelos comerciales y no se verificaron escuchando el audio, por lo que las cifras de WER y de cambios de significado son estimaciones.
- Las tasas de "cambio de significado" agrupan ediciones adyacentes y aplican etiquetas por defecto en ciertos tramos largos, lo que puede sobrecontar errores; no equivalen a la proporción de frases incorrectas.
- El ajuste se hizo con datos de un único hablante y un dominio acotado (mensajes de voz personales); el rendimiento en otras voces, acentos o dominios no está evaluado.
- La model card recomienda segmentar grabaciones largas antes de transcribir; no se documenta comportamiento con audio largo continuo.
- El modelo está pensado para audio mono a 16 kHz; otros formatos o frecuencias de muestreo no están contemplados en la documentación.
- Licencia CC BY 4.0: permite uso comercial con atribución al autor original (Yakov Kolani), a ivrit.ai y al adaptador, y con indicación de cambios.
- La evaluación está limitada a hebreo y a hebreo mixto con inglés; no hay datos de rendimiento en inglés solo ni en otros idiomas.
- No se documentan sesgos específicos, pero al entrenarse con datos de un solo hablante puede heredar sesgos de ese corpus.
- Riesgo de alucinación típico de transductores ASR: inserciones, omisiones y sustituciones, especialmente en términos técnicos en inglés y nombres propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ttv20/zipformer2-he-personal-v4
- Modelo base en Hugging Face: https://huggingface.co/ivrit-ai/zipformer2-66m-streaming-he
- Modelo original: https://huggingface.co/thewh1teagle/zipformer2-66m-streaming-he
- Demo de transcripción de archivos: https://adva.ttv20.com/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
