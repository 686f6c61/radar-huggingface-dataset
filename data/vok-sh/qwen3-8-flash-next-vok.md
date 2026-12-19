# vok-sh/Qwen3.8-Flash-Next-Vok

## Resumen
Qwen3.8-Flash-Next-Vok es un empaquetado del modelo Qwen3.8-Flash-Next (desarrollado por Qwen y cuantizado por NVIDIA en formato NVFP4) realizado por el usuario vok-sh bajo el formato de pesos propietario GizStack. Se trata de un modelo de lenguaje y visión de arquitectura MoE (Mixture of Experts) con 125.000 millones de parámetros totales y 6.000 millones activos por token, repartidos entre 512 expertos por capa, además de una tabla de embeddings de n-gramas con hash de 51.000 millones de parámetros y un drafter MTP nativo de 4.000 millones para decodificación especulativa.

El modelo resuelve el problema de desplegar un MoE de gran tamaño en hardware de consumo o en una única GPU profesional, mediante tiering automático entre VRAM y RAM del host, sin necesidad de un clúster de 8× B200. Su relevancia actual radica en que combina contexto largo, capacidades visión-lenguaje, soporte de tool calling y agentes, y compatibilidad con APIs de OpenAI y Anthropic, todo con licencia NVIDIA Open Model License y Qwen Community License 1.0. El repositorio ocupa 103,3 GB y requiere al menos 96 GB de RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atención estándar, MTP nativo para decodificación especulativa y tabla de embeddings de n-gramas con hash |
| Parametros totales | 125.000 millones (125B), incluyendo 51B de tabla de n-gramas con hash y 4B del drafter MTP |
| Parametros activos | 6.000 millones (6B) por token, sobre 512 expertos por capa |
| Longitud de contexto | Hasta 65.536 tokens (64K) en configuraciones verificadas; 32.768 tokens en la configuración de RTX 5090 con 128 GB de RAM |
| Tipos de cuantizacion | FP4 (formato NVFP4 de NVIDIA), Q8 para KV cache, Q4_0 para la tabla de n-gramas; empaquetado en formato GizStack (no es GGUF, NVFP4 estándar ni FP8) |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko), japonés (ja), multilingüe |
| Licencia | NVIDIA Open Model License y Qwen Community License 1.0 (el toolchain `giz` es Apache-2.0; el motor `@giz/llm` es gratuito para uso comercial pero de código cerrado) |
| Formato de pesos | GizStack (formato propietario con ramas por formato, p. ej. rama `fp4` en `main`); no cargable por vLLM, Transformers ni llama.cpp |

## Arquitectura y entrenamiento
La arquitectura es un transformer MoE con 512 expertos por capa y 6B parámetros activos por token sobre un total de 125B. Incluye una tabla de embeddings de n-gramas con hash de 51B parámetros (mapeada en Q4_0, 28,8 GB, para acceso desde GPU) y un drafter MTP (Multi-Token Prediction) nativo de 4B parámetros que habilita decodificación especulativa. El modelo base es Qwen/Qwen3.8-Flash-Next, cuantizado por NVIDIA a NVFP4 (nvidia/Qwen3.8-Flash-Next-NVFP4) y posteriormente empaquetado por vok-sh en formato GizStack.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la información proporcionada. La innovación técnica destacable es el empaquetado GizStack con tiering automático de expertos entre VRAM y RAM del host, que permite ejecutar el modelo en una única GPU de 32 GB (RTX 5090) con 128 GB de RAM, o 100% residente en VRAM en una RTX PRO 6000 de 96 GB, con decodificación especulativa MTP nativa.

## Capacidades
- Generación de texto, razonamiento, código, matemáticas y conversación multi-turno.
- Capacidades visión-lenguaje (pipeline image-text-to-text), aunque las configuraciones verificadas de rendimiento usan `--no-vision`.
- Soporte de tool calling y function calling, con compatibilidad con APIs de OpenAI y Anthropic.
- Soporte de agentes y razonamiento multi-paso, con modo MCP (Model Context Protocol).
- Capacidades multilingües en inglés, chino, coreano y japonés.
- Decodificación especulativa nativa mediante drafter MTP (hasta 255 tok/s en solitario en RTX PRO 6000).
- Modo de pensamiento (etiquetas think) según los tags del modelo.
- Compatibilidad con Gizlang y GizStack para despliegue con `giz serve`.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 64K tokens, lo que permite mantener historiales largos y documentación de producto en la ventana de contexto sin truncamiento.
- Generación de código en producción: soporta tool calling y APIs compatibles con OpenAI y Anthropic, por lo que puede integrarse en pipelines de CI/CD y editores con function calling para autocompletado, revisión y generación de tests.
- Agentes autónomos multi-paso: con soporte de MCP y razonamiento multi-paso, puede orquestar herramientas externas en flujos de trabajo complejos, con hasta 32 agentes en paralelo (356 tok/s agregados en RTX PRO 6000).
- Procesamiento de documentos con visión: el pipeline image-text-to-text permite extraer información de imágenes y documentos escaneados, combinando OCR implícito con razonamiento sobre el contenido.
- Servicio de inferencia de alto rendimiento en una sola GPU: con 100% de residencia en VRAM en una RTX PRO 6000 de 96 GB, alcanza 1.253 tok/s agregados en 32 hilos paralelos y 8.317 tok/s de prefill en prompts de 16K, adecuado para servir a múltiples usuarios.
- Despliegue en hardware de consumo: con tiering automático en una RTX 5090 de 32 GB y 128 GB de RAM, ofrece 44-67 tok/s en solitario, suficiente para asistentes personales o prototipos con presupuesto limitado.
- Razonamiento matemático y JSON estructurado: las puertas de corrección dinámica verificadas (aritmética exacta, esquema JSON estricto y needle-in-a-haystack de 15K tokens) lo hacen apto para extracción de datos estructurados y cálculo verificable.
- Asistencia multilingüe: cubre inglés, chino, coreano y japonés, útil para soporte y localización en mercados asiáticos y anglosajones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia en hardware verificado:

| Workload | Concurrencia | Solo tok/s | Agregado tok/s | Pico tok/s | Prefill tok/s | TTFT p50 |
|---|---:|---:|---:|---:|---:|---:|
| 1× Code (RTX PRO 6000) | 1 | 255,2 | 255,2 | 255,2 | — | 74 ms |
| 1× JSON (RTX PRO 6000) | 1 | 247,6 | 247,6 | 247,6 | — | 70 ms |
| 1× Prose (RTX PRO 6000) | 1 | 237,4 | 237,4 | 237,4 | — | 138 ms |
| 1× Chat (RTX PRO 6000) | 1 | 229,6 | 229,6 | 229,6 | — | 64 ms |
| Prefill 2K (RTX PRO 6000) | 1 | 163,6 | 163,6 | 163,6 | 6.753 | 408 ms (86 ms warm) |
| Prefill 16K (RTX PRO 6000) | 1 | 141,6 | 141,6 | 141,6 | 8.317 | 2.692 ms (137 ms warm) |
| 32× Parallel (RTX PRO 6000) | 32 | 39,2 | 1.253 | 2.608 | — | 208 ms |
| 32× Agents (RTX PRO 6000) | 32 | 11,1 | 356,0 | 1.852 | — | 434 ms |
| 1× Prose (RTX 5090 tiered) | 1 | 66,9 | 66,9 | 66,9 | — | 390 ms |
| 1× Code (RTX 5090 tiered) | 1 | 54,4 | 54,4 | 54,4 | — | 385 ms |
| 1× Chat (RTX 5090 tiered) | 1 | 44,1 | 44,1 | 44,1 | — | 531 ms |
| 16× Parallel (RTX 5090 tiered) | 16 | 5,2 | 83,5 | 115 | — | 747 ms |

En RTX 5090 con tiering, el prefill en frío alcanza 804 tok/s en prompts de 2,7K y 792 tok/s en prompts de 22,4K. Todas las ejecuciones superaron las tres puertas de corrección dinámica (`exact_pass=1`): aritmética exacta, esquema JSON estricto y needle-in-a-haystack de 15K tokens.

## Requisitos de hardware
- VRAM estimada para inferencia: 100% de residencia en VRAM requiere una GPU de 96 GB (RTX PRO 6000); con tiering automático entre VRAM y RAM del host, funciona en una GPU de 32 GB (RTX 5090) con 128 GB de RAM del sistema.
- RAM del sistema: mínimo 96 GB, recomendado 128 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB GDDR7, verificado), NVIDIA GeForce RTX 5090 (32 GB GDDR7 + 108-128 GB RAM, verificado con tiering). El autor menciona H100 NVL y B200 como compatibles con 96 GB de GPU.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB mediante tiering con RAM del host.
- Opciones de despliegue: exclusivamente mediante `giz serve` (CLI `@gizai/cli`, instalable vía npm o instaladores nativos para Linux, macOS y Windows). No es compatible con vLLM, Transformers ni llama.cpp.
- Latencia y throughput estimados: 44-67 tok/s en solitario en RTX 5090 tiered; 229-255 tok/s en solitario en RTX PRO 6000 con MTP; hasta 1.253 tok/s agregados en 32 hilos paralelos; TTFT p50 de 64-138 ms en RTX PRO 6000 y 385-531 ms en RTX 5090.
- Consumo energético medido: 146-374 W según carga y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Vok (GizStack) | 125B totales / 6B activos (MoE) | Hasta 64K | 255 tok/s solo en RTX PRO 6000; 67 tok/s en RTX 5090 tiered | NVIDIA Open Model License + Qwen Community License 1.0 | Hugging Face (formato GizStack, solo `giz serve`) |
| Qwen/Qwen3.8-Flash-Next (base) | 125B totales / 6B activos (MoE) | No disponible | No disponible | Qwen Community License 1.0 | Hugging Face (formato estándar, compatible con vLLM/Transformers) |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125B totales / 6B activos (MoE) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (formato NVFP4) |

No se dispone de datos de benchmarks de precisión ni de modelos comparables de otros autores en la información proporcionada. La diferencia principal entre las tres variantes es el formato de pesos y el motor de inferencia: la versión Vok usa GizStack y `giz serve`, mientras que el modelo base y la versión NVFP4 de NVIDIA usan formatos estándar.

## Limitaciones y advertencias
- El formato GizStack no es estándar: vLLM, Transformers y llama.cpp no pueden cargarlo, lo que limita la portabilidad y obliga a usar el motor `@giz/llm`, que es de código cerrado (aunque gratuito para uso comercial).
- La licencia combina NVIDIA Open Model License y Qwen Community License 1.0; es necesario revisar ambas para uso comercial y redistribución.
- El modelo requiere al menos 96 GB de RAM del sistema y una descarga de 103,3 GB, lo que excluye equipos con menos memoria.
- Las configuraciones verificadas de rendimiento usan `--no-vision`, por lo que el rendimiento real con visión activada no está documentado.
- No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K), por lo que no hay evidencia pública de calidad en tareas estándar.
- Riesgo de alucinación no cuantificado en la información disponible; las puertas de corrección dinámica solo cubren aritmética exacta, JSON estricto y needle-in-a-haystack de 15K tokens.
- Sesgos conocidos no documentados en la información proporcionada.
- El contexto máximo verificado es de 64K tokens en RTX PRO 6000 y 32K en la configuración de RTX 5090 con 128 GB de RAM; contextos mayores no están verificados.
- El repositorio tiene 45 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.
- La fecha de creación (2026-12-13) y actualización (2026-12-17) son recientes; el ecosistema de herramientas GizStack puede estar en evolución.

## Enlaces
- Hugging Face: https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-Vok
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Documentación de GizStack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
- Benchmarks GizBench: https://bench.gizstack.com/models/qwen3.8-flash-next
- Gráfica de rendimiento: https://gizstack.com/gizbench/qwen3.8-flash-next.svg
