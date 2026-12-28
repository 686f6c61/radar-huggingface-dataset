# yash456k/Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB es una conversion cuantizada en EXL3 de precisión mixta del modelo asistente de cinco capas DFlash-2 de Meta, disponible en el Hub bajo el identificador yash456k/Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB. No es un modelo generativo autonomo, sino un modelo borrador (draft) para decodificacion especulativa: propone tokens que valida un modelo objetivo de mayor tamano, en concreto la conversion objetivo de 1,93 bpw SC-QAD del mismo autor.

La aportacion principal es su encaje en memoria: el payload residente de pesos ocupa 439,14 MiB en GPU, con un checkpoint en disco de 899.974.437 bytes, lo que permite ejecutar el borrador junto a un objetivo grande en una GPU de portatil de 8 GB (se documenta una RTX 4060 Laptop GPU con 8.188 MiB). El autor documenta 30,60 tokens/s de decodificacion ponderada en 164 peticiones de HumanEval, aunque con una tasa de aceptacion modesta de 6,67 tokens sobre 15 por ronda.

Su relevancia radica en la tecnica: reparte el modelo entre GPU, RAM anclada (pinned) y RAM mapeada (mapped) para caber en 8 GB, e incluye una proyeccion Head Swap K=256 para el objetivo. La ficha describe el modelo tal como aparece en el Hub; se trata de un repo con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas (asistente DFlash-2 para decodificacion especulativa), con atencion de ventana deslizante de 2.048 posiciones por capa |
| Parametros totales | 449.975.808 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2.048 posiciones por capa en el borrador; cache del objetivo de 16.384 tokens en las pruebas |
| Tipos de cuantizacion | EXL3 de precision mixta, media de 2,06262 bits de trellis por peso (conversion mul1, incluyendo fc); proyeccion de entrada fc en 4 bits |
| Idiomas soportados | No disponible (el Hub no lista idiomas) |
| Licencia | Apache 2.0 (se aplica tambien la Muse Glimmer Usage Policy del modelo base) |
| Formato de pesos | safetensors (libreria exllamav3; requiere runtime DFlash-2 compatible) |

## Arquitectura y entrenamiento

El modelo es un asistente de cinco bloques derivado del modelo base de Meta muse-models/Muse-Glimmer-1.5-30B-assistant, disenado para la decodificacion especulativa DFlash-2: propone tokens que el modelo objetivo valida y acepta si coinciden. Se conservan los cinco bloques y los taps del objetivo 1, 13, 25, 37 y 49. La conversion a EXL3 parte de la revision upstream f8417c127ef82fd30337acd210ea2a89c9f9f65c (model.safetensors con SHA-256 9f37550f29a8288ba01a449860bd1c430705b536c42eedda43dceb3e435d2788) y emplea una receta de precision mixta detallada en conversion_receipt.json.

La innovacion tecnica mas destacable es el reparto de peso por niveles de memoria. En la configuracion probada con ExLlamaV3 1.7.6 (batch 1 y cache del objetivo de 16.384 tokens con claves y valores en Q4), el payload resistente ocupa 439,14 MiB en GPU; los anillos de atencion de ventana deslizante (2.048 posiciones por capa) suman 50 MiB en GPU; la proyeccion de entrada fc en 4 bits ocupa 105,625 MiB en RAM anclada; dos tablas selectoras suman 197,3125 MiB en RAM de host; el MLP del primer bloque y las convoluciones de atencion y MLP de los bloques 0 y 1 ocupan 116,1875 MiB en RAM mapeada; y las filas de la cabeza del objetivo para re-puntuacion suman 2.565,0625 MiB en RAM anclada. Para cargarlo hay que fijar EXL3_DFLASH2_HOST_CB=1; el autor advierte de que la colocacion exige soporte del loader y no basta con las variables de entorno. En las pruebas tambien se fijan fc y trellis adicionales, se mapean de solo lectura los embeddings de entrada del objetivo, se usan trozos de prefill de 256 tokens y se ajusta EXL3_AUTOSPLIT_MARGIN_MB=32.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa junto al objetivo Muse-Glimmer-1.5-30B en EXL3 de 1,93 bpw.
- Re-puntuacion de candidatos frente a las filas mapeadas de la cabeza del objetivo mediante un cribado en GPU de 1 bit y una proyeccion Head Swap K=256.
- Union con un continuador de sufijo de 15 tokens: primero se intenta el sufijo y, en fallos, se invoca DFlash-2.
- Ajuste dinamico del esfuerzo de borrador: si tres rondas medias de borrador dan menos de 1,8 tokens aceptados, el objetivo ejecuta 16 pasos simples antes de una sonda neuronal.
- No dispone de capacidades generativas propias independientes: no hay tool calling, razonamiento autonomo ni multilingue documentados (no disponible).
- No se documentan modos think, vision, audio ni function calling.

## Casos de uso

- Aceleracion de codigo autocompletado en local: el borrador propone tokens que el objetivo valida; en el caso de edicion de ficheros Python se midio una tasa de 80,16 tokens/s en decodificacion, frente a 15,92 nativos, lo que lo hace adecuado para autocompletado interactivo en una GPU de 8 GB.
- Reescritura de JSONL en pipelines de datos: en el prompt JSONL se midio 96,76 tokens/s con borrador frente a 16,53 nativos, con coincidencia total de los 128 tokens nativos, util para procesar lotes de registros estructurados.
- Asistencia en transcripciones de herramientas (tool transcripts): el borrador gated logra 31,55 tokens/s frente a 16,93 nativos, indicando utilidad en interfaces conversacionales que encadenan llamadas a herramientas donde se repite vocabulario.
- Ejecucion de asistentes de programacion en portatil con RTX 4060 de 8 GB: el reparto GPU/RAM anclada/RAM mapeada permite ejecutar el asistente junto a un objetivo cuantizado a 1,93 bpw; en pruebas de 164 peticiones el uso de dispositivo llego a 7.897 MiB de pico.
- Evaluacion de HumanEval en local: la configuracion de 16K gated hibrida obtuvo 162/164 en HumanEval base y 151/164 en HumanEval+ estricto, apta para generar y validar soluciones cortas en una maquina de escritorio.
- Recuperacion con contexto largo (96K) y reescritura con cache: el autor probo recuperacion de 96K y reescritura en cache con busqueda en CPU y el asistente neuronal descargado, lo que sugiere uso como capa de borrador ligada a un servidor objetivo.
- Continuacion de prosa creativa: el borrador gated rinde 15,14 tokens/s frente a 16,28 nativos, por lo que es acertado en textos repetitivos pero no en generacion abierta, con divergencia reconocida frente a los tokens nativos.

## Benchmarks y rendimiento

Tabla del autor con decodificacion greedy pass@1 (una respuesta por tarea, HumanEvalPlus v0.1.10, puntuacion estricta requiere pruebas base y adicionales):

| Configuracion | HumanEval base | Strict HumanEval+ |
|---|---:|---:|
| Portatil, 16K gated hibrida | 162/164 | 151/164 |
| Respuestas de servidor con cabeza original, misma re-puntuacion | 162/164 | 151/164 |
| Archivo original de servidor | 162/164 | 152/164 |

Notas del autor: un timeout en la tarea 39 cambio la re-puntuacion del servidor; cuatro aciertos estrictos cambiaron en cada direccion entre el portatil y la re-puntuacion del servidor; el portatil alcanzo su limite de 4.096 tokens una vez; iguales recuentos no implican equivalencia de salidas.

Medidas de rendimiento (128 tokens por ejecucion separada, tokens/s de decodificacion):

| Prompt | Nativo | Gated | Gated repetido |
|---|---:|---:|---:|
| Cold Python LRU | 17,59 | 32,69 | 31,46 |
| Transcripcion sintetica de herramientas | 16,93 | 31,55 | 29,78 |
| Edicion de fichero Python | 15,92 | 80,16 | 79,99 |
| Reescritura JSONL | 16,53 | 96,76 | 92,86 |
| Prosa creativa | 16,28 | 15,14 | 14,53 |

Acumulado en 164 peticiones: decodificacion ponderada de 30,60 tok/s tras el primer lote emisor, o 25,52 tok/s incluyendo prefill y primeros lotes. El verificador acepto 39.685 de 89.265 propuestas en 5.951 rondas de borrador (6,67/15, fuentes combinadas). El uso de dispositivo muestreado alcanzo 7.897 MiB de pico; CUDA informo de 0 MiB libres en 71 tareas.

## Requisitos de hardware

- GPU documentada: RTX 4060 Laptop GPU con 8.188 MiB (Windows 11), con 439,14 MiB residentes en GPU y 50 MiB de anillos de atencion; uso pico total de 7.897 MiB.
- RAM de host adicional: al menos 2.565,0625 MiB para filas de re-puntuacion de la cabeza, 197,3125 MiB para las tablas selectoras, 105,625 MiB para fc en RAM anclada y 116,1875 MiB en RAM mapeada. Debe haber margen para el objetivo, cache, buffers de runtime y escritorio.
- Configuracion de entorno: EXL3_DFLASH2_HOST_CB=1, EXL3_AUTOSPLIT_MARGIN_MB=32, prefill en trozos de 256 tokens, prefetch del decoder desactivado en las pruebas.
- Software: ExLlamaV3 1.7.6 con soporte de colocacion host y runtime DFlash-2 compatible. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks; la decodificacion gated rindio mejor en codigo y JSONL (hasta 96,76 tok/s) y peor o similar en prosa (15,14 frente a 16,28 tok/s).
- Otros modelos comparables: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB (este) | 449.975.808 | Ventana deslizante de 2.048 posiciones por capa; cache objetivo 16.384 | Borrador especulativo cuantizado para GPU de 8 GB | Apache 2.0 | Hugging Face, 0 descargas; exige objetivo y runtime DFlash-2 |
| Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw | No disponible | No disponible | Objetivo de 1,93 bpw al que asiste este borrador | No disponible | Hugging Face (enlazado por el autor) |
| Modelo base meta-models/Muse-Glimmer-1.5-30B-assistant | No disponible en la informacion | No disponible | Asistente original de cinco capas DFlash-2 | Apache 2.0 (el repo declara licencia) | Hugging Face |

Los modelos comparables de terceros de la misma categoria no estan documentados en la informacion proporcionada.

## Limitaciones y advertencias

- No es autonomo: la generacion requiere el modelo objetivo SC-QAD de 1,93 bpw y un runtime DFlash-2 compatible; no sirve como modelo aislado.
- La colocacion en memoria solo funciona con el loader correcto y variables de entorno especificas; el autor avisa de que las variables por si solas no la implantan.
- La tasa de aceptacion del borrador es moderada (6,67 de 15 tokens), lo que reduce la ganancia de la decodificacion especulativa.
- El cribado en GPU de 1 bit es aproximado; las salidas pueden divergir de las nativas, como ocurrio en codigo en frio y prosa.
- El HumanEvalPlus estricto no registro mejoras frente al servidor original (151 frente a 152 de 164), por lo que igualar el recuento base no garantiza fidelidad.
- Riesgo de sesgos y alucinacion no evaluado en la informacion disponible.
- Idiomas soportados no disponibles; el modelo base puede heredar restricciones de la Muse Glimmer Usage Policy.
- En produccion hay que reservar memoria para el objetivo, la cache, buffers de runtime y el escritorio; el pico de 7.897 MiB en una GPU de 8 GB deja un margen muy estrecho y CUDA reporto 0 MiB libres en 71 tareas.
- El repo tiene 0 descargas y 0 likes: no hay evidencia comunitaria de estabilidad.
- La licencia Apache 2.0 del repo debe compatibilizarse con la Usage Policy del modelo base de Meta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Objetivo SC-QAD 1,93 bpw: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw
- Proyecto en GitHub: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal
- Codigo Head Swap (exl3_8gb_turbo): https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal/tree/main/exl3_8gb_turbo
- Resumenes de benchmarks (rtx4060_8gb_turbo): https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal/tree/main/results/rtx4060_8gb_turbo
- Licencia en el repo: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB/blob/main/LICENSE
- Receipt de conversion: conversion_receipt.json (en el repo de Hugging Face)
- Politica de uso: USAGE_POLICY.md (en el repo de Hugging Face)
