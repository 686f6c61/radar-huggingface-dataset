# Xylolabs/gemma-4-31B-GGUF

## Resumen

Gemma-4-31B-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo google/gemma-4-31B, publicada por Xylolabs para su uso con llama.cpp. El paquete incluye siete niveles de cuantizacion (desde Q8_0 hasta Q3_K_M) generados con una matriz de importancia (imatrix), lo que permite ejecutar un modelo de aproximadamente 30.700 millones de parametros en hardware de consumo y estaciones de trabajo. La torre de vision del modelo original se ha omitido, por lo que esta distribucion es exclusivamente de texto.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de la familia Gemma 4 de 31B en GPUs de 24 GB mediante cuantizaciones de 3 y 4 bits, con datos de divergencia KL y acuerdo top-1 frente a los pesos BF16 publicados por el autor. El repositorio ocupa 148,2 GB e incluye el fichero imatrix y graficas de precision.

La licencia declarada es Apache 2.0 y los idiomas indicados en la model card son ingles y coreano. El modelo base es google/gemma-4-31B, con 30.697.345.596 parametros segun los datos de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-31B); pesos GGUF para llama.cpp |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (con imatrix) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Esta distribucion no entrena un modelo nuevo: cuantiza los pesos del modelo base google/gemma-4-31B, un transformer de aproximadamente 30.700 millones de parametros. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimension oculta, atencion, etc.), por lo que esos datos deben consultarse en la ficha del modelo original. La innovacion tecnica de este repositorio es el proceso de cuantizacion: se ha generado una matriz de importancia (imatrix) de 27,56 MB y se han producido siete variantes GGUF que van desde 32,64 GB (Q8_0) hasta 15,29 GB (Q3_K_M).

El autor publica metricas de fidelidad frente a los pesos BF16 del propio modelo en formato GGUF, promediando WikiText-2 y texto reservado. No se aportan datos sobre el dataset de entrenamiento del modelo base, numero de tokens, ni si hubo RLHF o DPO; esa informacion no esta disponible en la model card de esta distribucion. La torre de vision del modelo original se ha omitido deliberadamente, por lo que la cuantizacion es solo de texto.

## Capacidades

- Generacion de texto en ingles y coreano, segun los idiomas declarados en la model card.
- Ejecucion local mediante llama.cpp (version b8730 o superior), con soporte de GPU via GGML_CUDA.
- Siete niveles de cuantizacion que permiten ajustar el equilibrio entre calidad y memoria.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio de generacion de texto.
- Capacidades del modelo base google/gemma-4-31B (razonamiento, codigo, matematicas, tool calling, etc.): no detalladas en esta model card; deben consultarse en la ficha del modelo original.
- Vision: no soportada en esta distribucion (torre de vision omitida).
- No se documentan capacidades de agentes, multi-step reasoning ni modo thinking en esta model card.

## Casos de uso

- Despliegue local en GPU de consumo: con la variante Q3_K_M (15,3 GB) el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB con contexto de 32K, segun la tabla de hardware del autor, lo que permite ejecutar un modelo de 31B en una sola GPU consumer.
- Estaciones de trabajo con 32 GB: la RTX 5090 puede cargar Q5_K_M (21,8 GB) manteniendo 32K de contexto, adecuado para generacion de texto de alta calidad en local.
- Servidores de una sola GPU: con una H100 de 80 GB o una H200 de 141 GB se puede cargar Q8_0 (32,6 GB), la variante de mayor fidelidad, para tareas que requieran maxima calidad.
- Equipos Apple Silicon: Mac Studio M5 Max y M5 Ultra con memoria unificada de 128 GB o superior pueden ejecutar Q8_0 con 32K de contexto, util para desarrollo y prototipado sin GPU dedicada.
- Pipelines de generacion de texto en produccion: la variante Q4_K_M (18,7 GB) ofrece un acuerdo top-1 del 94,775% en WikiText-2 y 95,098% en texto reservado, un compromiso razonable entre tamano y fidelidad para servicios de generacion.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md con comparativas frente a otras cuantizaciones, util para equipos que necesiten elegir el nivel de cuantizacion segun su presupuesto de memoria.
- Aplicaciones en ingles y coreano: al ser los idiomas declarados, es adecuado para asistentes o generacion de contenido en esos idiomas, no para otros sin validacion previa.

## Benchmarks y rendimiento

Metricas de fidelidad frente a los pesos BF16 publicadas por el autor (promedio de WikiText-2 y texto reservado):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Texto reservado KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 32,636 GB | 0,001502 | 98,647% | 0,001466 | 98,843% | 5/7 |
| Q6_K | 25,201 GB | 0,003033 | 97,765% | 0,003066 | 98,078% | 5/7 |
| Q5_K_M | 21,846 GB | 0,005631 | 97,078% | 0,006455 | 96,941% | 5/7 |
| Q4_K_M | 18,687 GB | 0,017493 | 94,775% | 0,017948 | 95,098% | 5/7 |
| Q4_K_S | 17,763 GB | 0,020118 | 94,647% | 0,021706 | 94,529% | 5/7 |
| IQ4_XS | 16,736 GB | 0,023972 | 93,588% | 0,030353 | 93,333% | 5/7 |
| Q3_K_M | 15,287 GB | 0,065676 | 90,039% | 0,075044 | 90,020% | 5/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las metricas anteriores miden unicamente la fidelidad de la cuantizacion respecto a BF16.

## Requisitos de hardware

- VRAM estimada: desde 15,3 GB (Q3_K_M) hasta 32,6 GB (Q8_0) solo para los pesos; hay que anadir memoria para el contexto KV (32K segun la tabla del autor).
- GPU recomendadas por el autor:
  - RTX 4090 / RTX 3090 (24 GB): Q3_K_M, contexto 32K.
  - RTX 5090 (32 GB): Q5_K_M, contexto 32K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0, contexto 32K.
  - H100 (80 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB), RTX PRO 6000 Blackwell (96 GB): Q8_0, contexto 32K.
  - DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB) y M5 Ultra (256/512 GB): Q8_0, contexto 32K.
- Cabe en GPU consumer: si, en RTX 4090/3090 con Q3_K_M y en RTX 5090 con Q5_K_M.
- Opciones de despliegue: llama.cpp version b8730 o superior (compilacion con GGML_CUDA=ON); el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-GGUF | 30,7B | 32K | GGUF (7 cuantizaciones) | Apache 2.0 | Hugging Face |
| google/gemma-4-31B (modelo base) | 30,7B | no disponible en esta ficha | safetensors | Apache 2.0 (segun esta distribucion) | Hugging Face |
| Otras cuantizaciones GGUF de gemma-4-31B | 30,7B | no disponible | GGUF | depende del autor | Hugging Face (referenciadas en BENCHMARKS.md) |

La model card menciona comparativas frente a "rivals" en BENCHMARKS.md, pero no se detallan en la informacion disponible. No se dispone de datos de rendimiento en tareas que permitan una comparacion cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Solo texto: la torre de vision del modelo original se ha omitido, por lo que no admite entradas de imagen.
- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano u otros idiomas no esta validado.
- Fidelidad degradada en cuantizaciones bajas: Q3_K_M cae a un acuerdo top-1 del 90,039% en WikiText-2 y 90,020% en texto reservado, con KL de 0,065676 y 0,075044 respectivamente; para produccion conviene valorar Q4_K_M o superior.
- El "answer check" es de 5/7 en todas las variantes, incluida Q8_0, lo que sugiere que incluso la cuantizacion mas alta no reproduce exactamente el comportamiento BF16 en esa prueba.
- Requiere llama.cpp b8730 o superior; versiones anteriores pueden no ser compatibles.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones especificas del modelo base en esta model card; deben consultarse en la ficha de google/gemma-4-31B.
- Licencia Apache 2.0 segun la model card; conviene revisar LICENSE y NOTICE del repositorio antes de uso comercial.
- El repositorio ocupa 148,2 GB, por lo que la descarga completa requiere espacio de almacenamiento considerable; se recomienda descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/gemma-4-31B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
