# skeptikaltechie/Muse-Glimmer-1.5-30B-INT4-Two-Pass-Loop-Adapter

## Resumen

Muse Glimmer 1.5 30B INT4 Two-Pass Loop Adapter es un adaptador experimental de 122 MiB publicado por el usuario skeptikaltechie (bajo la marca Skeptikal Strata 2026.12.1) sobre el modelo base meta-models/Muse-Glimmer-1.5-30B-INT4. Su funcion es ensenar al modelo base a ejecutar dos veces las capas 18-33 antes de predecir cada token, manteniendo congelados los pesos originales. No es un LoRA convencional: requiere un runtime especifico (Skeptikal Strata loop worker) que soporte profundidad recurrente, y los cargadores genericos de LoRA no pueden aplicarlo.

El adaptador resuelve un problema concreto de seguimiento de instrucciones en contextos con informacion desordenada: en pruebas con registros de pedidos repartidos entre notas irrelevantes y dos resultados de herramienta, el modelo base respondio 131/144 preguntas correctas frente a 144/144 con el adaptador, a cambio de un 46 % mas de tiempo total de ejecucion (331,43 s frente a 483,13 s). Es relevante porque demuestra que un ajuste de parametros pequeno (32.077.312 valores FP32 en 494 tensores) puede corregir fallos de razonamiento multi-paso en un modelo cuantizado a INT4 sin reentrenar los pesos base.

El modelo esta orientado exclusivamente a texto, es experimental y solo ha sido verificado en Linux sobre AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151, ROCm 7.14.1). El adaptador se entreno en una Radeon 8060S en 1 h 37 min 30 s y se comparo con un entrenamiento identico en H100 (7 min 12 s), produciendo secuencias de tokens identicas en 70 de 72 preguntas archivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (loop adapter): las capas 18-33 se ejecutan dos veces, con estado KV propio por visita |
| Parametros totales | 32.077.312 valores FP32 en el adaptador (494 tensores); modelo base de 30B no disponible en detalle |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en W4A8 nativo (INT4); adaptador en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador modifica el recorrido de inferencia del modelo base: las capas fisicas 0-17 se visitan una vez (visitas 0-17), las capas 18-33 se visitan dos veces (visitas 18-33 y 34-49) y las capas 34-51 se visitan una vez (visitas 50-67). Cada visita mantiene su propio estado KV. En cada capa repetida, el adaptador anade una transformacion de entrada de rango 32, cuatro mixers y actualizaciones de rango 16 sobre siete proyecciones. El modelo base permanece congelado y sigue produciendo una unica respuesta por peticion.

El entrenamiento se realizo con 900 ejemplos verificados programaticamente, en el mismo orden, cuatro por actualizacion, durante 225 actualizaciones. El checkpoint local se selecciono con 20 ejemplos de desarrollo antes de las comparaciones independientes; el checkpoint publicado corresponde a la actualizacion 150, que habia visto 600 ejemplos. El asistente oficial DFlash-2 es opcional para decodificacion especulativa. El adaptador se entreno en una Radeon 8060S (1 h 37 min 30 s) y se valido contra un entrenamiento en H100 (7 min 12 s) con receta identica.

## Capacidades

- Generacion de texto y razonamiento multi-paso con informacion desordenada en contextos de herramientas.
- Seguimiento de instrucciones secuenciales sobre registros (por ejemplo, aplicar cambios en orden de secuencia cuando llegan desordenados).
- Ejecucion de dos pasadas sobre las capas 18-33 para mejorar la precision de la respuesta final.
- Compatibilidad con decodificacion especulativa mediante el asistente DFlash-2 (opcional).
- Modo "immediate" con un lector separado, distinto del modo estandar de servicio que usa razonamiento xhigh.
- Solo texto; no se documentan capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Reconciliacion de registros con cambios secuenciales: el adaptador permite aplicar instrucciones en orden de secuencia aunque lleguen desordenadas entre notas irrelevantes; en las pruebas paso de 131/144 a 144/144 aciertos.
- Verificacion de respuestas en pipelines de datos tabulares: util para tareas donde el orden de las operaciones determina el resultado (sumas, asignaciones, ajustes).
- Experimentacion en investigacion sobre profundidad recurrente: permite estudiar el efecto de repetir capas intermedias sin reentrenar el modelo base.
- Comparacion controlada de checkpoints: el runtime permite ejecutar el mismo prompt con y sin adaptador (control de una pasada) manteniendo fijos el modo, el borrador y el limite de salida.
- Entrenamiento local en hardware de consumo: el adaptador se entreno integramente en una Radeon 8060S, lo que permite reproducir la receta en una maquina de 128 GB de memoria unificada.
- Evaluacion de cuantizacion INT4: sirve como banco de pruebas para medir si un adaptador de bajo rango compensa perdidas de precision en modelos cuantizados a W4A8.

## Benchmarks y rendimiento

| Tarea | Stock Glimmer R5.3 | Con adaptador | Tokens de salida | Tiempo total |
|---|---|---|---|---|
| 144 preguntas sinteticas (respuestas inmediatas) | 131/144 correctas | 144/144 correctas | 395 | 331,43 s frente a 483,13 s |
| 42 problemas adicionales | 33 correctas | 33 correctas | No disponible | No disponible |
| Comparacion H100 frente a Radeon (70 de 72 preguntas) | Secuencias de tokens identicas | Secuencias de tokens identicas | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el adaptador ocupa 122 MiB; el modelo base de 30B en INT4 requiere memoria no especificada en la informacion disponible.
- GPU verificada: AMD Radeon 8060S (gfx1151) en Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- Entorno verificado: Linux, ROCm 7.14.1, Python 3.12; otras GPU no estan verificadas.
- No se documenta compatibilidad con GPU NVIDIA para inferencia (solo para entrenamiento comparativo en H100).
- Opciones de despliegue: runtime Skeptikal Strata loop worker (requerido); no es compatible con cargadores LoRA genericos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: el modo de dos pasadas incrementa el tiempo total un 46 % en la prueba de 144 preguntas (331,43 s frente a 483,13 s); no se dan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4 (base) | 30B | No disponible | 131/144 | No disponible | Hugging Face |
| Este adaptador (dos pasadas) | 30B + 32,1M adaptador | No disponible | 144/144 | Apache 2.0 | Hugging Face |
| Entrenamiento equivalente en H100 | Mismo adaptador | No disponible | Identico en 70/72 | Apache 2.0 | Referenciado en la model card |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Experimental: no hay base para afirmar mejoras generales en codigo o conversacion; en 42 problemas adicionales ambos modelos empataron (33 correctas) y una prueba de codigo perdio dos comprobaciones de SQLite.
- Requiere un runtime especifico; los cargadores LoRA estandar no pueden aplicarlo.
- Solo verificado en Linux sobre AMD Strix Halo con ROCm 7.14.1; otras GPU no estan verificadas.
- Necesita sistema de archivos sensible a mayusculas: el paquete contiene dos archivos distintos llamados ADAPTER.json y adapter.json.
- El modo de dos pasadas es mas lento (un 46 % mas de tiempo en la prueba de 144 preguntas).
- Solo texto; sin capacidades de vision, audio ni agentes.
- Licencia Apache 2.0 en el adaptador, pero la licencia y condiciones del modelo base no estan disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no evaluado en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/skeptikaltechie/Muse-Glimmer-1.5-30B-INT4-Two-Pass-Loop-Adapter
- Repo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4/tree/a40eef960bfbb0afd41ced4ba1fc168f46d968bf
- Runtime (release v2026.12.1): https://github.com/LeoStehlik/skeptikal-strata/releases/tag/v2026.12.1
- Guia de instalacion: https://github.com/LeoStehlik/skeptikal-strata/blob/v2026.12.1/docs/GLIMMER_T2.md#run-the-experiment
- Resultados de entrenamiento y pruebas: https://github.com/LeoStehlik/local-llm-coding-bakeoff/blob/6ad9c0839c1e965ad818399b6128b9655d8e8cc0/docs/glimmer-two-pass.md
- Codigo: https://github.com/LeoStehlik/skeptikal-strata/tree/v2026.12.1
- Caso reproducible: https://github.com/LeoStehlik/skeptikal-strata/blob/v2026.12.1/docs/GLIMMER_T2.md#replay-a-recorded-answer
- Discusion sobre las dos diferencias H100/Radeon: https://github.com/LeoStehlik/skeptikal-strata/discussions/1
