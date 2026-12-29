# Xylolabs/KV1-1.2B-GGUF

## Resumen
KV1-1.2B-GGUF es un conjunto de cuantizaciones GGUF calibradas con imatrix del modelo klein-ml/KV1-1.2B, derivado a su vez de LiquidAI/LFM2.5-1.2B-Instruct. Lo publica Xylolabs Inc. como artefacto listo para llama.cpp, con 18 variantes de cuantizacion que cubren desde IQ1_S (0,304 GB) hasta Q8_0 (1,246 GB), pensadas para desplegar un modelo conversacional de aproximadamente 1.170 millones de parametros en hardware muy limitado.

El problema que resuelve es la brecha de precision en cuantizaciones agresivas: la calibracion con imatrix reduce la divergencia respecto al BF16 de referencia, de modo que la variante por defecto (Q4_K_M, 0,731 GB) alcanza una KL media de 0,0286 frente a 0,0417 de la cuantizacion equivalente publicada por klein-ml. El repositorio acumula 14.309 descargas y esta etiquetado como compatible con endpoints, llama-cpp y generacion de texto.

Es relevante porque permite ejecutar un modelo de ~1,2B en GPU consumer de 8 GB con 32K de contexto (variante Q8_0) o incluso en entornos de memoria muy ajustada con las variantes de 2 bits, manteniendo una fidelidad medible frente al checkpoint original. La longitud de contexto del modelo base no figura en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LFM2 de LiquidAI); detalles internos no disponibles |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la guia de uso emplea `-c 4096` y el autor indica que Q8_0 cabe en 8 GB con contexto de 32K |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, con fichero LICENSE y NOTICE en el repo) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El repositorio distribuye pesos cuantizados en GGUF, no el entrenamiento original. El modelo base declarado es klein-ml/KV1-1.2B, marcado como relacion "quantized", y este a su vez deriva de LiquidAI/LFM2.5-1.2B-Instruct, perteneciente a la familia LFM2 de LiquidAI. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni las fases de ajuste (RLHF, DPO u otras), por lo que esos datos quedan como no disponibles.

La innovacion tecnica destacable es la calibracion con imatrix de las 18 variantes publicadas. El autor advierte de un punto importante: llama.cpp estandar ejecuta cache KV en FP16/Q8, no la cache KV personalizada de 2 bits que asume el checkpoint original, de modo que la calidad en produccion con llama.cpp no equivale exactamente a la del checkpoint de referencia. La evaluacion de fidelidad se hace frente a klein-ml/KV1-1.2B-GGUF en BF16, sobre WikiText-2 (80 chunks), chat (40 chunks) y texto retenido (40 chunks) con `-c 512`.

## Capacidades
- Generacion de texto y uso conversacional: el repositorio esta etiquetado como "conversational" y el checkpoint base es una variante Instruct.
- Razonamiento, codigo y matematicas: no disponible (no se documenta ningun resultado ni capacidad especifica).
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Agentes y razonamiento multi-paso: no disponible; la unica referencia a agentes es la instruccion de "Quickstart with agents", que describe como pedir a un agente de programacion que ejecute el modelo en llama.cpp.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo thinking, vision o audio: no disponible.
- Despliegue local: cuantizaciones listas para llama.cpp, con variantes extremas (1 y 2 bits) para entornos con menos de 0,5 GB de pesos.

## Casos de uso
- Servicio de chat ligero en GPU consumer: con Q4_K_M (0,731 GB) o Q8_0 (1,246 GB) el modelo se ejecuta con `llama-cli -ngl 99` en tarjetas de 8 GB o inferiores, adecuado para chatbots locales de un solo usuario y baja concurrencia.
- Asistentes conversacionales en el borde o en dispositivos con poca memoria: las variantes IQ2 e IQ3 (0,365-0,600 GB) permiten mantener un modelo conversacional en equipos con memoria restringida, a costa de una KL media notablemente mayor (0,24-1,18 frente a 0,0286 de Q4_K_M).
- Prototipado y pruebas de integracion de pipelines con llama.cpp: el repositorio incluye instrucciones para lanzar el modelo con `llama-cli -hf` y una guia de Model Zoo, lo que facilita validar integraciones antes de pasar a pesos de mayor precision.
- Evaluacion comparativa de cuantizaciones en un pipeline propio: los ficheros BENCHMARKS.md y accuracy-by-size.csv del repo sirven de linea base reproducible (KL media y top-1 en WikiText-2) para comprobar si otras tecnicas de cuantizacion mejoran o empeoran el resultado en el mismo checkpoint.
- Generacion de texto offline en portatiles sin GPU dedicada: la variante Q4_K_S (0,700 GB) o IQ4_XS (0,663 GB) son las opciones mas equilibradas para CPU con memoria limitada, manteniendo un top-1 de 88-89,8 por ciento.
- Inferencia con contexto amplio y maxima fidelidad en 8 GB: si el caso exige 32K de contexto y la mayor precision posible, Q8_0 (1,246 GB, KL media 0,0008, top-1 98,35 por ciento) es la variante indicada segun el propio autor.
- Aplicaciones donde la memoria de la cache KV es el cuello de botella: el autor aclara que llama.cpp usa cache KV FP16/Q8 en lugar de la de 2 bits del checkpoint, por lo que en despliegues con contexto largo conviene presupuestar memoria adicional para la cache y no solo para los pesos.

## Benchmarks y rendimiento
Los datos publicados son de fidelidad frente a klein-ml/KV1-1.2B-GGUF en BF16, sobre WikiText-2 (80 chunks), chat (40 chunks) y texto retenido (40 chunks) con `-c 512`. No se publican resultados de tareas estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | KL media | WikiText-2 top-1 | Variante | Nota del autor |
|---|---|---|---|---|---|
| IQ1_S | 0,304 GB | 2,8281 | 29,98 % | Xylolabs | extreme |
| IQ1_M | 0,327 GB | 2,0532 | 39,26 % | Xylolabs | extreme |
| IQ2_XXS | 0,365 GB | 1,1817 | 51,64 % | Xylolabs | extreme |
| IQ2_XS | 0,396 GB | 0,7908 | 59,44 % | Xylolabs | extreme |
| IQ2_S | 0,404 GB | 0,6458 | 63,12 % | Xylolabs | extreme |
| IQ2_M | 0,434 GB | 0,4748 | 67,25 % | Xylolabs | tiny |
| Q2_K | 0,483 GB | 0,4761 | 65,57 % | Xylolabs | tiny |
| IQ3_XXS | 0,491 GB | 0,2392 | 74,92 % | Xylolabs | tiny |
| IQ3_S | 0,558 GB | 0,1476 | 78,83 % | Xylolabs | small |
| IQ3_M | 0,567 GB | 0,1257 | 80,16 % | Xylolabs | small |
| Q3_K_M | 0,600 GB | 0,1100 | 81,50 % | Xylolabs | small |
| IQ4_XS | 0,663 GB | 0,0437 | 88,18 % | Xylolabs | compact 4-bit |
| IQ4_NL | 0,696 GB | 0,0432 | 87,95 % | Xylolabs | compact 4-bit |
| Q4_K_S | 0,700 GB | 0,0319 | 89,81 % | Xylolabs | compact 4-bit |
| Q4_K_M | 0,731 GB | 0,0286 | 90,11 % | Xylolabs | default |
| Q5_K_M | 0,843 GB | 0,0085 | 94,75 % | Xylolabs | balanced |
| Q6_K | 0,963 GB | 0,0034 | 96,47 % | Xylolabs | high accuracy |
| Q8_0 | 1,246 GB | 0,0008 | 98,35 % | Xylolabs | near-lossless |

Comparativa destacada por el autor: en Q4_K_M (0,731 GB), Xylolabs obtiene una KL media de 0,0286 frente a 0,0417 de la cuantizacion equivalente de klein-ml. El repositorio indica que los splits completos y las filas de rivales estan en BENCHMARKS.md y accuracy-by-size.csv. No se proporcionan cifras de latencia ni throughput.

## Requisitos de hardware
- VRAM para pesos: desde 0,304 GB (IQ1_S) hasta 1,246 GB (Q8_0), segun la tabla de cuantizaciones. A eso hay que sumar la cache KV, que en llama.cpp estandar es FP16 o Q8 y no la de 2 bits del checkpoint.
- El autor indica explicitamente que Q8_0 cabe en una GPU de 8 GB con contexto de 32K.
- Por tamano, cualquier variante cabe en GPU consumer de 4, 6, 8, 12 y 16 GB; las variantes IQ1 e IQ2 caben incluso en tarjetas de 2 GB, aunque su fidelidad es muy baja (top-1 entre 29,98 % y 67,25 %).
- El ejemplo de ejecucion usa `-ngl 99`, es decir, descarga completa en GPU: `llama-cli -hf Xylolabs/KV1-1.2B-GGUF:Q4_K_M -ngl 99 -c 4096`.
- Opciones de despliegue soportadas segun las etiquetas del repositorio: llama-cpp (principal) y endpoints compatibles. No se mencionan vLLM, TGI, Ollama ni otros motores en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-GGUF (Q4_K_M) | 1.170.340.608 | no disponible; guia con `-c 4096`, hasta 32K en 8 GB con Q8_0 | KL media 0,0286 frente a BF16; top-1 WikiText-2 90,11 % | lfm1.0 | GGUF, 18 cuantizaciones, 14.309 descargas |
| klein-ml/KV1-1.2B-GGUF | ~1,17B (modelo base) | no disponible | KL media 0,0417 en la cuantizacion equivalente en Q4_K_M segun Xylolabs | no disponible en la info | GGUF; citado como referencia BF16 del seeding |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B (familia 1.2B) | no disponible | No comparece en la tabla de precision del repo; es el origen de la familia | no disponible en la info | Hugging Face (enlace en la model card) |

No hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para ninguno de los tres en la informacion proporcionada, por lo que la comparacion se limita a la fidelidad de cuantizacion y a los datos declarados.

## Limitaciones y advertencias
- Las variantes IQ1_S, IQ1_M e IQ2_XXS tienen una fidelidad muy baja: KL media desde 1,1817 hasta 2,8281 y top-1 en WikiText-2 por debajo del 52 por ciento. El propio autor las etiqueta como "extreme".
- La cache KV de llama.cpp estandar es FP16/Q8, no la de 2 bits del checkpoint original; en contextos largos, la memoria adicional por cache puede superar la de los propios pesos.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card. Por tamano (1,17B parametros) y fidelidad en cuantizaciones bajas, con cuantizaciones int4 o inferiores conviene validar las salidas antes de usarlas en produccion.
- Idiomas soportados: no disponible; no conviene asumir multilingues de forma no verificada.
- Capacidades de tool calling, agentes, vision o modo de razonamiento no verificadas.
- Licencia lfm1.0 con `license: other`: hay ficheros LICENSE y NOTICE en el repo. Las condiciones exactas para uso comercial no se detallan en la informacion disponible y deben revisarse antes de optar a produccion.
- El repositorio ocupa 10,8 GB y contiene 18 ficheros de cuantizacion; si se descarga el dataset completo en vez de una variante concreta, el consumo de almacenamiento y de red es considerable.
- Las cifras de calidad se midieron en una configuracion concreta (`-c 512`, chunks indicados) y no garantizan el mismo comportamiento en otras tareas o longitudes de contexto.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo origen de la familia: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Guia de la Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/kv1-1.2b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ficheros de evaluacion citados por el autor: BENCHMARKS.md y accuracy-by-size.csv (dentro del repositorio de Hugging Face)
- Licencia y avisos: LICENSE y NOTICE (dentro del repositorio de Hugging Face)
