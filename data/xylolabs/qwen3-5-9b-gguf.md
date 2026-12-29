# Xylolabs/Qwen3.5-9B-GGUF

## Resumen

Xylolabs/Qwen3.5-9B-GGUF es la version cuantizada en formato GGUF de Qwen/Qwen3.5-9B, publicada por Xylolabs para su uso con llama.cpp y llama-mtmd-cli. El modelo base es un modelo multimodal (pipeline image-text-to-text) de 8.953.803.264 parametros que acepta entradas de imagen y texto y genera texto, con soporte declarado para ingles y coreano. La cuantizacion la realiza Xylolabs aplicando tecnicas como imatrix, block OBS/GPTQ y cuantizacion de baja precision (IQ1 a Q8), ofreciendo un rango muy amplio de ficheros cuyo tamano va desde 2,743 GB hasta 9,515 GB.

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal de ~9B parametros en hardware de consumo, con una tabla de fidelidad publicada frente a los pesos BF16 de referencia: desde Q8_0 con KL de 0,001223 y 98,441 % de coincidencia top-1 en WikiText-2, hasta IQ1_S con KL de 0,177108 y 81,539 % de top-1. Incluye ademas el modulo de prediccion de multiples tokens en el propio archivo y ficheros mmproj separados (Q8_0 y BF16) para vision.

El repositorio ocupa 86,6 GB por incluir todas las variantes, se distribuye bajo licencia Apache 2.0 y ha acumulado 35.508 descargas desde el 14 de noviembre de 2026. Segun la model card, la variante Q8_0 cabe en una GPU de 16 GB con 32K de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base Qwen3.5-9B; pesos en GGUF para llama.cpp) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra oficial; la model card indica que Q8_0 cabe en GPU de 16 GB con 32K de contexto |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; ficheros mmproj en Q8_0 y BF16 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para vision) |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo base Qwen/Qwen3.5-9B (tipo de transformer, atencion, capas, dimensiones). Si se conoce que es un modelo multimodal con pipeline image-text-to-text, que soporta entradas de texto e imagen y que el autor declara datos de entrenamiento y procedimiento de ajuste no disponibles en la ficha.

La innovacion tecnica destacable de esta version es el procedimiento de cuantizacion de Xylolabs. La model card indica que los pesos de referencia eran BF16 y que se aplico cuantizacion con imatrix y, en el caso del Q4_K_M reconstruido el 6 de diciembre de 2026, con block OBS/GPTQ. Los ficheros incluyen el modulo de prediccion de multiples tokens (multi-token prediction). El autor documenta fidelidad frente a BF16 en WikiText-2 y en un conjunto held-out mediante divergencia KL y acuerdo top-1, con reconstrucciones sucesivas que redujeron el KL medio de los ficheros pequenos (por ejemplo, IQ2_S de 0,31 a 0,09 e IQ1_S de 1,37 a 0,19). No se mencionan RLHF, DPO, SFT ni composicion del dataset de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Comprension de imagenes y texto (image-text-to-text) mediante los ficheros mmproj-Qwen3.5-9B-Q8_0.gguf y mmproj-Qwen3.5-9B-BF16.gguf.
- Ejecucion en llama.cpp desde la version b12343 o superior, con soporte de plantillas jinja (--jinja).
- Integracion con llama-cli para texto y llama-mtmd-cli para entrada multimodal.
- Prediccion de multiples tokens incorporada en el archivo GGUF.
- Formato compatible con endpoints y etiqueta conversational.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, matematica o codigo en la informacion disponible.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: usar llama-mtmd-cli con el fichero mmproj para consultar imagenes y documentos escaneados en ingles o coreano sin salida a la nube, aprovechando la cuantizacion Q4_K_M o Q5_K_M en una GPU de consumo.
- Analisis de capturas de pantalla y diagramas en flujos de desarrollo: el modelo puede describir imagenes y generar texto asociado en un portatil con 16 GB de VRAM usando Q8_0 con 32K de contexto, segun la model card.
- Chat conversacional multilingue ingles-coreano: servicios de atencion o soporte que necesiten alternar entre ambos idiomas, desplegados con llama-server y plantillas jinja.
- Prototipado rapido de aplicaciones con imagen y texto: emplear la variante IQ4_XS (5,167 GB, KL 0,015413) o Q4_K_M (5,580 GB, KL 0,010995) para iterar en entornos con memoria limitada.
- Despliegue en entornos sin GPU dedicada: las variantes IQ2_XXS (3,102 GB) e IQ1_S (2,743 GB) permiten ejecutar el modelo en CPU, aceptando una perdida notable de fidelidad (top-1 de 85,162 % y 81,539 % respectivamente).
- Evaluacion comparativa de cuantizaciones en pipelines de investigacion: usar la tabla de KL y top-1 de la model card para seleccionar el punto de equilibrio entre tamano y calidad segun los requisitos del proyecto.
- Educacion e investigacion local: ejecutar un modelo multimodal de 9B con llama.cpp en laboratorio, documentando los resultados frente a BF16 mediante los datos de WikiText-2 y held-out publicados.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a los pesos BF16 de referencia (WikiText-2 KL, top-1, held-out KL y top-1). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,515 GB | 0,001223 | 98,441 % | 0,000973 | 98,529 % |
| Q6_K | 7,353 GB | 0,004740 | 97,304 % | 0,002953 | 97,451 % |
| Q5_K_M | 6,461 GB | 0,007396 | 96,363 % | 0,005525 | 96,363 % |
| Q4_K_M | 5,580 GB | 0,010995 | 95,775 % | 0,010002 | 95,549 % |
| IQ4_NL | 5,369 GB | 0,023495 | 93,093 % | 0,022397 | 92,892 % |
| Q4_K_S | 5,352 GB | 0,019286 | 93,534 % | 0,019709 | 93,647 % |
| IQ4_XS | 5,167 GB | 0,015413 | 94,912 % | 0,014820 | 94,794 % |
| Q3_K_M | 4,624 GB | 0,027537 | 93,108 % | 0,026912 | 92,824 % |
| IQ3_M | 4,415 GB | 0,030690 | 92,554 % | 0,032581 | 92,088 % |
| IQ3_S | 4,371 GB | 0,031697 | 92,392 % | 0,033790 | 91,618 % |
| IQ3_XXS | 3,938 GB | 0,050551 | 90,358 % | 0,057796 | 89,324 % |
| Q2_K | 3,827 GB | 0,063863 | 89,328 % | 0,070714 | 88,775 % |
| IQ2_M | 3,607 GB | 0,068986 | 88,343 % | 0,074380 | 88,402 % |
| IQ2_S | 3,428 GB | 0,083201 | 87,270 % | 0,096068 | 86,765 % |
| IQ2_XS | 3,285 GB | 0,096491 | 86,324 % | 0,114768 | 85,225 % |
| IQ2_XXS | 3,102 GB | 0,114350 | 85,162 % | 0,146412 | 83,667 % |
| IQ1_M | 2,877 GB | 0,146650 | 83,113 % | 0,177672 | 81,471 % |
| IQ1_S | 2,743 GB | 0,177108 | 81,539 % | 0,206408 | 80,765 % |

## Requisitos de hardware

- VRAM estimada: los ficheros van de 2,743 GB (IQ1_S) a 9,515 GB (Q8_0); a estos hay que sumar el coste de la cache KV segun contexto. La model card afirma que Q8_0 cabe en una GPU de 16 GB con 32K de contexto.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por tamano, Q8_0 y Q6_K requieren GPUs de al menos 16 GB para contexto largo; Q4_K_M (5,580 GB) e IQ4_XS (5,167 GB) son candidatas para GPUs de 8-10 GB; las variantes IQ2 e IQ1 pueden ejecutarse en GPU de 4-6 GB o en CPU.
- Cabe en GPU de consumo: si, en el rango de 4 GB a 16 GB segun cuantizacion; la model card confirma 16 GB para Q8_0 con 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli, llama-server) desde la build b12343 o superior; el repo usa library_name gguf y etiquetas llama-cpp y endpoints_compatible. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de version: llama.cpp b12343 o posterior, obligatorio por la inclucion del modulo de prediccion de multiples tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-GGUF | 8.953.803.264 (9B) | No disponible (32K verificado en Q8_0 con 16 GB) | Tabla KL/top-1 frente a BF16 (ver seccion de benchmarks) | Apache 2.0 | Hugging Face, 35.508 descargas |
| Qwen/Qwen3.5-9B (base) | 9B (no disponible como cifra exacta) | No disponible | No disponible | Apache 2.0 (segun modelo base) | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3.5-9B | 9B | No disponible | No disponibles en esta informacion | Apache 2.0 | No disponible |

No se especifican en la informacion proporcionada modelos comparables de otros autores con datos de rendimiento que permitan una comparativa numerica adicional.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano u otros idiomas no esta verificado.
- Las cuantizaciones por debajo de 4 bits degradan notablemente la fidelidad: IQ2 e IQ1 bajan del 89 % de top-1 y presentan KL de 0,06 a 0,18, lo que obliga a validar calidad por tarea antes de usar en produccion.
- Riesgo de alucinacion inherente a modelos generativos de ~9B; no se documentan tecnicas de mitigacion ni evaluaciones factuales.
- Sesgos sociales o culturales conocidos: no disponibles.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su soporte.
- La cuantizacion requiere llama.cpp b12343 o superior; versiones anteriores no cargaran el modulo de prediccion de multiples tokens.
- Changelog con reconstrucciones recientes: varios ficheros (los cinco mas pequenos, IQ2_M a Q4_K_M, IQ2_M y Q2_K, y el Q4_K_M de 5,58 GB) fueron reconstruidos el 6 y el 28 de diciembre de 2026, por lo que las copias antiguas deben volver a descargarse.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumpliendo las condiciones de la licencia; no se anaden restricciones adicionales en la model card.
- La ficha del repositorio ocupa 86,6 GB, por lo que la descarga completa no es adecuada si solo se necesita una cuantizacion; conviene usar el selector -hf con el fichero concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release b12343 de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/tag/b12343
- Documento de benchmarks: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF/blob/main/BENCHMARKS.md
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
