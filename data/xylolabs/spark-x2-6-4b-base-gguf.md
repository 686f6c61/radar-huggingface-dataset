# Xylolabs/Spark-X2.6-4B-Base-GGUF

## Resumen

Spark-X2.6-4B-Base-GGUF es el repositorio de cuantizaciones GGUF del modelo base XHToken/Spark-X2.6-4B-Base, publicado por Xylolabs. Se trata de un modelo de generacion de texto de 4.112.079.360 parametros (aproximadamente 4,1 B) distribuido en formato GGUF para su ejecucion con llama.cpp, con calibracion imatrix y un rango de cuantizaciones que va desde IQ1_S (1,22 GB) hasta Q8_0 (4,38 GB).

El modelo resuelve el problema de desplegar un LLM de ~4 B en hardware modesto: con la cuantizacion Q8_0 (4,4 GB) la model card indica que cabe en GPUs de 8 GB o superiores y en Macs con Apple Silicon con hasta 32K de contexto. La relevancia practica esta en la disponibilidad de 18 variantes de cuantizacion con metricas objetivas de degradacion (divergencia KL y acuerdo top-1 frente a la referencia BF16), lo que permite elegir el compromiso tamano/calidad segun el presupuesto de memoria.

La licencia es Apache 2.0 y el repositorio acumula 20.590 descargas. Los metadatos del Hub no declaran idiomas soportados ni longitud de contexto oficial; el dato de 32K proviene de la seccion de hardware de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | 4.112.079.360 (~4,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K segun la model card (con Q8_0, 4,4 GB) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), calibracion imatrix |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base XHToken/Spark-X2.6-4B-Base en la documentacion proporcionada: no se detalla si emplea atencion estandar, atencion lineal u otra variante, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco se especifican los datos de entrenamiento (numero de tokens, composicion del dataset) ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La informacion disponible se refiere exclusivamente al proceso de cuantizacion: Xylolabs genera cuantizaciones GGUF calibradas con imatrix para llama.cpp, partiendo del commit `ec7af5e1` del modelo base. El repositorio incluye metricas de fidelidad frente a una referencia GGUF en BF16, evaluadas sobre WikiText-2 y prosa reservada (held-out), lo que permite cuantificar la perdida de calidad de cada nivel de compresion.

## Capacidades

- Generacion de texto en modo conversacional (el repositorio incluye la etiqueta `conversational`).
- Ejecucion local mediante llama.cpp, con compatibilidad declarada con endpoints (`endpoints_compatible`).
- Rango de cuantizaciones desde 1,22 GB (IQ1_S) hasta 4,38 GB (Q8_0), lo que permite ajustar memoria y calidad.
- Contexto de hasta 32K tokens segun la model card (con la variante Q8_0).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en portatil o Mac con Apple Silicon: usar Q4_K_M (2,60 GB) o Q8_0 (4,38 GB) con llama.cpp para generar texto sin conexion, aprovechando que cabe en 8 GB de memoria unificada con contexto de hasta 32K.
- Prototipado rapido de aplicaciones de chat: la etiqueta `conversational` y la compatibilidad con endpoints permiten levantar un servidor llama.cpp y consumirlo como API compatible con OpenAI para pruebas de producto.
- Despliegue en GPU de gama de entrada (8 GB): con Q5_K_M (2,98 GB) o Q6_K (3,38 GB) queda margen de VRAM para cache KV y lotes de generacion.
- Evaluacion de compromiso calidad/memoria: las tablas de divergencia KL y acuerdo top-1 permiten seleccionar la cuantizacion minima aceptable para un caso concreto (por ejemplo, IQ3_M con 84,41 % de top-1 en WikiText-2 frente a Q8_0 con 98,44 %).
- Generacion de texto por lotes en CPU: las variantes IQ2_M (1,64 GB) o Q2_K (1,79 GB) reducen el coste de memoria en servidores sin GPU a cambio de una perdida medible de fidelidad (73,36 % y 73,60 % de top-1 en WikiText-2).
- Integracion en pipelines de CI para pruebas de regresion de cuantizaciones: comparar las metricas KL/top-1 publicadas contra nuevas calibraciones imatrix.
- Aplicaciones embebidas con restricciones severas de memoria: IQ1_S (1,22 GB) es la variante mas pequena, aunque su fidelidad es baja (17,57 % de top-1 en WikiText-2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,22 GB | 4,099004 | 17,57 % | 4,895818 | 10,64 % |
| IQ1_M | 1,28 GB | 2,994779 | 28,91 % | 2,730368 | 24,28 % |
| IQ2_XXS | 1,39 GB | 1,264873 | 51,68 % | 1,279886 | 48,22 % |
| IQ2_XS | 1,49 GB | 0,732392 | 62,47 % | 0,767531 | 59,72 % |
| IQ2_S | 1,55 GB | 0,473658 | 69,50 % | 0,503036 | 67,25 % |
| IQ2_M | 1,64 GB | 0,339654 | 73,36 % | 0,336274 | 72,43 % |
| Q2_K | 1,79 GB | 0,342462 | 73,60 % | 0,327963 | 72,89 % |
| IQ3_XXS | 1,80 GB | 0,190407 | 79,71 % | 0,168019 | 80,67 % |
| IQ3_S | 1,98 GB | 0,129571 | 83,03 % | 0,107366 | 84,42 % |
| IQ3_M | 2,04 GB | 0,111013 | 84,41 % | 0,092525 | 85,75 % |
| Q3_K_M | 2,17 GB | 0,086883 | 86,20 % | 0,073539 | 86,87 % |
| IQ4_XS | 2,38 GB | 0,039405 | 90,56 % | 0,031179 | 91,35 % |
| Q4_K_S | 2,43 GB | 0,037025 | 90,67 % | 0,031269 | 91,32 % |
| IQ4_NL | 2,48 GB | 0,037388 | 90,72 % | 0,030466 | 91,49 % |
| Q4_K_M | 2,60 GB | 0,032443 | 91,21 % | 0,026768 | 92,02 % |
| Q5_K_M | 2,98 GB | 0,010625 | 94,84 % | 0,007802 | 95,36 % |
| Q6_K | 3,38 GB | 0,005166 | 96,63 % | 0,002594 | 97,25 % |
| Q8_0 | 4,38 GB | 0,001883 | 98,44 % | 0,000674 | 98,93 % |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,22 GB (IQ1_S) y 4,38 GB (Q8_0) solo para los pesos; hay que anadir la cache KV, cuyo tamano exacto no se detalla.
- GPU recomendadas: no se especifican modelos concretos. La model card afirma que cabe en GPUs de 8 GB o superiores y en Macs con Apple Silicon con hasta 32K de contexto usando Q8_0 (4,4 GB).
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM; las variantes Q4_K_M (2,60 GB) y Q5_K_M (2,98 GB) dejan margen amplio para cache KV.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Spark-X2.6-4B-Base-GGUF:Q4_K_M`), y por el formato GGUF cualquier runtime compatible (por ejemplo Ollama o servidores llama.cpp). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento de Spark-X2.6-4B-Base con alternativas de ~4 B (como Qwen3-4B, Llama 3.2 3B o Gemma 3 4B). La comparacion se limita a parametros, licencia y disponibilidad segun la informacion disponible:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.6-4B-Base-GGUF | ~4,1 B | hasta 32K (segun model card) | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de ~3-4 B | no disponible | no disponible | no disponible | no disponible |

No disponible la comparativa de rendimiento frente a modelos de la misma categoria.

## Limitaciones y advertencias

- Es un modelo base: no se documenta alineacion (RLHF/DPO) ni ajuste de instrucciones, por lo que la calidad conversacional puede no estar garantizada pese a la etiqueta `conversational`.
- Las cuantizaciones extremas (IQ1_S, IQ1_M) muestran una degradacion severa: acuerdo top-1 del 17,57 % y 28,91 % en WikiText-2, lo que las hace inadecuadas para uso en produccion.
- No se especifican idiomas soportados; no hay garantia de buen rendimiento en castellano ni en otros idiomas distintos del ingles.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- La longitud de contexto de 32K solo se cita en la seccion de hardware y condicionada a Q8_0; no se confirma en metadatos ni en la model card como especificacion oficial.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base XHToken/Spark-X2.6-4B-Base por si anaden restricciones.
- El repositorio ocupa 39,0 GB porque contiene las 18 variantes; descargar solo la cuantizacion necesaria.
- No hay informacion sobre tool calling ni soporte de agentes, lo que limita su uso en pipelines que requieran function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets/calibracion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
