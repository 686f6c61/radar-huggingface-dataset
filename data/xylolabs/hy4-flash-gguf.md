# Xylolabs/Hy4-flash-GGUF

## Resumen

Hy4-flash GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal tencent/Hy4-flash, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 218.938.353.741 parametros totales (aproximadamente 220B) y 12B parametros activos por token, disenado para tareas de imagen-texto-a-texto. Esta ficha cubre especificamente la version cuantizada, que permite ejecutar un modelo de este tamano en hardware que va desde una unica GPU de 24 GB (con offload) hasta servidores con multiples aceleradores.

La relevancia de esta publicacion radica en que traduce un modelo MoE multimodal de escala frontier a formatos practicos para inferencia local y en servidor, con una matriz de cuantizaciones que abarca desde Q8_0 (228,9 GB) hasta IQ2_XXS (83,1 GB). Incluye ademas un proyector de vision independiente (mmproj) en BF16 y Q8_0, y una tabla Engram empaquetada como segunda parte de cada cuantizacion, lo que exige gestionar el offload de esa tabla a memoria del sistema para mantener la huella de VRAM bajo control.

El modelo esta disponible bajo licencia Tencent Hy License, soporta ingles y chino, y requiere una version especifica de llama.cpp (pull request #32517) que todavia no se ha fusionado en la rama principal en el momento de la publicacion. No se incluye el drafter de decodificacion especulativa DFly2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto-a-texto) |
| Parametros totales | 218.938.353.741 (aprox. 220B) |
| Parametros activos | 12B |
| Longitud de contexto | Hasta 1M tokens en configuraciones de 512 GB; 256K en H200; 128K en H100 y DGX Spark; 64K en Mac Studio M5 Max; 32K en GPU de 24-48 GB con offload |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, NVFP4, Q4M-E5, Q4M-E4, IQ4_XS-E4, Q3_K_M-E4, IQ3_M-E4, IQ3_XXS-E4, IQ2_M-E4, IQ2_XXS-E4 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Tencent Hy License (tencent-hy-license) |
| Formato de pesos | GGUF (llama.cpp), dividido en dos partes por cuantizacion; proyector de vision en mmproj BF16/Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 220B parametros totales y 12B activos, lo que implica un ratio de activacion bajo y, por tanto, un coste computacional por token mas cercano al de un modelo denso de 12B que al de uno de 220B. La model card de la cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base tencent/Hy4-flash, no incluida en la informacion proporcionada.

La innovacion estructural mas destacable es la tabla Engram, empaquetada como segunda parte de cada cuantizacion y almacenada en FP8 E4M3 (o Q5_0 en los ficheros -E5 e IQ4_NL en los -E4, con MXFP4 en IQ2_XXS-E4). Para ejecutar el modelo se recomienda mantener esa tabla en RAM del sistema mediante `--override-tensor '^per_layer_token_embd\.weight$=CPU'` y `--load-mode mmap --lazy-mode on`, de modo que solo se lean las filas que necesita cada prompt. El modelo base incorpora un drafter de decodificacion especulativa DFly2 que no se incluye en esta distribucion GGUF. La cuantizacion se ha realizado con una matriz de importancia (imatrix) propia incluida en el repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes y respuesta en texto (pipeline image-text-to-text) mediante el proyector de vision mmproj en BF16 o Q8_0.
- Razonamiento y generacion de codigo, segun las capacidades declaradas del modelo base.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su exposicion como servicio HTTP mediante llama-server.
- Capacidad de manejar contextos largos: hasta 1M tokens en configuraciones de 512 GB de memoria unificada, 256K en H200 y 128K en H100.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Asistencia conversacional multilingue ingles-chino: el modelo gestiona dialogos multi-turno con contexto de hasta 128K-1M tokens segun hardware, adecuado para atencion al cliente o asistentes internos en organizaciones con operaciones en ambos idiomas.
- Analisis de documentos e imagenes en local: con el proyector de vision mmproj, se pueden procesar capturas, diagramas o documentos escaneados y generar descripciones o respuestas textuales sin enviar datos a la nube, usando llama-server sobre una GPU de 24 GB con offload.
- Despliegue en estaciones de trabajo con una sola GPU: las cuantizaciones IQ3_XXS-E4 (100,5 GB, 64,9 GB en GPU) caben en una H100 de 80 GB con contexto de 128K, lo que permite servir el modelo en una unica tarjeta para prototipado y evaluacion.
- Procesamiento por lotes en servidores con memoria unificada: en un Mac Studio M5 Ultra de 256 GB o 512 GB se puede ejecutar Q5_K_M o Q8_0 con contextos de 512K-1M tokens para tareas de resumen y extraccion sobre corpus extensos.
- Investigacion sobre cuantizacion y calidad: la tabla de divergencia KL y acuerdo top-1 frente al modelo BF16 permite seleccionar el punto de equilibrio entre tamano y fidelidad; por ejemplo, Q4_K_M/E4M3 ofrece 85,1% de top-1 en WikiText-2 con 161,2 GB, frente al 88,3% de Q8_0 con 228,9 GB.
- Evaluacion de modelos multimodales en infraestructura propia: el formato GGUF y la compatibilidad con llama.cpp permiten integrar el modelo en pipelines de investigacion sin depender de frameworks propietarios, con control total sobre la cuantizacion y el offload.
- Servicio HTTP compatible con endpoints: el tag endpoints_compatible y llama-server permiten exponer el modelo como API para aplicaciones existentes, manteniendo la tabla Engram en RAM del sistema para reducir la presion sobre VRAM.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de la cuantizacion frente al modelo BF16 (divergencia KL media y acuerdo top-1) sobre WikiText-2, chat y texto reservado, no benchmarks de capacidad como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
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

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion y del offload de la tabla Engram. Ejemplos de la model card: IQ3_XXS-E4 ocupa 64,9 GB en GPU en una H100 de 80 GB; Q3_K_M-E4 ocupa 78,6 GB en una RTX PRO 6000 Blackwell de 96 GB; Q5_K_M ocupa 113,4 GB en una H200 de 141 GB; Q6_K ocupa 129,9 GB en una B200 de 192 GB.
- GPU recomendadas: H100 (80 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada) y Mac Studio M5 Ultra (256 GB o 512 GB unificada).
- GPU de consumo: una RTX 4090 o RTX 3090 de 24 GB, o una RTX 5090 de 32 GB, pueden ejecutar el modelo con offload y contexto de 32K; dos GPU de 24 GB o una RTX 6000 Ada de 48 GB permiten contexto de 32K con offload.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) con el pull request #32517 aplicado; compilacion con `-DGGML_CUDA=ON` para NVIDIA. NVFP4 esta pensado para GPU NVIDIA Blackwell.
- Gestion de memoria: se debe mantener la tabla Engram en RAM del sistema con `--override-tensor '^per_layer_token_embd\.weight$=CPU'` y `--load-mode mmap --lazy-mode on`, pasando solo la primera parte de cada cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona la existencia de "rivals" en el fichero BENCHMARKS.md del repositorio, pero no se incluye su contenido ni sus especificaciones, por lo que no es posible elaborar una tabla comparativa con parametros, contexto, rendimiento y licencia de alternativas.

## Limitaciones y advertencias

- La licencia Tencent Hy License no es una licencia de codigo abierto estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- El modelo solo soporta oficialmente ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- La tabla Engram debe residir en RAM del sistema; ignorar los flags de offload puede provocar fallos de memoria o un rendimiento muy degradado.
- Las cuantizaciones de 2 y 3 bits (IQ2_XXS, IQ2_M, IQ3_XXS) muestran una degradacion notable: IQ2_XXS baja al 69,3% de top-1 en WikiText-2 y su divergencia KL se multiplica por mas de cinco respecto a Q8_0.
- El drafter de decodificacion especulativa DFly2 no esta incluido, por lo que no se aprovecha la aceleracion por decodificacion especulativa del modelo base.
- Requiere una version de llama.cpp con el pull request #32517, no fusionado en la rama principal; esto implica compilar desde una rama especifica y asumir riesgo de inestabilidad.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan en la informacion disponible sesgos especificos ni evaluaciones de seguridad.
- No se documenta soporte de tool calling ni de modo thinking en la informacion disponible, lo que limita su uso en pipelines de agentes.
- El repositorio ocupa 1277,8 GB, lo que exige planificar el almacenamiento antes de descargar varias cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/LICENSE
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32517
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
