# Xylolabs/Hy4-flash-GGUF

## Resumen

Hy4-flash es un modelo multimodal de tipo image-text-to-text desarrollado por Tencent, publicado originalmente como `tencent/Hy4-flash`. Se trata de un transformer disperso (MoE) de 218.938.353.741 parámetros totales según los metadatos del Hub, de los cuales aproximadamente 12B están activos por token, lo que lo sitúa en la categoria de modelos de razonamiento de gran escala con coste de inferencia contenido. El repositorio analizado, `Xylolabs/Hy4-flash-GGUF`, es una cuantizacion comunitaria en formato GGUF preparada por Xylolabs para su uso con llama.cpp en CUDA, Metal y CPU.

La relevancia de esta publicacion es doble. Por un lado, permite ejecutar un modelo de ~220B parámetros en hardware que va desde una RTX 4090 de 24 GB (con offload de expertos a RAM del sistema) hasta una B300 de 288 GB, pasando por DGX Spark y Mac Studio con memoria unificada. Por otro, incluye una tabla de calibracion de 14 cuantizaciones con divergencia KL y acuerdo top-1 frente al modelo BF16, ademas de un imatrix propio, lo que permite elegir el compromiso tamaño/calidad con datos medidos en lugar de estimaciones.

El modelo cubre idiomas ingles y chino, emplea una licencia propietaria (Tencent Hy License 1.0) y no incluye en este repositorio el drafter de decodificacion especulativa DFly2 del modelo original, un detalle relevante para quien espere el rendimiento completo del checkpoint oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso (MoE) multimodal image-text-to-text |
| Parametros totales | 218.938.353.741 (~219B) |
| Parametros activos | ~12B |
| Longitud de contexto | Hasta 1M tokens segun hardware y cuantizacion (32K en 24 GB, 128K en 80-128 GB, 256K en H200, 1M en B200/B300 y Mac Studio de 512 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, NVFP4, Q4M-E5, Q4M-E4, IQ4_XS-E4, Q3_K_M-E4, IQ3_M-E4, IQ3_XXS-E4, IQ2_M-E4, IQ2_XXS-E4; tablas Engram en FP8 E4M3, Q5_0, IQ4_NL o MXFP4 segun variante |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (licencia propietaria, etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 partes por cuantizacion; proyector de vision en `mmproj-Hy4-flash-BF16.gguf` y `mmproj-Hy4-flash-Q8_0.gguf` |

## Arquitectura y entrenamiento

La informacion disponible confirma que Hy4-flash es un modelo MoE multimodal con aproximadamente 219B parámetros totales y 12B activos, disenado para entrada image-text-to-text. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron fases de RLHF, DPO o aprendizaje por refuerzo con verificadores; todos esos datos deben considerarse no disponibles en la informacion proporcionada.

Un elemento arquitectonico distintivo es la presencia de una tabla Engram (`per_layer_token_embd.weight`), almacenada como segunda parte de cada cuantizacion. Segun las instrucciones del autor, esta tabla puede mantenerse en RAM del sistema y leerse solo por filas bajo demanda mediante `--override-tensor` y `--load-mode mmap --lazy-mode on`, lo que reduce la VRAM necesaria en GPU. El modelo original incorpora ademas un drafter de decodificacion especulativa denominado DFly2, que no se incluye en este repositorio GGUF. La cuantizacion se ha realizado con una matriz de importancia (imatrix) propia, `Hy4-flash.imatrix.gguf`, y las variantes con sufijo `-E4`/`-E5` difieren en el formato de la tabla Engram (IQ4_NL o MXFP4 frente a Q5_0 o FP8 E4M3).

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`) en llama.cpp.
- Procesamiento de imagenes junto a texto (pipeline image-text-to-text) mediante los proyectores `mmproj` BF16 o Q8_0.
- Razonamiento de varios pasos y cadenas de pensamiento, segun la categoria del modelo base.
- Capacidades multilingues limitadas a ingles y chino.
- Ejecucion local en CUDA, Metal y CPU a traves de llama.cpp, con offload parcial de expertos a RAM del sistema.
- Contexto extensible hasta 1M tokens en configuraciones de memoria alta (B200, B300, Mac Studio de 512 GB).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking con etiquetas think; debe verificarse contra la model card de `tencent/Hy4-flash`.

## Casos de uso

- Analisis de documentos tecnicos extensos con imagenes intercaladas: gracias a ventanas de 128K-1M tokens en hardware de 80 GB o superior, puede procesar manuales completos con diagramas en una sola pasada sin trocear el contexto.
- Asistente de codigo en estaciones de trabajo con GPU unica: una H100 de 80 GB ejecutando `IQ3_XXS-E4` (100,5 GB, 64,9 GB en GPU) permite mantener 128K de contexto para repositorios medianos con calidad cercana al modelo completo (77,3% top-1 en WikiText-2).
- Procesamiento por lotes en CPU o Mac Studio: con `IQ2_M-E4` (91,9 GB) en un Mac Studio M5 Max de 128 GB se pueden ejecutar tareas de resumen y clasificacion de imagenes y texto sin GPU dedicada, a 64K de contexto.
- Despliegue en DGX Spark para prototipado: `IQ3_M-E4` (108,1 GB) sobre 128 GB de memoria unificada ofrece 128K de contexto con una perdida de calidad moderada (79,4% top-1), adecuado para entornos de desarrollo sin servidor GPU dedicado.
- Servicio conversacional bilingue ingles-chino: el modelo cubre ambos idiomas de forma nativa, lo que lo hace apto para atencion al cliente o soporte interno en organizaciones con operaciones en ambas regiones.
- Investigacion sobre cuantizacion: la tabla de divergencia KL y acuerdo top-1 por cuantizacion permite estudiar el impacto de la compresion en un MoE de ~219B con datos reproducibles, incluida la comparacion entre formatos de tabla Engram (FP8, Q5_0, IQ4_NL, MXFP4).
- Evaluacion comparativa de infraestructura: la tabla de hardware del autor mapea cada GPU o sistema a un fichero y una longitud de contexto concretos, lo que facilita dimensionar clústeres antes de adquirir equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente proporciona metricas de fidelidad de cuantizacion frente al modelo BF16, medidas como divergencia KL media y acuerdo top-1 sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 / E4M3 | 228,9 GB | 0,1450 | 88,3% | 0,2483 | 87,5% | 0,1051 | 90,3% |
| Q6_K / E4M3 | 193,3 GB | 0,1458 | 87,9% | 0,2486 | 87,2% | 0,0998 | 90,4% |
| Q5_K_M / E4M3 | 176,7 GB | 0,1664 | 87,5% | 0,2705 | 86,6% | 0,1127 | 89,5% |
| Q4_K_M / E4M3 | 161,2 GB | 0,2123 | 85,1% | 0,3205 | 85,3% | 0,1444 | 88,5% |
| Q4_K_S / E4M3 | 155,5 GB | 0,2202 | 84,9% | 0,3498 | 85,1% | 0,1489 | 88,2% |
| NVFP4 / E4M3 | 154,9 GB | 0,2511 | 83,8% | 0,4033 | 83,3% | 0,1724 | 87,3% |
| Q4_K_M / Q5_0 | 141,4 GB | 0,2235 | 85,0% | 0,3586 | 85,1% | 0,1416 | 88,9% |
| Q4_K_M / IQ4_NL | 133,5 GB | 0,2333 | 85,0% | 0,3514 | 84,4% | 0,1556 | 88,3% |
| IQ4_XS / IQ4_NL | 122,6 GB | 0,2362 | 84,4% | 0,3671 | 84,3% | 0,1706 | 87,7% |
| Q3_K_M / IQ4_NL | 114,2 GB | 0,3393 | 81,0% | 0,5192 | 81,2% | 0,2446 | 84,8% |
| IQ3_M / IQ4_NL | 108,1 GB | 0,4028 | 79,4% | 0,5664 | 79,8% | 0,3105 | 82,8% |
| IQ3_XXS / IQ4_NL | 100,5 GB | 0,4698 | 77,3% | 0,6502 | 78,6% | 0,3389 | 81,4% |
| IQ2_M / IQ4_NL | 91,9 GB | 0,6412 | 73,3% | 0,8604 | 74,9% | 0,4699 | 78,2% |
| IQ2_XXS + IQ2_S / MXFP4 | 83,1 GB | 0,8349 | 69,3% | 1,1280 | 72,1% | 0,6276 | 75,1% |

No se proporcionan datos de latencia ni de throughput (tokens por segundo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 24 GB con offload de expertos a RAM del sistema hasta 165,5 GB en GPU para Q8_0 en una B300; los ficheros completos van de 83,1 GB (IQ2_XXS-E4) a 228,9 GB (Q8_0).
- GPU recomendadas segun el autor: RTX 4090/3090 (24 GB, offload, 32K), RTX 5090 (32 GB, offload, 32K), RTX 6000 Ada o 2x24 GB (48 GB, offload, 32K), H100 (80 GB, IQ3_XXS-E4, 128K), RTX PRO 6000 Blackwell GDDR7 (96 GB, Q3_K_M-E4, 128K), H200 (141 GB, Q5_K_M, 256K), B200 (192 GB, Q6_K, 1M), B300 (288 GB, Q8_0, 1M).
- Sistemas de memoria unificada: DGX Spark con 128 GB (IQ3_M-E4, 128K), Mac Studio M5 Max con 128 GB (IQ2_M-E4, 64K), Mac Studio M5 Ultra con 256 GB (Q5_K_M, 512K) y con 512 GB (Q8_0, 1M).
- Si cabe en GPU de consumo: si, en RTX 4090/3090 y RTX 5090, pero solo con offload de expertos a RAM del sistema (`--n-cpu-moe 42`) y limitado a 32K de contexto.
- Opciones de despliegue: llama.cpp (rama del PR #32517 hasta su fusion) con `llama-cli` o `llama-server`, en CUDA, Metal o CPU. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con otros modelos de ~200B parámetros o de categoria multimodal MoE. La unica comparacion documentada por el autor es interna, entre las propias cuantizaciones (ver tabla de benchmarks). Cualquier comparacion con modelos como Mixtral, DeepSeek-V3 o Qwen-VL requeriria datos que no se han facilitado.

## Limitaciones y advertencias

- Licencia propietaria Tencent Hy License 1.0: no es una licencia open source y las condiciones de uso comercial deben revisarse en el fichero `LICENSE` antes de desplegar en produccion.
- Cobertura linguistica limitada a ingles y chino; no se documenta soporte de castellano ni de otros idiomas.
- El drafter de decodificacion especulativa DFly2 no esta incluido, por lo que el rendimiento en tokens por segundo sera inferior al del checkpoint original de Tencent.
- Requiere compilar llama.cpp desde el PR #32517, aun no fusionado; esto implica inestabilidad potencial de la API y ausencia de soporte en herramientas que dependan de versiones estables.
- La tabla Engram debe residir en RAM del sistema para configuraciones con poca VRAM; sin los flags `--override-tensor` y `--load-mode` el modelo no cabra en GPUs de 24-96 GB.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad factual en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Las cuantizaciones por debajo de Q4 muestran perdidas notables de fidelidad (IQ2_XXS-E4 baja al 69,3% de acuerdo top-1 en WikiText-2), lo que desaconseja su uso en tareas sensibles a la precision.
- El repositorio ocupa 1.277,8 GB; descargar una unica cuantizacion requiere gestionar dos ficheros que deben mantenerse en la misma carpeta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32517
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Organizacion Xylolabs en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de cuantizaciones: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/LICENSE
