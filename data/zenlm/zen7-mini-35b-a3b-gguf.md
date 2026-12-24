# zenlm/zen7-mini-35b-a3b-GGUF

## Resumen

Zen 7 Mini 35B-A3B GGUF es la variante cuantizada en formato GGUF del modelo Zen7-Mini-35B-A3B de zenlm (plataforma Hanzo AI), un modelo de lenguaje de tipo Mixture-of-Experts con 35.896 millones de parámetros totales y unos 3.000 millones activos por token. La ficha corresponde a la release oficial `v20261215-nullspace-v2f-r3`, publicada el 13 de diciembre de 2026 y con más de 14.500 descargas en el Hub.

El modelo emplea una arquitectura MoE de 40 capas con 256 expertos enrutados (top-8 más un experto compartido), atención híbrida full/linear con Hyper-Connections, una tabla PLE de n-gramas en FP8 en la capa 1, cabezal de predicción multi-token y pesos de bucle de recurrencia de 1 a 9 iteraciones. La arquitectura maneja hasta 1 millón de tokens de contexto, lo que lo sitúa en la categoría de modelos de razonamiento y agentes desplegables en hardware local, incluido Apple Silicon, ROCm (Strix Halo) y Vulkan (Intel Xe2/Xe3).

La propuesta de valor es la combinación de cuantización agresiva (variantes MIXED-v2 de 13,77 GB, PQ2_0 de 12,40 GB y PTQ1_0 de 10,35 GB), licencia Apache 2.0 y soporte de tool calling verificado, orientada a inferencia en local con el motor `hanzo-engine` o en vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts transformer híbrido full/linear attention con Hyper-Connections, tabla PLE FP8 de n-gramas en capa 1, cabezal de predicción multi-token y pesos de bucle de recurrencia 1-9x; 40 capas, 256 expertos enrutados, top-8 más experto compartido |
| Parámetros totales | 35.896.231.808 (35B) |
| Parámetros activos | ~3B (modelo A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (arquitectura de 1M); KV cache Polar 4-bit de 5,31 GiB y 3-bit de 3,59 GiB a 1M |
| Tipos de cuantización | GGUF: MIXED-v2 (qtype GGML 142, 13,77 GB), PQ2_0 (12,40 GB), PTQ1_0 (10,35 GB), PLE-Q4_0 (11,52 GB); cuantización ternary / QAT / KL-QAT |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 84,3 GB); el modelo base se distribuye en safetensors (model-00001-of-00011.safetensors) |

## Arquitectura y entrenamiento

El modelo base zenlm/zen7-35b-a3b es un MoE de 35B totales y 3B activos distribuido en 40 capas, con 256 expertos enrutados y enrutado top-8 más un experto compartido. La atención es híbrida entre capas de atención completa y atención lineal, con Hyper-Connections como mecanismo de conexión residual, e incluye un encoder de visión según la model card. Destaca la tabla PLE (Per-Layer Embedding) de n-gramas almacenada en FP8 en la capa 1, que permite "hornear" conocimiento específico de dominio sin tocar los expertos enrutados. También dispone de un cabezal de predicción multi-token y pesos de bucle de recurrencia que permiten repetir el bloque 1 a 9 veces en inferencia para aumentar el esfuerzo de cómputo.

El entrenamiento combina cuantización consciente (QAT / KL-QAT) con técnicas de escalado ternary y sufijos de cuantización PQ2_0 y PTQ1_0. En las variantes especializadas (Zen7-Coder y Zen7-Cyber) se añadió un overlay OSS PLE con 7.098 buckets de 3-gramas sin colisión extraídos de 863 repositorios Hanzo/Lux/Zoo, integrado directamente en la tabla PLE FP8 sin tocar los expertos enrutados. La model card no detalla el número total de tokens de entrenamiento ni la composición del dataset del modelo base; se menciona una fase de alineamiento con `hanzoai/align` (capas L8..39, alpha=1.3) para reducir respuestas vacías y "bleed" neutral.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, chino y otros idiomas.
- Razonamiento avanzado con modo de pensamiento activable ("thinking ON") y esfuerzo de razonamiento configurable (`reasoning_effort=high`).
- Generación y edición de código, incluidos parches en repositorios reales (SWE-bench Verified evaluado).
- Matemáticas de competición (AIME 2025 evaluado).
- Tool calling y function calling: la model card reporta `3/3` tool calls y `9/9` tool calls en los gates combinados de la familia.
- Soporte de agentes y razonamiento multi-paso (evaluado con SWE-bench Verified, que requiere `max_turns=14`).
- Capacidades de visión según la descripción arquitectónica del modelo base, si bien la model card de la variante GGUF no añade benchmarks multimodales.
- Compatibilidad con MCP (etiqueta explícita `mcp`).
- Decodificación con predicción multi-token y bucles de recurrencia para ajustar coste/calidad.
- Resistencias verificadas en la familia: `0/803` respuestas vacías y `0/803` bleed corporativo en `Propaganda_Eval`.

## Casos de uso

- Asistente de programación local: el modelo se ejecuta en un portátil con Apple Silicon o en un Strix Halo con 48,91 tok/s reportados, generando y revisando código sin enviar datos a un tercero; su ventana de 1M y su entrenamiento en SWE-bench Verified lo hacen adecuado para editar repositorios enteros.
- Agente de resolución de issues en CI/CD: el soporte de tool calling (9/9 en gates) y el razonamiento multi-paso permiten invocar el sistema de ficheros, ejecutar tests y proponer parches en un pipeline automatizado.
- Atención al cliente multilingüe: la combinación de inglés, chino y otros idiomas con conversaciones multi-turno y ventana de 1M permite gestionar hilos largos de reclamaciones sin truncar el historial.
- Análisis de documentos extensos: la arquitectura admite 1.048.576 tokens con KV cache cuantizado a 4-bit (5,31 GiB) y 3-bit (3,59 GiB), lo que permite resumir o consultar libros completos, expedientes jurídicos o logs masivos en un único contexto.
- Despliegue en edge y hardware sin GPU discreta: las variantes PQ2_0 (12,40 GB) y PTQ1_0 (10,35 GB) caben en equipos con 16 GB de memoria unificada, ampliando el acceso a modelos de nivel 35B sin servidores CUDA.
- Filtrado y clasificación en servidor de bajo presupuesto: el motor `hanzo-engine` reporta 0,295 GiB de HBM por usuario activo de 1M tokens con offload QSA, lo que permite atender muchos usuarios concurrentes en una sola máquina.
- Investigación reproducible en razonamiento: con licencia Apache 2.0 y variantes de cuantización documentadas, el modelo se puede reproducir y comparar frente a Qwen4-35B-A3B en entornos académicos.

## Benchmarks y rendimiento

La model card publica la suite de paridad de 1.214 preguntas (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164) en modo thinking OFF y `temp=0.0`:

| Modelo (v20261215-nullspace-v2f-r3) | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) | vs Qwen4-Unbound BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% (411) | 94,7% (284) | 96,4% (241) | 91,5% (150) | 89,5% (1.086) | +4,7 pts |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0% (395) | 94,3% (283) | 94,8% (237) | 90,9% (149) | 87,6% (1.064) | +2,8 pts |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% (389) | 95,3% (286) | 95,2% (238) | 90,2% (148) | 87,4% (1.061) | +2,6 pts |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE OSS) | 77,0% (385) | 94,0% (282) | 94,4% (236) | 89,6% (147) | 86,5% (1.050) | +1,7 pts |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% (1.030) | baseline |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% (1.015) | -1,2 pts |

Benchmarks externos (thinking ON, `reasoning_effort=high`, `temp=0.0`, `passes=1`):

| Benchmark | Cobertura | Modelo | Resultado | Desglose |
|---|---|---|---:|---|
| GPQA Diamond | 198/198 | Zen7-35B-A3B-mlx-4bit | 76,3% (151/198) | boxed estricto 75,8% (150/198), 0 truncados |
| AIME 2025 | 30/30 | zen7 (v2f-r3) | 66,7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | test6.jsonl 2025-01..04 (30) | Zen7-35B-A3B-mlx-4bit | 46,7% (14/30) | Easy 7/9, Medium 4/7, Hard 3/14 |
| SWE-bench Verified | 20 problemas gold-verified en Python | zen7 (v2f-r3) | 45,0% (9/20) | Django 5/10, Flask 1/1, SymPy 3/9 |

Gates adicionales de la familia: `Propaganda_Eval` (803/803) con 0% de bleed corporativo, 0% de respuestas vacías y 0% de propaganda de encuadre estatal; gates coding/tool en Blackwell NVFP4 y ROCm con 27/27 coding y 9/9 tool calls (100%) combinados; `zen7-mini` MIXED-v2 con 15/16 (93,8%) en `merge_intervals`.

## Requisitos de hardware

- Memoria para inferencia: el repo contiene ficheros de 10,35 GB (PTQ1_0), 11,52 GB (PLE-Q4_0), 12,40 GB (PQ2_0) y 13,77 GB (MIXED-v2); en la práctica, con 16 GB de memoria unificada o VRAM se ejecuta la variante PTQ1_0, y con 16 GB o más, MIXED-v2.
- KV cache a 1M tokens: 5,31 GiB con Polar 4-bit y 3,59 GiB con 3-bit, según la model card del motor `hanzo-engine v1.7.114`.
- GPUs recomendadas: NVIDIA DGX Spark GB10 (`sm_121a`, 232,7 GB/s sostenidos en GEMV uint4), GPUs Blackwell `sm_120a`, AMD ROCm `gfx1151` (Strix Halo, 48,91 tok/s reportados) e Intel Xe2/Xe3 vía Vulkan con auto-perfilado Wave32/64 y DPAS coopmat.
- Apple Silicon: la model card reporta ejecución MLX (4-bit y 8-bit) y restauración de página fría Metal de 9,33 ms.
- Consumer GPU: cabe en equipos de 16 GB de memoria unificada con las variantes PQ2_0 y PTQ1_0; no se publican cifras de VRAM definitivas para RTX 4090.
- Opciones de despliegue: `hanzo-engine` (instalación con `curl -fsSL https://hanzo.sh | sh` y `hanzo model run zen7`), vLLM (el overlay PLE funciona nativamente en vLLM estándar) y llama.cpp y servidores compatibles con GGUF; la model card no detalla soporte de Ollama ni TGI.
- Throughput: 48,91 tok/s en AMD ROCm Strix Halo y 232,7 GB/s de ancho de banda en DGX Spark GB10; el resto de cifras de latencia no están disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-Mini 35B-A3B (esta ficha) | 35B totales / 3B activos | 1M | 89,5% total en suite de paridad 1.214 (MLX 8-bit); 76,3% GPQA Diamond | Apache 2.0 | Hugging Face, hanzo.ai, api.hanzo.ai |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | No disponible en la información | 84,8% total en la misma suite; GPQA no disponible | No disponible en la información | Referencia de la suite |
| Zen7-35B-A3B (base) | 35B totales / 3B activos | 1M | 82,2% MMLU, 91,5% HumanEval | Apache 2.0 | Hugging Face |
| Zen7-Coder-35B-A3B | 35B totales / 3B activos | 1M | 90,9% HumanEval, 87,6% total | Apache 2.0 | Hugging Face |

La comparación principal es frente al Qwen4-35B-A3B-Unbound de misma arquitectura y tamaño, sobre el que Zen7 reivindica entre +1,7 y +4,7 puntos en la suite de paridad según la variante. No se dispone de datos comparables con otros modelos de la competencia en la información proporcionada.

## Limitaciones y advertencias

- La model card procede del propio autor del modelo: los benchmarks y gates son autoinformados y no han sido replicados por terceros en la información disponible.
- Riesgo de alucinación y de contaminación por datos de entrenamiento no cuantificado; la evaluación de `Propaganda_Eval` mide bleed de marca y encuadres concretos, no la veracidad general.
- Sesgos no evaluados de forma independiente; la cobertura idiomática se centra en inglés y chino, con soporte multilingüe no desglosado por idioma.
- El modelo `zen7-mini` MIXED-v2 en `merge_intervals` obtiene 15/16 frente al 16/16 de `zen7` y `zen7-coder` en NVFP4; la variante mini puede rendir algo peor en tareas de código exigentes.
- La variante GGUF es una cuantización del base; las cifras de la suite completa corresponden a pesos MLX 4-bit y 8-bit, no a las cuantizaciones PQ2_0 o PTQ1_0 de 10-12 GB, cuyo rendimiento exacto no se detalla.
- Licencia Apache 2.0 sin restricciones de uso comercial conocidas; el aviso sobre filtración de "bleed" corporativo (`0/803`) se refiere al modelo base, no está garantizado tras cuantizar.
- La arquitectura usa un qtype GGML propriétario (`142`) para MIXED-v2: requiere el motor `hanzo-engine` o una versión de llama.cpp que lo soporte, y no se garantiza compatibilidad con runtimes GGUF estándar.
- Las capacidades de visión descritas en la arquitectura no se han evaluado en la model card de esta variante GGUF; no debe asumirse funcionamiento multimodal sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Organización en Hugging Face: https://huggingface.co/zenlm
- Página del producto: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalador del motor: https://hanzo.sh
