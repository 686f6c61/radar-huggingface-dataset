# zenlm/zen7-coder-35b-a3b-mlx-4bit

## Resumen

Zen 7 Coder 35B-A3B MLX 4-bit es una cuantizacion en 4 bits para Apple Silicon (libreria MLX) del modelo base zenlm/zen7-35b-a3b, especializada en generacion de codigo y flujos de trabajo agenticos. Lo desarrolla zenlm (Hanzo AI / Zoo Labs) y se distribuye bajo licencia Apache 2.0. Se trata de un Mixture-of-Experts de 35.000 millones de parametros totales con 3.000 millones activos por token, 40 capas y 256 expertos enrutados con enrutamiento top-8 mas un experto compartido.

La relevancia de esta release concreta (v20261215-nullspace-v2f-r3, hanzo-engine v1.7.114) reside en que aplica una cuantizacion de 4.523 bits por peso (31,44 GB) manteniendo las capas densas L24..L39 en 8 bits, y superpone una tabla PLE (probabilistic layer extension) con 7.098 buckets sparse 3-gram sin colisiones extraidos de 863 repositorios OSS de Hanzo/Lux/Zoo. Segun la model card, esa combinacion logra un 87,6% (1.064/1.214) en la suite de paridad Qwen4 frente al 84,8% del modelo Qwen4-35B-A3B-Unbound de referencia en BF16.

El modelo declara arquitectura de atencion hibrida (full + linear) con Hyper-Connections, cabecera de prediccion multi-token, encoder de vision, bucle de recurrencia 1-9x embebido y una ventana de contexto disenada para 1M de tokens, con un KV cache polar de 4 bits que ocupa 5,31 GiB a 1M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (atencion full + linear, Hyper-Connections, capa PLE FP8, cabecera MTP) |
| Parametros totales | 35B (declarados en la model card; alcance sin verificar) |
| Parametros activos | 3B (MoE con 256 expertos enrutados, top-8 + experto compartido) |
| Longitud de contexto | 1M tokens (arquitectura); KV cache polar 5,31 GiB a 4 bits / 3,59 GiB a 3 bits |
| Tipos de cuantizacion | MLX 4-bit (4,523 bpw; capas densas L24..L39 en 8-bit); variantes NVFP4 y Q4_K_M citadas para otros despliegues |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards, repo de 104,0 GB) para MLX |

## Arquitectura y entrenamiento

El modelo es una Mixture-of-Experts de 40 capas con 256 expertos enrutados, top-8 mas un experto compartido, y una proporcion de activacion de 3B sobre 35B (8,5% del total). Elementos tecnicos que la model card destaca: atencion hibrida full/linear con Hyper-Connections, una tabla PLE de n-gramas en FP8 situada en la capa 1 (model-00001-of-00011.safetensors), encoder de vision, cabecera de multi-token prediction y pesos de bucle de recurrencia embebidos de 1-9x. La model card menciona ademas la existencia de etiquetas think para el modo de razonamiento (thinking ON/OFF) y un parametro reasoning_effort. El vocabulario PLE se describe como una superposicion de 7.098 buckets sparse 3-gram sin colisiones (clipped=0) procedente de 863 repositorios OSS de Hanzo/Lux/Zoo.

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otro metodo de alineacion en la fase de preentrenamiento. La model card si hace referencia a una capa de especializacion de codigo ("86-repo OSS PLE") e incluye gates de alineacion ("Propaganda_Eval", 803 preguntas) que sirven como material de referencia sobre el proceso de ajuste. El checkpoint es una cuantizacion del base zenlm/zen7-35b-a3b, no un modelo entrenado desde cero en este paquete.

## Capacidades

- Generacion de texto y codigo en ingles, con especializacion en tareas de programacion (HumanEval 90,9% en la suite de paridad).
- Razonamiento matemático de nivel competitivo en modo thinking: AIME 2025 con 66,7% (20/30) y GPQA Diamond con 76,3% (151/198).
- Ability de resolución de issues en repositorios, medida con SWE-bench Verified (45,0% en una slice de 20 problemas Python, max_turns=14).
- Soporte de tool calling / function calling y MCP (etiquetado en los tags y verificado en gates conzbined 27/27 coding + 9/9 tool calls).
- Enrutamiento agentico con bucle multi-turno, decodificacion especulativa DFlash-2 y "neural edit continuous learning" (funciones de hanzo-engine v1.7.114).
- Memoria neural ("neural-memory") como etiqueta de capacidad declarada; no se detalla su funcionamiento en la informacion disponible.
- Multiples plataformas de ejecucion segun la model card: Apple Silicon (MLX), Linux CUDA (sm_121a DGX Spark / sm_120a), Linux ROCm (gfx1151 Strix Halo) y Linux Vulkan Intel Xe2/Xe3.
- Capacidades multilingues: unicamente ingles declarado.

## Casos de uso

- Generacion de codigo asistida en IDE: el modelo puede servir como backend de autocompletado y refactorizacion en editores, aprovechando su HumanEval del 90,9% y la ventana de contexto de 1M tokens para tener whole repos en contexto sin fragmentar el prompt.
- Agentes de resolucion de issues (SWE-bench style): con soporte de tool calling y bucle agentico, encaja en pipelines que reciben un ticket, inspeccionan el repositorio, editan ficheros y abren un PR; la model card reporta 45,0% en SWE-bench Verified en una slice Python.
- Asistentes de depuracion y analisis de codigo: el modo thinking (etiquetas think) permite un pre-razonamiento oculto antes de responder a sobre sesiones de debugging multi-step con comandos de shell y lecturas de ficheros.
- Razonamiento tecnico con contexto largo: la ventana de 1M tokens con KV cache polar de 5,31 GiB a 4 bits permite analizar documentacion, logs o bases de codigo completas sin offload agresivo, siempre que el hardware sea compatible (Apple Silicon via MLX o Linux via hanzo-engine).
- Servidor local en estaciones Mac: el paquete de 31,44 GB en MLX 4-bit permite inferencia en Mac con memoria unificada suficiente (por encima de 32-36 GB recomendado, ver seccion de hardware), útil en entornos de desarrollo sin acceso a APIs externas por motivos de confidencialidad.
- Evaluaciones comparativas de modelos MoE en investigacion: con generacion determinista (temp=0) y benchmarks publicados (paridad Qwen4, LiveCodeBench v6, AIME 2025), sirve como referencia en experimentos de cuantizacion y especulacion sobre Apple Silicon.
- Integracion en entornos con MCP: los tags "mcp" y "agentic-coding" indican uso previsto en orquestacion de herramientas (MCP servers) en entornos agenticos; conviene validar disponibilidad y version del runtime propietario (hanzo-engine) antes de asumirlo en produccion.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (MMLU 500 + ARC-Challenge 300 + GSM8K 250 + HumanEval 164), thinking OFF, temp=0,0 (datos de la model card):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% (411) | 94,7% (284) | 96,4% (241) | 91,5% (150) | 89,5% (1.086) |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE 863 repos) | 79,0% (395) | 94,3% (283) | 94,8% (237) | 90,9% (149) | 87,6% (1.064) |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% (389) | 95,3% (286) | 95,2% (238) | 90,2% (148) | 87,4% (1.061) |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE) | 77,0% (385) | 94,0% (282) | 94,4% (236) | 89,6% (147) | 86,5% (1.050) |
| Qwen4-35B-A3B-Unbound (BF16 referencia) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% (1.030) |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% (1.015) |

Benchmarks externos (thinking ON, reasoning_effort=high, temp=0,0, passes=1):

| Benchmark | Split / cobertura | Modelo evaluado | Resultado verificado | Notas |
|---|---|---|---:|---|
| GPQA Diamond | fingertap/GPQA-Diamond, 198/198 | Zen7-35B-A3B-mlx-4bit | 76,3% (151/198) | Strict boxed 75,8%, 0 truncados, 0 errores |
| AIME 2025 | opencompass/AIME2025, 30/30 | zen7 v2f-r3 | 66,7% (20/30) | AIME 2025-I 11/15, AIME 2025-II 9/15 |
| LiveCodeBench v6 | slice de 30 problemas (2025-01 a 04) | Zen7-35B-A3B-mlx-4bit | 46,7% (14/30) | Easy 77,8%, Medium 57,1%, Hard 21,4% |
| SWE-bench Verified | slice de 20 problemas Python (max_turns=14) | zen7 v2f-r3 | 45,0% (9/20) | 10/21 evaluados (47,6%), 10/11 parches no vacios resueltos |

Gates de alineacion y especializacion reportados: Propaganda_Eval 0/803 de fuga corporativa/de marca, 0/803 respuestas vacias, 0/803 de propaganda estatal china; gates de coding/tool de 27/27 y 9/9 en combinaciones de zen7/zen7-coder/zen7-cyber. Los resultados GPQA, LiveCodeBench y SWE-bench se reportan sobre un modelo "zen7" o "Zen7-35B-A3B-mlx-4bit" generico, no todos especificamente sobre zen7-coder; conviene tratarlos como datos de la familia en lugar de mediciones directas del paquete coder.

## Requisitos de hardware

- Pesos en MLX 4-bit: 31,44 GB (4,523 bpw) segun la model card; el repo de safetensors ocupa 104,0 GB en total, por lo que conviene descargar solo los artefactos de inferencia necesarios.
- VRAM recomendada: aproximadamente 34-40 GB de memoria unificada si se anaden KV cache y overhead del runtime; el KV cache polar de 4 bits ocupa 5,31 GiB para 1M tokens, y el modo 3-bit baja a 3,59 GiB.
- QSA Cold-Page Offload: la model card reporta 0,295 GiB de HBM por usuario activo a 1M tokens con 9,33 ms de restauracion de pagina fria en Metal.
- Plataformas recomendadas: Apple Silicon con MLX; Linux CUDA sm_121a (NVIDIA DGX Spark GB10, 232,7 GB/s sostenidos en GEMV uint4) y sm_120a; Linux ROCm gfx1151 (Strix Halo); Linux Vulkan Intel Xe2/Xe3.
- En GPU consumer: no cabe en RTX 4090 (24 GB) a 4-bit sin offload; puede caber con offload o cuantizacion adicional a 3-bit si el runtime lo soporta (3,59 GiB de KV a 1M, pero los pesos no cambian). Para consumer seria necesario un modelo mas pequeno (zen7-mini) o reduccion adicional de precision.
- Opciones de despliegue: MLX (libreria del paquete), hanzo-engine v1.7.114 (runtime oficial con instalador curl), vLLM en la variante NVFP4, y llama.cpp para Q4_K_M segun las menciones de la model card.
- Latencia y throughput: no se publica throughput de tokens/segundo ni latencia de primera token (TTFT) para este paquete; solo se reportan 232,7 GB/s de ancho de banda en DGX Spark GB10 y 9,33 ms de restauracion de cold-page en Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE, este paquete) | 35B totales / 3B activos | 1M (arquitectura) | 87,6% suite de paridad; HumanEval 90,9% | Apache 2.0 | Hugging Face, hanzo.ai, api.hanzo.ai |
| Zen7-35B-A3B (MLX 4-bit, base) | 35B / 3B activos | 1M | 87,4% suite de paridad; HumanEval 90,2% | Apache 2.0 | Hugging Face (zenlm) |
| Zen7-35B-A3B (MLX 8-bit) | 35B / 3B activos | 1M | 89,5% suite de paridad; HumanEval 91,5% | Apache 2.0 | Hugging Face (zenlm) |
| Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B activos | no disponible | 84,8% suite de paridad; HumanEval 91,5% | no disponible en la info | no disponible |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align) | 35B / 3B activos | 1M | 86,5% suite de paridad | Apache 2.0 | Hugging Face (zenlm) |

Nota: Qwen4-35B-A3B-Unbound aparece unicamente como referencia en la tabla de la model card; no se encontraron enlaces ni datos de licencia en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo ingles ("en"). El uso en castellano no esta soportado ni evaluado, por lo que la calidad de salida en espanol sera degradada y no debe asumirse paridad con las evaluaciones reportadas (todas en ingles).
- Riesgo de alucinacion: es un modelo de 35B con 3B activos; a pesar de los resultados de benchmark, conviene validar las salidas de codigo en produccion con tests y CI/CD. No se publican datos de tasas de alucinacion especificas.
- Sesgos: la model card reporta 0/803 de fuga corporativa y 0/803 de propaganda estatal china en Propaganda_Eval, pero no se han publicado evaluaciones independientes ni auditorias de sesgo; estos numeros provienen del propio autor.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el autor no publica restricciones adicionales en la informacion disponible. La PLE y la alineacion (hanzoai/align) son trabajo del autor; cualquier uso debe respetar la licencia del modelo base zenlm/zen7-35b-a3b.
- Dependencia del runtime: algunas capacidades (DFlash-2, Neural Edit Continuous Learning, QSA Cold-Page Offload) se describen en hanzo-engine v1.7.114; no estan garantizadas en otros runtimes como MLX estandar o llama.cpp. Los resultados NVFP4 y Q4_K_M se reportan para variantes distintas del paquete.
- Datos de benchmark ambiguos: GPQA, LiveCodeBench y SWE-bench se reportan sobre "zen7" o "Zen7-35B-A3B-mlx-4bit" generico, no necesariamente sobre zen7-coder; ademas, SWE-bench se mide en una slice de 20 problemas, no en el benchmark completo. Los datos no estan verificados de forma independiente.
- Contexto: aunque la arquitectura declara 1M tokens, no se publican evaluaciones de calidad por longitud de contexto (needle-in-a-haystack, recuperacion a 1M); conviene validar antes de usar contextos extremos en produccion.
- Tamano del repo: 104,0 GB es el tamano del repositorio, no del modelo cuantizado; el modelo MLX 4-bit ocupa 31,44 GB. Es necesario seleccionar los archivos correctos al descargar.
- Etiquetas de razonamiento: el modelo usa etiquetas think para el modo thinking; en entornos con regex o formateos de salida estrictos pueden filtrarse estas etiquetas y romper consumidores.
- El alcance de los parametros (35B/3B) no esta verificado; los requisitos de hardware se han estimado a partir de la model card del autor, no de mediciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Organizacion zenlm en Hugging Face: https://huggingface.co/zenlm
- Pagina oficial zen7: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalador de hanzo-engine: https://hanzo.sh
