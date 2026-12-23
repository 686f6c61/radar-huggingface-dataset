# Xylolabs/gemma-4-31B-GGUF

## Resumen

Xylolabs/gemma-4-31B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo google/gemma-4-31B, preparada por Xylolabs para su uso con llama.cpp y el stack ggml. El repositorio ofrece 18 variantes de cuantizacion que van desde Q8_0 (32,6 GB) hasta IQ1_S (7,2 GB), todas acompanadas de projectores de vision cuantizados (Q8_0 y BF16) para entrada multimodal, lo que permite ejecutar el modelo tanto en modo texto como con imagenes.

El modelo base tiene aproximadamente 30.700 millones de parametros (30.697.345.596 segun los metadatos del Hub) y esta etiquetado con soporte para ingles y coreano. La relevancia practica de este repositorio radica en que proporciona curvas de fidelidad frente al BF16 de referencia (divergencia KL y acuerdo top-1 sobre WikiText-2) para cada tamano de archivo, algo que permite elegir la cuantizacion optima segun la memoria disponible sin sacrificar calidad de forma imprevisible.

El repositorio acumula 36.897 descargas y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en entornos comerciales y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-31B) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K recomendado en las guias de hardware del autor; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; projectores de vision en Q8_0 y BF16 |
| Idiomas soportados | ingles, coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ggml) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base google/gemma-4-31B en la documentacion disponible. Los metadatos indican que se trata de un modelo de generacion de texto de tipo transformer (familia Gemma 4), con aproximadamente 30,7 mil millones de parametros, y que el repositorio incluye projectores de vision, lo que implica soporte multimodal en el modelo base.

El trabajo de Xylolabs consiste en la cuantizacion del modelo base a formatos GGUF usando una matriz de importancia (imatrix) de 27,56 MB (`gemma-4-31B.imatrix`) para guiar la cuantizacion de los tensores. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles y coreano.
- Procesamiento multimodal: el repositorio incluye projectores de vision (`mmproj-gemma-4-31B-Q8_0.gguf` y `mmproj-gemma-4-31B-BF16.gguf`) para entrada de imagenes con `llama-mtmd-cli`.
- Inferencia local mediante llama.cpp con soporte de offload completo a GPU (`-ngl 99`).
- Cuantizacion con imatrix para preservar la calidad en rangos bajos de bits.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: usando `Q3_K_M` (15,3 GB) se puede ejecutar el modelo con contexto de 32K en una RTX 4090 o similar, segun la tabla de hardware del autor.
- Servidores con 48 GB de VRAM: `Q8_0` (32,6 GB) ofrece practicamente la fidelidad del BF16 (KL de 0,0015 y acuerdo top-1 del 98,65% en WikiText-2), adecuado para evaluacion y generacion de alta calidad.
- Procesamiento de imagenes en local: combinando el modelo con el projector `mmproj-gemma-4-31B-Q8_0.gguf` mediante `llama-mtmd-cli` se pueden construir pipelines de descripcion de imagenes o extraccion de informacion visual sin depender de APIs externas.
- Integracion en aplicaciones de escritorio o edge con memoria limitada: las variantes IQ3/IQ2 (10-14 GB) permiten ejecutar el modelo en GPUs consumer de gama alta con perdida controlada de calidad (acuerdo top-1 entre el 80% y el 90%).
- Experimentacion academica con modelos de ~30B: el repositorio ofrece una curva completa de calidad frente a tamano que facilita estudiar el impacto de la cuantizacion en tareas de generacion.
- Generacion de texto en ingles y coreano en entornos con requisitos de licencia permisiva: Apache 2.0 permite uso comercial sin restricciones adicionales.
- Benchmarking de infraestructura de inferencia: las metricas KL y top-1 publicadas permiten validar configuraciones de llama.cpp frente a una referencia conocida.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al BF16 de referencia (divergencia KL y acuerdo top-1) sobre WikiText-2 (40 chunks de evaluacion, 20 de held-out), con `-ngl 99 -c 512`:

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 32,636 GB | 0,0015 | 98,65% | 0,0015 | 98,84% |
| Q6_K | 25,201 GB | 0,0030 | 97,77% | 0,0031 | 98,08% |
| Q5_K_M | 21,846 GB | 0,0056 | 97,08% | 0,0065 | 96,94% |
| Q4_K_M | 18,687 GB | 0,0175 | 94,78% | 0,0179 | 95,10% |
| Q4_K_S | 17,763 GB | 0,0201 | 94,65% | 0,0217 | 94,53% |
| IQ4_NL | 17,651 GB | 0,0238 | 93,92% | 0,0311 | 93,25% |
| IQ4_XS | 16,736 GB | 0,0240 | 93,59% | 0,0304 | 93,33% |
| Q3_K_M | 15,287 GB | 0,0657 | 90,04% | 0,0750 | 90,02% |
| IQ3_M | 14,424 GB | 0,0584 | 90,73% | 0,0704 | 89,82% |
| IQ3_S | 13,761 GB | 0,0686 | 89,84% | 0,0854 | 88,28% |
| IQ3_XXS | 12,077 GB | 0,1352 | 86,58% | 0,1543 | 85,29% |
| Q2_K | 11,911 GB | 0,2261 | 82,50% | 0,2663 | 79,92% |
| IQ2_M | 10,917 GB | 0,2177 | 82,90% | 0,2617 | 80,02% |
| IQ2_S | 10,158 GB | 0,2960 | 80,29% | 0,3504 | 77,69% |
| IQ2_XS | 9,530 GB | 0,4225 | 76,37% | 0,4643 | 74,14% |
| IQ2_XXS | 8,675 GB | 0,7807 | 66,00% | 0,7292 | 66,98% |
| IQ1_M | 7,726 GB | 1,2792 | 55,70% | 1,4492 | 51,69% |
| IQ1_S | 7,156 GB | 2,2351 | 41,32% | 2,3834 | 35,61% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: desde 7,2 GB (IQ1_S) hasta 32,6 GB (Q8_0), mas el projector de vision si se usa entrada multimodal.
- Guia del autor por memoria disponible:
  - 24 GB: `gemma-4-31B-Q3_K_M.gguf` (15,3 GB) con contexto de 32K.
  - 32 GB: `gemma-4-31B-Q5_K_M.gguf` (21,8 GB) con contexto de 32K.
  - 48 GB: `gemma-4-31B-Q8_0.gguf` (32,6 GB) con contexto de 32K.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) con cuantizaciones Q3_K_M o inferiores; para Q4_K_M (18,7 GB) el margen es reducido y depende de la longitud de contexto y del uso de KV cache.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-mtmd-cli`), cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python) y endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-GGUF | 30,7B | 32K recomendado | GGUF (18 cuantizaciones) | Apache 2.0 | Incluye projectores de vision y curvas KL/top-1 |
| google/gemma-4-31B | 30,7B | no disponible | safetensors (modelo base) | Apache 2.0 | Modelo original sin cuantizar; referencia BF16 |
| Otras cuantizaciones GGUF de Gemma 4 31B | 30,7B | no disponible | GGUF | Apache 2.0 | No disponibles en la informacion proporcionada |

No se dispone de datos de rendimiento de tareas para comparar con modelos de la misma categoria (por ejemplo, Llama 3.x 30B o Qwen 32B) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base solo declara soporte para ingles y coreano; el rendimiento en castellano no esta documentado y puede ser inferior.
- Las cuantizaciones por debajo de Q4_K_M muestran perdidas notables de fidelidad: IQ3_XXS cae al 86,58% de acuerdo top-1 y las variantes IQ1/IQ2 bajan del 80%, lo que las hace inadecuadas para tareas sensibles a la precision.
- No hay informacion sobre sesgos del modelo base ni sobre tasas de alucinacion.
- La longitud de contexto maxima del modelo base no esta documentada; la guia de hardware asume 32K, pero no se confirma como limite superior.
- El repositorio ocupa 274,2 GB en total; descargar todas las cuantizaciones es impractical para la mayoria de usuarios, conviene seleccionar una o dos variantes.
- Aunque la licencia es Apache 2.0, el modelo base google/gemma-4-31B puede tener terminos adicionales que conviene revisar antes de uso comercial.
- La cuantizacion con imatrix y los projectores de vision requieren versiones recientes de llama.cpp con soporte multimodal (`llama-mtmd-cli`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-31b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF/blob/main/accuracy-by-size.csv
