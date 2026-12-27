# zenlm/zen7-mini-35b-a3b-GGUF

## Resumen

Zen 7 Mini 35B-A3B GGUF es la distribucion en formato GGUF de cuantizacion ternaria verdadera (PTQ1_0, 1,75 bpw) del modelo Zen 7 35B-A3B, un Mixture of Experts de 35.000 millones de parametros totales y 3.000 millones activos desarrollado por Zen LM (hanzo-ai / zoo-labs). El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo: los expertos enrutados se representan con pesos ternarios exactos del conjunto {-1, 0, +1} multiplicados por una escala, lo que reduce el peso principal a 9,64 GiB y el uso activo de VRAM en GPU a unos 11,6 GiB.

El modelo base emplea 40 capas, 256 expertos enrutados con top-8 mas un experto compartido, una combinacion 3:1 de Gated DeltaNet y Query-Sparse Attention (QSA), embeddings por capa (PLE) en la capa 2 y una ventana de contexto nativa de 1M tokens. La distribucion GGUF anade un companero PLE-Q8_0 que se carga por mmap desde NVMe sin consumir VRAM adicional en GPU.

Es relevante ahora porque permite ejecutar un MoE de 35B con contexto de un millon de tokens en GPUs de 12-16 GB y en sistemas con memoria unificada, con velocidades declaradas de 40-61 tok/s en CUDA. Conviene senalar que el propio autor indica que los pesos estan en fase de pre-lanzamiento pendientes de certificacion independiente completa (12/12) bajo su protocolo HIP-0311.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 3:1 Gated DeltaNet + Query-Sparse Attention (QSA), 40 capas, 256 expertos enrutados top-8 + experto compartido, PLE en capa 2 |
| Parametros totales | 35B nominales (20.480.458.752 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens (nativa) |
| Tipos de cuantizacion | Ternaria verdadera PTQ1_0 (1,75 bpw, tipo GGML 143, {-1, 0, +1}·d); PLE companion en Q4_0 (publico) y Q8_0; PQ2_0 y pesos mixtos listados en el repo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 84,3 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas, 256 expertos enrutados con seleccion top-8 y un experto compartido. La atencion combina Gated DeltaNet y Query-Sparse Attention en proporcion 3:1, lo que permite sostener el contexto nativo de 1M tokens con un coste de atencion reducido. Incluye Per-Layer Embeddings (PLE) en la capa 2, tablas de embeddings n-gram que en esta distribucion se sirven desde un archivo separado por mmap sobre NVMe.

La cuantizacion se realiza desde el maestro canonico en BF16 (zenlm/zen7-35b-a3b) bajo la configuracion v2g-hardortho-a085. Los expertos enrutados se convierten a ternaria verdadera de tres niveles (PTQ1_0) con una fidelidad declarada de rel_rmse = 0,4441 frente al BF16 canonico. El autor menciona recuperacion mediante QAT con profesor BF16 en Rust puro, pero la propia model card indica que esa recuperacion esta en cola y que los pesos actualmente alojados permanecen sin tocar hasta que se publiquen los recibos de certificacion (eval_receipts/*.json). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y tareas de codigo y agentes: la coleccion del autor se presenta como "expert routing for code and agents".
- Soporte de MCP (Model Context Protocol) segun los tags del repositorio, orientado a integracion con herramientas y agentes.
- Capacidades multilingues con enfasis en ingles y chino, mas soporte multilingue generico.
- Contexto largo nativo de 1M tokens, adecuado para documentos extensos y conversaciones persistentes.
- Ejecucion local multiplataforma via hanzo-engine en CUDA, Metal, ROCm, Vulkan y CPU.
- Gestion de memoria adaptativa: presets de presupuesto de memoria (nano, mobile, mini, pro, console, handheld, desktop, auto) y governor adaptativo que reduce la cache de expertos activos y transmite expertos frios desde SSD.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Despliegue local en GPU de consumo: con 11,6 GiB de VRAM activa y el PLE por mmap en host, el modelo cabe en GPUs de 12-16 GB y en APUs con memoria unificada, permitiendo inferencia de un MoE de 35B sin servidor dedicado.
- Asistentes de codigo en estaciones de trabajo: el modelo esta orientado a codigo y agentes, y su bajo consumo de VRAM permite mantenerlo residente junto al IDE y otras herramientas.
- Analisis de repositorios y documentos extensos: la ventana nativa de 1M tokens permite procesar codebases o contratos completos sin troceado agresivo ni recuperacion externa obligatoria.
- Agentes con tool calling via MCP: los tags mcp y agent indican soporte para orquestacion de herramientas; el modelo puede actuar como cerebro de agentes multi-paso en entornos locales.
- Atencion al cliente multilingue (ingles y chino): conversaciones multi-turno con contexto largo para historiales extensos, desplegable en hardware modesto.
- Sistemas embebidos y handhelds: los presets de memoria nano, mobile y handheld, junto con la carga por mmap desde SSD, permiten ejecutar el modelo en dispositivos con RAM limitada y almacenamiento NVMe.
- Procesamiento por lotes en CPU: el soporte nativo de CPU en hanzo-engine permite ejecutar tareas de generacion offline en servidores sin GPU a cambio de mayor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente metricas de fidelidad y rendimiento del propio formato, bajo su protocolo HIP-0311:

| Metrica | Ambito | Resultado | Estado |
|---|---|---|---|
| Fidelidad de pesos ternarios (PTQ1_0) | BF16 canonico a PTQ1_0 (1,75 bpw) | rel_rmse = 0,4441; 9,64 GiB de pesos | Verificado |
| Fidelidad del PLE por mmap (PLE-Q8_0) | Companion PLE en capa 2 via mmap en RAM host | cos = 0,999986; 0,00 GiB de VRAM extra | Verificado |
| Huella y throughput en runtime | CUDA con PTQ1_0 + PLE-Q8_0 | 11,6 GiB de VRAM activa; 40-61 tok/s | Verificado |
| Gate de capacidad pre-QAT (Gate 6) | weight_only (HMEM=OFF, TTT=OFF) | PASS (pre-QAT) | Verificado |
| Certificacion QAT con profesor BF16 (12 gates) | Recibos completos eval_receipts/*.json | Recuperacion QAT en Rust puro en cola | En staging |

## Requisitos de hardware

- VRAM estimada: 11,6 GiB activos en GPU con PTQ1_0 + PLE-Q8_0; pesos principales de 9,64 GiB. El PLE puede quedar en RAM host o NVMe via mmap con 0,00 GiB de VRAM adicional.
- GPU recomendadas: cualquier GPU con 12-16 GB o mas. El autor no publica una lista de modelos concretos; la distribucion soporta CUDA, Metal, ROCm, Vulkan y CPU.
- GPU de consumo: si cabe en tarjetas de 12-16 GB (por ejemplo, gamas RTX x070/x080 de 12-16 GB), segun la cifra de 11,6 GiB activos.
- Opciones de despliegue: runtime oficial hanzo-engine (CLI `hanzo model pull` / `hanzo model serve`). La model card no menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el tipo GGML 143 es especifico de este formato ternario.
- Latencia y throughput: 40-61 tok/s en CUDA segun medida del autor. No hay datos de latencia ni throughput para Metal, ROCm, Vulkan o CPU.
- Gestion de memoria: flag `--adaptive-memory` y presets `--mem-budget` (nano, mobile, mini, pro, console, handheld, desktop, auto) para sistemas con poca RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Mini 35B-A3B GGUF (este) | 35B totales / 3B activos | 1M | Ternaria PTQ1_0, 1,75 bpw, 11,6 GiB VRAM | Apache 2.0 | Hugging Face, runtime hanzo-engine |
| Zen 7 Base 35B-A3B (BF16) | 35B totales / 3B activos | 1M | BF16, 105,86 GiB | Apache 2.0 | zenlm/zen7-35b-a3b |
| Zen 7 Base 35B-A3B NVFP4 | 35B totales / 3B activos | 1M | NVFP4 W4A4, 43,68 GiB, SEI v1.0 69,75/100 | Apache 2.0 | zenlm/zen7-35b-a3b-nvfp4, solo Blackwell |
| Zen 7 Base 35B-A3B GGUF estandar | 35B totales / 3B activos | 1M | Q2_K-Q8_0 y PQ2_0 (2,125 bpw) | Apache 2.0 | zenlm/zen7-35b-a3b-GGUF |

No se dispone en la informacion proporcionada de datos de benchmarks que permitan comparar el rendimiento de tarea frente a modelos de otros desarrolladores de tamano o categoria similares.

## Limitaciones y advertencias

- Estado de certificacion: el autor declara que los pesos PTQ1_0 y PLE-Q8_0 estan en staging pre-lanzamiento a la espera de certificacion independiente 12/12; los recibos de evaluacion no estan publicados aun.
- Fidelidad limitada de la cuantizacion: rel_rmse = 0,4441 frente al BF16 canonico implica una degradacion apreciable de los pesos; no hay benchmarks de tarea publicados para cuantificar el impacto en calidad.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- Cobertura de idiomas: los idiomas documentados son ingles, chino y multilingue generico; no hay evaluacion especifica para castellano.
- Restricciones de runtime: el formato ternario GGML tipo 143 requiere hanzo-engine; no se documenta soporte en llama.cpp, vLLM, Ollama o TGI, lo que limita la portabilidad a ecosistemas estandar.
- Consistencia de datos: la model card menciona explicitamente el archivo Zen7-Mini-35B-A3B-PLE-Q4_0.gguf como PLE publico, mientras que las metricas verificadas se refieren a PLE-Q8_0.gguf; conviene verificar que archivo se descarga en cada caso.
- Uso comercial: licencia Apache 2.0, sin restricciones adicionales documentadas, pero sujeta al estado de pre-lanzamiento del artefacto.
- Despliegue en produccion: la combinacion de certificacion pendiente, ausencia de benchmarks de tarea y dependencia de un runtime propietario son caveats importantes antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Modelo base BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Coleccion Zen 7 Mini true ternary: https://huggingface.co/collections/zenlm/zen-7-mini-true-ternary
- Coleccion Zen 7: https://huggingface.co/collections/zenlm/zen-7-expert-routing-for-code-and-agents
- GGUF estandar del modelo base: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Variante NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Web del autor: https://zenlm.io
- Instalador del CLI: https://hanzo.sh
