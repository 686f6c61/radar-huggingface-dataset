# Xylolabs/Hy4-flash-GGUF

## Resumen
Hy4-flash es un modelo de lenguaje multimodal (image-text-to-text) desarrollado por Tencent, con 218.938.353.741 parámetros totales según los pesos en safetensors y una arquitectura MoE que activa aproximadamente 12B parámetros por token. Esta ficha cubre la versión cuantizada en GGUF publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal y CPU, que constituye la vía práctica de ejecutar el modelo fuera de infraestructura propietaria.

La relevancia de esta publicación radica en que permite desplegar un modelo de 220B en hardware de gama alta de consumo mediante offload parcial y una tabla Engram almacenada en RAM del sistema, con cuantizaciones que van desde Q8_0 (228,9 GB) hasta IQ2_XXS (83,1 GB). El repositorio incluye además los proyectores de visión en BF16 y Q8_0, un imatrix propio y datos de divergencia KL frente al modelo BF16 de referencia.

El modelo base está orientado a conversación, razonamiento y comprensión de imágenes, con soporte declarado de inglés y chino. La licencia es la Tencent Hy License, que no es de código abierto en sentido estricto y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tabla Engram y torre de visión; detalles completos de la arquitectura del modelo base no disponibles |
| Parametros totales | 218.938.353.741 |
| Parametros activos | 12B (aproximado, según model card) |
| Longitud de contexto | Hasta 1M tokens según hardware (1M en B200/B300 y Mac Studio 512 GB; 512K en Mac Studio 256 GB; 256K en H200; 128K en H100, RTX PRO 6000 y DGX Spark; 64K en Mac Studio 128 GB; 32K en RTX 4090/3090/5090 y configuraciones de 48 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, NVFP4, Q4M-E5, Q4M-E4, IQ4_XS-E4, Q3_K_M-E4, IQ3_M-E4, IQ3_XXS-E4, IQ2_M-E4, IQ2_XXS-E4; proyectores de visión en BF16 y Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | GGUF (llama.cpp), dividido en dos partes por cuantización; parte 2 contiene la tabla Engram en FP8 E4M3, Q5_0, IQ4_NL o MXFP4 según variante |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) de 220B parámetros totales y aproximadamente 12B activos por token. La publicación GGUF revela un componente poco habitual denominado Engram table, una tabla de embeddings por capa (`per_layer_token_embd.weight`) que se almacena aparte y puede mantenerse en RAM del sistema mediante `--override-tensor` y `--load-mode mmap --lazy-mode on`, leyendo solo las filas que necesita cada prompt. Esta separación es lo que permite que cuantizaciones de 100-160 GB funcionen con offload parcial en GPUs de 24-96 GB.

El modelo incorpora una torre de visión servida mediante proyectores `mmproj` independientes (BF16 de 1,0 GB y Q8_0 de 0,8 GB), lo que confirma la modalidad image-text-to-text. La model card menciona un drafter de decodificación especulativa denominado DFly2, que no se incluye en esta publicación GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO en la información proporcionada.

## Capacidades
- Generación de texto conversacional multi-turno, con soporte de plantilla de chat vía `--jinja`.
- Comprensión de imágenes (image-text-to-text) mediante los proyectores de visión incluidos.
- Razonamiento y respuesta a instrucciones en inglés y chino.
- Ejecución local en llama.cpp sobre CUDA, Metal y CPU.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Decodificación especulativa prevista vía drafter DFly2, aunque no incluido en este repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso
- Asistente conversacional local con contexto largo: gracias a ventanas de 128K-1M tokens según hardware, puede mantener historiales extensos de conversación o documentos completos en memoria sin truncamiento agresivo.
- Análisis de documentos e imágenes en estaciones de trabajo: con los proyectores `mmproj` se pueden procesar capturas, diagramas o páginas escaneadas junto a texto en un mismo prompt, útil para revisión técnica o extracción de información.
- Despliegue en DGX Spark o Mac Studio para prototipado: las cuantizaciones IQ3_M-E4 (108,1 GB) e IQ2_M-E4 (91,9 GB) caben en memoria unificada de 128 GB, permitiendo probar un modelo de 220B sin clúster GPU.
- Procesamiento por lotes en un solo H100 o H200: con IQ3_XXS-E4 (100,5 GB, 64,9 GB en GPU) o Q5_K_M (176,7 GB, 113,4 GB en GPU) se puede servir el modelo con contexto de 128K-256K para tareas de resumen y clasificación de documentos largos.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 frente a BF16 permiten elegir el punto de equilibrio tamaño/calidad para un pipeline concreto antes de invertir en hardware.
- Investigación sobre arquitecturas MoE con tablas Engram: el repositorio expone el desglose de la tabla y las banderas de llama.cpp necesarias, lo que facilita estudiar el impacto del offload selectivo en latencia y calidad.
- Servicio interno bilingüe inglés-chino: para equipos que necesitan respuestas en ambos idiomas sin depender de APIs externas, con la salvedad de revisar la licencia.

## Benchmarks y rendimiento
Los datos publicados son métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente al modelo BF16 en WikiText-2, chat y texto reservado), no benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16, flash attention off | 375,4 GB | 0,1152 | 89,8% | 0,1987 | 89,0% | 0,0818 | 91,7% |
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

La model card incluye además comparaciones con cuantizaciones AngelSlim: AngelSlim Q4_K_M (168,3 GB) obtiene KL 0,2161 y top-1 85,1% en WikiText-2, AngelSlim Q3_K (155,4 GB) KL 0,2969 y 82,4%, y AngelSlim IQ2_AH (135,0 GB) KL 0,7328 y 71,4%. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

| Hardware | Memoria | Fichero recomendado | Contexto |
|---|---|---|---|
| RTX 4090 / RTX 3090 | 24 GB | offload | 32K |
| RTX 5090 | 32 GB | offload | 32K |
| RTX 6000 Ada o 2 x 24 GB | 48 GB | offload | 32K |
| Una H100 | 80 GB | IQ3_XXS-E4 (100,5 GB, 64,9 GB en GPU) | 128K |
| RTX PRO 6000 Blackwell (GDDR7) | 96 GB | Q3_K_M-E4 (114,2 GB, 78,6 GB en GPU) | 128K |
| DGX Spark | 128 GB unificada | IQ3_M-E4 (108,1 GB) | 128K |
| Mac Studio M5 Max | 128 GB unificada | IQ2_M-E4 (91,9 GB) | 64K |
| Una H200 (HBM3e) | 141 GB | Q5_K_M (176,7 GB, 113,4 GB en GPU) | 256K |
| Una B200 | 192 GB | Q6_K (193,3 GB, 129,9 GB en GPU) | 1M |
| Mac Studio M5 Ultra | 256 GB unificada | Q5_K_M (176,7 GB) | 512K |
| Mac Studio M5 Ultra | 512 GB unificada | Q8_0 (228,9 GB) | 1M |
| Una B300 (HBM3e) | 288 GB | Q8_0 (228,9 GB) | 1M |

- VRAM estimada: depende de la cuantización; el modelo completo en BF16 ocupa 375,4 GB. Las variantes GGUF van de 83,1 GB a 228,9 GB, más 0,8-1,0 GB del proyector de visión.
- GPU recomendadas: H100, H200, B200, B300, RTX PRO 6000 Blackwell para despliegue completo o casi completo; RTX 4090/3090/5090 y configuraciones de 48 GB solo con offload.
- Cabe en GPU de consumo únicamente con offload parcial de la tabla Engram a RAM del sistema; no cabe entero en 24-32 GB.
- Opciones de despliegue: llama.cpp (PR #32517 hasta su merge) con `llama-cli` y `llama-server`; requiere compilar con `-DGGML_CUDA=ON` para NVIDIA. vLLM, TGI, Ollama y otros motores no están documentados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash (este GGUF) | 218,9B | ~12B | hasta 1M según hardware | tencent-hy-license | GGUF en llama.cpp vía PR |
| Hy4-flash BF16 (base) | 218,9B | ~12B | no disponible | tencent-hy-license | safetensors en tencent/Hy4-flash |
| AngelSlim Q4_K_M (cuantización alternativa de Hy4-flash) | 218,9B | ~12B | no disponible | tencent-hy-license | 168,3 GB, calidad inferior en KL (0,2161 vs 0,2123) |
| AngelSlim IQ2_AH (cuantización alternativa de Hy4-flash) | 218,9B | ~12B | no disponible | tencent-hy-license | 135,0 GB, KL 0,7328, top-1 71,4% |

No se dispone de datos de otros modelos de la misma categoría (220B MoE multimodal) en la información proporcionada para establecer una comparativa cruzada de rendimiento.

## Limitaciones y advertencias
- La licencia tencent-hy-license no es de código abierto; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial o redistribución.
- Idiomas soportados declarados: solo inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- El drafter de decodificación especulativa DFly2 no se incluye, por lo que se pierde la aceleración prevista en el modelo original.
- Las cuantizaciones por debajo de Q4_K_M muestran degradación notable: IQ3_M baja a 79,4% top-1 en WikiText-2 e IQ2_XXS a 69,3%, con KL muy superior al BF16.
- El soporte en llama.cpp depende de un PR no fusionado (#32517); actualizaciones del repositorio pueden romper la compilación o el formato.
- El offload de la tabla Engram a RAM del sistema introduce latencia dependiente del ancho de banda de memoria y del tamaño del prompt.
- Riesgo de alucinación inherente a modelos de este tamaño; no se han publicado evaluaciones específicas de sesgos en la información disponible.
- NVFP4 requiere GPUs NVIDIA Blackwell; no es portable a otras arquitecturas.
- El repositorio ocupa 1277,8 GB, lo que exige planificación de almacenamiento incluso para descargar una sola cuantización.
- No hay datos publicados de benchmarks de tareas ni de rendimiento en producción (throughput, latencia) en la información disponible.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/LICENSE
- PR de llama.cpp con soporte Hy4-flash: https://github.com/ggml-org/llama.cpp/pull/32517
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Gráfica de KL por tamaño: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/resolve/main/accuracy-by-size-dark.png
- Gráfica de top-1 por tamaño: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/resolve/main/top1-by-size-dark.png
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
