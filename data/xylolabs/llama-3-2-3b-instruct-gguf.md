# Xylolabs/Llama-3.2-3B-Instruct-GGUF

## Resumen

Llama-3.2-3B-Instruct-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer decoder-only de 3.212.749.888 parametros (3,2B) afinado para instrucciones, y esta ficha distribuye versiones comprimidas desde IQ1_S (0,87 GB) hasta Q8_0 (3,42 GB), pasando por la familia K-quant y las cuantizaciones IQ de llama.cpp.

El problema que resuelve es el despliegue de un modelo instructivo de 3B en hardware modesto: con Q4_K_M (2,02 GB) se obtiene un 92,72 % de coincidencia top-1 con la referencia BF16 en WikiText-2, y con Q8_0 (3,42 GB) se alcanza el 98,68 %. Segun la model card, cabe en GPU de 6 GB o superiores y en Macs con Apple Silicon con hasta 32K de contexto usando la variante Q8_0.

Es relevante porque permite ejecutar un modelo conversacional de la familia Llama 3.2 en portatiles, equipos de escritorio y entornos sin GPU dedicada, con metricas de degradacion publicadas por cuantizacion (KL divergence y top-1 frente a BF16), lo que facilita elegir el compromiso tamano/calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.888 (3,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card (con Q8_0) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible (la model card no los detalla; hereda los del modelo base) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamano del repo | 29,9 GB (todas las cuantizaciones) |
| Calibracion | imatrix |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct (commit 0cb88a4f) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 3,2B parametros de la familia Llama 3.2, afinado para instrucciones por Meta. Esta publicacion de Xylolabs no reentrena el modelo: convierte los pesos a GGUF y los cuantiza con calibracion imatrix, generando variantes desde 1 bit (IQ1_S) hasta 8 bits (Q8_0). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica destacable de esta ficha es la calibracion imatrix (importance matrix) aplicada a las cuantizaciones IQ y K-quant, que reduce la perdida de calidad en bitrates bajos. La model card publica metricas de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa reservada, con KL divergence media y coincidencia top-1, lo que permite comparar objetivamente cada nivel de cuantizacion.

## Capacidades

- Generacion de texto conversacional en modo instruct (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones en un modelo de 3,2B de la familia Llama 3.2 Instruct.
- Generacion de codigo y matematicas basicas, heredadas del modelo base (no se detallan capacidades especificas en la model card).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecucion local mediante llama.cpp (llama-cli, llama-server) y ecosistemas que consumen GGUF.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil: con Q4_K_M (2,02 GB) se puede ejecutar en una GPU de 6 GB o en CPU con llama.cpp, manteniendo un 92,72 % de coincidencia top-1 con BF16 en WikiText-2, adecuado para chat y resumen de documentos.
- Prototipado rapido de aplicaciones de texto: la variante Q8_0 (3,42 GB) ofrece un 98,68 % de coincidencia top-1 con la referencia, por lo que sirve para validar prompts y flujos antes de pasar a un modelo mayor.
- Despliegue en Macs con Apple Silicon: la model card indica que cabe en Macs con Apple Silicon hasta 32K de contexto usando Q8_0, lo que permite asistentes locales con ventanas largas sin GPU dedicada.
- Clasificacion y extraccion de informacion en pipelines offline: con IQ3_M (1,60 GB) y un 87,55 % de top-1 se obtiene un modelo ligero para tareas de etiquetado o extraccion por lotes en entornos sin conexion.
- Educacion y experimentacion con cuantizacion: la tabla de KL divergence y top-1 por cuantizacion permite estudiar el efecto de la compresion en un modelo de 3B con datos reproducibles.
- Generacion de texto en entornos con restricciones de memoria: IQ2_M (1,23 GB) o IQ3_XXS (1,35 GB) permiten ejecutar el modelo en dispositivos con menos de 2 GB de VRAM, con la perdida de calidad documentada en la tabla.
- Integracion en servidores llama.cpp: el formato GGUF y la compatibilidad con llama-cli (-hf Xylolabs/Llama-3.2-3B-Instruct-GGUF:Q4_K_M) facilitan exponer el modelo como API local en aplicaciones internas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (KL divergence media y coincidencia top-1 frente a la referencia BF16) en WikiText-2 y en prosa reservada:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 0,87 GB | 2,506769 | 34,17 % | 3,022378 | 23,54 % |
| IQ1_M | 0,92 GB | 1,566647 | 48,55 % | 2,053456 | 36,45 % |
| IQ2_XXS | 1,02 GB | 0,850036 | 60,91 % | 1,262626 | 49,00 % |
| IQ2_XS | 1,10 GB | 0,559438 | 67,37 % | 0,839047 | 58,93 % |
| IQ2_S | 1,15 GB | 0,428586 | 70,57 % | 0,611968 | 64,08 % |
| IQ2_M | 1,23 GB | 0,336567 | 74,09 % | 0,448477 | 68,84 % |
| IQ3_XXS | 1,35 GB | 0,171614 | 81,09 % | 0,267422 | 75,87 % |
| Q2_K | 1,36 GB | 0,325052 | 74,29 % | 0,491366 | 66,85 % |
| IQ3_S | 1,54 GB | 0,102076 | 85,58 % | 0,162659 | 81,03 % |
| IQ3_M | 1,60 GB | 0,072011 | 87,55 % | 0,109943 | 84,41 % |
| Q3_K_M | 1,69 GB | 0,059207 | 88,29 % | 0,090798 | 84,63 % |
| IQ4_XS | 1,83 GB | 0,026521 | 91,81 % | 0,041784 | 89,55 % |
| IQ4_NL | 1,92 GB | 0,025938 | 91,86 % | 0,040365 | 89,72 % |
| Q4_K_S | 1,93 GB | 0,022471 | 92,53 % | 0,033763 | 90,36 % |
| Q4_K_M | 2,02 GB | 0,020474 | 92,72 % | 0,031131 | 90,67 % |
| Q5_K_M | 2,32 GB | 0,007542 | 95,61 % | 0,012022 | 94,28 % |
| Q6_K | 2,64 GB | 0,003542 | 97,02 % | 0,005878 | 95,75 % |
| Q8_0 | 3,42 GB | 0,000587 | 98,68 % | 0,001137 | 98,23 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,87 GB (IQ1_S) y 3,42 GB (Q8_0) solo para los pesos; a anadir la memoria del contexto KV cache.
- La model card indica que cabe en GPU de 6 GB o superiores y en Macs con Apple Silicon hasta 32K de contexto usando Q8_0 (3,4 GB).
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada; por tamano, cualquier GPU consumer con 6 GB o mas (por ejemplo, RTX 3060 6 GB y superiores de la gama RTX) es compatible segun el dato de la model card.
- Cabe en GPU consumer: si, segun la model card, en GPU de 6 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y cualquier runtime compatible con GGUF; la model card menciona endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-Instruct-GGUF | 3,2B | hasta 32K (segun model card) | GGUF (18 cuantizaciones) | Llama 3.2 Community License | Cuantizaciones calibradas con imatrix y metricas KL/top-1 publicadas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | no disponible en esta ficha | safetensors | Llama 3.2 Community License | Modelo base original en BF16 |
| Otras cuantizaciones GGUF de Llama-3.2-3B-Instruct | 3,2B | depende del modelo base | GGUF | Llama 3.2 Community License | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de baja precision (IQ1_S a IQ2_M) presentan una degradacion notable: IQ1_S solo alcanza un 34,17 % de coincidencia top-1 en WikiText-2 y un 23,54 % en prosa reservada, por lo que no son recomendables para produccion.
- Riesgo de alucinacion inherente a un modelo de 3,2B; la cuantizacion agrava la perdida de fidelidad respecto a BF16, especialmente por debajo de Q4.
- Idiomas soportados no disponibles en la informacion proporcionada; no se garantiza un rendimiento multilingue uniforme.
- Restricciones de licencia: Llama 3.2 Community License, con Acceptable Use Policy en USE_POLICY.md; es necesario revisar ambas para uso comercial.
- El modelo base es un modelo de 3,2B, con capacidad limitada de razonamiento y codigo frente a modelos de mayor tamano.
- El repositorio ocupa 29,9 GB en total por incluir todas las cuantizaciones; conviene descargar solo la variante necesaria.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K), solo metricas de fidelidad de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE.txt (en el repositorio de Hugging Face)
- Acceptable Use Policy: USE_POLICY.md (en el repositorio de Hugging Face)
