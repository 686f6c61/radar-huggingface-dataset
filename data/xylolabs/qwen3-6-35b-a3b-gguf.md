# Xylolabs/Qwen3.6-35B-A3B-GGUF

## Resumen

Xylolabs/Qwen3.6-35B-A3B-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo base Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs para su uso con llama.cpp y el ecosistema ggml. El modelo base tiene 34.660.610.688 parametros (segun metadatos del Hub) y es un modelo de generacion de texto de arquitectura Mixture of Experts (MoE), aunque la model card no detalla el numero de parametros activos.

La aportacion principal de esta release no es el modelo original, sino el conjunto de cuantizaciones optimizadas con imatrix y validadas mediante divergencia KL frente al BF16 de referencia. El repositorio incluye 19 variantes de cuantizacion que van desde 7,484 GB (IQ1_S) hasta 36,845 GB (Q8_0), con metricas de calidad medidas sobre WikiText-2 y un conjunto de texto held-out.

Es relevante ahora porque permite ejecutar un modelo de ~35B parametros en hardware de consumo (hasta 12 GB de VRAM con IQ2_XXS y 64K de contexto) o en estaciones de trabajo de 24-48 GB con cuantizaciones de mayor fidelidad, manteniendo una licencia permisiva Apache-2.0 y compatibilidad con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer; detalles internos no disponibles |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K con Q8_0 en 48 GB o mas; 64K recomendado en 12-32 GB; 32K en Q4_K_M con 24 GB |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_S, IQ2_XXS, IQ2_XS, IQ2_M, Q2_K, IQ3_S, IQ3_XXS, IQ3_M, Q4_K_S, Q3_K_M, IQ4_NL, IQ4_XS-Q8_0, Q4_K-Q8_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B emplea una arquitectura Mixture of Experts (MoE) con 34,7B de parametros totales. La model card del repositorio cuantizado no proporciona informacion sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones arquitectonicas adicionales mas alla de la naturaleza MoE. No se dispone de detalles sobre la dimension de la capa, numero de cabezas de atencion ni tamano del kernel expert.

La release de Xylolabs se ha construido mediante cuantizacion con imatrix (importancia por matriz) y ha sido evaluada frente a un GGUF BF16 del mismo modelo. Las metricas de calidad se expresan como divergencia KL media entre la salida del modelo cuantizado y la del BF16, calculada como promedio de dos conjuntos: WikiText-2 (80 chunks) y texto held-out (40 chunks). El proceso de cuantizacion se ha actualizado el 2026-12-27, reemplazando IQ3_S, Q4_K_S e IQ4_NL por archivos mas cercanos al BF16 en el mismo tamano (KL medio reducido de 0,382 a 0,105, de 0,309 a 0,045 y de 0,217 a 0,033 respectivamente).

## Capacidades

- Generacion de texto conversacional (`conversational` y `text-generation` en los tags del Hub).
- Razonamiento y generacion en ingles y coreano (unico par de idiomas declarados).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`), lo que sugiere soporte de API estilo OpenAI.
- Ejecucion en llama.cpp via CLI o servidor, con soporte de capa GPU (`-ngl 99`).
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.
- La arquitectura MoE del modelo base puede implicar razonamiento multi-paso, pero no esta confirmado explicitamente en la model card.

## Casos de uso

- Despliegue local en hardware de consumo: con IQ2_XXS (9,5 GB) y 12 GB de VRAM se puede ejecutar el modelo con 64K de contexto, lo que permite prototipar asistentes conversacionales en una unica GPU de gama media.
- Servicio conversacional en ingles/coreano: la model card lo marca como `conversational` y soporta ambos idiomas, adecuado para chatbots bilingues en atencion al cliente o soporte interno en organizaciones con mercados en esos idiomas.
- Investigacion en cuantizacion: el repositorio incluye 19 variantes con metricas KL medidas, util como punto de partida para estudiar el equilibrio entre tamano de archivo y fidelidad de salida.
- Inferencia en estaciones de trabajo de 24 GB: con Q4_K_M (22,1 GB) y 32K de contexto se puede ejecutar el modelo completo en una RTX 4090 o A6000 con calidad razonable (KL medio 0,0167).
- Servidor en 48 GB o mas: con Q8_0 (36,8 GB) y 256K de contexto se obtiene la mayor fidelidad de la coleccion (KL medio 0,0047) y contexto extendido, apto para analisis de documentos largos.
- Integracion en pipelines llama.cpp/ggml: el formato GGUF y el comando `llama-cli -hf Xylolabs/Qwen3.6-35B-A3B-GGUF:Q4_K_M` facilitan la adopcion rapida en entornos ya basados en llama.cpp.
- Generacion de codigo o agentes: no hay datos especificos en la informacion disponible que confirmen soporte de tool calling, por lo que no se recomienda como caso de uso principal sin validacion previa.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son metricas de cuantizacion (divergencia KL media frente al BF16 y top-1 match, este ultimo solo referenciado en los enlaces). No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | KL medio | KL WikiText-2 | KL held-out |
|---|---:|---:|---:|---:|
| Xylolabs IQ1_S | 7,484 GB | 0,9392 | 0,9248 | 0,9537 |
| Xylolabs IQ1_M | 8,239 GB | 0,6892 | 0,6734 | 0,7050 |
| Xylolabs IQ2_S | 9,421 GB | 0,5868 | 0,5661 | 0,6076 |
| Xylolabs IQ2_XXS | 9,497 GB | 0,4337 | 0,3996 | 0,4678 |
| Xylolabs IQ2_XS | 10,507 GB | 0,3276 | 0,2890 | 0,3661 |
| Xylolabs IQ2_M | 11,523 GB | 0,1695 | 0,1344 | 0,2045 |
| Xylolabs Q2_K | 12,291 GB | 0,1397 | 0,1078 | 0,1717 |
| Xylolabs IQ3_S | 12,993 GB | 0,1052 | 0,0757 | 0,1347 |
| Xylolabs IQ3_XXS | 13,211 GB | 0,1003 | 0,0689 | 0,1317 |
| Xylolabs IQ3_M | 15,440 GB | 0,0939 | 0,0769 | 0,1110 |
| Xylolabs Q4_K_S | 16,487 GB | 0,0450 | 0,0324 | 0,0575 |
| Xylolabs Q3_K_M | 16,839 GB | 0,0425 | 0,0305 | 0,0545 |
| Xylolabs IQ4_NL | 18,026 GB | 0,0332 | 0,0233 | 0,0432 |
| Xylolabs IQ4_XS-Q8_0 | 19,536 GB | 0,0236 | 0,0174 | 0,0299 |
| Xylolabs Q4_K-Q8_0 | 20,543 GB | 0,0217 | 0,0155 | 0,0280 |
| Xylolabs Q4_K_M | 22,123 GB | 0,0167 | 0,0126 | 0,0208 |
| Xylolabs Q5_K_M | 26,456 GB | 0,0098 | 0,0073 | 0,0123 |
| Xylolabs Q6_K | 29,308 GB | 0,0080 | 0,0062 | 0,0098 |
| Xylolabs Q8_0 | 36,845 GB | 0,0047 | 0,0039 | 0,0055 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, segun la tabla del autor y contexto objetivo:
  - 12 GB de memoria: IQ2_XXS (9,5 GB) con 64K de contexto.
  - 16 GB: IQ3_XXS (13,2 GB) con 64K de contexto.
  - 24 GB: Q4_K_M (22,1 GB) con 32K de contexto.
  - 32 GB: Q6_K (29,3 GB) con 64K de contexto.
  - 48 GB o mas: Q8_0 (36,8 GB) con 256K de contexto.
- Cada archivo recomendado es el de menor KL medio que cabe junto con su KV cache y 1 GB de buffers.
- GPU: no se recomiendan modelos concretos en la model card. Por tamano, encajan RTX 4090/3090 (24 GB) para Q4_K_M, A6000/L40S (48 GB) para Q8_0, y A100/H100 (80 GB) para Q8_0 con margen amplio.
- Cabe en GPU de consumo: si, con cuantizaciones IQ2_XXS (9,5 GB) en GPUs de 12 GB o Q4_K_M (22,1 GB) en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (recomendado y probado por el autor), via `llama-cli -hf ... -ngl 99`; el repositorio es compatible con endpoints (`endpoints_compatible`). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos en la informacion proporcionada. La model card menciona "Full rival comparisons" en BENCHMARKS.md, pero los resultados concretos no se han incluido en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles y coreano; el rendimiento en castellano no esta verificado.
- El tamano del repositorio es de 317,5 GB, ya que contiene las 19 cuantizaciones; descargar el repo completo es poco practico en muchos entornos.
- Las cuantizaciones IQ1 e IQ2 tienen divergencias KL altas (hasta 0,94 en IQ1_S), con riesgo de degradacion visible de calidad frente al BF16; solo IQ4, Q5, Q6 y Q8 mantienen KL por debajo de 0,05.
- La model card no documenta sesgos conocidos, tasa de alucinacion, ni comportamiento en contextos muy largos.
- No se confirma soporte de tool calling, function calling, agentes ni modo de razonamiento explicito, pese a las capacidades que suele tener el modelo base Qwen.
- La licencia Apache-2.0 es permisiva y permite uso comercial, pero el autor recomienda verificar el archivo LICENSE del repositorio.
- La ausencia de parametros activos documentados impide estimar con precision el coste computacional real por token.
- Los archivos IQ3_S, Q4_K_S e IQ4_NL se reemplazaron el 2026-12-27; si se descargaron antes, conviene volver a descargarlos para obtener el KL medio reducido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
