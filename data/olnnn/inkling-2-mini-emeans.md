# olnnn/Inkling-2-Mini-EMEANS

## Resumen

Inkling-2-Mini-EMEANS es una cuantización experimental de bajos bits del modelo Inkling-2-Mini, desarrollada por el usuario olnnn. El modelo base, de thinkingmachines, es un transformer de tipo mezcla de expertos (MoE) con 26.200 millones de parámetros totales y 5.400 millones de parámetros activos por token, orientado a tareas de imagen-texto-a-texto. Esta versión empaqueta los pesos en un formato propietario `.emns` que emplea cuantización de precisión mixta basada en codebooks vectoriales (e-means), permitiendo ejecutar el modelo completo dentro de GPUs de consumo de 12 GB o incluso 8 GB.

La relevancia de esta ficha radica en que demuestra una vía para desplegar un MoE multimodal de más de 26.000 millones de parámetros en hardware asequible, sin recurrir a offloading a RAM. El build recomendado de 3,04 bits por peso ocupa 9,20 GiB de VRAM y alcanza 47,6 tok/s en una RX 6700 XT de 12 GB, con ventanas de contexto de entre 52.000 y 72.000 tokens. El build experimental de 2,27 bits reduce la huella a 6,88 GiB para GPUs de 8 GB.

El modelo conserva las capacidades multimodales del original (pipeline image-text-to-text) e incorpora un LoRA de recuperación GRPO fusionado en los pesos. No obstante, requiere un loader modificado de llama.cpp y no es compatible con LM Studio, Ollama ni llama.cpp estándar, lo que limita su adopción a usuarios dispuestos a compilar o descargar binarios específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente (capas L6-L17 ejecutadas 3 veces por token) |
| Parametros totales | 26.200 millones (26,2B) |
| Parametros activos | 5.400 millones (5,4B) por token |
| Longitud de contexto | 52K-72K (build 3,04 bpw en 12 GB); 8K-32K (build 2,27 bpw en 8 GB) |
| Tipos de cuantizacion | Precisión mixta: 4,0 bits (densas, atención, embeddings, lm_head), 3,0 bits (expertos MoE del núcleo recurrente), 2,5 bits (expertos MoE externos) en 3,04 bpw; 4,0/2,0/2,0 bits en 2,27 bpw; routers, norms y sconv en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.emns` (formato propietario de bajos bits) + stub GGUF de metadatos y tokenizer; visión en `mmproj` `.emns` |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con una peculiaridad estructural: las 12 capas centrales (L6 a L17) se ejecutan tres veces por cada token generado, lo que amplifica el coste computacional y la acumulación de error de cuantización en esa región. La cuantización E-MEANS responde a esta característica asignando 3,0 bits a los expertos de ese núcleo recurrente en el build de 3,04 bpw, frente a 2,0 bits en el build de 2,27 bpw, mientras que los expertos externos (ejecutados una sola vez) se comprimen más agresivamente mediante codebooks vectoriales 2D. Las capas densas, de atención, embeddings y `lm_head` se mantienen a 4,0 bits por su mayor sensibilidad.

El proceso de cuantización fusiona los 120 adaptadores LoRA de recuperación GRPO (presentes en 120 de 120 tensores) antes del empaquetado, de modo que los pesos resultantes ya incorporan el ajuste por refuerzo del modelo original. Los routers, las normas y las convoluciones `sconv` se conservan en FP32 por su reducido tamaño y su impacto en la estabilidad del enrutamiento. El formato `.emns` no es compatible con llama.cpp estándar: requiere el loader `llama.cpp-emeans` (versión v0.1.1-emeans), que añade kernels HIP/CUDA con WMMA para descomprimir los codebooks e-means en GPU. El parche de referencia aplica limpiamente sobre el commit `b2236cb39` de llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 72K tokens en el build de 12 GB).
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text) mediante el codificador visual opcional `mmproj-Inkling-2-Mini-Q4.emns`.
- Razonamiento con modo de esfuerzo de pensamiento configurable (etiquetas think), con niveles `low` y presumiblemente superiores; el nivel `low` resolvió 7 de 8 tareas de código en 9,5 s de media.
- Generación de código y tareas de programación, evaluado en el conjunto `ab_bench` de 13 tareas.
- Capacidades de agente y razonamiento multi-paso, heredadas del modelo base y del ajuste GRPO.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Servidor compatible con la API de OpenAI (`/v1`) a través del loader, integrable en Open WebUI, OpenCode, Cline, SillyTavern o clientes Python.

## Casos de uso

- Asistencia de código en estación de trabajo local: con 9,20 GiB de VRAM y 47,6 tok/s en una GPU de 12 GB, el modelo puede ejecutarse junto a un IDE o un agente tipo Cline para autocompletado, refactorización y explicación de código sin depender de la nube.
- Agente de programación autónomo en hardware de consumo: el conjunto `ab_bench` muestra 10 de 13 tareas superadas con 12.240 tokens totales, lo que lo hace viable para pipelines de resolución de incidencias en repositorios pequeños o medianos.
- Procesamiento de documentos con imagen y texto: el codificador visual de 4 bits permite extraer información de capturas, diagramas o formularios y combinarla con el contexto largo para resumir expedientes completos.
- Chat multi-turno con contexto extenso: la ventana de 52K-72K tokens permite mantener conversaciones largas o analizar contratos, manuales técnicos o hilos de soporte sin truncar.
- Despliegue en estaciones de trabajo con GPU de 8 GB: el build de 2,27 bpw (6,88 GiB) posibilita prototipos y pruebas de concepto en portátiles con RTX 3060/4060 o similares, aceptando menor contexto (8K-16K en escritorio).
- Servicio interno compatible con OpenAI: el loader expone un endpoint `/v1` que permite conectar herramientas existentes (Open WebUI, SillyTavern, scripts Python) sin reescribir integraciones.
- Evaluación e investigación de cuantización extrema: útil para estudiar la degradación de perplexity y KLD en MoE con núcleo recurrente, con datos de referencia publicados (Wiki PPL 7,023 frente a 6,609 del original).

## Benchmarks y rendimiento

Resultados del build 3,04 bpw en `ab_bench` (13 tareas, contexto 32K, RX 6700 XT 12 GB, noviembre de 2026):

| Modelo | Bits | Tamano | Superadas | Tareas dificiles | Tok/s | Tokens totales | Tiempo total | Atascadas |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Unsloth UD-Q2_K_XL | mixto ~2-3 | 9,14 GB | 8/13 | 4/8 | 51,3 | 22.202 | 444,9 s | 4 |
| Este build (3,04 bpw) | mixto 2,5-4 | 9,20 GiB | 10/13 | 6/8 | 47,6 | 12.240 | 264,9 s | 1 |

Perplexity y divergencia KL frente al checkpoint original (pre-GRPO):

| Variante | Tamano | Wiki PPL | Code PPL | KLD vs original |
|---|---:|---:|---:|---:|
| Original (NVFP4/MXFP8/BF16) | ~20 GB | 6,609 | 1,573 | 0,000 (ref.) |
| 3,04 bpw (pre-GRPO) | 9,20 GiB | 7,023 | 1,595 | 0,083 |

Esfuerzo de pensamiento (8 tareas de código en RX 6700 XT):

| Esfuerzo | Superadas | Tiempo medio/tarea | Tokens totales |
|---|---:|---:|---:|
| low (recomendado) | 7/8 | 9,5 s | 3.418 |

El build de 2,27 bpw no tiene benchmarks publicados; el autor indica que las pruebas en vivo están pendientes.

## Requisitos de hardware

- VRAM para inferencia: 9,20 GiB (build 3,04 bpw, sin spill a RAM) y 6,88 GiB (build 2,27 bpw).
- GPU recomendadas: RX 6700 XT 12 GB (medido), RTX 3060 12 GB, RTX 4070/4070 Ti 12 GB, RTX 4080/4090 16-24 GB para mayor contexto; RTX 3060 Ti/4060 de 8 GB para el build de 2,27 bpw.
- Cabe en GPU de consumo: sí, en 12 GB con el build recomendado y en 8 GB con el experimental.
- Opciones de despliegue: exclusivamente `llama.cpp-emeans` (binarios de GitHub Actions o compilación propia); servidor con API compatible OpenAI en el puerto elegido; `llama-cli` para terminal. No funciona en LM Studio, Ollama ni llama.cpp estándar.
- Codificador visual: `mmproj-Inkling-2-Mini-Q4.emns` (167,7 MiB), ejecutable en CPU sin consumo de VRAM o con doble de velocidad en GPU.
- Latencia y throughput: 47,6 tok/s de decodificación en RX 6700 XT con 3,04 bpw; 51,3 tok/s en la comparativa Unsloth sobre el mismo hardware.
- Soporte de ROCm y CUDA mediante kernels HIP/CUDA con WMMA incluidos en el loader.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-EMEANS 3,04 bpw | 26,2B (5,4B activos) | 52K-72K | Apache 2.0 | `.emns` | Hugging Face, loader propio |
| Unsloth UD-Q2_K_XL de Inkling-2-Mini | 26,2B (5,4B activos) | 32K (medido) | Apache 2.0 | GGUF | Hugging Face, llama.cpp estándar |
| Inkling-2-Mini original | 26,2B (5,4B activos) | no disponible | Apache 2.0 | NVFP4/MXFP8/BF16 (~20 GB) | Hugging Face |

Frente al GGUF de Unsloth, el build E-MEANS supera 2 tareas más en `ab_bench` (10/13 frente a 8/13) con un 45% menos de tokens generados y 1,68 veces menos tiempo total, a costa de una velocidad de decodificación ligeramente inferior (47,6 frente a 51,3 tok/s) y de requerir un loader no estándar. Frente al checkpoint original, la pérdida de calidad es moderada (KLD 0,083; Wiki PPL 7,023 frente a 6,609) con una reducción de tamaño superior al 50%.

## Limitaciones y advertencias

- El formato `.emns` no es un GGUF estándar: no se puede abrir en LM Studio, Ollama ni llama.cpp sin el loader `llama.cpp-emeans`, lo que añade fricción operativa y dependencia de un binario de terceros.
- El build de 2,27 bpw está marcado como experimental: la generación en vivo y los benchmarks están pendientes, por lo que no se recomienda en producción.
- La cuantización a 3,0 y 2,0 bits en los expertos MoE introduce degradación medible: Wiki PPL sube de 6,609 a 7,023 y KLD de 0 a 0,083 respecto al original.
- El núcleo recurrente ejecutado tres veces por token amplifica el error de cuantización; por eso el build de 8 GB rebaja a 2,0 bits esa región y puede degradar más la calidad.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de modelos generativos.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingüe homogéneo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los pesos derivados.
- El contexto máximo depende del hardware y del KV cache: 52K-72K en escritorio/headless con 12 GB, y 8K-16K con 8 GB usando KV `q4_0`.
- El repositorio tiene 869 descargas y 0 likes en el momento de la consulta, con un único autor; no hay validación independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olnnn/Inkling-2-Mini-EMEANS
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Loader llama.cpp-emeans (releases): https://github.com/olsn-bit/llama.cpp-emeans/releases/latest
- Repositorio del loader: https://github.com/olsn-bit/llama.cpp-emeans
- Parche de kernels HIP/CUDA: `patches/0001-ggml-cuda-add-e-means-.emns-HIP-CUDA-kernels-WMMA-pr.patch` (en el repositorio del modelo)
