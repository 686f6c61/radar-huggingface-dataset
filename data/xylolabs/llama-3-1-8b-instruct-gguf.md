# Xylolabs/Llama-3.1-8B-Instruct-GGUF

## Resumen

Xylolabs/Llama-3.1-8B-Instruct-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer denso de 8.030.261.312 parametros (~8B) desarrollado por Meta, orientado a generacion de texto conversacional e instrucciones, con una longitud de contexto nativa de 128K tokens en el modelo original.

El aporte de esta publicacion no es un modelo nuevo, sino un conjunto amplio de cuantizaciones (desde Q8_0 de 8.537 GB hasta IQ1_S de 2.020 GB) con matrices de importancia (imatrix) y metricas de divergencia KL y acuerdo top-1 frente a BF16, lo que permite elegir el compromiso entre tamano, calidad y requisitos de memoria. Incluye 18 variantes cuantizadas, con datos medidos de WikiText-2 y un conjunto held-out.

Es relevante para desarrolladores que necesitan desplegar un modelo de 8B en GPU de consumo, Apple Silicon o CPU, con control cuantitativo de la perdida de calidad y soporte de contexto largo (hasta 64K segun la model card) en hardware de 12 GB o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), modelo base meta-llama/Llama-3.1-8B-Instruct |
| Parametros totales | 8.030.261.312 (~8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K en el modelo base; la model card indica hasta 64K en hardware de 12 GB+ con Q5_K_M |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles y coreano (etiquetas de la model card: en, ko); el modelo base de Meta soporta multilingue amplio |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Llama 3.1 con 8.030.261.312 parametros, entrenado por Meta y documentado en el informe tecnico arXiv:2407.21783. La model card de esta publicacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original de Meta y no se reproducen aqui.

La contribucion tecnica de esta publicacion es la conversion a GGUF y la cuantizacion con llama.cpp, incluyendo ficheros imatrix (`Llama-3.1-8B-Instruct.imatrix` de 10.04 MB y `Llama-3.1-8B-Instruct-Q4_K_M.imatrix` de 5.02 MB) para las variantes IQ. Se recomienda llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, con los flags `--jinja -c 8192 -ngl 99` para `llama-cli` y `llama-server`.

## Capacidades

- Generacion de texto conversacional e instrucciones (pipeline text-generation, etiqueta conversational).
- Razonamiento, codigo y matematicas heredados del modelo base Llama 3.1 8B Instruct.
- Soporte de tool calling y function calling del modelo base (Llama 3.1 fue disenado con soporte de herramientas).
- Capacidades multilingues del modelo base, con etiquetas explicitas en ingles y coreano.
- Ejecucion en llama.cpp sobre CUDA, Metal o CPU.
- Contexto largo: la model card indica hasta 64K en hardware de 12 GB+ con Q5_K_M.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con Q4_K_M (4.994 GB, 94.721% top-1 en WikiText-2) se puede ejecutar en una GPU de 8-12 GB y mantener conversaciones multi-turno con contexto de varios miles de tokens.
- Despliegue en Apple Silicon: la model card indica que Q5_K_M (5.733 GB) cabe en Macs con Apple Silicon hasta 64K de contexto, adecuado para asistentes de escritorio sin GPU dedicada.
- Servidor de inferencia ligero con `llama-server`: los mismos flags de `llama-cli` permiten exponer una API compatible con endpoints, util para prototipos internos y pruebas de integracion.
- Generacion de codigo asistida en entornos con recursos limitados: el modelo base soporta instrucciones de programacion; las variantes Q5_K_M o Q6_K (6.594 GB, 97.245% top-1) conservan mas fidelidad para tareas sensibles a la precision.
- Procesamiento de documentos largos en CPU: con IQ3_M (3.785 GB) o Q3_K_M (4.012 GB) se puede ejecutar en equipos sin GPU, aceptando una perdida de calidad (87.485% y 88.387% top-1 respectivamente).
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar la variante optima para un presupuesto de memoria concreto en pipelines de investigacion.
- Clasificacion y extraccion de informacion en ingles y coreano: las etiquetas de idioma de la model card incluyen ambos, util para tareas bilingues basicas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2 y un conjunto held-out, no benchmarks de tareas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8.537 GB | 0.000677 | 98.647% | 0.000880 | 98.549% |
| Q6_K | 6.594 GB | 0.003118 | 97.245% | 0.003774 | 96.922% |
| Q5_K_M | 5.733 GB | 0.006656 | 96.235% | 0.008190 | 95.206% |
| Q4_K_M | 4.994 GB | 0.013757 | 94.721% | 0.017192 | 93.922% |
| Q4_K_S | 4.685 GB | 0.023826 | 92.892% | 0.030007 | 91.549% |
| IQ4_NL | 4.677 GB | 0.025548 | 92.676% | 0.033011 | 91.245% |
| IQ4_XS-imat | 4.448 GB | 0.026609 | 92.353% | 0.034046 | 90.961% |
| Q3_K_M | 4.012 GB | 0.064559 | 88.387% | 0.086122 | 86.078% |
| IQ3_M | 3.785 GB | 0.080567 | 87.485% | 0.109095 | 84.108% |
| IQ3_S | 3.682 GB | 0.085581 | 87.010% | 0.121445 | 83.010% |
| IQ3_XXS | 3.275 GB | 0.147650 | 82.985% | 0.204729 | 78.824% |
| Q2_K | 3.178 GB | 0.292226 | 75.794% | 0.425605 | 70.941% |
| IQ2_M | 2.948 GB | 0.264734 | 77.373% | 0.375642 | 71.696% |
| IQ2_S | 2.758 GB | 0.351512 | 73.343% | 0.530607 | 67.461% |
| IQ2_XS | 2.606 GB | 0.455993 | 70.495% | 0.725378 | 62.402% |
| IQ2_XXS | 2.399 GB | 0.678817 | 63.676% | 1.071558 | 55.431% |
| IQ1_M | 2.162 GB | 1.218936 | 54.108% | 1.929748 | 40.206% |
| IQ1_S | 2.020 GB | 2.050134 | 42.667% | 3.021455 | 26.529% |

## Requisitos de hardware

- VRAM estimada: entre 2.020 GB (IQ1_S) y 8.537 GB (Q8_0) solo para pesos; hay que sumar la cache KV para el contexto elegido (la model card indica hasta 64K en 12 GB+ con Q5_K_M de 5.7 GB).
- GPU recomendadas: la model card indica que cabe en GPU de 12 GB o superiores; no se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: si, cabe en GPU de 12 GB o mas con Q5_K_M o inferiores; las variantes Q3/IQ3 y menores permiten GPUs de 6-8 GB con perdida de calidad.
- Apple Silicon: soportado via Metal; la model card menciona Macs con Apple Silicon hasta 64K de contexto con Q5_K_M.
- CPU: soportado via llama.cpp; las variantes IQ3_M (3.785 GB) o menores son las opciones razonables para CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas para comparar directamente; la comparativa se limita a parametros y contexto del modelo base.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-GGUF | 8.030.261.312 | 128K (base), 64K indicado en 12 GB+ | Llama 3.1 Community License | GGUF cuantizado |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.261.312 | 128K | Llama 3.1 Community License | Safetensors (BF16) |
| Otras cuantizaciones GGUF de Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | GGUF |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: IQ1_S e IQ1_M degradan el acuerdo top-1 hasta 42.667% y 54.108% en WikiText-2, lo que las hace inadecuadas para tareas sensibles a la precision.
- Riesgo de alucinacion inherente al modelo base Llama 3.1 8B Instruct; no se han publicado evaluaciones especificas de alucinacion para estas cuantizaciones.
- Sesgos conocidos del modelo base de Meta; no se documentan analisis de sesgo en la model card.
- Idiomas etiquetados: ingles y coreano; el rendimiento en otros idiomas no esta verificado en esta publicacion.
- Restricciones de licencia: Llama 3.1 Community License con Acceptable Use Policy; es necesario revisar ambas antes de uso comercial.
- La model card indica hasta 64K de contexto en hardware de 12 GB+, por debajo de los 128K del modelo base; el contexto efectivo depende de la VRAM disponible para la cache KV.
- Requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; versiones anteriores pueden no soportar los ficheros imatrix o el formato de chat con `--jinja`.
- El repositorio ocupa 72.5 GB por incluir todas las variantes; descargar solo el fichero GGUF necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Informe tecnico Llama 3: https://arxiv.org/abs/2407.21783
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-gguf/
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio de Hugging Face)
