# Xylolabs/Qwen3-4B-Thinking-2507-GGUF

## Resumen
Xylolabs/Qwen3-4B-Thinking-2507-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-4B-Thinking-2507, un transformer denso de aproximadamente 4.022 millones de parametros (4,02B) orientado a generacion de texto con modo de razonamiento extendido ("thinking"). El repositorio lo publica Xylolabs y esta calibrado con imatrix para su uso en llama.cpp, cubriendo un rango de cuantizacion que va desde IQ1_S (1,06 GB) hasta Q8_0 (4,28 GB).

El valor del repositorio es permitir ejecutar un modelo de 4B con razonamiento explicito en hardware muy modesto: la variante Q4_K_M ocupa 2,50 GB con un 92,47 % de coincidencia top-1 frente a la referencia BF16, y Q8_0 (4,28 GB) alcanza el 98,28 %. La model card indica que con Q8_0 cabe en GPUs de 8 GB o superiores y en Macs con Apple Silicon hasta 32K de contexto.

Es relevante ahora porque combina la familia Qwen3 Thinking (licencia Apache 2.0, uso comercial permitido) con cuantizaciones calibradas que documentan degradacion medida (KL y top-1) en cada nivel, lo que permite elegir el punto de equilibrio entre tamanos de 1,06 GB y 4,28 GB. El repo pesa 37,0 GB en total por acumular todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 (4,02B) segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K indicado en la model card para Q8_0 |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); variantes de 1,06 GB a 4,28 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 4,02B de parametros y este repositorio no entrena ni ajusta el modelo: produce cuantizaciones GGUF calibradas con imatrix a partir de Qwen/Qwen3-4B-Thinking-2507 (referencia de revision `768f209d`). La cuantizacion con imatrix usa estadisticas de importancia por columna/neurona obtenidas de datos de calibracion, lo que mejora la preservacion de pesos relevantes en niveles bajos de precision frente a la cuantizacion no calibrada.

La model card documenta la evaluacion de cada variante midiendo divergencia KL media y acuerdo top-1 frente a la referencia BF16 GGUF, tanto en WikiText-2 como en prosa reservada (held-out). No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO; tampoco se describen innovaciones internas de la arquitectura del Qwen3-4B-Thinking-2507. El tag `imatrix`, `quantized` y `conversational` confirma unicamente el proceso de cuantizacion y el uso previsto.

## Capacidades
- Generacion de texto conversacional (tag `conversational`) y de un solo turno, con el modo de razonamiento del modelo base Qwen3-4B-Thinking-2507 (etiquetas think gestionadas por la plantilla de chat).
- Razonamiento multi-paso: el modelo base esta orientado a Thinking, por lo que produce trazas de razonamiento antes de la respuesta final.
- Generacion de codigo y matemáticas (heredadas del modelo base, no medidas de forma independiente en esta ficha).
- Soporte de contexto largo hasta 32K segun la model card (variante Q8_0 sobre 8 GB de hardware).
- Ejecucion local en llama.cpp con `llama-cli -hf`, compatible con endpoints.
- Eleccion granular de cuantizacion para ajustar calidad frente a memoria (18 variantes documentadas).
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada para este repositorio.

## Casos de uso
- Despliegue local en portatil o sobremesa sin GPU dedicada: usar Q4_K_M (2,50 GB, 92,47 % top-1 en WikiText-2) para obtener respuestas razonadas con calidad cercana a la referencia BF16 en equipos con 8 GB de RAM/VRAM o Macs Apple Silicon.
- Inferencia en GPU de consumo (8 GB o superior): Q8_0 (4,28 GB, 98,28 % top-1) permite mantener hasta 32K de contexto segun la model card, adecuado para asistentes de codigo o chat de larga duracion.
- Servicio en servidor con requisitos estrictos de memoria: IQ4_XS (2,27 GB, 91,54 % top-1) o IQ4_NL (2,38 GB, 91,66 % top-1) reducen huella frente a Q4_K_M con perdida medida de cerca de un punto porcentual de coincidencia top-1.
- Prototipos y testing en CI sobre maquinas con poca RAM: variantes IQ2_M (1,51 GB) o IQ2_S (1,42 GB) permiten validar prompts y flujos de agentes con un modelo de 4B antes de pasar a cuantizaciones superiores.
- Aplicaciones con presupuesto de disco o contenedor muy limitado: IQ1_M (1,13 GB) o IQ1_S (1,06 GB) caben en imagenes minimas, con la advertencia de una degradacion fuerte (top-1 de 45,38 % y 29,41 % respectivamente).
- Integracion en llama.cpp como backend de texto en un pipeline de procesamiento por lotes: la ejecucion mediante `llama-cli` y la compatibilidad con endpoints permite servir el modelo de forma reproducible con un fichero GGUF versionado.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a BF16 GGUF) sobre WikiText-2 y prosa reservada:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,06 GB | 3,025038 | 29,41 % | 3,620272 | 19,70 % |
| IQ1_M | 1,13 GB | 1,808929 | 45,38 % | 2,151873 | 37,33 % |
| IQ2_XXS | 1,25 GB | 1,013193 | 58,86 % | 1,240838 | 53,58 % |
| IQ2_XS | 1,35 GB | 0,604004 | 67,97 % | 0,717815 | 64,81 % |
| IQ2_S | 1,42 GB | 0,495976 | 70,41 % | 0,586079 | 68,02 % |
| IQ2_M | 1,51 GB | 0,379102 | 74,21 % | 0,429158 | 73,43 % |
| Q2_K | 1,67 GB | 0,309184 | 76,69 % | 0,376487 | 74,98 % |
| IQ3_XXS | 1,67 GB | 0,215395 | 80,41 % | 0,241915 | 79,84 % |
| IQ3_S | 1,90 GB | 0,108463 | 85,86 % | 0,118483 | 85,27 % |
| IQ3_M | 1,96 GB | 0,105451 | 86,15 % | 0,111910 | 85,51 % |
| Q3_K_M | 2,08 GB | 0,098871 | 86,38 % | 0,111466 | 86,72 % |
| IQ4_XS | 2,27 GB | 0,034857 | 91,54 % | 0,036137 | 91,71 % |
| IQ4_NL | 2,38 GB | 0,034554 | 91,66 % | 0,035632 | 91,82 % |
| Q4_K_S | 2,38 GB | 0,034398 | 91,89 % | 0,035464 | 91,90 % |
| Q4_K_M | 2,50 GB | 0,029217 | 92,47 % | 0,031708 | 92,19 % |
| Q5_K_M | 2,89 GB | 0,010457 | 95,20 % | 0,012350 | 95,46 % |
| Q6_K | 3,31 GB | 0,004391 | 96,83 % | 0,005375 | 96,82 % |
| Q8_0 | 4,28 GB | 0,001171 | 98,28 % | 0,001327 | 98,22 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden unicamente la fidelidad de la cuantizacion frente a la referencia BF16, no la calidad del modelo base.

## Requisitos de hardware
- VRAM estimada: entre 1,06 GB (IQ1_S) y 4,28 GB (Q8_0) para los pesos; con Q8_0 la model card indica que cabe en GPUs de 8 GB o superiores hasta 32K de contexto, lo que deja aproximadamente 3,7 GB para KV cache y overhead.
- GPUs recomendadas: la model card no especifica modelos concretos; cita de forma generica GPUs de 8 GB+ y Macs con Apple Silicon. Cualquier RTX con 8 GB o mas (por ejemplo 3070, 4060 Ti, 4070) resulta suficiente con Q8_0 a contexto moderado.
- Cabe en consumer GPU: si, en cualquier GPU con 8 GB o mas para Q4_K_M (2,50 GB) y Q8_0 (4,28 GB); las variantes Q4_K_S, IQ4_XS e inferiores caben tambien en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Qwen3-4B-Thinking-2507-GGUF:Q4_K_M`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de estilo OpenAI. Ollama, vLLM o TGI no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles; la model card no publica numeros de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-GGUF | 4,02B | hasta 32K | apache-2.0 | GGUF en llama.cpp | 18 cuantizaciones con KL y top-1 medidos |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4,02B | no disponible en esta ficha | apache-2.0 | Pesos originales (safetensors) | Referencia BF16 de las cuantizaciones |
| Otras cuantizaciones GGUF de Qwen3-4B-Thinking-2507 | 4,02B | no disponible | apache-2.0 (heredada) | GGUF en llama.cpp | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone en la informacion proporcionada de otras alternativas comparables con metricas verificables (por ejemplo, variantes de otros proveedores para el mismo modelo base, o modelos de 4B de otros autores en GGUF); su comparacion detallada queda como no disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base Qwen3 no documenta aqui sus sesgos y la model card de la cuantizacion no los analiza.
- Riesgo de alucinacion: no evaluado en la model card; las metricas publicadas son solo de fidelidad frente a BF16, no de veracidad.
- Degradacion por cuantizacion: niveles IQ1 e IQ2 pierden mucho acuerdo top-1 (IQ1_S: 29,41 % en WikiText-2 y 19,70 % en held-out), por lo que no son recomendables para tareas sensibles a la precision; Q4_K_M en adelante ofrecen acuerdos superiores al 92 %.
- Contexto e idioma: la model card solo indica 32K para Q8_0; el repo no lista idiomas soportados y la evaluacion de KL/top-1 se ha realizado sobre textos en ingles (WikiText-2 y prosa reservada), sin datos para castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial; si se distribuye el modelo, conviene conservar los avisos de licencia del repo y del modelo base.
- El repositorio ocupa 37,0 GB por incluir las 18 variantes: descargar solo el fichero GGUF necesario para evitar llenar el disco.
- No hay evidencia publicada de soporte de tool calling, agentes o vision en esta ficha; cualquier uso de ese tipo debe validarse antes de llevarlo a produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
