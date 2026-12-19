# vok-sh/Qwen3.8-Flash-Next-GizStack

## Resumen

Qwen3.8-Flash-Next-GizStack es un empaquetado del modelo Qwen3.8-Flash-Next (125B parámetros totales, 6B activos por token, arquitectura MoE con 512 expertos por capa) realizado por el usuario vok-sh, orientado al runtime propietario `giz serve` de Gizlang. No es un checkpoint estándar NVFP4, FP8 ni GGUF: vLLM, Transformers y llama.cpp no pueden cargarlo. El paquete parte de `nvidia/Qwen3.8-Flash-Next-NVFP4`, a su vez derivado de `Qwen/Qwen3.8-Flash-Next`, e incluye una tabla de embeddings de n-gramas con hash de 51B parámetros y un drafter MTP nativo de 4B para decodificación especulativa.

Su relevancia radica en que permite ejecutar un modelo MoE de 125B en una única GPU de 96 GB (RTX PRO 6000) con residencia total en VRAM, o incluso en una RTX 5090 de 32 GB mediante tiering automático de expertos entre VRAM y RAM del host. El modelo es multimodal (image-text-to-text), soporta inglés, chino, coreano, japonés y multilingüe, y se distribuye bajo NVIDIA Open Model License y Qwen Community License 1.0. El repo ocupa 103,3 GB y requiere al menos 96 GB de RAM de sistema (128 GB recomendados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (512 expertos por capa) con MTP drafter nativo y tabla de embeddings de n-gramas con hash |
| Parametros totales | 125B (más 51B de tabla de embeddings n-grama y 4B de drafter MTP) |
| Parametros activos | 6B por token |
| Longitud de contexto | Hasta 65.536 tokens (configurado vía `--context`; verificado con 64K en RTX PRO 6000) |
| Tipos de cuantizacion | FP4 (formato GizStack propietario); KV cache Q8/Q4 configurable |
| Idiomas soportados | Inglés, chino, coreano, japonés, multilingüe |
| Licencia | NVIDIA Open Model License + Qwen Community License 1.0; herramienta `giz` Apache-2.0; motor `@giz/llm` propietario (GizStack Inference Free License) |
| Formato de pesos | GizStack (no compatible con safetensors estándar, GGUF, NVFP4 ni FP8); ramas por formato (`fp4` en `main`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 125B parámetros totales y 6B activos por token, distribuidos en 512 expertos por capa. Incorpora una tabla de embeddings de n-gramas con hash de 51B parámetros (mapeada como Q4_0, 28,8 GB) y un drafter MTP (Multi-Token Prediction) nativo de 4B que habilita decodificación especulativa sin modelo auxiliar externo. El pipeline es image-text-to-text, lo que confirma capacidades de visión y lenguaje.

El empaquetado GizStack convierte los pesos desde `nvidia/Qwen3.8-Flash-Next-NVFP4` y añade compatibilidad con APIs OpenAI y Anthropic, además de MCP (Model Context Protocol). La inferencia se ejecuta mediante el motor `@giz/llm` de Gizlang, que implementa tiering automático de expertos entre VRAM y RAM del host fijada (pinned), permitiendo ejecutar el modelo en GPUs de 32 GB. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, chino, coreano, japonés y multilingüe.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con opción de desactivar visión (`--no-vision`).
- Razonamiento y generación de código (verificado en benchmarks de código con 255,2 tok/s en RTX PRO 6000).
- Salida JSON estricta (verificado con gate de corrección de schema JSON estricto).
- Aritmética exacta (verificado con gate de corrección de aritmética exacta).
- Recuperación de información en contexto largo (verificado con needle-in-a-haystack de 15K tokens).
- Decodificación especulativa nativa mediante MTP drafter (hasta 2.608 tok/s pico en 32× paralelo).
- Compatibilidad con APIs OpenAI y Anthropic.
- Soporte de MCP (Model Context Protocol) para integración con herramientas y agentes.
- Soporte de tool calling / function calling (implícito en la compatibilidad OpenAI/Anthropic y MCP).
- Ejecución en paralelo con múltiples slots (hasta 32 slots configurados).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 65.536 tokens, lo que permite mantener historiales largos y documentación de producto en el contexto. Con 32 slots en paralelo y 1.253 tok/s agregados en RTX PRO 6000, puede atender decenas de conversaciones simultáneas.
- Generación de código en producción: soporta salida JSON estricta y tool calling vía APIs compatibles con OpenAI/Anthropic, lo que facilita su integración en pipelines de CI/CD para generación de tests, revisión de código o autocompletado con verificación de schema.
- Agentes autónomos multi-paso: la compatibilidad con MCP y las APIs OpenAI/Anthropic permite conectar el modelo a herramientas externas. El benchmark de 32× Agents en RTX PRO 6000 (356 tok/s agregados, 1.852 tok/s pico) demuestra viabilidad para cargas de agentes concurrentes.
- Análisis de documentos con imagen: el pipeline image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto con texto, útil en extracción de datos de facturas o informes.
- Razonamiento matemático y aritmética exacta: el gate de corrección de aritmética exacta verificado indica que el modelo es adecuado para tareas de cálculo financiero o científico donde la precisión numérica es crítica.
- Procesamiento de contexto largo (RAG): con 64K de contexto y needle-in-a-haystack de 15K verificado, el modelo puede indexar y recuperar información de corpus extensos en una sola pasada, reduciendo la necesidad de chunking agresivo.
- Despliegue en hardware de consumo: mediante tiering automático en RTX 5090 (32 GB) + 128 GB RAM, el modelo puede ejecutarse en estaciones de trabajo sin cluster, con 44-67 tok/s en modo solo, adecuado para prototipado y desarrollo local.
- Servicio de inferencia de alta concurrencia: en RTX PRO 6000 con 32 slots y MTP, alcanza 2.608 tok/s pico, apto para servir a múltiples usuarios simultáneamente en entornos de producción.

## Benchmarks y rendimiento

Los benchmarks disponibles son de rendimiento de inferencia (tok/s, TTFT, prefill) medidos con GizBench, no de calidad de modelo (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de calidad en la información disponible.

**Rendimiento en 1× NVIDIA RTX PRO 6000 (96 GB, 100% VRAM + MTP):**

| Carga | Concurrencia | Solo tok/s | Agregado tok/s | Pico tok/s | Prefill tok/s | TTFT p50 | Potencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| Code | 1 | 255,2 | 255,2 | 255,2 | — | 74 ms | 296 W |
| JSON | 1 | 247,6 | 247,6 | 247,6 | — | 70 ms | 284 W |
| Prose | 1 | 237,4 | 237,4 | 237,4 | — | 138 ms | 299 W |
| Chat | 1 | 229,6 | 229,6 | 229,6 | — | 64 ms | 304 W |
| Prefill 2K | 1 | 163,6 | 163,6 | 163,6 | 6.753 | 408 ms (86 ms warm) | 255 W |
| Prefill 16K | 1 | 141,6 | 141,6 | 141,6 | 8.317 | 2.692 ms (137 ms warm) | 297 W |
| 4× Parallel | 4 | 102,5 | 409,9 | 462 | — | 99 ms | 365 W |
| 8× Parallel | 8 | 74,7 | 597,8 | 818 | — | 93 ms | 329 W |
| 16× Parallel | 16 | 32,6 | 522,1 | 1.238 | — | 123 ms | 327 W |
| 32× Parallel (warm swarm) | 32 | 39,2 | 1.253 | 2.608 | — | 208 ms | 374 W |
| 32× Agents | 32 | 11,1 | 356,0 | 1.852 | — | 434 ms | 298 W |

**Rendimiento en 1× NVIDIA RTX 5090 (32 GB + 108 GB RAM, tiering automático):**

| Carga | Concurrencia | Solo tok/s | Agregado tok/s | Pico tok/s | TTFT p50 | Potencia |
|---|---:|---:|---:|---:|---:|---:|
| Prose | 1 | 66,9 | 66,9 | 66,9 | 390 ms | 174 W |
| Code | 1 | 54,4 | 54,4 | 54,4 | 385 ms | 146 W |
| JSON | 1 | 52,8 | 52,8 | 52,8 | 406 ms | 176 W |
| Chat | 1 | 44,1 | 44,1 | 44,1 | 531 ms | 163 W |
| 4× Parallel | 4 | 22,8 | 91,1 | 112 | 658 ms | 170 W |
| 16× Parallel | 16 | 5,2 | 83,5 | 115 | 747 ms | 153 W |
| 16× Agents | 16 | 4,5 | 71,9 | 115 | 2.995 ms | 146 W |

Prefill en frío en RTX 5090 (tiered): 804 tok/s en prompts de 2,7K (3.425 ms frío → 112 ms caliente) y 792 tok/s en prompts de 22,4K (28.256 ms frío → 120 ms caliente).

Todos los runs superaron los 3 gates de corrección dinámica (`exact_pass=1`): aritmética exacta, schema JSON estricto y needle-in-a-haystack de 15K tokens.

## Requisitos de hardware

- VRAM estimada: 96 GB para residencia total en VRAM (RTX PRO 6000); 32 GB con tiering automático de expertos a RAM del host (RTX 5090).
- RAM de sistema: mínimo 96 GB (128 GB recomendados); la tabla de n-gramas Q4_0 ocupa 28,8 GB mapeados para acceso GPU.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB GDDR7, verificado), NVIDIA GeForce RTX 5090 (32 GB GDDR7 + 128 GB RAM, verificado con tiering). El README menciona H100 NVL y B200 como compatibles con 96 GB.
- Cabe en consumer GPU: sí, en RTX 5090 (32 GB) mediante tiering, con rendimiento reducido (44-67 tok/s solo).
- Opciones de despliegue: exclusivamente `giz serve` de Gizlang (`npm install -g @gizai/cli` o instaladores nativos para Linux, macOS y Windows). No compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tablas de benchmarks arriba. TTFT p50 de 64-138 ms en RTX PRO 6000 solo; 385-531 ms en RTX 5090 solo.
- Descarga: 103,3 GB (96,2 GiB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Compatibilidad runtime |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GizStack | 125B totales / 6B activos (MoE) | Hasta 65.536 | GizStack (propietario) | NVIDIA Open Model License + Qwen Community License 1.0 | Solo `giz serve` |
| Qwen/Qwen3.8-Flash-Next | 125B totales / 6B activos (MoE) | No disponible | Safetensors estándar | Qwen Community License 1.0 | vLLM, Transformers, llama.cpp |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125B totales / 6B activos (MoE) | No disponible | NVFP4 | NVIDIA Open Model License | vLLM (NVFP4), TensorRT-LLM |

El modelo base Qwen3.8-Flash-Next y la versión NVFP4 de NVIDIA son las alternativas directas. La diferencia clave de GizStack es el empaquetado con MTP drafter nativo, tabla de n-gramas y tiering automático, a costa de quedar atado al runtime propietario `giz serve`. No se dispone de datos de benchmarks de calidad para comparar rendimiento entre las tres variantes.

## Limitaciones y advertencias

- Formato propietario: los pesos GizStack no son compatibles con vLLM, Transformers, llama.cpp, Ollama ni TGI. El uso queda ligado al runtime `@giz/llm` de Gizlang, que es closed source (aunque gratuito para uso comercial bajo GizStack Inference Free License).
- Licencia restrictiva: NVIDIA Open Model License y Qwen Community License 1.0 imponen condiciones para uso comercial que deben revisarse antes de producción.
- Requisitos de RAM elevados: mínimo 96 GB de RAM de sistema (128 GB recomendados), lo que excluye la mayoría de estaciones de trabajo convencionales.
- Descarga de 103,3 GB: requiere almacenamiento y ancho de banda considerables.
- Visión desactivada en los benchmarks verificados: todos los runs usan `--no-vision`, por lo que el rendimiento con visión activa no está medido.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que permitan estimar la tasa de alucinación o la fidelidad factual.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de idioma: el modelo soporta inglés, chino, coreano, japonés y multilingüe; no se especifica el nivel de soporte para español.
- Contexto verificado: los benchmarks usan 32K y 64K de contexto; no hay verificación publicada más allá de 64K.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Dependencia de un único proveedor de runtime: la hoja de ruta de Gizlang y `@giz/llm` condiciona la disponibilidad futura del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-GizStack
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Documentación de formatos GizStack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
- Benchmarks GizBench: https://bench.gizstack.com/models/qwen3.8-flash-next
- Gráfico de rendimiento: https://gizstack.com/gizbench/qwen3.8-flash-next.svg
