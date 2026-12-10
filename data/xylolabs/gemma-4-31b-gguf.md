# Xylolabs/gemma-4-31B-GGUF

## Resumen

Xylolabs/gemma-4-31B-GGUF es una distribucion de pesos en formato GGUF del modelo google/gemma-4-31B, preparada por Xylolabs para su uso con llama.cpp. No se trata de un modelo nuevo, sino de una cuantizacion optimizada del modelo base de Google, orientada a inferencia local y en hardware de consumo mediante el ecosistema ggml. El repositorio incluye siete niveles de cuantizacion (desde Q8_0 hasta Q3_K_M) mas una matriz de importancia (imatrix) propia y dos proyectores multimodales (mmproj) en BF16 y Q8_0.

El modelo base cuenta con 30.697.345.596 parametros totales (aproximadamente 30,7 mil millones), lo que lo situa en la gama de modelos densos de gran tamano aptos para una sola GPU de 80 GB o configuraciones multi-GPU. La model card indica que la torre de vision del modelo original se ha omitido de los pesos GGUF de texto, aunque se ofrecen proyectores multimodales separados para su uso con llama-mtmd-cli, lo que sugiere que el modelo base es multimodal y que la cuantizacion conserva esa capacidad mediante ficheros auxiliares.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~31B parametros en GPUs de consumo (RTX 4090/3090 con 24 GB usando Q3_K_M) o en estaciones de trabajo con memoria unificada, manteniendo una fidelidad alta respecto a los pesos BF16: la cuantizacion Q8_0 alcanza un 98,6 % de coincidencia top-1 con el modelo de referencia en WikiText-2. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-31B; la model card no detalla la arquitectura interna) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de recomendacion de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M; imatrix propia; mmproj BF16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |
| Tamano del repositorio | 150,2 GB |
| Version minima de llama.cpp | b8730 |
| Vision | torre de vision omitida en los GGUF de texto; disponible via ficheros mmproj separados |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo base google/gemma-4-31B: no se especifica si es un transformer denso, un hibrido o si incorpora mecanismos de atencion lineal u otras innovaciones. Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Toda esa informacion corresponderia a la model card del modelo original de Google, que no se ha incluido en la informacion proporcionada.

Lo que si documenta esta ficha es el proceso de cuantizacion: Xylolabs ha generado una importance matrix (imatrix) propia de 27,56 MB, anadida el 2026-11-29, y ha publicado una tabla de fidelidad frente a los pesos BF16 del propio modelo. La evaluacion se realiza promediando WikiText-2 y un conjunto de texto reservado (held-out), midiendo divergencia KL y coincidencia top-1. Los resultados muestran una degradacion gradual y controlada: Q8_0 mantiene un 98,6 % de top-1 en WikiText-2, Q4_K_M baja al 94,8 % y Q3_K_M al 90,0 %, con un aumento notable de la KL (0,0657 frente a 0,0015 en Q8_0). La columna "Answer check" refleja 5 aciertos sobre 7 en todos los niveles, lo que sugiere que la cuantizacion agresiva afecta mas a la distribucion de probabilidad que a la correccion de respuestas en esa prueba concreta.

## Capacidades

- Generacion de texto en ingles y coreano, los dos idiomas declarados en la model card.
- Capacidad multimodal: aunque los GGUF de texto omiten la torre de vision, los ficheros mmproj-gemma-4-31B-BF16.gguf y mmproj-gemma-4-31B-Q8_0.gguf permiten entrada de imagenes mediante llama-mtmd-cli.
- Inferencia local con llama.cpp a partir de la version b8730, con soporte de aceleracion CUDA (GGML_CUDA).
- Ejecucion en CPU, GPU y memoria unificada (Mac Studio, DGX Spark) segun la tabla de hardware del autor.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servicios de inferencia.
- No se documentan en la informacion disponible capacidades especificas de tool calling, function calling, agentes, modo thinking, audio o matematicas avanzadas; estas dependen del modelo base y no se detallan aqui.

## Casos de uso

- Inferencia local en estacion de trabajo con una RTX 4090 o RTX 3090: usar gemma-4-31B-Q3_K_M.gguf (15,3 GB) con 32K de contexto permite ejecutar un modelo de ~31B parametros completamente en una GPU de 24 GB, adecuado para prototipado y desarrollo sin depender de la nube.
- Despliegue en servidor con una H100 o H200: cargar Q8_0 (32,6 GB) con 32K de contexto ofrece la maxima fidelidad respecto a BF16 y es apropiado para tareas de generacion de texto de calidad en produccion con una sola GPU.
- Procesamiento de documentos con imagenes: mediante llama-mtmd-cli y el fichero mmproj-gemma-4-31B-Q8_0.gguf (0,81 GB) se puede alimentar el modelo con capturas, diagramas o paginas escaneadas junto a texto, util para extraccion de informacion y resumenes multimodales.
- Atencion al cliente multilingue en ingles y coreano: el modelo declara soporte para en y ko, por lo que puede gestionar conversaciones multi-turno con 32K de contexto en entornos de soporte para esos mercados.
- Ejecucion en hardware Apple Silicon: con un Mac Studio M5 Max o M5 Ultra (memoria unificada de 128 a 512 GB) se puede cargar Q8_0 y mantener 32K de contexto, lo que facilita el desarrollo offline y la experimentacion sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye una tabla de fidelidad (KL y top-1) que permite elegir el nivel de cuantizacion segun el compromiso entre tamano y calidad, util para equipos que calibran despliegues en produccion.
- Generacion de texto por lotes en CPU: con llama-completion y los ficheros Q4_K_M o Q4_K_S se puede ejecutar el modelo en servidores sin GPU, a costa de mayor latencia, para tareas de procesamiento por lotes no interactivas.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Lo que si publica es una tabla de fidelidad de las cuantizaciones frente a los pesos BF16 del propio modelo, promediando WikiText-2 y un conjunto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 32,636 GB | 0,001502 | 98,647 % | 0,001466 | 98,843 % | 5/7 |
| Q6_K | 25,201 GB | 0,003033 | 97,765 % | 0,003066 | 98,078 % | 5/7 |
| Q5_K_M | 21,846 GB | 0,005631 | 97,078 % | 0,006455 | 96,941 % | 5/7 |
| Q4_K_M | 18,687 GB | 0,017493 | 94,775 % | 0,017948 | 95,098 % | 5/7 |
| Q4_K_S | 17,763 GB | 0,020118 | 94,647 % | 0,021706 | 94,529 % | 5/7 |
| IQ4_XS | 16,736 GB | 0,023972 | 93,588 % | 0,030353 | 93,333 % | 5/7 |
| Q3_K_M | 15,287 GB | 0,065676 | 90,039 % | 0,075044 | 90,020 % | 5/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): entre 15,3 GB (Q3_K_M) y 32,6 GB (Q8_0). Hay que anadir el espacio para el contexto KV segun la longitud (la model card recomienda 32K) y, si se usa vision, el mmproj (0,81 GB en Q8_0 o 1,2 GB en BF16).
- GPU recomendadas segun el autor:
  - RTX 4090 / RTX 3090 (24 GB): Q3_K_M, 32K de contexto.
  - RTX 5090 (32 GB): Q5_K_M, 32K de contexto.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0, 32K de contexto.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256/512 GB), B300 (288 GB): Q8_0, 32K de contexto.
- Cabe en GPU de consumo: si, con Q3_K_M en 24 GB (RTX 4090/3090) y Q5_K_M en 32 GB (RTX 5090). En 16 GB no se recomienda ninguna cuantizacion de este modelo, ya que incluso Q3_K_M supera los 15 GB solo en pesos.
- Opciones de despliegue: llama.cpp (version b8730 o superior), con binarios llama-completion y llama-mtmd-cli para multimodal. El tag endpoints_compatible sugiere compatibilidad con servicios de endpoints, pero no se detalla el soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no publica mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada (ni de benchmarks de tareas ni de especificaciones de alternativas). La unica comparacion interna posible es entre las propias cuantizaciones de este repositorio, resumida en la tabla de benchmarks. Comparativa con modelos similares: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al ser una cuantizacion del modelo base de Google, heredaria los sesgos del original, que no se detallan aqui.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion para esta cuantizacion ni para el modelo base en la informacion disponible.
- Idiomas: solo se declaran en y ko. El rendimiento en castellano no esta garantizado ni documentado.
- Perdida de calidad por cuantizacion: Q3_K_M presenta una KL de 0,0657 y un 90,0 % de top-1, una degradacion notable frente a Q8_0 (0,0015 y 98,6 %). Para tareas sensibles a la fidelidad de la distribucion de probabilidad conviene usar Q6_K o Q8_0.
- Vision: los GGUF de texto omiten la torre de vision; para entrada multimodal es obligatorio cargar el fichero mmproj correspondiente con llama-mtmd-cli.
- Version de llama.cpp: se requiere b8730 o superior; versiones anteriores pueden no cargar correctamente los ficheros o la imatrix.
- Licencia: Apache 2.0, que permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio, asi como las condiciones del modelo base google/gemma-4-31B.
- Contexto: la recomendacion de 32K procede de la tabla de hardware del autor; no se confirma si el modelo base soporta contextos mayores ni como se comporta la cuantizacion a longitudes superiores.
- Datos de rendimiento: no hay benchmarks de tareas (MMLU, HumanEval, GSM8K) ni mediciones de latencia o throughput, por lo que la evaluacion de calidad en produccion requiere pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio): https://huggingface.co/Xylolabs/gemma-4-31B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
