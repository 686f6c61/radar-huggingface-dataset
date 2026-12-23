# OpensourceWTF/DeepSeek-V4.1-Flash-1214-HINT8

## Resumen

DeepSeek-V4.1-Flash-1214-HINT8 es un pack cuantizado del modelo mixture-of-experts (MoE) DeepSeek-V4.1-Flash-1214, publicado por el usuario OpensourceWTF el 15 de diciembre de 2026 y actualizado el 22 de diciembre del mismo año. El pack ocupa 424 GB en disco y está pensado para ejecutarse con mlx-serve, un servidor de LLM para Apple silicon, mediante el plugin ds41_hint8 (anteriormente llamado nvfp4_ds41). El modelo base pertenece a la familia DeepSeek-V4.1 de DeepSeek.

La cuantización combina formatos int8, MXFP8 y MXFP4, y el pack ofrece dos rutas de ejecución: Zero-MLX, que utiliza el runtime Quicksilver sobre Metal 4 y es la vía más rápida, y la ruta estándar de MLX, basada en la librería de Apple. Ambas rutas son con pérdida (lossy) con este pack. El requisito de hardware es un Mac con chip M5 Ultra y 512 GB de memoria, ya que los kernels int8 emplean los aceleradores neuronales de la GPU M5.

La relevancia de esta ficha radica en que documenta una cuantización de muy baja precisión de un modelo MoE de gran tamaño, con métricas medidas de velocidad, latencia, memoria y calidad (KLD y benchmarks de código) sobre hardware Apple silicon. El modelo base es de tipo MoE, pero los datos concretos de parámetros totales, parámetros activos y longitud de contexto no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), segun la model card del pack; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; las pruebas del pack cubren prompts de hasta 1M de tokens (1.032.192 tokens en la fila de 1M) |
| Tipos de cuantizacion | int8, MXFP8, MXFP4 (pack HINT8; el plugin admite lecturas de expertos en MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 424.0 GB, 150 descargas, 2 likes, modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, relacion con el modelo base: quantized.

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de DeepSeek, segun la model card del pack. La informacion proporcionada no detalla el numero de capas, la dimension del modelo, el numero de expertos ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF o DPO). Tampoco se especifica si emplea atencion lineal u otras innovaciones de atencion.

La innovacion tecnica documentada en el pack es la cuantizacion HINT8 con formatos int8, MXFP8 y MXFP4, junto con dos rutas de ejecucion sobre Apple silicon: Zero-MLX (runtime Quicksilver sobre Metal 4) y la ruta estandar de MLX. El pack incorpora DSpark, el drafter integrado de DeepSeek para decodificacion especulativa, activado por defecto. La model card indica que DSpark obtiene aproximadamente 4,8 tokens de salida por ronda en un prompt y aproximadamente 2,8 en tres prompts de codigo. El plugin ds41_hint8 incluye 12 correcciones listadas en su changelog.

## Capacidades

- Generacion de texto y codigo: la model card reporta resultados en EvalPlus 0.3.1 (HumanEval, HumanEval+, MBPP, MBPP+), lo que evidencia capacidad de generacion de codigo.
- Decodificacion especulativa con DSpark, activada por defecto.
- Procesamiento de prompts largos: las pruebas cubren prompts desde 1K hasta 1M de tokens.
- Concurrencia: soporta al menos cuatro peticiones concurrentes con mediciones de decode total.
- Modo de muestreo configurable (temperatura 1.0, top-p 0.95 en los ajustes de la model card) y decodificacion greedy.
- Capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de codigo en produccion: el pack alcanza 98,8 % de pass@1 en HumanEval y 97,9 % en MBPP con decodificacion greedy en EvalPlus 0.3.1, lo que lo hace adecuado para asistentes de codigo y pipelines de CI/CD en entornos Apple silicon.
- Procesamiento de repositorios y documentos largos: con prompts de hasta 1M de tokens y un tiempo hasta el primer token de 166,10 s en ese regimen, puede analizar codebases completos o corpus extensos en una sola pasada.
- Servidor de inferencia local en Mac Studio: con mlx-serve y el plugin ds41_hint8, se puede desplegar un endpoint LLM en un M5 Ultra con 512 GB para uso interno de equipos.
- Evaluacion de cuantizaciones: las metricas de KLD frente a los pesos nativos (0,0191 en Zero-MLX y 0,0175 en la ruta MLX, sobre Wikitext-2) permiten usar el pack como referencia para estudiar el impacto de int8/MXFP8/MXFP4.
- Atencion a peticiones concurrentes: con cuatro peticiones concurrentes de unos 17.600 tokens de prompt cada una, el pack decodifica 194,4 tok/s en total con greedy y 153,3 tok/s con muestreo, adecuado para cargas multiusuario moderadas.
- Generacion de escenas e imagenes descritas: la model card incluye ejemplos de generacion de escenas (pagoda, faro, base en Marte) comparando las releases 1017 y 1214, lo que sugiere uso en tareas creativas de generacion de texto descriptivo.
- Comparacion de releases del modelo: permite evaluar diferencias entre DeepSeek-V4.1-Flash-1017 y 1214 en velocidad y calidad antes de fijar una version en produccion.

## Benchmarks y rendimiento

Rendimiento del pack en Mac Studio con M5 Ultra y 512 GB de memoria:

| Medicion | Zero-MLX | Ruta estandar MLX |
|---|---:|---:|
| Prefill, prompts de unos 17.600 tokens | 8.236,0 tok/s | 6.366,9 tok/s |
| Decode, DSpark activado | 100,93 tok/s | 96,57 tok/s |
| Decode, DSpark desactivado | 61,33 tok/s | No medido |
| Tiempo hasta el primer token | 2,15 s | 2,77 s |
| Memoria pico con `--ctx-size 32768` | 446,2 GB | 447,9 GB |
| KLD medio frente a nativo, Wikitext-2 held-out | 0,0191 | 0,0175 |

Velocidad por longitud de prompt en Zero-MLX, greedy y DSpark activado:

| Tokens de prompt | Prefill (tok/s) | Decode (tok/s) | Tiempo hasta el primer token (s) | Memoria pico (GB) |
|---|---:|---:|---:|---:|
| 1K | 2.253 | 139,7 | 0,46 | 438,3 |
| 2K | 4.336 | 141,3 | 0,48 | 438,8 |
| 4K | 5.809 | 143,9 | 0,71 | 440,1 |
| 8K | 7.232 | 138,9 | 1,14 | 441,9 |
| 16K | 8.140 | 140,0 | 2,02 | 442,9 |
| 32K | 8.400 | 139,8 | 3,91 | 443,9 |
| 64K | 8.549 | 137,6 | 7,68 | 446,6 |
| 128K | 8.387 | 140,8 | 15,64 | 453,1 |
| 256K | 8.073 | 134,4 | 32,49 | 452,2 |
| 512K | 7.342 | 137,1 | 71,45 | 455,2 |
| 1M | 6.217 | 136,8 | 166,10 | 457,9 |

Decode total con peticiones concurrentes (cuatro peticiones de unos 17.600 tokens de prompt): 194,4 tok/s en total con greedy y 153,3 tok/s con muestreo (temperatura 1,0, top-p 0,95). Frente a la release 1017, con cuatro peticiones concurrentes y greedy, la mejora es del +54 %.

Calidad en codigo (EvalPlus 0.3.1, greedy, pass@1, Zero-MLX):

| Benchmark | Resultado |
|---|---:|
| HumanEval | 162 de 164 (98,8 %) |
| HumanEval+ | 154 de 164 (93,9 %) |
| MBPP | 370 de 378 (97,9 %) |
| MBPP+ | 319 de 378 (84,4 %) |

La model card advierte de que estos tests no se ejecutaron sobre los pesos propios de DeepSeek, por lo que no muestran el efecto de la cuantizacion. Las cifras de velocidad y memoria son medias de tres prompts de codigo con greedy y 1.024 tokens de salida; la columna Zero-MLX procede del plugin actual (2026-12-21) y la estandar de una build anterior (2026-12-15).

## Requisitos de hardware

- Requisito documentado: Mac con chip M5 Ultra y 512 GB de memoria. Los kernels int8 usan los aceleradores neuronales de la GPU M5.
- Otros chips o plataformas: no probados segun la model card.
- VRAM/memoria: memoria pico medida de 438,3 GB (prompt de 1K) a 457,9 GB (prompt de 1M) con Zero-MLX; 446,2 GB con `--ctx-size 32768`.
- GPU consumer (RTX 4090, etc.): no aplica segun la informacion disponible; el pack esta orientado a Apple silicon.
- Opciones de despliegue: mlx-serve con el plugin ds41_hint8 (Zero-MLX sobre Quicksilver/Metal 4, o ruta MLX estandar). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo hasta el primer token de 0,46 s (1K) a 166,10 s (1M); decode de 134,4 a 143,9 tok/s en el rango de 1K a 1M en Zero-MLX.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con el pack anterior de DeepSeek-V4.1-Flash-1017 (procedente del checkpoint NVFP4 de NVIDIA):

| Aspecto | Pack 1214 (HINT8) | Pack 1017 |
|---|---|---|
| Modelo base | DeepSeek-V4.1-Flash-1214 | DeepSeek-V4.1-Flash-1017 |
| Cuantizacion | int8, MXFP8, MXFP4 | NVFP4; expertos leidos como MXFP4 sin perdida en el grafico de concurrencia (etiqueta MXL) |
| Decode total, 4 peticiones concurrentes, greedy | 194,4 tok/s (+54 % frente a 1017) | No disponible en el texto; la mejora del +54 % corresponde a este pack |
| Decode total, 4 peticiones concurrentes, muestreo | 153,3 tok/s | 126,1 tok/s (ajuste con perdida) |
| Decode con una peticion, greedy / muestreo | +2,9 % / −2,0 % frente a 1017 | Referencia |
| Licencia | MIT | no disponible |

La model card senala que 1017 y 1214 son modelos distintos que generan texto distinto, por lo que las cifras de decode comparan trabajo diferente. No se dispone de comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion es con perdida (lossy) en ambas rutas de ejecucion; el KLD medio frente a los pesos nativos es de 0,0191 (Zero-MLX) y 0,0175 (MLX) sobre Wikitext-2.
- Los benchmarks de codigo (HumanEval, MBPP) se ejecutaron solo sobre este pack, no sobre los pesos originales de DeepSeek, por lo que no aislar el efecto de la cuantizacion.
- Requisito de hardware muy restrictivo: Mac con M5 Ultra y 512 GB de memoria; no se han probado otros chips o plataformas.
- El pack ocupa 424 GB en disco y la memoria pico supera los 438 GB, lo que impide su uso en equipos con menos memoria.
- La velocidad de DSpark depende del texto y las dos rutas escriben texto diferente.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de tool calling o agentes.
- La licencia del pack es MIT, pero no se detallan restricciones adicionales del modelo base.
- El recuento de parametros del repositorio esta sin verificar segun la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/DeepSeek-V4.1-Flash-1214-HINT8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Plugin ds41_hint8: https://github.com/CommunityServe/plugins/tree/main/plugins/ds41_hint8
- Changelog del plugin: https://github.com/CommunityServe/plugins/blob/main/plugins/ds41_hint8/CHANGELOG.md
- Runtime Quicksilver: https://github.com/quicksilver-ai/quicksilver
