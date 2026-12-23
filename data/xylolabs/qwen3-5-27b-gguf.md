# Xylolabs/Qwen3.5-27B-GGUF

## Resumen

Xylolabs/Qwen3.5-27B-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo base Qwen/Qwen3.5-27B, publicado por Xylolabs Inc. Su proposito es ofrecer versiones comprimidas del modelo de 27.320.697.856 parametros (unos 27,3 mil millones) listas para ejecutarse en llama.cpp, desde IQ1_S hasta Q8_0, cubriendo 18 niveles de cuantizacion distintos. El repositorio incluye pesos MTP nativos embebidos y proyectores de vision en Q8_0 y BF16, lo que indica que el modelo base es multimodal (texto y vision).

La relevancia practica de esta publicacion radica en que permite ejecutar un modelo de 27B en hardware de consumo: la variante Q4_K_M ocupa 16,811 GB y cabe en GPU de 24 GB o en Macs con Apple Silicon de 32 GB, mientras que Q8_0 (29,047 GB) requiere 48 GB o mas. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite comparar objetivamente el coste en precision de cada nivel de compresion. El repositorio acumula 27.808 descargas y esta licenciado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-27B; detalles de atencion y capas no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (18 niveles), calibradas con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); proyectores de vision en Q8_0 y BF16 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones de atencion. Lo que si se documenta es el proceso de cuantizacion: se trata de cuantizaciones GGUF calibradas con imatrix (importance matrix), generadas a partir de Qwen/Qwen3.5-27B mediante la herramienta de Xylolabs (tensix-bfp-gptq). Las cuantizaciones incluyen pesos MTP (multi-token prediction) nativos embebidos en los 18 niveles, y el repositorio proporciona proyectores de vision Q8_0 y BF16 para entrada multimodal.

La calibracion con imatrix es relevante porque ajusta la asignacion de bits segun la importancia de cada tensor, lo que explica que IQ4_NL (15,948 GB) y Q4_K_S (15,825 GB) mantengan un acuerdo top-1 cercano al 95% frente a BF16 pese a la compresion. El autor publica graficas de divergencia KL media y acuerdo top-1 por tamano de fichero, ademas de un BENCHMARKS.md con comparativas frente a cuantizaciones rivales.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repositorio).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-27B, aunque no se detallan en la model card.
- Multimodalidad: el repositorio incluye proyectores de vision (mmproj) en Q8_0 y BF16, lo que habilita entrada de imagenes mediante `llama-mtmd-cli`.
- Prediccion multi-token (MTP): los pesos MTP nativos estan embebidos en los 18 niveles de cuantizacion, lo que puede habilitar decodificacion especulativa en llama.cpp.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue en infraestructura de inferencia gestionada.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub esta vacio).

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de 24 GB: usar Q4_K_M (16,811 GB) con `llama-cli -hf Xylolabs/Qwen3.5-27B-GGUF:Q4_K_M` permite ejecutar un modelo de 27B con un acuerdo top-1 del 95,31% frente a BF16, adecuado para asistentes de codigo y chat sin depender de la nube.
- Despliegue en Mac con Apple Silicon de 32 GB: la misma cuantizacion Q4_K_M cabe en memoria unificada, lo que habilita prototipado y evaluacion de un modelo de 27B en portatiles.
- Analisis de imagenes y documentos: combinando el modelo con `mmproj-Qwen3.5-27B-Q8_0.gguf` mediante `llama-mtmd-cli` se pueden procesar capturas, diagramas o documentos escaneados en flujos de extraccion de informacion.
- Servidores con 48 GB o mas de VRAM: la variante Q8_0 (29,047 GB) ofrece un acuerdo top-1 del 98,80% en WikiText-2 y del 98,72% en el conjunto held-out, apropiada para tareas sensibles a la precision como generacion de codigo en produccion o resumenes tecnicos.
- Entornos con memoria muy restringida: las variantes IQ2_M (10,268 GB) o Q2_K (10,865 GB) permiten ejecutar el modelo en GPU de 12 GB con un acuerdo top-1 del 83,67% y 85,60% respectivamente, utiles para clasificacion, extraccion de entidades o borradores de bajo riesgo.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y top-1 por nivel, lo que permite a un equipo de investigacion elegir el punto de equilibrio tamano/precision para su hardware concreto antes de desplegar.
- Decodificacion especulativa: los pesos MTP embebidos permiten experimentar con tecnicas de aceleracion en llama.cpp para reducir latencia en generacion autoregresiva.

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 (`-ngl 99 -c 512`, WikiText-2 con 80 chunks y 40 chunks held-out). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,0033 | 98,80% | 0,0007 | 98,72% |
| Q6_K | 22,431 GB | 0,0061 | 97,96% | 0,0019 | 98,06% |
| Q5_K_M | 19,536 GB | 0,0074 | 97,25% | 0,0041 | 97,19% |
| Q4_K_M | 16,811 GB | 0,0159 | 95,31% | 0,0138 | 95,47% |
| IQ4_NL | 15,948 GB | 0,0178 | 94,87% | 0,0186 | 94,54% |
| Q4_K_S | 15,825 GB | 0,0178 | 94,71% | 0,0166 | 95,23% |
| IQ4_XS | 15,309 GB | 0,0188 | 94,79% | 0,0185 | 94,35% |
| Q3_K_M | 13,501 GB | 0,0460 | 90,92% | 0,0556 | 91,36% |
| IQ3_M | 12,844 GB | 0,0538 | 90,53% | 0,0629 | 90,35% |
| IQ3_S | 12,683 GB | 0,0527 | 90,68% | 0,0622 | 90,30% |
| IQ3_XXS | 11,450 GB | 0,0987 | 87,36% | 0,0924 | 88,11% |
| Q2_K | 10,865 GB | 0,1215 | 85,60% | 0,1678 | 83,68% |
| IQ2_M | 10,268 GB | 0,1490 | 83,67% | 0,1743 | 83,57% |
| IQ2_S | 9,626 GB | 0,1980 | 81,47% | 0,2303 | 81,39% |
| IQ2_XS | 9,354 GB | 0,2096 | 80,97% | 0,2511 | 80,58% |
| IQ2_XXS | 8,696 GB | 0,2933 | 77,48% | 0,3326 | 76,82% |
| IQ1_M | 7,894 GB | 0,5008 | 70,72% | 0,5757 | 69,64% |
| IQ1_S | 7,413 GB | 0,7389 | 64,30% | 0,7864 | 64,64% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,413 GB (IQ1_S) y 29,047 GB (Q8_0) solo para los pesos; hay que sumar el contexto KV, cuyo tamano depende de la longitud de contexto y no esta documentado.
- GPU recomendadas: 24 GB o mas para Q4_K_M (16,811 GB) y cuantizaciones inferiores; 48 GB o mas para Q8_0 (29,047 GB). El autor menciona explicitamente GPU de 24 GB+ y Macs con Apple Silicon de 32 GB para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (por ejemplo RTX 3090, RTX 4090) con Q4_K_M o inferiores; en tarjetas de 12 GB solo con IQ2_M, Q2_K o inferiores, con perdida notable de precision (top-1 por debajo del 86%).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para multimodal), y por el tag `endpoints_compatible`, infraestructura de endpoints gestionados. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni de Qwen3.5-27B en BF16 ni de cuantizaciones rivales; el autor enlaza un BENCHMARKS.md con comparativas que no se ha podido consultar). Los unicos puntos de referencia son las metricas internas del propio repositorio frente a BF16, recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision medible: por debajo de Q4_K_M el acuerdo top-1 cae por debajo del 95%, y en IQ2/IQ1 baja del 85% y del 71% respectivamente, lo que desaconseja su uso en tareas sensibles.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en idiomas distintos del ingles; el campo de idiomas del Hub esta vacio.
- La longitud de contexto no esta documentada en el repositorio; hay que consultar la model card del modelo base Qwen/Qwen3.5-27B para planificar el consumo de KV cache.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-27B, ya que la cuantizacion hereda sus obligaciones.
- El repositorio ocupa 251,1 GB en total por contener los 18 niveles mas los proyectores; descargar solo la variante necesaria evita consumo innecesario de disco y ancho de banda.
- Las metricas publicadas (KL y top-1 sobre WikiText-2) miden fidelidad frente a BF16, no calidad absoluta en tareas downstream; no sustituyen a una evaluacion propia en el caso de uso concreto.
- El autor indica que los pesos MTP estan embebidos, pero no documenta como activarlos ni que ganancia de latencia ofrecen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF/blob/main/accuracy-by-size.csv
