# Xylolabs/gemma-4-31B-GGUF

## Resumen

`Xylolabs/gemma-4-31B-GGUF` es una cuantizacion en formato GGUF de los pesos de texto del modelo `google/gemma-4-31B`, publicada por Xylolabs para su uso con llama.cpp. Incluye el modelo completo de 30.697.345.596 parametros en versiones cuantizadas de Q3_K_M a Q8_0, con ficheros sidecar de imatrix y un proyector multimodal (mmproj) opcional para entrada de imagen, aunque la torre de vision no forma parte de los pesos GGUF principales.

La relevancia practica de esta publicacion reside en que permite ejecutar un modelo de ~31.000 millones de parametros en hardware de consumo y estaciones de trabajo con GPU de 24-48 GB de VRAM, manteniendo una fidelidad medible frente a los pesos BF16 originales (KL divergence y top-1 agreement documentados por cuantizacion). La licencia declarada es Apache 2.0 y los idiomas soportados segun la model card son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `google/gemma-4-31B`; pesos en formato GGUF para llama.cpp) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (recomendado en la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido; pesos base en `google/gemma-4-31B`) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base `google/gemma-4-31B` (tipo de transformer, atencion, capas, dimensiones, uso de MoE o no), ni sobre el dataset de entrenamiento, numero de tokens, composicion o si se aplicaron tecnicas de RLHF/DPO. La model card de esta publicacion se limita a describir el proceso de cuantizacion y el uso con llama.cpp.

La innovacion tecnica documentada en esta ficha es el proceso de cuantizacion: se emplea un fichero de imatrix (`gemma-4-31B.imatrix`, 27,56 MB) para guiar la cuantizacion, y se publican metricas de fidelidad frente a los pesos BF16 GGUF de referencia (KL divergence en WikiText-2 y en texto held-out, top-1 agreement y una comprobacion de respuestas de 7 preguntas). La torre de vision se omite de los pesos GGUF principales y se distribuye como ficheros `mmproj` separados en BF16 y Q8_0 para su uso con `llama-mtmd-cli`.

## Capacidades

- Generacion de texto en ingles y coreano.
- Cuantizacion optimizada para inferencia local con llama.cpp (requiere build `b8730` o superior).
- Soporte de entrada multimodal mediante los ficheros `mmproj-gemma-4-31B-BF16.gguf` o `mmproj-gemma-4-31B-Q8_0.gguf` con `llama-mtmd-cli`.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidad de tool calling, agentes, modo thinking o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no documentadas en la model card.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la variante Q5_K_M (21,8 GB) o Q8_0 (32,6 GB) el modelo cabe en GPUs de 32 GB y 48 GB respectivamente, permitiendo inferencia de un modelo de ~31B sin depender de servicios en la nube.
- Inferencia en GPU de consumo: la variante Q3_K_M (15,3 GB) cabe en una GPU de 24 GB con contexto de 32K, lo que habilita ejecucion local en tarjetas como la RTX 4090 o similares.
- Generacion de texto en ingles y coreano: el modelo declara soporte para ambos idiomas, por lo que es adecuado para tareas de redaccion, resumen o traduccion entre ingles y coreano en entornos locales.
- Procesamiento multimodal con imagenes: usando los ficheros `mmproj` junto con `llama-mtmd-cli` se puede pasar imagen y texto al modelo, aunque la torre de vision no esta incluida en los GGUF principales.
- Integracion en pipelines con llama.cpp: al ser GGUF y usar la libreria `llama-cpp`, se puede integrar en aplicaciones existentes que ya usen llama.cpp o wrappers compatibles (por ejemplo, servidores locales con API compatible con OpenAI, segun el tag `endpoints_compatible`).
- Evaluacion comparativa de cuantizaciones: las metricas publicadas (KL, top-1 agreement, answer check) permiten elegir el compromiso tamano/calidad adecuado para cada presupuesto de VRAM en un entorno de produccion o de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica metricas de fidelidad de la cuantizacion frente a los pesos BF16 GGUF:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 32,636 GB | 0,001502 | 98,647% | 0,001466 | 98,843% | 5/7 |
| Q6_K | 25,201 GB | 0,003033 | 97,765% | 0,003066 | 98,078% | 5/7 |
| Q5_K_M | 21,846 GB | 0,005631 | 97,078% | 0,006455 | 96,941% | 5/7 |
| Q4_K_M | 18,687 GB | 0,017493 | 94,775% | 0,017948 | 95,098% | 5/7 |
| Q4_K_S | 17,763 GB | 0,020118 | 94,647% | 0,021706 | 94,529% | 5/7 |
| IQ4_XS | 16,736 GB | 0,023972 | 93,588% | 0,030353 | 93,333% | 5/7 |
| Q3_K_M | 15,287 GB | 0,065676 | 90,039% | 0,075044 | 90,020% | 5/7 |

Todas las variantes obtienen 5/7 en la comprobacion de respuestas. El repositorio incluye ademas graficos de KL media y top-1 frente a tamano de fichero (`accuracy-mean-kl-dark.png`, `accuracy-top1-dark.png`) y un `BENCHMARKS.md` con todas las comparaciones.

## Requisitos de hardware

- VRAM estimada: entre 15,3 GB (Q3_K_M) y 32,6 GB (Q8_0) solo para los pesos; hay que sumar el contexto KV cache para 32K tokens.
- Guia de la model card: 24 GB de VRAM para Q3_K_M con contexto de 32K; 32 GB para Q5_K_M con 32K; 48 GB para Q8_0 con 32K.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX A6000 (48 GB) para las variantes grandes; RTX 4090 (24 GB) o similar para Q3_K_M.
- Cabe en GPU de consumo: si, con la variante Q3_K_M (15,3 GB) en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (build `b8730` o superior, con `-DGGML_CUDA=ON` para CUDA); `llama-completion` para texto y `llama-mtmd-cli` para multimodal. Otras herramientas compatibles con GGUF (Ollama, servidores compatibles con OpenAI) no se mencionan explicitamente en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano total del repositorio: 274,2 GB (incluye todas las cuantizaciones, mmproj, imatrix y graficos).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, la unica comparacion posible es con el modelo base sin cuantizar `google/gemma-4-31B` (mismos 30.697.345.596 parametros, licencia Apache 2.0 segun esta ficha, pesos originales presumiblemente en BF16/safetensors), frente al cual esta publicacion ofrece versiones GGUF de menor tamano con fidelidad medida en la tabla de benchmarks anterior. No hay datos disponibles sobre otros modelos de ~30B (por ejemplo, familias Qwen, Llama o Mistral) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; la model card no publica evaluaciones de factualidad.
- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano u otros idiomas no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben respetar los ficheros `LICENSE` y `NOTICE` del repositorio; conviene verificar la licencia del modelo base `google/gemma-4-31B` de forma independiente.
- La torre de vision no esta incluida en los pesos GGUF principales; para multimodal hay que cargar los ficheros `mmproj` aparte.
- Requiere llama.cpp `b8730` o superior; versiones anteriores pueden no ser compatibles.
- La cuantizacion Q3_K_M reduce la fidelidad de forma apreciable (KL 0,065676 y top-1 90,039% en WikiText-2), por lo que no es recomendable para tareas sensibles a la precision.
- El repositorio ocupa 274,2 GB en total; descargar solo el fichero de cuantizacion necesario.
- No hay informacion sobre tool calling, agentes ni modo thinking; no asumir su disponibilidad sin verificar en el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio del modelo.
