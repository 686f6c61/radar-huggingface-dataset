# Xylolabs/Ora-BF16-GGUF

## Resumen

Ora-BF16-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) de 9B parametros disenado para razonar en lenguaje natural y controlar dos brazos roboticos a 30 Hz. El modelo original lo desarrolla Amazon FAR y esta basado en Qwen3.5-9B; Xylolabs publica las cuantizaciones calibradas con imatrix para su uso en llama.cpp y entornos compatibles.

La relevancia de esta ficha radica en que permite ejecutar un modelo VLA de 9B en hardware local mediante GGUF, con cuantizaciones desde Q2_K (3.940 GB) hasta Q8_0 (9.561 GB), manteniendo una fidelidad medida frente a BF16. Esto facilita el despliegue en robots de bajo coste o entornos de investigacion sin GPU de datacenter.

La arquitectura exacta, el contexto maximo y los idiomas no se detallan en la informacion disponible; el pipeline es image-text-to-text y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Qwen3.5-9B; detalles de arquitectura no disponibles |
| Parametros totales | 8.985.383.424 (aprox. 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K; proyector visual Q8_0 y BF16; imatrix incluido |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en GGUF; tambien disponible en NVFP4 |

## Arquitectura y entrenamiento

Ora es un modelo vision-language-action de 9B parametros basado en Qwen3.5-9B, exportado en BF16 por Amazon FAR sin cuantizacion. El repositorio incluye el procesador de camara y los tokenizadores de texto y de acciones, lo que indica que el modelo consume imagenes de camara y emite tokens de accion ademas de texto. El modelo razona en palabras y controla dos brazos roboticos a 30 Hz.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El autor indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan pendientes de publicacion. Las cuantizaciones GGUF de Xylolabs estan calibradas con imatrix y evaluadas frente a BF16 con `llama-perplexity` en una NVIDIA H200 con FlashAttention.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural como parte del bucle de control del robot.
- Procesamiento de imagenes de camara (pipeline image-text-to-text) mediante el proyector multimodal mmproj.
- Generacion de tokens de accion para controlar dos brazos roboticos a 30 Hz.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints y llama.cpp (`--jinja`).
- Capacidades multilingues: no disponibles.
- Tool calling, agentes y modos de razonamiento especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Control de brazos roboticos en laboratorio: el modelo recibe imagenes de camara y emite tokens de accion a 30 Hz, adecuado para tareas de manipulacion de dos brazos en entornos de investigacion.
- Despliegue en robot de bajo coste: con cuantizaciones Q4_K_M (5.703 GB) o Q4_K_S (5.380 GB) el modelo cabe en GPU de consumo, permitiendo prototipos de robotica sin hardware de datacenter.
- Investigacion en VLA: la version Q8_0 (9.561 GB) ofrece una fidelidad cercana a BF16 (KL medio 0.001431, Top-1 98.29%) para experimentos que requieren reproducibilidad.
- Evaluacion comparativa de cuantizaciones: la tabla de KL por tamano permite elegir el compromiso precision/memoria segun la GPU disponible en cada experimento.
- Integracion en pipelines llama.cpp: el servidor `llama-server` con `--mmproj-url` y `-c 8192` permite exponer el modelo como servicio HTTP para pruebas de percepcion y accion.
- Prototipado de politicas de robotica en simulacion o banco de pruebas: el modelo puede razonar en texto sobre la escena antes de emitir acciones, facilitando la depuracion del comportamiento.
- Uso en entornos sin aceleracion FP8/NVFP4: la version BF16 y sus GGUF son la opcion indicada cuando la GPU o el runtime no soportan esos formatos.

## Benchmarks y rendimiento

Resultados de fidelidad de las cuantizaciones GGUF frente a BF16, medidos con `llama-perplexity` en NVIDIA H200 (WikiText-2 80x512, chat nativo 39x512 y held-out 40x512):

| Cuantizacion | Tamano | KL Wiki | KL Chat | KL Held | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 9.561 GB | 0.001393 | 0.001343 | 0.001558 | 0.001431 | 98.29% | 6/7 |
| Q6_K | 7.385 GB | 0.003830 | 0.003223 | 0.003096 | 0.003383 | 97.13% | 6/7 |
| Q5_K_M | 6.519 GB | 0.006927 | 0.007142 | 0.006305 | 0.006791 | 95.86% | 6/7 |
| Q5_K_S | 6.329 GB | 0.008445 | 0.007839 | 0.007679 | 0.007988 | 95.71% | 6/7 |
| Q4_K_M | 5.703 GB | 0.021997 | 0.019911 | 0.019246 | 0.020385 | 93.01% | 6/7 |
| Q4_K_S | 5.380 GB | 0.025786 | 0.022235 | 0.022748 | 0.023590 | 92.48% | 6/7 |
| IQ4_XS | 5.281 GB | 0.031345 | 0.026449 | 0.026601 | 0.028132 | 92.12% | 6/7 |
| Q3_K_M | 4.701 GB | 0.094346 | 0.080480 | 0.086578 | 0.087135 | 86.47% | 6/7 |
| IQ3_XXS | 4.028 GB | 0.139325 | 0.125467 | 0.128414 | 0.131069 | 83.17% | 6/7 |
| Q2_K | 3.940 GB | 0.222854 | 0.203120 | 0.214002 | 0.213325 | 78.94% | 5/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, exito en tareas roboticas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3.940 GB (Q2_K) y 9.561 GB (Q8_0) para los pesos, mas el proyector mmproj (624.2 MB en Q8_0 o 921.7 MB en BF16) y la cache KV segun contexto.
- GPU recomendadas: NVIDIA H200 para las mediciones de referencia; cualquier GPU con memoria suficiente para la cuantizacion elegida.
- GPU de consumo: Q4_K_M (5.703 GB) y Q4_K_S (5.380 GB) caben en GPU de 8 GB o superiores; Q2_K (3.940 GB) y IQ3_XXS (4.028 GB) caben en GPU de 6 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-perplexity`), endpoints compatibles; el autor no menciona vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el control de los brazos roboticos se especifica a 30 Hz en el modelo original, pero no se detalla el rendimiento de las cuantizaciones GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-BF16-GGUF (esta ficha) | ~9B | no disponible | GGUF, NVFP4 | Apache 2.0 | Hugging Face |
| Amazon-FAR/Ora-BF16 | ~9B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9B | no disponible | BF16 y otros | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con otras alternativas VLA; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo VLA, las salidas de accion deben validarse en el bucle de control.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas no se indican; el ejemplo de ejecucion usa 8192 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial; deben respetarse los avisos LICENSE y NOTICE del repositorio.
- En cuantizaciones bajas (Q3_K_M, IQ3_XXS, Q2_K) la fidelidad cae notablemente (KL medio 0.087135, 0.131069 y 0.213325; Top-1 86.47%, 83.17% y 78.94%), por lo que no se recomiendan para control robotico preciso.
- El modelo base indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan pendientes de publicacion, lo que limita la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Repositorio GitHub: https://github.com/amazon-far/Ora
- Web del proyecto: https://ora-omni.github.io
- Demo en Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Formato NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Proyecto Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark: https://huggingface.co/Xylolabs/Ora-BF16-GGUF/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/Ora-BF16-GGUF/blob/main/accuracy-by-size.csv
- Manifiesto: https://huggingface.co/Xylolabs/Ora-BF16-GGUF/blob/main/MANIFEST
