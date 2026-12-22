# omko-ai/Inkling-2-Mini-llama_cpp-GGUF

## Resumen

Inkling-2-Mini-llama_cpp-GGUF es un conjunto de builds cuantizados en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, un modelo de razonamiento de 26.070.385.152 parámetros (~26B) publicado por Thinking Machines. El repositorio lo mantiene omko-ai y está pensado para ejecutarse en llama.cpp estándar (stock), sin parches ni forks, en GPU o CPU compatibles.

El modelo base es multimodal (texto e imagen) y el repo incluye el codificador de imagen en un archivo mmproj separado. Las builds de omko-ai se centran en cuantizaciones de 2 y 3 bits (IQ2_XXS, Q2_K y Q3_K_M) con una receta propia denominada Omko Fit v1, orientada a maximizar la precisión retenida por gigabyte en modelos de razonamiento.

Su relevancia actual radica en que permite ejecutar un modelo de 26B con capacidades de razonamiento y visión en hardware de consumo (por ejemplo, un Mac mini con Apple M5 Pro de 48 GB o GPUs Intel Arc), manteniendo entre el 77,5% y el 85,2% de la precisión media del modelo original en seis benchmarks de razonamiento, matemáticas y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de razonamiento multimodal; detalles no publicados en la informacion disponible) |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1.048.576 tokens (maximo del modelo); se recomienda fijar `-c 65536` en llama.cpp |
| Tipos de cuantizacion | IQ2_XXS (10,1 GB), Q2_K (9,1 GB), Q3_K_M (14,5 GB); codificador de imagen Q8_0 (0,35 GB) |
| Idiomas soportados | no disponible |
| Licencia | OOML (license_name: ooml, license: other) |
| Formato de pesos | GGUF (safetensors del modelo base: 20,2 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atención, capas, etc.) ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se indica es que Inkling-2-Mini es un modelo de razonamiento de 26B parámetros con soporte de entrada de imagen (texto e imagen), lo que implica un codificador visual acoplado al modelo de lenguaje.

En el lado de la cuantización, el repositorio aplica la receta Omko Fit v1 para generar builds de baja precisión (2 y 3 bits) compatibles con llama.cpp estándar. Los datos publicados muestran que Omko IQ2_XXS (10,1 GB) retiene el 83,5% de la precisión media del modelo original (86,9%), frente al 81,4% de bartowski IQ2_XXS (10,3 GB) y el 76,4% de AtomicChat AD-IQ2_XXS (10,4 GB). La build Omko Q3_K_M (14,5 GB) alcanza el 85,2%, muy cerca del original, frente al 82,8% de bartowski Q3_K_M del mismo tamaño. La métrica de precisión es la media de seis benchmarks: GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6. Para imagen, con Omko IQ2_XXS se reporta MMMU-Pro 66,0% (original 70,0%) y ChartQA 81,0% (original 84,0%).

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento de alto nivel: el modelo base se evalúa en GPQA Diamond, MMLU-Pro, AIME 2025 y HMMT (competiciones de matemáticas), lo que indica capacidades de razonamiento científico y matemático.
- Generación y razonamiento sobre código: evaluado en LiveCodeBench v6.
- Entrada de imagen: el repo incluye `mmproj-Inkling-2-Mini-Q8_0.gguf` (0,35 GB) y `llama-server` acepta imágenes; evaluado en MMMU-Pro y ChartQA.
- Contexto largo: soporte de hasta 1.048.576 tokens en el modelo base, con recomendación de usar 65.536 tokens en llama.cpp para no dimensionar buffers excesivos.
- Compatibilidad con API OpenAI: `llama-server` expone un endpoint compatible con OpenAI; el repo está marcado como `endpoints_compatible`.
- Modo conversacional multi-turno mediante `llama-cli` / `llama-server`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible de forma explícita, aunque el perfil de benchmarks de razonamiento sugiere aptitud para tareas de varios pasos.
- Capacidades multilingües: no disponible (idiomas no listados).

## Casos de uso

- Razonamiento matemático y científico en local: usar la build IQ2_XXS (10,1 GB) en un Mac con Apple silicon para resolver problemas de tipo AIME/HMMT/GPQA sin depender de la nube, aprovechando que retiene el 83,5% de la precisión del original.
- Asistente de código en estación de trabajo: integrar `llama-server` con API compatible OpenAI en un IDE o pipeline de revisión de código, apoyándose en la evaluación LiveCodeBench v6 del modelo base.
- Análisis de documentos con gráficos: enviar imágenes de gráficos o tablas a `llama-server` (con el mmproj incluido) para extracción de datos; el modelo obtiene 81,0% en ChartQA con la cuantización IQ2_XXS.
- Despliegue en hardware de consumo con VRAM limitada: la build Q2_K (9,1 GB) permite ejecutar un modelo de 26B en GPUs de gama media o en un Intel Arc B390 (12,8 tok/s medidos en Vulkan), algo inviable con el modelo en precisión completa (20,2 GB).
- Procesamiento de contexto largo en local: con `-c 65536` y KV cache de 8 bits, el consumo medido es de 11,1 GB (IQ2_XXS) o 10,1 GB (Q2_K) a 32.768 tokens, adecuado para resumir contratos, informes o transcripciones extensas en una sola máquina.
- Evaluación comparativa de cuantizaciones: usar `llama-bench` con `-p 64 -n 256` para medir tokens/s en el hardware propio y decidir entre IQ2_XXS, Q2_K y Q3_K_M según la relación velocidad/precisión requerida.
- Chat web local: levantar `llama-server` en `http://localhost:8080` para disponer de una interfaz de chat y API OpenAI-compatible en una red interna, sin coste de API externa.

## Benchmarks y rendimiento

Precisión media en seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026, LiveCodeBench v6) según la model card:

| Build | Tamano (GB) | Precision media |
|---|---:|---:|
| AtomicChat AD-IQ2_M | 8,7 | 72,7% |
| Omko Q2_K | 9,1 | 77,5% |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7% |
| Omko IQ2_XXS | 10,1 | 83,5% |
| bartowski IQ2_XXS | 10,3 | 81,4% |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4% |
| ISTA IQ3_XXS | 10,6 | 81,4% |
| Omko Q3_K_M | 14,5 | 85,2% |
| bartowski Q3_K_M | 14,5 | 82,8% |
| Modelo original | 20,2 | 86,9% |

Benchmarks multimodales con Omko IQ2_XXS:

| Benchmark | Omko IQ2_XXS | Modelo original |
|---|---:|---:|
| MMMU-Pro | 66,0% | 70,0% |
| ChartQA | 81,0% | 84,0% |

Velocidad de generación en llama.cpp estándar (tokens/s), al inicio de un chat y con 8.192 tokens de contexto:

| Maquina | Omko IQ2_XXS | Omko Q2_K |
|---|---:|---:|
| Mac mini, Apple M5 Pro 48 GB (Metal) | 39,6 / 36,4 | 37,9 / 34,9 |
| NVIDIA H200 (CUDA) | 78,8 | no disponible |
| Intel Arc B390, Panther Lake (Vulkan) | no disponible | 12,8 |

## Requisitos de hardware

- VRAM/RAM para inferencia: 9,1 GB (Q2_K), 10,1 GB (IQ2_XXS) y 14,5 GB (Q3_K_M) para los pesos, más 0,35 GB del codificador de imagen si se usa visión.
- Memoria con contexto largo: 11,1 GB (IQ2_XXS) y 10,1 GB (Q2_K) a 32.768 tokens con KV cache de 8 bits, medido en Mac.
- GPU recomendadas: NVIDIA H200 (CUDA, 78,8 tok/s con IQ2_XXS); Apple M5 Pro 48 GB (Metal, 39,6 tok/s); Intel Arc B390 Panther Lake (Vulkan, 12,8 tok/s con Q2_K).
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~10 GB de VRAM para IQ2_XXS/Q2_K; Q3_K_M requiere ~15 GB. También en Mac con Apple silicon de 16 GB o más (48 GB probado).
- Opciones de despliegue: llama.cpp estándar build b12672 o superior (probado con b12723); `llama-cli`, `llama-server` (API OpenAI-compatible y chat web en localhost:8080) y `llama-bench`. Existen builds alternativos para Apple silicon (MLX/oMLX), Intel Panther Lake (OpenVINO) y Hexagon (QNN) en repos separados de omko-ai.
- Ajustes recomendados: `-ngl 99 -c 65536 -ub 64 --temp 1.0 --top-p 1.0 --top-k 0 --min-p 0`. Sin `-c 65536`, llama.cpp dimensiona el contexto para el máximo de 1.048.576 tokens.
- Latencia y throughput: ver tabla de velocidad; el rendimiento cae ligeramente al pasar de inicio de chat a 8.192 tokens de contexto (por ejemplo, 39,6 a 36,4 tok/s en M5 Pro).

## Comparativa con modelos similares

| Build / modelo | Parametros | Contexto | Precision media (6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko IQ2_XXS (este repo) | 26B (cuantizado 2-bit) | hasta 1.048.576 (recomendado 65.536) | 83,5% | OOML | Hugging Face, llama.cpp |
| Omko Q3_K_M (este repo) | 26B (cuantizado 3-bit) | hasta 1.048.576 | 85,2% | OOML | Hugging Face, llama.cpp |
| bartowski IQ2_XXS | 26B (cuantizado 2-bit) | no disponible | 81,4% | OOML (derivada) | Hugging Face, llama.cpp |
| Unsloth UD-Q2_K_XL | 26B (cuantizado 2-bit) | no disponible | 75,7% | OOML (derivada) | Hugging Face, llama.cpp |
| Inkling-2-Mini original | 26B | 1.048.576 | 86,9% | OOML | Hugging Face (thinkingmachines) |

La comparativa se limita a builds del mismo modelo base, ya que la información disponible no incluye modelos de otros autores con los que contrastar.

## Limitaciones y advertencias

- Licencia OOML (license: other): es una licencia personalizada; es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Las cuantizaciones de 2 y 3 bits degradan la precisión: IQ2_XXS pierde 3,4 puntos de precisión media frente al original y Q2_K pierde 9,4 puntos; en visión, MMMU-Pro baja de 70,0% a 66,0% y ChartQA de 84,0% a 81,0%.
- Riesgo de alucinación: no se han publicado tasas de alucinación; en tareas de razonamiento largo conviene validar las salidas.
- Contexto: aunque el modelo admite hasta 1.048.576 tokens, la model card recomienda fijar `-c 65536` en llama.cpp; usar el máximo por defecto dimensiona buffers de forma excesiva y puede agotar la memoria.
- Idiomas soportados: no disponibles; no se puede asumir un buen rendimiento en castellano sin evaluación propia.
- Compatibilidad: requiere llama.cpp build b12672 o superior; versiones anteriores no están soportadas.
- Tool calling y uso como agente: no hay información que confirme soporte nativo de function calling ni de flujos agénticos; conviene verificarlo antes de integrarlo en pipelines automatizados.
- Rendimiento en hardware modesto: en Intel Arc B390 se miden 12,8 tok/s con Q2_K, lo que puede ser insuficiente para aplicaciones interactivas exigentes.
- El modelo base es multimodal, pero las builds de este repo solo incluyen el codificador de imagen en Q8_0; otras modalidades no están cubiertas en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- llama.cpp release b12723: https://github.com/ggml-org/llama.cpp/releases/tag/b12723
- Build Apple silicon (MLX): https://huggingface.co/omko-ai/Inkling-2-Mini-AppleSilicon-MLX
- Build Intel Panther Lake (OV): https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Build Hexagon (QNN): https://huggingface.co/omko-ai/Inkling-2-Mini-QNN
