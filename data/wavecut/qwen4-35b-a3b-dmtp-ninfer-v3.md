# WaveCut/Qwen4-35B-A3B-DMTP-NInfer-v3

## Resumen

Qwen4-35B-A3B-DMTP-NInfer-v3 es un modelo borrador (draft model) en BF16 de 684,5 MiB publicado por WaveCut para su uso con el motor de inferencia NInfer-all. No es un modelo generativo autonomo: se carga junto a Qwen4-35B-A3B y actua como acelerador de decodificacion especulativa mediante la tecnica DMTP (Draft Model Token Prediction), proponiendo hasta seis tokens adicionales por ronda que el modelo objetivo verifica despues. El modelo base del que deriva es Piggy12/Qwen4-35B-A3B-dmtp, a su vez un fine-tune de Qwen4-35B-A3B.

La relevancia de esta publicacion es practica: demuestra una integracion de decodificacion especulativa de multiples tokens sobre un modelo MoE de 35B parametros totales con 3B activos, con mediciones reales sobre una RTX 4090. Los resultados son mixtos y dependen fuertemente de la carga de trabajo: mejora la decodificacion en tareas de longitud fija (+27,6% y +29,2% en JSON y traduccion) pero degrada el rendimiento en continuaciones de documentos y en chat interactivo.

El modelo esta bajo licencia Apache 2.0 y se distribuye en formato propietario `.ninfer`, no en safetensors ni GGUF, lo que limita su uso al ecosistema NInfer-all. La version publica de NInfer-all del 13 de diciembre de 2026 no incluye soporte DMTP; se requiere una build de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model Transformer de 5 capas (4 con sliding window y 1 de historial completo) sobre el modelo objetivo Qwen4-35B-A3B |
| Parametros totales | No disponible (pesos de 684,5 MiB en BF16) |
| Parametros activos | No disponible (el objetivo es MoE con 3B activos; el draft no es MoE) |
| Longitud de contexto | Hasta 262.144 posiciones, sujeto a memoria disponible |
| Tipos de cuantizacion | BF16 (unico formato publicado para el draft) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all); 121 tensores en BF16 |

## Arquitectura y entrenamiento

El draft model consta de cinco capas Transformer: cuatro con atencion de ventana deslizante y una de historial completo. Se convirtio desde Piggy12/Qwen4-35B-A3B-dmtp aplicando la receta `dmtp_bf16` de NInfer-all, conservando los 121 tensores originales en BF16 sin recuantizar. El modelo objetivo subyacente es Qwen4-35B-A3B: un MoE de cuatro flujos, 40 capas y vocabulario de 248.320 tokens, con bloque MTP nativo, embeddings en dispositivo y cabeza de salida completa.

El mecanismo DMTP funciona en dos fases. Primero, el bloque MTP del modelo objetivo propone el primer token. Despues, el draft model utiliza ese token, el estado oculto que lo predijo, el ultimo token emitido y caracteristicas del objetivo para predecir hasta seis tokens mas en paralelo. El objetivo verifica la cadena completa y solo los tokens aceptados junto con la salida propia del objetivo entran en el historial confirmado. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el draft. La innovacion tecnica principal es la decodificacion especulativa multi-token con verificacion por el objetivo, combinada con una tabla de n-gramas BF16 opcional que permanece en disco.

## Capacidades

- El modelo no genera texto de forma autonoma; es un overlay de aceleracion para Qwen4-35B-A3B.
- Decodificacion especulativa con longitud de borrador configurable de 2 a 7 tokens (por defecto 7).
- Propone hasta seis tokens adicionales por ronda tras el token inicial del bloque MTP del objetivo.
- Soporta concurrencia de hasta 8 slots, con asignacion dinamica de borradores segun carga (dos peticiones activas obtienen hasta 3 borradores cada una; tres o cuatro solo reciben el token MTP; cinco o mas decodifican de forma normal).
- Compatible con tabla de n-gramas BF16 para mejorar la prediccion.
- Soporta contexto de hasta 262.144 posiciones.
- Entrada de texto en una sola GPU; sin soporte de vision, adaptadores de bucle ni copy drafting.
- No soporta tool calling ni function calling por si mismo (depende del modelo objetivo).

## Casos de uso

- Generacion de JSON estructurado en produccion: en las mediciones del autor, DMTP redujo el tiempo de decodificacion un 27,6% frente a MTP nativo en una tarea de JSON, lo que lo hace adecuado para APIs que devuelven respuestas con esquema fijo.
- Traduccion automatica de documentos largos: la mejora del 29,2% en la tarea de traduccion medida sugiere que DMTP es util cuando las continuaciones son predecibles y el objetivo acepta muchos tokens por ronda.
- Despliegue de Qwen4-35B-A3B en una unica RTX 4090: el draft ocupa solo 684,5 MiB, por lo que se puede anadir al pipeline existente sin cambiar el archivo objetivo ni la tabla de n-gramas.
- Servicio de chat de baja concurrencia: con una o dos peticiones simultaneas el motor asigna hasta 3 borradores por peticion, lo que puede reducir la latencia de finalizacion en conversaciones cortas, aunque el autor recomienda MTP nativo para conversaciones breves.
- Pipelines de generacion de codigo con salida predecible: la tarea de Python medida mostro una mejora del 4,3% con DMTP, util en entornos de CI/CD donde se generan fragmentos de codigo con estructura repetitiva.
- Experimentacion en investigacion sobre decodificacion especulativa: el modelo sirve como referencia reproducible para comparar DMTP frente a MTP nativo bajo las mismas condiciones de cache y prompt.
- Prellenado y continuacion de documentos tecnicos: aunque el rendimiento en continuaciones de documentos fue peor (hasta un 65% mas lento), el modelo permite medir el punto de cruce donde el borrador largo deja de compensar.

## Benchmarks y rendimiento

Mediciones del autor en Linux, GeForce RTX 4090 de 24 GB a 450 W, CUDA 12.9.2, decodificacion greedy, contexto de 8.192 posiciones, un slot de concurrencia.

| Carga de trabajo | Sin borradores | MTP nativo | DMTP |
|---|---:|---:|---:|
| Cuatro tareas de 256 tokens de salida · tokens/s de decodificacion | 255,9 | 434,5 | 512,2 |
| Siete continuaciones de documento, 672 tokens en total · tokens/s | 253,8 | 377,6 | 287,3 |
| 100 peticiones de chat en streaming · tiempo total de cliente | 31,83 s | 23,95 s | 32,09 s |
| Chat, tiempo hasta primer texto · p50 / p99 | 36,6 / 44,9 ms | 38,6 / 45,9 ms | 39,0 / 47,3 ms |
| Chat, tiempo hasta finalizacion · p50 / p99 | 346,0 / 355,1 ms | 250,8 / 351,9 ms | 355,8 / 515,0 ms |

Desglose de las cuatro tareas de longitud fija con DMTP frente a MTP: Python +4,3%, explicacion +0,7%, JSON +27,6%, traduccion +29,2%. En el conjunto de documentos el cambio oscilo entre un 1,6% mas rapido y un 65,0% mas lento. En el test de chat, DMTP termino antes que MTP en 15 de 100 peticiones, con variaciones entre un 32,5% mas rapido y un 82,4% mas lento. Las 11 salidas de longitud fija y las 100 respuestas de chat coincidieron token a token con la linea base. El autor advierte que las muestras son pequenas y no predicen otros workloads. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del draft: 684,5 MiB de pesos en BF16, mas 80 MiB de KV de borrador por secuencia a 32.768 posiciones, mas snapshots y workspace.
- GPU recomendada por el autor: GeForce RTX 4090 de 24 GB; el modelo objetivo Qwen4-35B-A3B en UD-IQ4_XS cabe en esa misma tarjeta.
- Cabe en GPU de consumo: si, al menos en RTX 4090 con el objetivo cuantizado a IQ4_XS; ocho slots a 8.192 posiciones no caben en la tarjeta de prueba.
- Despliegue: exclusivamente mediante `ninfer-serve` del proyecto NInfer-all. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion recomendada: `--max-context 8192 --max-concurrency 1 --prefill-chunk 512 --kv-dtype int8`.
- Throughput medido: hasta 512,2 tokens/s de decodificacion en tareas de longitud fija; 287,3 tokens/s en continuaciones de documento; 23,95 s a 32,09 s para 100 peticiones de chat.
- Latencia: tiempo hasta primer texto p50 de 39,0 ms y p99 de 47,3 ms en modo DMTP.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento relativo | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DMTP-NInfer-v3 | Draft model DMTP | No disponible (684,5 MiB BF16) | 262.144 | +27,6% en JSON y +29,2% en traduccion frente a MTP; -65% en documentos | Apache 2.0 | `.ninfer` |
| MTP nativo de Qwen4-35B-A3B | Draft integrado | Incluido en el objetivo | 262.144 | Linea base; mejor en chat y documentos | Apache 2.0 (Qwen4) | Integrado en el objetivo |
| Piggy12/Qwen4-35B-A3B-dmtp | Modelo fuente del draft | No disponible | No disponible | Base de la conversion | No disponible | No disponible |
| Sin borradores (`--spec none`) | Decodificacion normal | N/A | 262.144 | 255,9 tokens/s frente a 512,2 con DMTP | N/A | N/A |

No se dispone de comparacion con draft models de otros ecosistemas (por ejemplo, EAGLE o Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no puede generar texto por si solo; requiere Qwen4-35B-A3B como objetivo y el motor NInfer-all.
- La version publica de NInfer-all del 13 de diciembre de 2026 (2026-12-13.5) no incluye soporte DMTP; hay que verificar con `ninfer-serve --help` que aparece `dmtp` bajo `--spec`.
- El rendimiento es muy dependiente de la carga: en continuaciones de documentos fue hasta un 65% mas lento que MTP y en chat hasta un 82,4% mas lento por peticion.
- El autor recomienda usar MTP nativo para conversaciones cortas y reservar DMTP para continuaciones predecibles como JSON o traduccion.
- Sin soporte de vision, adaptadores de bucle ni copy drafting.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni composicion del dataset de entrenamiento del draft.
- El formato `.ninfer` es propietario y limita la portabilidad a otros motores de inferencia.
- En la prueba de prompt editado, reutilizar prefijo y empezar desde cero produjo tokens greedy distintos en los tres modos; hay que mantener la configuracion de cache consistente al comparar salidas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del objetivo Qwen4-35B-A3B, cuyos terminos hay que verificar por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-DMTP-NInfer-v3
- Modelo base del draft: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3
- Tabla de n-gramas BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Metodo DMTP: https://sylvan820.github.io/D-MTP/
- Paper DMTP: https://arxiv.org/abs/2611.37561
