# Xylolabs/gemma-4-26B-A4B-it-GGUF

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo `google/gemma-4-26B-A4B-it`, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 25.233.142.046 parametros totales (aproximadamente 26B) y 4B de parametros activos por token, segun indica el sufijo A4B. Esta version GGUF omite la torre de vision del modelo original en los pesos de texto, aunque el repositorio incluye ficheros `mmproj` para habilitar entrada multimodal con `llama-mtmd-cli`.

El interes practico de esta publicacion reside en la variedad de cuantizaciones disponibles (desde Q8_0 de 26,86 GB hasta IQ1_S de 8,29 GB) y en la tabla de fidelidad publicada por el autor, que mide la divergencia KL y la coincidencia top-1 respecto a BF16 para cada fichero. Esto permite elegir el compromiso entre calidad y memoria de forma informada, algo poco habitual en repositorios de cuantizacion.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial. El repositorio tiene 14.097 descargas y 0 likes en el momento de la consulta, con fecha de creacion el 27 de noviembre de 2026 y ultima actualizacion el 13 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el sufijo A4B del modelo base |
| Parametros totales | 25.233.142.046 (aproximadamente 26B) |
| Parametros activos | 4B (segun el sufijo A4B del modelo base) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en la guia de despliegue del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye ficheros `mmproj` en BF16 y Q8_0 para vision |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un modelo de la familia Gemma 4 de Google con arquitectura de mezcla de expertos: 25.233.142.046 parametros totales y 4B activos por token. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el sufijo `-it` indica que se trata de un modelo ajustado para instrucciones.

Esta publicacion concreta no entrena el modelo, sino que lo cuantiza. El autor ha generado las cuantizaciones con llama.cpp (version `caea914e9d05153aa32b96a846dca543e7cb16be` o superior) e incluye un fichero `imatrix` de 113,89 MB, lo que sugiere el uso de calibracion por matriz de importancia para las cuantizaciones de tipo IQ. La torre de vision se ha omitido de los pesos de texto, pero se distribuye por separado en los ficheros `mmproj-gemma-4-26B-A4B-it-BF16.gguf` (1,195 GB) y `mmproj-gemma-4-26B-A4B-it-Q8_0.gguf` (0,806 GB). Varias cuantizaciones de baja precision (IQ3_M, IQ1_M, IQ2_S, IQ4_NL, IQ3_S, IQ3_XXS, IQ1_S, IQ2_M, IQ2_XXS, IQ2_XS) aparecen marcadas como "pending" y con tipos de tensor ajustados al tamano de una cuantizacion publica de referencia.

## Capacidades

- Generacion de texto conversacional: el modelo base esta ajustado para instrucciones y la cuantizacion conserva la plantilla de chat (el autor mide la fidelidad especificamente en la columna "chat-template KL").
- Entrada multimodal: aunque los pesos de texto omiten la torre de vision, el repositorio incluye ficheros `mmproj` que permiten procesar imagenes con `llama-mtmd-cli`.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Gemma 4; la informacion disponible no cuantifica su rendimiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con el fichero Q4_K_M (17,7 GB) el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB con contexto de 32K, lo que permite ejecutar un MoE de 26B en hardware de gama alta de escritorio sin depender de la nube.
- Servicio de chat con contexto largo: la ventana de 32K tokens y la conservacion de la plantilla de chat (KL de 0,020625 en Q4_K_M) lo hacen adecuado para asistentes conversacionales multi-turno con documentos extensos en el contexto.
- Procesamiento de documentos con imagenes: usando los ficheros `mmproj` junto con `llama-mtmd-cli`, se puede extraer informacion de capturas, formularios escaneados o graficos dentro de un pipeline local.
- Prototipado en equipos con memoria limitada: las cuantizaciones IQ2 e IQ1 (entre 8,29 y 10,01 GB) permiten probar el modelo en GPUs de 12-16 GB, asumiendo la perdida de calidad documentada (KL de 2,12 en Q2_K frente a 0,02 en Q4_K_M).
- Evaluacion comparativa de cuantizaciones: la tabla de fidelidad publicada (KL, top-1, WikiText-2, held-out) sirve como referencia para decidir el fichero en funcion del presupuesto de VRAM en un entorno de investigacion.
- Integracion en herramientas de desarrollo con llama.cpp: el comando de ejemplo (`llama-server -m ... --jinja -ngl 99 -c 32768`) permite levantar un endpoint compatible con la API de chat para prototipos de aplicaciones.
- Inferencia en hardware unificado (Mac Studio, DGX Spark): con Q8_0 (26,9 GB) el modelo se ejecuta en equipos con memoria unificada de 128 GB o superior, util para laboratorios sin GPUs de datacenter.

## Benchmarks y rendimiento

El autor publica una tabla de fidelidad de cuantizacion respecto a BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son los siguientes:

| Cuantizacion | Tamano | KL plantilla de chat | Top-1 chat | KL WikiText-2 | Top-1 WikiText-2 | KL chat crudo | Top-1 chat crudo | KL held-out | Top-1 held-out | Verificacion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 26,860 GB | 0,007752 | 96,991% | 0,734945 | 74,824% | 0,656015 | 77,490% | 0,959860 | 72,059% | 7/7 |
| Q6_K | 23,172 GB | 0,008201 | 97,065% | 0,761321 | 74,304% | 0,657585 | 76,882% | 1,044788 | 70,902% | 7/7 |
| Q5_K_M | 19,882 GB | 0,012776 | 96,673% | 0,894163 | 72,637% | 0,704299 | 76,275% | 1,189361 | 68,922% | 7/7 |
| Q4_K_M | 17,725 GB | 0,020625 | 95,572% | 0,995949 | 70,216% | 0,893623 | 73,863% | 1,197674 | 67,745% | 7/7 |
| Q4_K_S | 16,440 GB | 0,021641 | 95,377% | 1,025057 | 70,010% | 0,919036 | 72,667% | 1,276607 | 67,078% | 7/7 |
| IQ4_XS | 14,965 GB | 0,030095 | 94,154% | 1,213326 | 67,284% | 1,059041 | 71,686% | 1,475098 | 63,824% | 7/7 |
| Q3_K_M | 14,386 GB | 0,061478 | 92,490% | 1,425497 | 63,765% | 1,345543 | 67,843% | 1,786277 | 60,373% | 7/7 |
| Q2_K | 11,872 GB | 0,169775 | 86,840% | 2,265193 | 53,529% | 2,124483 | 58,647% | 2,955757 | 48,333% | 7/7 |

El autor indica que en texto crudo el modelo ajustado para instrucciones da KL de 0,6 a 1,0 en todos los stacks, incluido Q8_0 de llama.cpp, y que la columna comparable es la de plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 8,29 GB (IQ1_S) hasta 26,86 GB (Q8_0) solo para pesos; hay que anadir la memoria del contexto (32K tokens) y el fichero `mmproj` (0,806-1,195 GB) si se usa vision.
- GPU recomendadas segun el autor: RTX 4090 / RTX 3090 (24 GB) con Q4_K_M; RTX 5090 (32 GB) con Q6_K; RTX 6000 Ada o 2 x 24 GB (48 GB) con Q8_0; H100 (80 GB) con Q8_0; RTX PRO 6000 Blackwell (96 GB) con Q8_0; B200 (192 GB) y B300 (288 GB) con Q8_0.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M (17,7 GB) y en RTX 5090 con Q6_K (23,2 GB). En GPUs de 12-16 GB solo con cuantizaciones IQ2/IQ1, con perdida de calidad notable.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256/512 GB) ejecutan Q8_0 segun la guia del autor.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-mtmd-cli` para multimodal); el repositorio esta etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---:|---:|---:|---|---|
| gemma-4-26B-A4B-it (esta cuantizacion) | 25,23B | 4B | 32K (ejemplo del autor) | Apache 2.0 | GGUF |
| Modelo base google/gemma-4-26B-A4B-it | 25,23B | 4B | no disponible | Apache 2.0 | safetensors (original) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye otros modelos comparables de la misma familia o tamano con datos verificables, por lo que no se puede establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La torre de vision esta omitida de los pesos de texto; para entrada multimodal hay que cargar ademas un fichero `mmproj` con `llama-mtmd-cli`.
- Las cuantizaciones por debajo de 4,5 bpw (IQ3_M, IQ1_M, IQ2_S, IQ4_NL, IQ3_S, IQ3_XXS, IQ1_S, IQ2_M, IQ2_XXS, IQ2_XS) estan marcadas como "pending" y con tipos de tensor ajustados al tamano de una cuantizacion publica de referencia, no validadas por el autor.
- La perdida de calidad es significativa en cuantizaciones bajas: Q2_K presenta KL de 0,169775 y top-1 de 86,840% en plantilla de chat, frente a 0,007752 y 96,991% en Q8_0.
- La model card no declara idiomas soportados ni sesgos conocidos; no hay informacion sobre alucinacion o limitaciones linguisticas.
- No se han publicado benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) ni datos de tool calling o razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero se debe consultar el fichero `LICENSE` y `NOTICE` del repositorio para las condiciones completas.
- El contexto de 32K aparece como valor de ejemplo en el comando de despliegue; no se confirma como limite maximo del modelo base en la informacion disponible.
- Requiere llama.cpp version `caea914e9d05153aa32b96a846dca543e7cb16be` o superior para funcionar correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Tabla completa de benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-GGUF/blob/main/BENCHMARKS.md
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado en los tags (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
