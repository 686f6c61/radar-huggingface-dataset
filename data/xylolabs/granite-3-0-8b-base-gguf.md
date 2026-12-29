# Xylolabs/granite-3.0-8b-base-GGUF

## Resumen

Granite-3.0-8b-base-GGUF es una coleccion de cuantizaciones GGUF del modelo base ibm-granite/granite-3.0-8b-base, publicada por Xylolabs. El modelo original lo desarrolla IBM y es un transformer denso de 8.170.835.968 parametros (~8,17 B) orientado a generacion de texto como modelo base, sin ajuste conversacional.

Xylolabs ofrece versiones calibradas con imatrix desde IQ1_S (1,836 GB) hasta Q8_0 (8,684 GB), pensadas para ejecutarse en llama.cpp. La contribucion practica es permitir desplegar el modelo en hardware muy limitado (entre 8 y 12 GB de memoria) con criterios de seleccion documentados por perdida de precision (KL divergence y top-1 agreement frente a BF16/F16).

Es relevante porque cubre el tramo de cuantizaciones extremas (IQ1, IQ2) poco habituales, con metricas de calidad publicadas por fichero, lo que facilita elegir el tamano de cuantizacion segun memoria disponible y tolerancia aceptable a degradacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer denso; detalles de la arquitectura del modelo original no figuran en la informacion proporcionada) |
| Parametros totales | 8.170.835.968 (~8,17 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de hardware citan 4K como contexto de referencia para las cuantizaciones) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. El modelo subyacente es ibm-granite/granite-3.0-8b-base, un modelo base de IBM de 8.170.835.968 parametros. La informacion proporcionada no detalla la arquitectura interna del modelo original, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; en un modelo base estas ultimas suelen no estar presentes, pero no se puede confirmar con los datos disponibles.

La innovacion tecnica de esta publicacion es la calibracion con imatrix para cuantizaciones de llama.cpp. El repositorio incluye un fichero sidecar granite-3.0-8b-base-imat.imatrix de 12,05 MB y publica, por cada cuantizacion, la KL divergence y el top-1 agreement frente a la referencia BF16/F16, medidos en WikiText-2 (80 chunks) y en un conjunto held-out de 40 chunks con -ngl 99 -c 512.

## Capacidades

- Generacion de texto autoregresiva como modelo base (continuacion de contexto, no chat).
- Razonamiento y generacion de codigo: capacidad heredada del modelo base, sin datos de evaluacion publicados en esta ficha.
- No dispone de plantilla de chat ni de ajuste instructivo documentado; no hay soporte declarado de tool calling ni de function calling.
- No hay soporte documentado de modo thinking, vision ni audio.
- Multilingue: no disponible (no se indican idiomas soportados).
- Ejecutable en llama.cpp mediante llama-completion con descarga directa desde el Hub (-hf).
- Compatible con endpoints (tag endpoints_compatible).
- Suite completa de cuantizaciones con calidad medida, util para ajustar el compromiso memoria/precision.

## Casos de uso

- Continuacion y completado de texto en local: usar llama-completion con la cuantizacion Q4_K_M (4,943 GB) o Q5_K_M (5,797 GB) para tareas de prediccion de secuencia sin dependencias de servicio, aprovechando que el modelo es base y no requiere plantilla conversacional.
- Despliegue en portatiles o estaciones con 8 GB de memoria: seleccionar Q5_K_M (5,8 GB) segun la tabla de hardware del autor, que la recomienda como el fichero de menor KL que cabe con la KV cache y 1 GB de buffers.
- Servicios de generacion con GPU de 12 GB o mas: usar Q8_0 (8,7 GB) para maximizar fidelidad respecto a BF16, con KL de 0,0011 en WikiText-2 y top-1 del 98,15%.
- Evaluacion comparativa de cuantizaciones: emplear los datos de accuracy-by-size.csv y BENCHMARKS.md para reproducir el analisis de KL y top-1 y decidir el punto de operacion para un caso concreto.
- Generacion aumentada por recuperacion (RAG) en entornos sin GPU dedicada: cuantizaciones IQ4_XS (4,428 GB) o Q4_K_S (4,686 GB) permiten cargar el modelo en CPU con llama.cpp para resumir o completar documentos, asumiendo perdida de precision frente a Q8_0.
- Inferencia en entornos edge o contenedores con limite estricto de memoria: IQ3_M (3,739 GB) o Q3_K_M (3,997 GB) son las opciones con KL entre 0,0677 y 0,0824 en WikiText-2, adecuadas cuando no se dispone de mas de 8 GB y se acepta degradacion controlada.
- Fine-tuning posterior y evaluacion de modelos base: partir del base_model original y usar estas cuantizaciones como referencia para medir como afecta la cuantizacion a tareas downstream antes de adoptar una.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion publicadas por el autor (KL divergence y top-1 agreement frente a BF16/F16; -ngl 99 -c 512; WikiText-2, 80 chunks; held-out de 40 chunks). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | KL Wiki | Top-1 Wiki | KL Held | Top-1 Held |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,684 GB | 0,0011 | 98,15 % | 0,0014 | 97,88 % |
| Q6_K | 6,705 GB | 0,0030 | 97,26 % | 0,0032 | 96,87 % |
| Q5_K_M | 5,797 GB | 0,0061 | 96,16 % | 0,0062 | 95,93 % |
| Q4_K_M | 4,943 GB | 0,0193 | 93,59 % | 0,0188 | 92,95 % |
| Q4_K_S | 4,686 GB | 0,0226 | 93,39 % | 0,0226 | 92,10 % |
| IQ4_NL | 4,672 GB | 0,0263 | 93,01 % | 0,0269 | 91,54 % |
| IQ4_XS | 4,428 GB | 0,0274 | 92,83 % | 0,0278 | 91,33 % |
| Q3_K_M | 3,997 GB | 0,0677 | 89,00 % | 0,0813 | 86,37 % |
| IQ3_M | 3,739 GB | 0,0824 | 88,09 % | 0,0939 | 84,73 % |
| IQ3_S | 3,615 GB | 0,0848 | 87,70 % | 0,0996 | 84,46 % |
| IQ3_XXS | 3,201 GB | 0,1393 | 84,16 % | 0,1744 | 79,60 % |
| Q2_K | 3,104 GB | 0,1997 | 81,50 % | 0,3034 | 73,53 % |
| IQ2_M | 2,837 GB | 0,3235 | 76,95 % | 0,3928 | 70,10 % |
| IQ2_S | 2,622 GB | 0,3981 | 74,26 % | 0,5514 | 64,69 % |
| IQ2_XS | 2,501 GB | 0,4861 | 72,17 % | 0,7748 | 59,41 % |
| IQ2_XXS | 2,266 GB | 0,5668 | 69,50 % | 1,1332 | 50,73 % |
| IQ1_M | 1,997 GB | 0,9059 | 61,49 % | 1,7731 | 38,89 % |
| IQ1_S | 1,836 GB | 1,3450 | 53,94 % | 2,3741 | 29,62 % |

## Requisitos de hardware

- VRAM/memoria: segun el autor, con 8 GB de memoria el fichero recomendado es Q5_K_M (5,8 GB) con contexto de 4K; con 12 GB o mas, Q8_0 (8,7 GB) con contexto de 4K. El criterio es el fichero con menor KL medio que cabe junto con la KV cache y 1 GB de buffers.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Los ejemplos de calibracion usan -ngl 99, es decir, descarga completa de capas a GPU.
- Cabe en GPU de consumo: si, con las cuantizaciones de hasta ~8,7 GB (Q8_0) en tarjetas de 12 GB o mas; con tarjetas de 8 GB, Q5_K_M.
- Opciones de despliegue: llama.cpp (principal, con llama-completion y descarga directa -hf); el tag endpoints_compatible indica compatibilidad con endpoints. No hay documentacion de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponible.
- Tamano total del repositorio: 71,6 GB, al contener todas las cuantizaciones.

## Comparativa con modelos similares

No se han publicado comparativas con modelos rivales en la informacion proporcionada (el autor menciona un BENCHMARKS.md con comparativas rivales, pero los datos no figuran en el material disponible).

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-base-GGUF | 8,17 B | no disponible | GGUF (18 cuantizaciones) | Apache 2.0 |
| ibm-granite/granite-3.0-8b-base | 8,17 B | no disponible | safetensors (original) | Apache 2.0 |
| Otros modelos de ~8 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no instruct: genera continuaciones y no sigue instrucciones ni conversa de forma fiable sin ajuste posterior.
- Las cuantizaciones por debajo de Q4 pierden precision de forma apreciable: IQ2_XXS cae a 50,73 % de top-1 en held-out e IQ1_S a 29,62 %, lo que las hace poco aconsejables para tareas sensibles.
- Riesgo de alucinacion inherente a un modelo generativo base; no hay datos de evaluacion de factualidad en la informacion disponible.
- Idiomas soportados no declarados; no se puede asumir un buen rendimiento multilingue sin verificacion.
- La longitud de contexto del modelo original no figura en la informacion proporcionada; los ejemplos de hardware citan 4K, pero debe tomarse como referencia de despliegue, no como limite confirmado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y mantener las atribuciones correspondientes (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.).
- Los ficheros de cuantizacion extrema (IQ1/IQ2) pueden presentar comportamiento degradado en tareas generativas aunque el top-1 de predicciones sea aceptable.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del proyecto Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y accuracy-by-size.csv: referenciados en la model card del modelo en Hugging Face
