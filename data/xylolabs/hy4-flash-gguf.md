# Xylolabs/Hy4-flash-GGUF

## Resumen

Hy4-flash-GGUF es la version cuantizada en formato GGUF del modelo multimodal tencent/Hy4-flash, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo original es un transformer MoE de 220.000 millones de parametros totales con 12.000 millones activos, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) en ingles y chino.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 220B en hardware muy diverso: desde un equipo con 24 GB de VRAM (con offload parcial y contexto de 32K) hasta configuraciones de 80-128 GB con contexto de 128K. El repo ofrece cuantizaciones desde Q8_0 (228,9 GB) hasta IQ2_XXS + IQ2_S / MXFP4 (83,1 GB), con metricas de divergencia KL y acuerdo top-1 frente al modelo BF16.

El repo incluye tambien sidecars multimodales (`mmproj` en BF16 y Q8_0) y un fichero imatrix para cuantizacion, y requiere un pull request de llama.cpp aun no fusionado (PR #32517) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal |
| Parametros totales | 218.938.353.741 (~220B) |
| Parametros activos | 12B |
| Longitud de contexto | Hasta 128K (segun cuantizacion y memoria disponible) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, NVFP4, IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS, IQ2_M, IQ2_XXS + IQ2_S (combinados con E4M3, Q5_0, IQ4_NL o MXFP4) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF (multiparte, p. ej. `-00001-of-00002.gguf`) + sidecars mmproj BF16/Q8_0 + imatrix |
| Tamano del repo | 1277,8 GB |
| Modelo base | tencent/Hy4-flash |
| Libreria | gguf (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts (MoE) con 220B de parametros totales y 12B activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. Es multimodal: acepta imagen y texto como entrada y genera texto, segun el pipeline `image-text-to-text`. El modelo incluye una tabla de embeddings por capa (`per_layer_token_embd.weight`) referida en la model card como "Engram table", que debe mantenerse en RAM del sistema con `--override-tensor` y `--load-mode mmap` para leer solo las filas necesarias de cada prompt.

La model card menciona un drafter de decodificacion especulativa llamado DFly2, que no esta incluido en este repo GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. La cuantizacion se realizo con un fichero imatrix (`Hy4-flash.imatrix.gguf`, 0,8 GB), lo que indica calibracion para preservar la precision en cuantizaciones bajas.

## Capacidades

- Generacion de texto en ingles y chino.
- Procesamiento de imagen y texto (multimodal image-text-to-text) mediante los sidecars `mmproj` en BF16 (1,0 GB) o Q8_0 (0,8 GB).
- Razonamiento y conversacion multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de plantilla Jinja (`--jinja` en el ejemplo de llama-cli).
- Decodificacion especulativa disponible en el modelo base mediante el drafter DFly2, aunque no incluido en este repo GGUF.
- No se especifican en la informacion disponible capacidades de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Asistente multimodal de escritorio con GPU consumer: con 24 GB de VRAM y offload parcial se puede ejecutar con contexto de 32K, adecuado para preguntas sobre imagenes y conversacion en ingles o chino.
- Servicio de atencion al cliente bilingue (ingles/chino): el modelo maneja conversaciones multi-turno y puede desplegarse en un servidor con 80 GB de VRAM usando IQ3_XXS (100,5 GB totales, 64,9 GB en GPU) con contexto de 128K.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o paginas escaneadas combinando el sidecar mmproj con prompts de texto largo, aprovechando el contexto de hasta 128K.
- Prototipado en estaciones con memoria unificada de 128 GB (p. ej. Apple Silicon): IQ3_M (108,1 GB) o IQ2_M (91,9 GB) permiten ejecutar el modelo completo con contexto de 64K-128K.
- Evaluacion comparativa de cuantizaciones: el repo publica divergencia KL y acuerdo top-1 por cuantizacion, util para decidir el equilibrio precision/memoria antes de pasar a produccion.
- Integracion en pipelines llama.cpp existentes: al ser GGUF multiparte compatible con `llama-cli` y `llama.cpp`, se puede incorporar en herramientas que ya usan esta libreria en CUDA, Metal o CPU.
- Investigacion sobre modelos MoE de gran escala: el modelo permite estudiar el comportamiento de un MoE de 220B/12B activos en entornos con recursos limitados.

## Benchmarks y rendimiento

La model card publica precision de cuantizacion frente al modelo BF16 (divergencia KL media y acuerdo top-1) en WikiText-2, chat y texto held-out. No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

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

## Requisitos de hardware

- VRAM estimada: desde 24 GB con offload parcial (contexto 32K) hasta 80 GB de GPU para IQ3_XXS (100,5 GB totales, 64,9 GB en GPU) o 96 GB para Q3_K_M (114,2 GB totales, 78,6 GB en GPU).
- Memoria unificada de 128 GB: soporta IQ3_M (108,1 GB, contexto 128K) e IQ2_M (91,9 GB, contexto 64K).
- GPU recomendadas: A100 de 80 GB, H100 de 80 GB o GPUs con 96 GB para las cuantizaciones de 3 bits con contexto de 128K; en consumer, RTX 4090 (24 GB) solo con offload parcial y contexto reducido.
- Opciones de despliegue: llama.cpp (CUDA, Metal, CPU) con el PR #32517; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no incluye cifras de rendimiento; solo indica que el drafter DFly2 de decodificacion especulativa no esta incluido en el repo.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables con datos verificables. Como referencia estructural, el propio modelo base tencent/Hy4-flash (BF16) seria la alternativa de mayor precision, mientras que las distintas cuantizaciones de este repo compiten entre si en el equilibrio tamano/precision mostrado en la tabla de benchmarks.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documentan tasas; como cualquier LLM, puede generar contenido incorrecto, especialmente en cuantizaciones bajas (IQ2_XXS + IQ2_S / MXFP4 tiene top-1 del 69,3% en WikiText-2).
- Idiomas: solo se soportan ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia: Tencent Hy License, Version 1.0 (`license: other`); es necesario revisar los terminos exactos del fichero `LICENSE` antes de uso comercial, ya que no se detallan en la informacion proporcionada.
- Requiere un pull request de llama.cpp aun no fusionado (#32517) y un checkout especifico, por lo que no funciona en versiones estables de llama.cpp.
- La tabla de embeddings por capa (`per_layer_token_embd.weight`) debe mantenerse en RAM del sistema con `--override-tensor` y `--load-mode mmap`; omitir esta configuracion puede impedir la carga o disparar el uso de memoria.
- El drafter DFly2 de decodificacion especulativa no esta incluido, por lo que no se aprovecha esa aceleracion.
- Los ficheros estan divididos en partes; hay que mantener ambas en la misma carpeta y pasar la parte 1 a llama-cli.
- El modelo es multimodal solo si se cargan los sidecars `mmproj`; sin ellos, la entrada de imagen no estara disponible.

## Enlaces

- Hugging Face (repo GGUF): https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32517
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repo de Hugging Face
- Licencia: fichero LICENSE dentro del repo de Hugging Face
