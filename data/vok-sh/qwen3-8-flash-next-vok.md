# vok-sh/Qwen3.8-Flash-Next-Vok

## Resumen

Qwen3.8-Flash-Next-Vok es un paquete multimodal preconvertido del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario vok-sh. Se trata de un transformer MoE de 125B parámetros totales con 6B activos, repartidos en 512 expertos por capa, al que se añaden una tabla de n-gramas hasheados de 51B parámetros, un drafter MTP nativo de 4B y una torre de visión. El paquete deriva de la versión cuantizada en NVFP4 de NVIDIA y se distribuye en el formato propietario de safetensors de Vok (quant_method: gizstack), pensado para ejecutarse con el runtime vok (Apache-2.0, versión mínima 0.4.6).

Su relevancia radica en que permite servir un modelo MoE multimodal de gran tamaño íntegramente en VRAM en una única GPU de 96 GB (RTX PRO 6000) con decodificación especulativa MTP activada, o en modo escalonado (tiered) entre una RTX 5090 de 32 GB y 128 GB de RAM del sistema. Incluye endpoints compatibles con OpenAI y Anthropic, soporte MCP y decodificación especulativa nativa, lo que lo orienta a despliegues de agentes y cargas concurrentes. El repositorio ocupa 103,3 GB y la licencia combina NVIDIA Open Model License y Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 512 expertos por capa, tabla de n-gramas hasheados, drafter MTP nativo y torre de visión |
| Parametros totales | 125B (modelo) + 51B (tabla de n-gramas hasheados) + 4B (drafter MTP) + torre de visión |
| Parametros activos | 6B |
| Longitud de contexto | Hasta 65.536 tokens en configuraciones verificadas (32.768 en modo tiered con 16 slots) |
| Tipos de cuantizacion | Vok FP4 (E2M1 con escalas de bloque E4M3) en expertos enrutados y lineales; Q4_0 para n-gramas hasheados; KV cache Q8 o Q4 según configuración |
| Idiomas soportados | Inglés, chino, coreano, japonés y multilingüe |
| Licencia | NVIDIA Open Model License + Qwen Community License 1.0 (pesos); runtime vok bajo Apache-2.0 |
| Formato de pesos | Safetensors en layout Vok (quant_method: gizstack); rama fp4 idéntica a main; no cargable directamente por transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 512 expertos por capa y 6B parámetros activos sobre 125B totales. Sobre esa base, el paquete Vok añade tres componentes: una tabla de n-gramas hasheados de 51B parámetros cuantizada en Q4_0 (28,80 GB), un drafter MTP (multi-token prediction) nativo de 4B con una capa MoE y hyper-connection para decodificación especulativa, y una torre de visión de 898 MB cargada bajo demanda desde visual.safetensors. Los expertos enrutados y las capas lineales están cuantizados en FP4 con formato E2M1 y escalas de bloque E4M3.

La conversión parte de nvidia/Qwen3.8-Flash-Next-NVFP4, a su vez derivado de Qwen/Qwen3.8-Flash-Next. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable del paquete es la integración de decodificación especulativa MTP nativa (activable con --draft mtp en modo residente) y el particionado automático de expertos entre VRAM y RAM del host en modo tiered, que permite ejecutar el modelo en una GPU de 32 GB.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de contexto de hasta 65.536 tokens.
- Razonamiento y matemáticas: las pruebas de correctitud de VokBench incluyen aritmética exacta y recuperación de aguja en 15K tokens.
- Generación de código y salida estructurada: validación estricta de esquema JSON en las pruebas de correctitud.
- Capacidades de visión y texto (pipeline image-text-to-text); la torre de visión se carga bajo demanda y puede desactivarse con --no-vision.
- Soporte multilingüe en inglés, chino, coreano y japonés.
- Tool calling y function calling mediante endpoints compatibles con OpenAI (/v1/chat/completions, /v1/responses, /v1/completions) y Anthropic (/v1/messages).
- Soporte de agentes y razonamiento multi-paso, con endpoint MCP (/mcp) y compatibilidad con Claude Code mediante vok connect claude.
- Decodificación especulativa MTP nativa para acelerar la generación en modo residente.
- Gestión de VRAM en caliente: /v1/sleep y /v1/wake en Linux CUDA, /api/models/unload en cualquier sistema operativo.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto y 32 slots concurrentes en una RTX PRO 6000, lo que permite mantener historiales largos y atender a varios usuarios en paralelo con TTFT p50 de 64-138 ms.
- Generación de código en producción: con tool calling y salida JSON estricta, puede integrarse en pipelines de CI/CD para revisión de código, generación de parches o validación de esquemas; en la prueba 1× Code alcanza 255,2 tok/s en solitario.
- Agentes autónomos multi-paso: el soporte MCP y los endpoints Anthropic permiten conectar el modelo a herramientas externas; la prueba 32× Agents sostiene 356 tok/s agregados con 32 agentes concurrentes.
- Procesamiento de documentos con visión: la torre de visión permite extraer información de imágenes y documentos escaneados en flujos image-text-to-text, con la opción de desactivarla para cargas solo de texto.
- Asistente de programación en IDE: mediante la compatibilidad con Claude Code (vok connect claude) y el endpoint /v1/messages, se puede usar como backend local para asistentes de código sin depender de APIs externas.
- Despliegue en estación de trabajo con GPU de consumo: en modo tiered sobre una RTX 5090 de 32 GB más 128 GB de RAM se pueden servir 16 slots con contexto de 32.768 tokens, adecuado para equipos de desarrollo que no disponen de GPU de centro de datos.
- Recuperación aumentada con contexto largo: la prueba de needle retrieval en 15K tokens y el pool KV de 1,30M tokens en Q8 permiten flujos RAG con documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente mediciones de rendimiento de inferencia (VokBench) con compuertas de correctitud dinámica (aritmética exacta, esquema JSON estricto y recuperación de aguja en 15K tokens):

| Workload | Concurrencia | Solo tok/s | Agregado tok/s | TTFT p50 | Potencia |
|---|---:|---:|---:|---:|---:|
| 1× Code (RTX PRO 6000) | 1 | 255,2 | 255,2 | 74 ms | 296 W |
| 1× JSON (RTX PRO 6000) | 1 | 247,6 | 247,6 | 70 ms | 284 W |
| 1× Prose (RTX PRO 6000) | 1 | 237,4 | 237,4 | 138 ms | 299 W |
| 1× Chat (RTX PRO 6000) | 1 | 229,6 | 229,6 | 64 ms | 304 W |
| Prefill 2K (RTX PRO 6000) | 1 | 163,6 | 163,6 | 408 ms (86 ms en caliente) | 255 W |
| Prefill 16K (RTX PRO 6000) | 1 | 141,6 | 141,6 | 2.692 ms (137 ms en caliente) | 297 W |
| 4× Parallel (RTX PRO 6000) | 4 | 102,5 | 409,9 | 99 ms | 365 W |
| 8× Parallel (RTX PRO 6000) | 8 | 74,7 | 597,8 | 93 ms | 329 W |
| 16× Parallel (RTX PRO 6000) | 16 | 32,6 | 522,1 | 123 ms | 327 W |
| 32× Parallel (RTX PRO 6000) | 32 | 39,2 | 1.253 | 208 ms | 374 W |
| 32× Agents (RTX PRO 6000) | 32 | 11,1 | 356,0 | 434 ms | 298 W |

Prefill medido en 6.753 tok/s (2K) y 8.317 tok/s (16K) en la RTX PRO 6000. Las mediciones en RTX 5090 en modo tiered aparecen truncadas en la información proporcionada, por lo que no se incluyen cifras completas para esa configuración.

## Requisitos de hardware

- VRAM para inferencia: 96 GB en modo 100% residente con MTP activado; 32 GB de VRAM más 128 GB de RAM del sistema en modo tiered (mínimo 96 GB de RAM). El repositorio ocupa 103,3 GB en disco.
- GPU recomendadas: RTX PRO 6000 Blackwell Server Edition de 96 GB GDDR7 (configuración verificada, residente con MTP); RTX 5090 de 32 GB GDDR7 (configuración verificada en modo tiered con 128 GB de RAM).
- GPU de consumo: cabe en una RTX 5090 de 32 GB únicamente en modo tiered; no cabe en GPUs de consumo con menos VRAM.
- Opciones de despliegue: exclusivamente el runtime vok (versión mínima 0.4.6) mediante vok serve, vok pull o vok chat. No es cargable por transformers, vLLM, SGLang ni llama.cpp.
- Latencia y throughput: en RTX PRO 6000 con 32 slots y contexto de 65.536, TTFT p50 de 64-138 ms en cargas de un solo usuario, 255,2 tok/s en generación de código y hasta 1.253 tok/s agregados con 32 peticiones paralelas en caliente.
- Endpoints expuestos: OpenAI, Anthropic nativo, MCP, monitor local y control de VRAM (/v1/sleep, /v1/wake).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Vok | 125B totales / 6B activos (+51B n-gramas +4B MTP) | Hasta 65.536 tokens | Safetensors Vok (gizstack), solo runtime vok | NVIDIA Open Model License + Qwen Community License 1.0 | Hugging Face, 87 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 125B totales / 6B activos | No disponible en la información | Safetensors estándar | Qwen Community License 1.0 | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125B totales / 6B activos | No disponible en la información | NVFP4 | NVIDIA Open Model License | Hugging Face |

No se dispone de datos de benchmarks académicos ni de modelos comparables de otros fabricantes en la información proporcionada, por lo que la comparación se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias

- El formato de pesos Vok (quant_method: gizstack) no es compatible con transformers, vLLM, SGLang ni llama.cpp; el despliegue queda ligado al runtime vok, lo que limita la portabilidad.
- La licencia combina NVIDIA Open Model License y Qwen Community License 1.0; es necesario revisar ambas para uso comercial y redistribución.
- La cuantización FP4 en expertos y Q4_0 en n-gramas puede degradar la precisión frente al modelo base en tareas sensibles; las compuertas de correctitud publicadas solo cubren aritmética, JSON estricto y recuperación de aguja.
- La torre de visión se carga bajo demanda y las configuraciones verificadas de rendimiento se midieron con --no-vision; el rendimiento con visión activada no está documentado.
- El modo tiered depende de RAM del host (mínimo 96 GB, recomendado 128 GB) y de la velocidad de transferencia entre GPU y host, con impacto en latencia no cuantificado en la información disponible.
- Los idiomas soportados son inglés, chino, coreano y japonés; el rendimiento en castellano no está documentado.
- El repositorio tiene solo 87 descargas y 0 likes, y la información de benchmarks académicos y de sesgos conocidos no está disponible.
- La decodificación especulativa MTP requiere el modo residente de 96 GB; en modo tiered debe desactivarse (--drafts 0).
- Riesgo de alucinación no cuantificado en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-Vok
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Versión NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Documentación del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalación de vok: https://vok.sh/install
- Paquetes de vok: https://vok.sh/packages
- Releases de vok: https://github.com/vok-sh/vok/releases/latest
- VokBench: https://bench.vok.sh/models/qwen3.8-flash-next
