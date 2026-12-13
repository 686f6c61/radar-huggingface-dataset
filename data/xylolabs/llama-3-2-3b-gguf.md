# Xylolabs/Llama-3.2-3B-GGUF

## Resumen

Llama-3.2-3B-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo meta-llama/Llama-3.2-3B, publicadas por Xylolabs para su uso con llama.cpp. El modelo base es un transformer decoder-only de 3.212.749.888 parametros desarrollado por Meta, orientado a generacion de texto y conversacion multilingue. Esta version no modifica los pesos originales: unicamente los convierte a GGUF y los cuantiza con calibracion imatrix, ofreciendo una escalera de cuantizaciones que va desde Q2_K (1,36 GB) hasta Q8_0 (3,42 GB), ademas de variantes IQ propias del autor.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 3B parametros en hardware de consumo con perdidas de calidad medibles y documentadas. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que facilita elegir la cuantizacion adecuada segun la restriccion de memoria. El modelo base soporta una ventana de contexto de 128.000 tokens, aunque la tabla de hardware de esta ficha solo documenta despliegues a 32K.

La licencia es la Llama 3.2 Community License, heredada del modelo original, con su correspondiente Acceptable Use Policy. El repositorio tiene 29,9 GB y acumula 8.208 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Llama 3.2 3B) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; la tabla de hardware de esta ficha documenta 32K |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ1_M, IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, IQ2_XS, IQ3_M, IQ3_S, IQ3_XXS |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.2, con 3.212.749.888 parametros. Esta publicacion no reentrena ni afina el modelo: se limita a la conversion a GGUF y a la cuantizacion con calibracion imatrix, partiendo de la revision `13afe512` de meta-llama/Llama-3.2-3B. Los detalles de composicion del dataset de entrenamiento, numero de tokens y proceso de alineacion (RLHF/DPO) corresponden al modelo original de Meta y no se reproducen en esta model card.

La innovacion tecnica destacable de esta publicacion es la calibracion imatrix, que ajusta los parametros de cuantizacion por capa usando estadisticas de activacion, y la evaluacion sistematica de la perdida de calidad. El autor reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite seleccionar la cuantizacion con criterio cuantitativo. Ademas incluye variantes IQ (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_NL) orientadas a entornos con memoria muy limitada, algunas por debajo de 4,5 bits por peso.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Llama 3.2 3B.
- Razonamiento basico y respuesta a instrucciones, segun las capacidades del modelo original.
- Generacion de codigo y tareas de matematicas simples, limitadas por el tamano de 3B parametros.
- Soporte multilingue: no documentado en esta model card; consultar la model card del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue en infraestructuras tipo Hugging Face Inference Endpoints.
- Ejecucion en CPU y GPU mediante llama.cpp, incluyendo llama-cli, llama-server y bindings derivados.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en esta publicacion.

## Casos de uso

- Prototipado local en portatil: usar Q4_K_M (2,02 GB) con llama.cpp para validar prompts y flujos conversacionales antes de pasar a un modelo mayor o a un despliegue en produccion.
- Asistentes de texto en dispositivos con poca memoria: las variantes IQ1_S (0,868 GB) e IQ1_M (0,924 GB) permiten ejecutar el modelo en equipos con 2-4 GB de RAM disponible, a costa de una perdida de calidad significativa.
- Generacion de texto por lotes en CPU: Q8_0 (3,42 GB) ofrece un acuerdo top-1 del 98,68% en WikiText-2 frente a BF16, adecuado para tareas de resumen o clasificacion donde la fidelidad importa y no hay GPU.
- Servicio de inferencia ligero con llama-server: desplegar Q4_K_M o Q5_K_M en una sola GPU de consumo para atender peticiones de baja latencia en entornos de desarrollo o demos internas.
- Educacion e investigacion: comparar el impacto de distintas cuantizaciones sobre la calidad usando las metricas KL y top-1 publicadas, como caso de estudio de cuantizacion con imatrix.
- Filtrado y preprocesado de datos: usar el modelo para tareas de etiquetado, reescritura o normalizacion de texto donde un modelo de 3B es suficiente y el coste por token debe ser minimo.
- Base para fine-tuning ligero: partir de una cuantizacion Q8_0 o de los pesos originales para adaptar el modelo a un dominio concreto con LoRA, dado el reducido coste de entrenamiento de un 3B.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar documenta metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,36 GB | 0,345659 | 73,42% | 0,450136 | 67,64% |
| Q3_K_M | 1,69 GB | 0,070606 | 87,19% | 0,077884 | 85,46% |
| IQ4_XS | 1,83 GB | 0,031852 | 91,07% | 0,035228 | 90,12% |
| Q4_K_S | 1,93 GB | 0,027127 | 92,01% | 0,030037 | 90,61% |
| Q4_K_M | 2,02 GB | 0,024528 | 92,65% | 0,025705 | 91,30% |
| Q5_K_M | 2,32 GB | 0,009271 | 95,47% | 0,009340 | 94,67% |
| Q6_K | 2,64 GB | 0,004323 | 96,89% | 0,004459 | 96,25% |
| Q8_0 | 3,42 GB | 0,000677 | 98,68% | 0,000849 | 98,21% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 0,868 GB (IQ1_S) hasta 3,42 GB (Q8_0) solo para los pesos; anadir overhead de contexto KV.
- GPU recomendadas segun el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, cualquier GPU con 4 GB o mas puede ejecutar Q4_K_M; con 8 GB o mas se puede usar Q8_0 con contexto amplio.
- Apple Silicon: el autor documenta Mac Studio M5 Max (128 GB) con Q8_0 y contexto de 32K.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), bindings derivados de llama.cpp; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-GGUF | 3,21B | 128K (32K documentado en hardware) | GGUF | Llama 3.2 Community | Cuantizaciones con imatrix y metricas KL publicadas |
| meta-llama/Llama-3.2-3B | 3,21B | 128K | safetensors | Llama 3.2 Community | Modelo base original, sin cuantizar |
| Otras cuantizaciones GGUF de Llama-3.2-3B | 3,21B | 128K | GGUF | Llama 3.2 Community | Depende del publicador; no siempre publican metricas KL |

No se dispone de datos de rendimiento en benchmarks de tareas para comparar con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad; en Q2_K el acuerdo top-1 cae al 73,42% en WikiText-2, lo que puede degradar tareas sensibles al detalle.
- Las variantes IQ1_S, IQ1_M e IQ2_XXS estan por debajo de 4,5 bits por peso y el propio autor las marca como "pending" y orientadas a entornos con memoria limitada; no se recomiendan para produccion con requisitos de calidad.
- Algunas variantes IQ figuran como "pending" en la model card, lo que sugiere que su evaluacion no esta completa.
- Riesgo de alucinacion inherente a un modelo de 3B parametros; no debe usarse como fuente de verdad sin verificacion.
- Sesgos conocidos del modelo base no documentados en esta publicacion; consultar la model card de meta-llama/Llama-3.2-3B.
- Idiomas soportados no documentados en esta ficha; verificar en el modelo base antes de desplegar en produccion multilingue.
- Licencia Llama 3.2 Community: restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); revisar LICENSE.txt y USE_POLICY.md antes de un despliegue comercial.
- El contexto maximo documentado en la tabla de hardware es 32K, aunque el modelo base soporte 128K; verificar el comportamiento a contextos mayores con la cuantizacion elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Acceptable Use Policy: https://www.llama.com/llama3_2/use-policy/
- llama.cpp: https://github.com/ggml-org/llama.cpp
