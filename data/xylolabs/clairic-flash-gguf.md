# Xylolabs/clairic-flash-GGUF

## Resumen

Clairic Flash GGUF es la versión cuantizada en formato GGUF de Cloudflare/clairic-flash, un modelo multimodal de 9B parámetros desarrollado por Cloudflare como fine-tune de Qwen/Qwen3.5-9B para extracción estructurada de información. Xylolabs se encarga de la conversión a GGUF y de la cuantización, publicando nueve variantes de cuantización más un proyector multimodal en BF16 para su uso con llama.cpp.

El modelo resuelve el problema de la extracción de información tipada a partir de entradas de texto e imagen, con soporte para salida estructurada mediante esquemas JSON. Incluye el codificador visual para entrada de imágenes, aunque omite la cabeza de extracción tipada de Cloudflare y el bloque de predicción multi-token no utilizado del checkpoint original.

Es relevante ahora porque permite ejecutar un modelo multimodal de 9B con contexto declarado de hasta 256K tokens en hardware de consumo (RTX 4090, Mac Studio, DGX Spark), manteniendo una fidelidad de cuantización alta: Q8_0 alcanza un 97,95% de acuerdo top-1 frente a inferencia f32 en BF16, y Q4_K_M mantiene un 94,72%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen/Qwen3.5-9B), con codificador visual |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (según tabla de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clairic-flash es un fine-tune de Qwen/Qwen3.5-9B orientado a extracción estructurada de información, con pipeline image-text-to-text. La versión GGUF conserva el codificador visual (proyector multimodal mmproj en BF16, 0,92 GB) pero excluye la cabeza de extracción tipada de Cloudflare y el bloque de predicción multi-token no utilizado del checkpoint. La arquitectura subyacente es un transformer denso de 9B parámetros, sin mezcla de expertos.

El proceso de cuantización emplea imatrix (se incluye clairic-flash.imatrix.gguf, 8,8 MB) y produce nueve variantes con fidelidad medida frente a inferencia f32 sobre pesos BF16 en texto mixto. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo base de Cloudflare y no se reproducen aquí.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Entrada de imágenes (image-text-to-text) mediante el proyector multimodal incluido.
- Salida estructurada: soporte de esquemas JSON vía response_format con json_schema en llama-server o --json-schema en llama-cli.
- Extracción de información tipada, propósito principal del fine-tune.
- Modo thinking configurable mediante chat-template-kwargs (enable_thinking), con etiquetas think.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de plantilla Jinja (--jinja) para formateo de chat.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Extracción estructurada de datos de facturas y documentos: el modelo recibe una imagen o texto y devuelve JSON validado contra un esquema, lo que permite integrarlo en pipelines de digitalización contable sin post-procesado manual.
- Procesamiento de formularios escaneados: gracias al codificador visual y a la ventana de 256K tokens, puede procesar lotes de documentos en una sola sesión manteniendo el contexto.
- Enriquecimiento de bases de datos: extracción de entidades y campos tipados desde correos, contratos o tickets para poblar tablas relacionales con salida JSON conforme a esquema.
- Asistente de atención al cliente con contexto largo: gestión de conversaciones multi-turno con historial extenso gracias a los 256K tokens de contexto, ejecutable en una RTX 4090 con Q8_0.
- Automatización de clasificación documental: uso del modo thinking desactivado para respuestas rápidas y deterministas en tareas de etiquetado estructurado.
- Despliegue en estaciones de trabajo Apple Silicon: con Q4_K_M (5,69 GB) funciona en un Mac mini M4 de 32 GB a 17,8 tok/s de generación y 210 tok/s de prompt processing, adecuado para prototipado local.
- Extracción multimodal en el borde: con IQ4_XS (5,27 GB) cabe en GPUs de 8-12 GB, permitiendo procesamiento de imágenes en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de cuantización (KL media y acuerdo top-1 frente a f32 sobre pesos BF16, en texto mixto):

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,0072 | 97,95% |
| Q6_K | 7,37 GB | 0,0132 | 96,94% |
| Q5_K_M | 6,50 GB | 0,0203 | 95,98% |
| Q4_K_M | 5,69 GB | 0,0293 | 94,72% |
| Q4_K_S | 5,37 GB | 0,0507 | 93,13% |
| IQ4_XS | 5,27 GB | 0,0562 | 92,61% |
| Q3_K_M | 4,69 GB | 0,1636 | 87,62% |
| IQ3_M | 4,48 GB | 0,1510 | 87,25% |
| Q2_K | 3,93 GB | 0,1670 | 86,37% |

Velocidad medida con llama-bench (batch 1):

| Hardware | Runtime | Fichero | Prompt processing | Generación | Contexto |
|---|---|---|---:|---:|---:|
| Mac mini M4, 32 GB | llama-bench b12531, Metal | Q4_K_M | 210,42 tok/s (pp512) | 17,83 tok/s (tg128) | depth 0 |
| Mac mini M4, 32 GB | llama-bench b12531, Metal | Q4_K_M | 200,62 tok/s (pp512) | 17,34 tok/s (tg128) | depth 4096 |
| MacBook Pro M5 Max, 128 GB | llama-bench e4b620af1, Metal | Q4_K_M | 2473,02 tok/s (pp512) | 71,00 tok/s (tg128) | depth 0 |
| MacBook Pro M5 Max, 128 GB | llama-bench e4b620af1, Metal | Q4_K_M | 2026,88 tok/s (pp512) | 71,02 tok/s (tg128) | depth 4096 |

## Requisitos de hardware

- VRAM estimada: desde ~4 GB (Q2_K, 3,93 GB) hasta ~9,5 GB (Q8_0, 9,53 GB), más ~0,92 GB del proyector multimodal BF16 si se usa entrada de imagen.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para Q8_0 con contexto 256K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB); RTX PRO 6000 Blackwell (96 GB).
- Cabe en GPU de consumo: sí; Q8_0 en RTX 4090/3090 y RTX 5090; Q4_K_M (5,69 GB) en GPUs de 8 GB o superiores.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256/512 GB).
- Despliegue: llama.cpp (llama-server, llama-cli, llama-bench), versión e4b620af1 o superior; compatible con endpoints.
- Latencia y throughput: ver tabla de velocidad medida; en Mac mini M4 con Q4_K_M, ~17,8 tok/s de generación y ~210 tok/s de prompt processing; en MacBook Pro M5 Max, ~71 tok/s de generación y ~2473 tok/s de prompt processing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Clairic Flash GGUF (Xylolabs) | 8,95B | 256K | Texto + imagen | Apache 2.0 | Sí (9 cuantizaciones) |
| Cloudflare/clairic-flash (base) | 8,95B | no disponible | Texto + imagen | Apache 2.0 | No |
| Qwen/Qwen3.5-9B (base del fine-tune) | ~9B | no disponible | Texto | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La versión GGUF no incluye la cabeza de extracción tipada de Cloudflare ni el bloque de predicción multi-token del checkpoint; el comportamiento de extracción estructurada depende del esquema JSON pasado en la petición, no de la cabeza original.
- Los idiomas soportados no están documentados en la información disponible; no se puede garantizar un rendimiento multilingüe.
- Riesgo de alucinación inherente a modelos generativos; en extracción estructurada conviene validar la salida contra el esquema JSON.
- Las cuantizaciones bajas (Q3_K_M, IQ3_M, Q2_K) degradan notablemente la fidelidad: acuerdo top-1 entre 86% y 88%, frente a más del 94% en Q4_K_M y superiores. No se recomiendan para producción.
- Requiere llama.cpp e4b620af1 o superior; versiones anteriores pueden no cargar correctamente el modelo o el proyector multimodal.
- El contexto de 256K se declara en la tabla de hardware, pero no se especifica si el modelo base fue entrenado con esa longitud; el rendimiento en contextos muy largos no está verificado con benchmarks.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE incluido y las condiciones del modelo base de Cloudflare.
- No hay datos publicados de sesgos conocidos en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clairic-flash-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Modelo Qwen base del fine-tune: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/clairic-flash-GGUF/blob/main/LICENSE
