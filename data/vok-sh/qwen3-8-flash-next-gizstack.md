# vok-sh/Qwen3.8-Flash-Next-GizStack

## Resumen

Qwen3.8-Flash-Next-GizStack es un paquete multimodal preconvertido del modelo Qwen/Qwen3.8-Flash-Next (125.000 millones de parámetros totales, 6.000 millones activos, arquitectura MoE con 512 expertos por capa), publicado por el usuario vok-sh. Se ha generado a partir de la versión cuantizada en NVFP4 de NVIDIA (nvidia/Qwen3.8-Flash-Next-NVFP4) y emplea el formato de pesos propietario de Vok, con cuantización FP4 en expertos y lineales enrutados y una tabla de n-gramas con hash cuantizada en Q4_0.

El modelo combina visión y texto, incluye un borrador MTP nativo (1 capa MoE con hyper-connection) para decodificación especulativa y añade una tabla de n-gramas con hash de 51.000 millones de parámetros, lo que lo hace especialmente interesante para despliegues de alto rendimiento en una sola GPU de 96 GB o en configuraciones escalonadas con 32 GB de VRAM y 128 GB de RAM. Su relevancia actual radica en que permite servir un MoE de 125B con contexto de 64K y decodificación especulativa a velocidades superiores a 250 tokens por segundo en hardware de gama profesional.

La licencia de los pesos es la NVIDIA Open Model License junto con la Qwen Community License 1.0, mientras que el runtime Vok es Apache-2.0. El modelo no es directamente cargable en transformers, vLLM, SGLang ni llama.cpp: requiere el runtime Vok 0.4.6 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión + texto) con MTP drafter nativo |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | 6.000 millones (6B) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de servicio residente); 32.768 en configuración escalonada |
| Tipos de cuantizacion | FP4 (E2M1 + escalas de bloque E4M3) en expertos y lineales; Q4_0 en tabla de n-gramas con hash; KV cache Q8 o Q4 |
| Idiomas soportados | inglés (en), chino (zh), coreano (ko), japonés (ja), multilingüe |
| Licencia | NVIDIA Open Model License + Qwen Community License 1.0 (pesos); Apache-2.0 (runtime Vok) |
| Formato de pesos | Safetensors con layout Vok (`quant_method: gizstack` en config.json; `vok convert` escribe `vok`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 125B parámetros totales con 6B activos, compuesto por 512 expertos por capa. Incluye además una tabla de n-gramas con hash de 51B parámetros (cuantizada en Q4_0, 28,80 GB), un drafter MTP nativo de 1 capa MoE con hyper-connection (4B parámetros, 1,51 GB) y una torre de visión (898 MB). El paquete total ocupa 103,3 GB en disco (96,2 GiB), desglosados en 72,09 GB de modelo, 28,80 GB de n-gramas Q4_0, 1,51 GB de MTP y 898 MB de visión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la decodificación especulativa mediante el drafter MTP nativo, que permite alcanzar velocidades de 255 tokens por segundo en modo residente en VRAM con una RTX PRO 6000 de 96 GB. También destaca el soporte de tiering automático entre VRAM y RAM del host para ejecutar el modelo en una RTX 5090 de 32 GB con 128 GB de RAM.

## Capacidades

- Generación de texto y razonamiento en modo conversacional multi-turno.
- Procesamiento de imágenes y texto (pipeline image-text-to-text); la torre de visión se carga bajo demanda y puede desactivarse con `--no-vision`.
- Soporte de tool calling y function calling a través de endpoints compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y Anthropic nativo (`/v1/messages`).
- Soporte de agentes y razonamiento multi-paso, con hasta 32 slots de concurrencia y modo "warm swarm".
- Capacidades multilingües en inglés, chino, coreano, japonés y otros idiomas.
- Integración con MCP (`/mcp`) para conectar herramientas externas.
- Decodificación especulativa mediante MTP nativo (opcional, activable con `--draft mtp`).
- Compatibilidad con Claude Code mediante `vok connect claude`.
- Endpoints de gestión de VRAM (`/v1/sleep`, `/v1/wake` en Linux CUDA; `/api/models/unload` en cualquier sistema operativo).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 64K tokens, suficiente para mantener el historial completo de una sesión de soporte con documentación adjunta. Su soporte multilingüe (en, zh, ko, ja) permite atender usuarios en varios idiomas sin cambiar de modelo.
- Generación de código en producción: el soporte de tool calling y los endpoints compatibles con OpenAI permiten integrarlo en pipelines de CI/CD para generación de tests, revisión de código o autocompletado asistido. El benchmark de carga `1× Code` alcanza 255,2 tokens por segundo en RTX PRO 6000.
- Agentes autónomos multi-paso: con 32 slots de concurrencia y modo warm swarm (1.253 tokens por segundo agregados en 32 hilos paralelos), el modelo puede orquestar agentes que ejecutan cadenas de herramientas y razonamiento multi-paso con latencia de primer token de 208 ms en p50.
- Procesamiento de documentos con imágenes: al ser un modelo visión-lenguaje, puede extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos, combinando la torre de visión con el razonamiento textual.
- Generación estructurada de JSON: el benchmark `1× JSON` alcanza 247,6 tokens por segundo con una puerta de corrección de esquema JSON estricto superada, lo que lo hace adecuado para pipelines de extracción de datos y generación de respuestas estructuradas.
- Asistentes de programación integrados en IDE: la compatibilidad con Anthropic (`/v1/messages`) y Claude Code permite sustituir el backend de asistentes de código por una instancia local, con contexto de 64K para proyectos grandes.
- Recuperación de información en contexto largo: el benchmark de needle retrieval de 15K tokens superado y una velocidad de prefill de 8.317 tokens por segundo en 16K permiten usar el modelo para búsqueda y síntesis sobre documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son los de velocidad de inferencia de VokBench, que se resumen a continuación.

Rendimiento en 1× RTX PRO 6000 Blackwell Server Edition (96 GB GDDR7, residente en VRAM + MTP, `--slots 32 --context 65536 --kv 8 --no-vision --draft mtp`):

| Carga | Concurrencia | Solo tok/s | Agregado tok/s | Pico tok/s | Prefill tok/s | TTFT (p50) | Potencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `1× Code` | 1 | 255,2 | 255,2 | 255,2 | — | 74 ms | 296 W |
| `1× JSON` | 1 | 247,6 | 247,6 | 247,6 | — | 70 ms | 284 W |
| `1× Prose` | 1 | 237,4 | 237,4 | 237,4 | — | 138 ms | 299 W |
| `1× Chat` | 1 | 229,6 | 229,6 | 229,6 | — | 64 ms | 304 W |
| `Prefill 2K` | 1 | 163,6 | 163,6 | 163,6 | 6.753 | 408 ms (86 ms en caliente) | 255 W |
| `Prefill 16K` | 1 | 141,6 | 141,6 | 141,6 | 8.317 | 2.692 ms (137 ms en caliente) | 297 W |
| `4× Parallel` | 4 | 102,5 | 409,9 | 462 | — | 99 ms | 365 W |
| `8× Parallel` | 8 | 74,7 | 597,8 | 818 | — | 93 ms | 329 W |
| `16× Parallel` | 16 | 32,6 | 522,1 | 1.238 | — | 123 ms | 327 W |
| `32× Parallel` (warm swarm) | 32 | 39,2 | 1.253 | 2.608 | — | 208 ms | 374 W |
| `32× Agents` | 32 | 11,1 | 356,0 | 1.852 | — | 434 ms | 298 W |

Todos los runs superaron las tres puertas de corrección dinámica de VokBench (`exact_pass=1`): aritmética, esquema JSON estricto y recuperación de aguja en 15K tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: 96 GB en modo 100% residente con MTP activado; o 32 GB de VRAM más 128 GB de RAM del sistema (mínimo 96 GB de RAM) en modo escalonado automático.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB GDDR7) para modo residente; NVIDIA RTX 5090 (32 GB GDDR7) para modo escalonado.
- No cabe en GPU de consumo de gama media o baja; la RTX 5090 es la opción de consumo más pequeña verificada, y requiere 128 GB de RAM del host.
- Opciones de despliegue: exclusivamente mediante el runtime Vok (`vok serve`, `vok chat`, `vok pull`, `vok convert`), versión 0.4.6 o superior. No es directamente cargable en transformers, vLLM, SGLang ni llama.cpp.
- Latencia y throughput estimados: en RTX PRO 6000 residente, 255,2 tokens por segundo en solitario para código, TTFT de 64 ms en chat, y hasta 1.253 tokens por segundo agregados con 32 hilos en modo warm swarm. En RTX 5090 escalonada, el throughput es menor (los datos completos de la tabla de RTX 5090 no están disponibles en la información proporcionada).
- Endpoints de servicio: OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`), Anthropic (`/v1/messages`), MCP (`/mcp`), monitor local (`/monitor`).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparativa se limita a los datos estructurales disponibles del propio modelo y sus versiones base:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GizStack (este) | 125B | 6B | 65.536 | NVIDIA Open Model License + Qwen Community License 1.0 | Safetensors formato Vok, runtime Vok |
| Qwen/Qwen3.8-Flash-Next (base) | 125B (según model card) | 6B (según model card) | no disponible | Qwen Community License 1.0 | Safetensors estándar |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125B (según model card) | 6B (según model card) | no disponible | NVIDIA Open Model License | Safetensors NVFP4 |

No hay datos de rendimiento comparativo con otros MoE de tamaño similar (por ejemplo, alternativas de 100B-150B con 5B-10B activos) en la información disponible.

## Limitaciones y advertencias

- El modelo no es directamente cargable en transformers, vLLM, SGLang ni llama.cpp; requiere el runtime Vok 0.4.6 o superior, lo que limita la portabilidad y la integración con stacks estándar.
- La licencia de los pesos combina la NVIDIA Open Model License y la Qwen Community License 1.0; es necesario revisar ambas para uso comercial, ya que pueden imponer restricciones adicionales.
- No se han publicado benchmarks de precisión (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar la calidad del modelo frente a alternativas más allá de las pruebas de velocidad.
- El modelo tiene 87 descargas y 0 likes en Hugging Face, lo que indica una adopción muy limitada y poca validación comunitaria.
- El alcance del recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.
- El modo escalonado con 32 GB de VRAM y 128 GB de RAM implica latencias mayores y requiere al menos 96 GB de RAM del sistema; el rendimiento en ese modo no está completamente documentado en la información disponible.
- La ventana de contexto efectiva depende de la configuración de servicio (`--context 65536` en residente, `--context 32768` en escalonado); no se especifica la longitud de contexto nativa del modelo base.
- El modelo está orientado a inglés, chino, coreano y japonés; el soporte de español no está listado entre los idiomas soportados.
- La tabla de n-gramas con hash de 28,80 GB añade un coste de memoria significativo que debe tenerse en cuenta en el dimensionamiento del despliegue.
- Riesgo de alucinación y sesgos: no se dispone de información sobre evaluaciones de sesgo o seguridad en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-GizStack
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base cuantizado NVFP4: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Documentación del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalación de Vok: https://vok.sh/install
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- Paquetes de Vok: https://vok.sh/packages
- VokBench: https://bench.vok.sh/models/qwen3.8-flash-next
- Rama fp4: https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-Vok/tree/fp4
