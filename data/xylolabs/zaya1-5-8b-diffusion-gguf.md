# Xylolabs/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-GGUF es la version cuantizada del modelo Zyphra/ZAYA1.5-8B-Diffusion, un modelo de lenguaje de ~8.840 millones de parametros distribuido en formato GGUF para su uso con llama.cpp. La cuantizacion la realiza Xylolabs mediante OBS/GPTQ, orientada a inferencia autorregresiva en la implementacion de llama.cpp.

El paquete incluye diez variantes de cuantizacion que abarcan desde Q8_0 (9,527 GB, 8,62 BPW) hasta Q3_K_S (4,168 GB, 3,77 BPW), y el repositorio ocupa 59,3 GB en total. Los metadatos del Hub etiquetan el modelo base como MoE ("moe") y enlazan un hermano en FP4 (NVFP4), ademas de la relacion de cuantizacion con el modelo original.

Resulta relevante porque permite ejecutar un modelo de 8,8B con capacidades conversacionales en hardware de consumo, dado que la variante Q4_K_M ocupa 5,612 GB. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (segun etiqueta "moe" de la model card); detalles internos no disponibles |
| Parametros totales | 8.840.069.624 (~8,84B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S (Q2_K no publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp |

## Arquitectura y entrenamiento

La model card identifica el modelo base como Zyphra/ZAYA1.5-8B-Diffusion y lo etiqueta con "moe", lo que indica una arquitectura de mezcla de expertos con ~8,84B parametros totales. No se proporciona informacion sobre parametros activos, capas, dimensiones ocultas, ni sobre el numero y tamano de los expertos.

Xylolabs aplica cuantizacion OBS/GPTQ (basada en optimizacion de redondeo y reconstruccion de pesos) para producir los ficheros GGUF, con un fichero de tabla de importancias imatrix. No se han publicado en la informacion disponible los datos de entrenamiento del modelo original (tokens, composicion del corpus, si hubo RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation y etiqueta "conversational").
- Inferencia autorregresiva en llama.cpp mediante cuantizaciones K-quant e I-quant.
- Compatible con endpoints de inferencia (etiqueta endpoints_compatible).
- Capacidades de razonamiento, codigo, matematicas y soporte multilingue: no disponibles en la informacion proporcionada.
- Tool calling y capacidades de agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: las variantes Q4_K_M (5,612 GB) y Q5_K_M (6,470 GB) permiten ejecutar un modelo de 8,8B en una GPU con 8 GB de VRAM, adecuado para chatbots personales o prototipos sin conexion.
- Despliegue en entornos sin GPU: las variantes Q3_K_S (4,168 GB) y Q3_K_M (4,553 GB) caben en memoria de CPU y permiten servir generacion de texto en equipamiento modesto, en linea con la indicacion de la model card de uso para "memory-limited setups".
- Evaluacion rapida en pipelines de desarrollo: la unica dependencia es llama.cpp, de modo que un equipo puede ejecutar `llama-cli -hf ...` para comparar cualidad y velocidad frente a otros modelos de 8B.
- Estudio y benchmarking de cuantizacion: la model card publica una tabla de acierto por cuantizacion (por ejemplo, Q8_0 obtiene 19/33 + 5/7 y BF16 19/33 + 6/7), util para medir la perdida de calidad frente a memoria ocupada.
- Servidor de API interno: al ser compatible con endpoints y con llama.cpp, puede integrarse en un servidor interno de inferencia para tareas de texto en produccion de bajo coste.
- Generacion de textos sin datos fuera del dispositivo: ejecutar el modelo en local es adecuado cuando los datos no deben salir de la infraestructura y el modelo puede copiarse libremente gracias a su licencia Apache 2.0.

## Benchmarks y rendimiento

La unica evaluacion publicada es la "answer check" interna del autor de la cuantizacion.

| Cuantizacion | Tamano | BPW | Answer check |
|---|---:|---:|---:|
| Q8_0 | 9,527 GB | 8,62 | 19/33 + 5/7 |
| Q6_K | 7,389 GB | 6,69 | 19/33 + 5/7 |
| Q5_K_M | 6,470 GB | 5,85 | 19/33 + 6/7 |
| Q5_K_S | 6,289 GB | 5,69 | 19/33 + 6/7 |
| Q4_K_M | 5,612 GB | 5,08 | 18/33 + 5/7 |
| Q4_K_S | 5,307 GB | 4,80 | 18/33 + 7/7 |
| IQ4_XS | 5,055 GB | 4,57 | 19/33 + 5/7 |
| Q3_K_L | 4,877 GB | 4,41 | 19/33 + 6/7 |
| Q3_K_M | 4,553 GB | 4,12 | 21/33 + 7/7 |
| Q3_K_S | 4,168 GB | 3,77 | 20/33 + 6/7 |
| BF16 (referencia) | — | — | 19/33 + 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de cache KV): de 4,17 GB (Q3_K_S) a 9,53 GB (Q8_0); Q4_K_M requiere 5,61 GB.
- GPU recomendadas: no hay datos especificos publicados; por tamano de pesos, modelos de 8 GB de VRAM como RTX 3070/4060 pueden ejecutar Q4_K_M, y tarjetas de 12-16 GB (RTX 4070, RTX 4080/4090) ejecutan hasta Q8_0 con margen.
- Cabe en GPU de consumo: si, al menos para las variantes Q3_K_S a Q6_K.
- Opciones de despliegue: llama.cpp (CLI y servidor), con soporte de `llama-cli -hf` y `--ngl 99` para descargar todas las capas a GPU; tambien disponibles como paquete hermano NVFP4 para hardware compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---:|---|---|
| ZAYA1.5-8B-Diffusion-GGUF | 8,84B | No disponible | GGUF | Apache 2.0 |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | 8,84B | No disponible | safetensors (base) | Apache 2.0 |
| Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4 | 8,84B | No disponible | NVFP4 | Apache 2.0 |

No hay mas modelos comparables identificados en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado datos de sesgos, evaluaciones de seguridad ni de alineacion en la informacion disponible.
- Riesgo de alucinacion: no se ha publicado informacion al respecto; por tratarse de un modelo de generacion de texto de 8B, debe validarse en produccion.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento en castellano.
- Las cuantizaciones por debajo de 4,5 BPW (Q3_K_L, Q3_K_M y Q3_K_S) se indican en la model card como destinadas a entornos con poca memoria y pueden degradar la calidad frente a BF16.
- La "answer check" es una evaluacion interna del autor (33 + 7 preguntas) y no sustituye a un benchmark estandar; no hay datos de MMLU, HumanEval o GSM8K.
- La cuantizacion se ha realizado con OBS/GPTQ; no hay garantia de paridad exacta con el modelo base BF16.
- Licencia Apache 2.0 heredada del modelo base; no se especifican restricciones adicionales en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Modelo hermano NVFP4: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/zaya1.5-8b-diffusion-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de evaluacion del repositorio: BENCHMARKS.md, accuracy-by-size.csv y MANIFEST (en la raiz del repositorio)
