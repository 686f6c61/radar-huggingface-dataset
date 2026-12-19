# twenim/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es un empaquetado cuantizado del modelo Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos por token) publicado por el usuario twenim en Hugging Face, con el modelo base Qwen/Qwen4-35B-A3B de Alibaba. Se distribuye en el formato propietario gizstack, orientado al motor de inferencia GizStack (construido sobre la herramienta de codigo abierto Gizlang), y no es un checkpoint estandar NVFP4, FP8 ni GGUF: ni vLLM, ni Transformers, ni llama.cpp pueden cargarlo directamente.

El paquete ofrece tres variantes en ramas distintas del repositorio: `fp4` (34,15 GB, para GPUs de 16-32 GB o superiores), `cb3` (20,3 GB, cuantizacion de 3 bits con codebooks para GPUs de 12-16 GB) y `fp8` (49,79 GB, para GPUs de 48-96 GB). Incluye dos drafters de decodificacion especulativa sin perdida (DFlash 2 de 396 MB y MTP nativo de Qwen4 de 503 MB), soporte multimodal de imagen y video, y endpoints compatibles con OpenAI, Anthropic y MCP.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con solo 3B activos en hardware de consumo (desde una GPU de portatil de 8 GB hasta una RTX 5090), con velocidades declaradas de 114,5 tok/s en un portatil de 8 GB y 439,1 tok/s en una RTX 5090 en solitario, ademas de una proteccion integrada contra fugas de caracteres chinos en la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, segun los tags `qwen4_moe` y `moe`; detalles de capas no disponibles |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | Hasta 262K tokens en H100 (mencionado en la model card); 77K con NIAH en cache caliente; no se especifica la ventana nominal exacta |
| Tipos de cuantizacion | FP4 (E2M1 con escalas de bloque E4M3), 3 bits con codebooks (`cb3`), FP8 E4M3 (`fp8`), KV en 16/8/4/2/nv4 bits, n-gramas Q4_0 y Q2_0 |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue (segun metadatos de la model card) |
| Licencia | Apache-2.0 para los pesos; la herramienta `giz` es Apache-2.0; `@giz/llm` es un binario cerrado gratuito bajo GizStack Inference Free License |
| Formato de pesos | gizstack safetensors (`quant_method: gizstack`), con ramas `fp4`, `cb3` y `fp8`; no compatible con GGUF, safetensors estandar de Transformers ni NVFP4 convencional |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token a la vez que mantiene la capacidad de un modelo de 35B. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; estos datos figuran como no disponibles.

La innovacion principal del paquete gizstack es el formato de cuantizacion propio: FP4 con valores E2M1 y escalas de bloque E4M3 en un orden de carriles especifico, con una escala por fila. Ademas, el paquete incluye dos drafters de decodificacion especulativa sin perdida (DFlash 2 y el MTP nativo de Qwen4), decodificacion autoregresiva pura como opcion (`--drafts 0`), un pool de KV compartido con reutilizacion de cache de prefijo en RAM y disco, y una funcion `--script-guard` activada por defecto que reduce las fugas de caracteres chinos en la salida (de 6/11 a 0/11 en las pruebas reportadas) sin coste de velocidad. El paquete tambien incluye `visual.safetensors` para entradas de imagen y video multiparte.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidades multimodales de vision: entrada de imagenes y video multifotograma bajo demanda (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso, con endpoints compatibles con OpenAI, Anthropic (Claude Code) y MCP.
- Capacidades multilingues en ingles, chino, coreano y japones.
- Modo de pensamiento (etiquetas think) preservado por el script-guard.
- Informe de capacidades via `/v1/models` y monitorizacion local en `/monitor`.
- Decodificacion especulativa con DFlash 2 o MTP nativo, seleccionable en tiempo de ejecucion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 77K tokens en cache caliente con NIAH en 251 ms) y soporta endpoints compatibles con OpenAI, lo que facilita integrarlo en backends existentes sin reescribir la capa de API.
- Asistentes de programacion en local: con tool calling, endpoints compatibles con Claude Code y MCP, y decodificacion especulativa que multiplica el throughput, es adecuado para flujos de edicion de codigo asistida ejecutados en la propia maquina del desarrollador.
- Analisis de imagenes y video en el borde: el soporte de vision y video multifotograma permite clasificar, describir o extraer informacion de fotogramas en un portatil con GPU de 8 GB usando la rama `cb3` (20,3 GB).
- Despliegue en hardware de consumo para prototipado: la rama `fp4` (34,15 GB) cabe en una RTX 5090 de 32 GB con preset `--slots 64 --kv 8`, y la rama `cb3` en GPUs de 12-16 GB, lo que permite iterar sobre prompts y agentes sin alquilar infraestructura.
- Generacion multilingue para mercados asiaticos: el soporte de chino, coreano y japones, junto con el script-guard que evita mezclas de escrituras, lo hace util para contenido en esos idiomas.
- Servicio de inferencia multi-cliente: con 32 slots de concurrencia y 9.170 tok/s agregados en una RTX 5090, es viable para servir a un equipo pequeno desde una sola GPU.
- Agentes autonomos con herramientas: la combinacion de MCP, tool calling y razonamiento multi-paso permite construir agentes que consultan APIs externas y ejecutan tareas encadenadas.

## Benchmarks y rendimiento

La model card solo reporta datos de velocidad de GizBench, no de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor | Hardware |
|---|---|---|
| Throughput en solitario | 114,5 tok/s | Portatil con GPU de 8 GB (RTX 4060 Laptop) |
| Throughput en solitario | 439,1 tok/s | RTX 5090 |
| Throughput a 32x concurrencia | 9.170 tok/s | RTX 5090 |
| NIAH 77K en cache caliente | 251 ms | No especificado |
| Contexto maximo | 262K | H100 |
| Script-guard (fugas de escritura) | 6/11 a 0/11 (15/15 en total) | Radeon 8060S, NVFP4 |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- RAM del sistema: 32 GB o mas segun la model card.
- Descarga: 34,15 GB (31,8 GiB) para la rama `fp4`; 20,3 GB para `cb3`; 49,79 GB para `fp8`.
- VRAM estimada: 16-32 GB o mas para `fp4`; 12-16 GB para `cb3`; 48-96 GB para `fp8`.
- GPUs recomendadas: RTX 5090 (32 GB) con `--slots 64 --kv 8`; RTX 4090 (24 GB) con `--slots 4 --kv 8`; RTX 4070 Ti SUPER o RTX 5080 (16 GB) con `--slots 32 --kv 4`; RTX 4060 Laptop (8 GB) para la rama `cb3`; RTX PRO 6000, H100/H200 y L40S para `fp8`.
- Cabe en GPU de consumo: si, desde una GPU de portatil de 8 GB con la rama `cb3` hasta una RTX 5090 con `fp4`.
- Opciones de despliegue: exclusivamente `giz serve` de GizStack (sobre Gizlang), con soporte para NVIDIA CUDA, AMD ROCm/HIP, Apple Silicon Metal, CPU y multi-GPU. No es cargable por vLLM, Transformers ni llama.cpp.
- Latencia y throughput: 114,5 tok/s en 8 GB, 439,1 tok/s en RTX 5090 en solitario, 9.170 tok/s a 32x concurrencia en RTX 5090; 251 ms para NIAH 77K en cache caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 | 35B totales, 3B activos | Hasta 262K (H100) | 114,5-439,1 tok/s segun GPU | Apache-2.0 (pesos); runtime cerrado gratuito | Solo via GizStack |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible | No disponible | Apache-2.0 | Hugging Face, formatos estandar |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona que GizBench compara el rendimiento con Basalt, llama.cpp, vLLM, SGLang, Strata y MLX, pero no se proporcionan cifras de esos motores en la informacion disponible. No se dispone de datos de benchmarks de calidad que permitan comparar frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- El formato gizstack no es compatible con vLLM, Transformers ni llama.cpp; el modelo solo puede ejecutarse con el motor GizStack, lo que introduce dependencia de un proveedor y de un binario cerrado (`@giz/llm`).
- La licencia Apache-2.0 cubre los pesos, pero el binario `@giz/llm` se rige por la GizStack Inference Free License, con terminos propios que deben revisarse para uso comercial.
- No se han publicado datos de entrenamiento, composicion del dataset ni procesos de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas concretas no esta verificado de forma independiente.
- El riesgo de alucinacion no esta cuantificado en la informacion disponible.
- La proteccion contra fugas de caracteres chinos (`--script-guard`) esta activada por defecto, pero los resultados reportados (6/11 a 0/11) provienen de una prueba concreta en Radeon 8060S con NVFP4 y no garantizan ausencia total de fugas en otros contextos.
- La longitud de contexto nominal no se especifica con precision; las cifras de 77K y 262K corresponden a pruebas NIAH en hardware concreto.
- El modelo esta etiquetado como multilingue, pero solo se enumeran cuatro idiomas explicitos (ingles, chino, coreano, japones); el soporte para otros idiomas no esta documentado.
- El repositorio tiene 94,4 GB de tamano total al incluir todas las ramas, lo que exige espacio en disco considerable aunque solo se descargue una rama.

## Enlaces

- Hugging Face: https://huggingface.co/twenim/Qwen4-35B-A3B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de formatos gizstack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- GizStack Inference: https://gizstack.com/inference
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
- GizBench: https://bench.gizstack.com/models/qwen4-35b-a3b
- Releases de Gizlang: https://github.com/gizai/gizlang/releases/latest
- Paquetes GizStack: https://gizstack.com/packages
- Demo en video: https://youtu.be/SxB13uQ-HUg
