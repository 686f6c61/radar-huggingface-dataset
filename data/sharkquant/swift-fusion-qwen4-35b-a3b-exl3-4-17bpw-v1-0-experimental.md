# SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.0-Experimental

## Resumen

SharkQuant Swift Fusion v1.0 Experimental es un checkpoint cuantizado en EXL3 a 4,17 bits por peso (bpw) derivado de ukisai/Swift-Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos. Lo publica SharkQuant como release experimental orientado a eficiencia, pensado para ejecutarse en GPU Intel Arc Pro B70 mediante el motor xe-serve con kernels personalizados.

El checkpoint es autocontenido (20,28 GB, tres ficheros safetensors indexados) e incorpora en los pesos las actualizaciones de GatedDeltaNet, de modo que no hace falta descargar el modelo original ni aplicar el LoRA en tiempo de ejecucion. Segun las mediciones del autor en una B70, v1.0 resuelve 81,70 tareas correctas por minuto frente a 74,87 del Swift EXL3 original, con 173,78 J por acierto frente a 189,44, a cambio de 13 aciertos menos sobre 1.400 tareas.

Su relevancia es acotada pero clara: demuestra una via de despliegue de un MoE de 35B en hardware Intel Arc con cuantizacion de 4,17 bpw y decodificacion especulativa (Glimpse), aunque la paridad de calidad con el modelo base no esta demostrada estadisticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas GatedDeltaNet (hibrida atencion/delta-net), segun la model card |
| Parametros totales | 35B (35.000 millones, segun el nombre del modelo) |
| Parametros activos | 3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | 524.288 tokens en la configuracion de evaluacion (contexto compartido, 8 slots); contexto nativo no disponible |
| Tipos de cuantizacion | EXL3 a 4,17 bpw; KV cache INT8; tabla PLE en INT8 (row128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 ficheros indexados, 20,28 GB) |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-Qwen4-35B-A3B, un MoE de la familia Qwen4 con 35B parametros totales y 3B activos por token. La model card indica que la mezcla de pesos (blend) parte del checkpoint Swift original y combina contribuciones iguales de Fable, DeepSeek, GLM y Kimi, comprimidas a rango 64 con fuerza global 1,50. Solo se modificaron 90 proyecciones GDN (GatedDeltaNet) repartidas en 30 capas, y esas actualizaciones quedan horneadas en los pesos del checkpoint publicado.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el pipeline de cuantizacion EXL3 a 4,17 bpw combinado con decodificacion especulativa mediante Glimpse v1 (draft model con vocabulario mapeado, hasta 7 tokens adaptativos) y una tabla PLE (probablemente embedding de n-gramas) en INT8, que se carga como fichero externo. El runtime empleado es xe-serve 0.16.0 con kernels personalizados para Intel Arc, y la carga con Transformers estandar no esta soportada para estos ficheros EXL3.

## Capacidades

- Generacion de texto y razonamiento en modo de bajo esfuerzo de razonamiento (la evaluacion usa low reasoning effort, temperatura 0 y limite de 512 tokens).
- Codigo y depuracion multi-fichero: la evaluacion cubre dominios de coding y multi-file debugging.
- Matematicas y ciencia: dominios evaluados explicitamente en el conjunto de 1.400 tareas.
- Finanzas cuantitativas y planificacion: dominios incluidos en la evaluacion.
- Uso exacto de herramientas (exact tool use): dominio evaluado, lo que sugiere soporte de tool calling, aunque la model card no documenta el formato de llamada.
- Vision: el launcher incluye un fichero de vision externo (qwen4_vision.safetensors), por lo que el perfil desplegado contempla entrada multimodal, sin detalles de resolucion o soporte.
- Multilingue: no disponible (no se listan idiomas).
- Decodificacion especulativa con Glimpse v1 y contexto compartido de hasta 524.288 tokens con 8 slots.
- No se mencionan modo thinking explicito ni capacidades de audio.

## Casos de uso

- Asistente de codigo en local sobre Intel Arc: el modelo cubre coding y multi-file debugging en la evaluacion; con 3B parametros activos y 4,17 bpw cabe en una Arc Pro B70 y permite generar codigo sin salida a la nube, util en entornos con requisitos de confidencialidad.
- Depuracion de repositorios multi-fichero: el contexto compartido de 524.288 tokens con 8 slots permite cargar varios ficheros y conversaciones simultaneas en un servidor loopback (xe-serve) para revisar errores entre modulos.
- Automatizacion de tareas con tool calling: el dominio de exact tool use evaluado indica que el modelo puede encadenar llamadas a funciones; se usaria como backend de agentes internos con esquemas JSON estrictos.
- Analisis cuantitativo y financiero: el dominio de quantitative finance de la evaluacion lo hace adecuado para calculos y resumenes de series dentro de pipelines de backtesting, siempre con validacion humana por el riesgo de alucinacion.
- Planificacion de tareas multi-paso: el dominio de planning evaluado permite usarlo como planificador en flujos de agentes donde se descompone un objetivo en subtareas y se delega la ejecucion a herramientas.
- Servidor de inferencia de bajo consumo energetico: con 173,78 J por acierto en B70, encaja en despliegues con restricciones de energia o en estaciones de trabajo con una sola GPU Intel Arc.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve como referencia reproducible (seed 472, temperatura 0) para medir el impacto de EXL3 4,17 bpw frente al modelo original en tareas sinteticas.

## Benchmarks y rendimiento

Evaluacion del autor en una Intel Arc Pro B70, 1.400 tareas sinteticas (200 por dominio en coding, multi-file debugging, math, science, quantitative finance, planning y exact tool use), low reasoning effort, temperatura 0, seed 472, limite de 512 tokens, KV INT8, prefill de 4.096, Glimpse adaptativo hasta 7 tokens, 8 slots y 524.288 tokens de contexto compartido:

| Checkpoint | Aciertos estrictos / 1.400 | Precision | Aciertos por minuto | J por acierto |
|---|---:|---:|---:|---:|
| Original Swift EXL3 | 1.167 | 83,36 % | 74,87 | 189,44 |
| Fusion v1.0 | 1.154 | 82,43 % | 81,70 | 173,78 |
| Fusion v1.1-rc1 | 1.165 | 83,21 % | 80,23 | 177,10 |

La diferencia de precision de v1.0 frente al Swift original tiene un limite inferior del intervalo de confianza al 95 % de -2,50 puntos porcentuales; la paridad de calidad no esta demostrada. Frente a v1.0, v1.1-rc1 mejora +0,79 puntos (IC 95 % de -0,64 a +2,29) y frente a Swift queda en -0,14 (-1,64 a +1,43). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 20,28 GB en disco; con KV cache INT8 y 524.288 tokens de contexto compartido el consumo en memoria es mayor, aunque la model card no da la cifra exacta de VRAM en ejecucion.
- GPU objetivo: Intel Arc Pro B70 con Level Zero, configuracion probada por el autor; no se documenta soporte para NVIDIA ni AMD.
- GPU consumer: no disponible; el perfil probado es una GPU de estacion de trabajo Intel Arc.
- Despliegue: xe-serve 0.16.0 con kernels personalizados y un parche de motor (engine-change.patch) sobre el commit fijado 18ebd6bddff8d14ebc0518e3a2fffd5a452e03f4; Transformers estandar no soporta estos ficheros EXL3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Ficheros externos obligatorios: tabla PLE INT8 (ngram_int8_row128.bin), vision (qwen4_vision.safetensors) y draft de Glimpse v1 (config.json, dflash_vocab_map.i32, model.safetensors); unos 22,5 GB adicionales en total.
- CPU y software: CPUs 0-11, Python 3.11+, Bash, directorio de assets en NVMe, 108 dependencias de runtime verificadas por verify.py.
- Latencia y throughput: 81,70 aciertos por minuto y 173,78 J por acierto en el conjunto de prueba descrito; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la prueba del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Original Swift EXL3 (ukisai/Swift-Qwen4-35B-A3B) | 35B totales / 3B activos | no disponible | 83,36 % | no disponible | Hugging Face |
| Fusion v1.0 (este modelo) | 35B totales / 3B activos | 524.288 tokens en evaluacion | 82,43 % | Apache 2.0 | Hugging Face |
| Fusion v1.1-rc1 | 35B totales / 3B activos | 524.288 tokens en evaluacion | 83,21 % | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes en la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Release experimental: el propio autor la etiqueta como experimental y la paridad de calidad con el modelo original no esta demostrada (limite inferior de -2,50 puntos porcentuales en la diferencia de precision).
- Sesgos conocidos: no disponibles; no hay documentacion sobre sesgos del modelo base ni del blend.
- Riesgo de alucinacion: no cuantificado; la evaluacion usa temperatura 0 y limite de 512 tokens, por lo que el comportamiento fuera de ese regimen es desconocido.
- Idiomas: no se documenta que idiomas soporta.
- Restricciones de licencia: Apache 2.0 en el checkpoint, pero los ficheros externos (PLE, vision, Glimpse) se distribuyen bajo sus propios terminos y hay que verificarlos por separado.
- Dependencia fuerte del runtime: requiere xe-serve 0.16.0 con kernels personalizados, hashes exactos verificados por verify.py y 108 dependencias; compilaciones independientes pueden diferir y Transformers estandar no carga los pesos.
- Hardware muy especifico: solo probado en Intel Arc Pro B70 con Level Zero; no hay garantia en otras GPU.
- El checkpoint no es autonomo sin los ficheros externos (~22,5 GB adicionales), pese a describirse como autocontenido respecto al modelo original.
- Los resultados de eficiencia y precision provienen de tareas sinteticas del propio autor y pueden no trasladarse a cargas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.0-Experimental
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Release v1.1-rc1: https://huggingface.co/SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.1-rc1
- Tabla PLE: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE/tree/7bccf9854a0c670cd7e57d70567c0c19d7538c52
- Vision: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9/tree/8718441be0bdf303c1a4483ae7f6de93db93c7a1
- Glimpse v1: https://huggingface.co/SergiioB/Glimpse-Qwen4-35B-A3B/tree/8b259dd604d7c5141ac29b0c4c860921f85565d6
- Motor xe-serve (commit fijado): https://github.com/SergiioB/xe-serve/tree/18ebd6bddff8d14ebc0518e3a2fffd5a452e03f4
- Revision anterior en formato delta: https://huggingface.co/SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.0-Experimental/tree/dea1093ee00da7a27438239c5c55c4dfe8e9cc47
