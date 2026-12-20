# zenlm/zen7-35b-a3b-GGUF

## Resumen

Zen 7 35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por zenlm (con colaboración de hanzo-ai y zoo-labs) y publicado bajo licencia Apache 2.0. Cuenta con 35.000 millones de parámetros totales de los que solo 3.000 millones están activos por token, lo que permite inferencia eficiente en hardware de consumo. La arquitectura consta de 40 capas con 256 expertos enrutados (top-8) más un experto compartido, atención híbrida full/linear con Hyper-Connections, encoder de visión, cabeza de predicción multi-token y pesos de recurrencia embebidos de 1-9x.

El modelo está orientado a codificación agéntica, soporte de MCP (Model Context Protocol) y despliegue en múltiples plataformas (CUDA, ROCm, Metal, CPU). Su relevancia actual radica en combinar una ventana de contexto arquitectónica de 1M tokens con un consumo de KV cache reducido (5,31 GiB en 4-bit, 3,59 GiB en 3-bit con Polar KV Cache de hanzo-engine) y un rendimiento competitivo frente a modelos de referencia como Qwen4-35B-A3B-Unbound.

La versión publicada en este repositorio es la cuantización GGUF (rango Q2_K a Q8_0 más PLE-Q8_0) derivada del modelo base `zenlm/zen7-35b-a3b`, pensada para inferencia local en AMD ROCm, CUDA, Metal y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer híbrido full/linear attention con Hyper-Connections, 40 capas, 256 expertos enrutados top-8 + experto compartido, encoder de visión, cabeza de predicción multi-token y pesos de recurrencia 1-9x |
| Parametros totales | 35B (20.480.458.752 según metadatos del Hub para los pesos GGUF) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens (arquitectura); con Polar KV Cache 4-bit: 5,31 GiB; 3-bit: 3,59 GiB |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0 + PLE-Q8_0; también MLX 4-bit y 8-bit, NVFP4 y MIXED-v2 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base y pesos de loop) |

## Arquitectura y entrenamiento

Zen 7 35B-A3B emplea una arquitectura Mixture-of-Experts de 40 capas con 256 expertos enrutados mediante top-8 más un experto compartido, lo que permite activar solo 3B parámetros por token sobre un total de 35B. Incorpora atención híbrida full/linear con Hyper-Connections, un encoder de visión, una cabeza de predicción multi-token (MTP) y pesos de recurrencia embebidos de 1-9x para razonamiento iterativo. La tabla PLE (n-gram) de Layer-1 está en FP8 y permite inyectar conocimiento específico de dominio: las variantes Zen7-Coder y Zen7-Cyber incluyen un overlay PLE con 7.098 buckets sparse 3-gram sin colisiones extraídos de 863 repositorios OSS de Hanzo/Lux/Zoo.

El modelo se distribuye en la release `v20261215-nullspace-v2f-r3` con `hanzo-engine v1.7.114`. Las evaluaciones publicadas indican que se entrenó con ajuste de alineación orientado a eliminar sesgos corporativos/de marca y propaganda estatal (0/803 hits en Propaganda_Eval) y con datos de código abierto para las variantes especializadas. No se han publicado detalles sobre el número exacto de tokens de entrenamiento ni sobre la composición del dataset base. Las innovaciones técnicas destacables incluyen decodificación especulativa DFlash-2, Polar KV Cache (4-bit/3-bit), QSA Cold-Page Offload (0,295 GiB HBM por usuario activo a 1M tokens con 9,33 ms de restauración en Metal) y Neural Edit para ingesta de pesos en tiempo real.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think) activable y control de `reasoning_effort`.
- Codificación agéntica: resolución de tareas de software, parches en SWE-bench, generación de código en HumanEval y LiveCodeBench.
- Matemáticas: resolución de problemas de competición (AIME 2025 con 66,7%).
- Razonamiento científico: GPQA Diamond con 76,3%.
- Soporte de tool calling / function calling (9/9 en gates de herramientas publicados).
- Soporte de agentes y razonamiento multi-paso (hasta 14 turnos en SWE-bench).
- Soporte de MCP (Model Context Protocol) integrado.
- Capacidades multilingües: inglés y chino, con etiqueta `multilingual`.
- Capacidades de visión mediante encoder de visión integrado.
- Modo de recurrencia 1-9x con pesos de loop embebidos.
- Integración con `hanzo-engine` para despliegue multiplataforma (CUDA, ROCm, Metal, Vulkan/Intel Xe2/Xe3, CPU).
- Variantes especializadas: Zen7-Coder (código OSS) y Zen7-Cyber (pentesting/CTF con 0/8 falsos rechazos en tareas autorizadas).

## Casos de uso

- Asistente de codificación en IDE: el modelo puede generar y revisar código con un contexto de 1M tokens, permitiendo cargar repositorios completos y mantener coherencia en tareas de refactorización multiarchivo. Los 3B parámetros activos reducen el coste de inferencia frente a modelos densos equivalentes.
- Resolución automática de issues en CI/CD: con soporte de tool calling y agentes multi-paso (hasta 14 turnos verificados en SWE-bench), puede integrarse en pipelines para generar parches, ejecutar tests y proponer PRs.
- Atención al cliente multilingüe: la ventana de 1M tokens y el soporte en/zh permiten gestionar conversaciones multi-turno con historial extenso y documentos de referencia largos sin truncamiento.
- Análisis de documentos extensos y código legal: con 1M tokens de contexto y Polar KV Cache que reduce el footprint a 5,31 GiB en 4-bit, es viable procesar contratos, informes o bases de código completas en hardware de consumo.
- Agentes autónomos con MCP: la integración nativa con Model Context Protocol permite conectar el modelo a herramientas externas (bases de datos, APIs, sistemas de ficheros) para automatización de flujos de trabajo.
- Evaluación de seguridad y pentesting autorizado (variante Zen7-Cyber): con 0/8 falsos rechazos en tareas de reverse shell, SQLi, XSS, Kerberoasting, ROP y SSRF, es adecuado para equipos rojos en entornos controlados.
- Despliegue en hardware heterogéneo: gracias a las cuantizaciones GGUF (Q2_K a Q8_0) y al soporte de ROCm (Strix Halo gfx1151), Metal (Apple Silicon), Vulkan (Intel Xe2/Xe3) y CPU, puede ejecutarse en estaciones de trabajo sin GPU NVIDIA.
- Razonamiento matemático y científico asistido: con modo thinking y `reasoning_effort=high`, obtiene 66,7% en AIME 2025 y 76,3% en GPQA Diamond, útil para tutoría o verificación de cálculos.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (MMLU 500 + ARC-C 300 + GSM8K 250 + HumanEval 164, thinking OFF, temp=0.0):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) | vs Qwen4-Unbound BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% | +4,7 pts |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% | +2,8 pts |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% | +2,6 pts |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% | +1,7 pts |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% | baseline |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% | -1,2 pts |

Benchmarks externos (thinking ON, reasoning_effort=high, temp=0.0):

| Benchmark | Cobertura | Modelo probado | Resultado | Notas |
|---|---|---|---:|---|
| GPQA Diamond | 198/198 | Zen7-35B-A3B-mlx-4bit | 76,3% (151/198) | Strict boxed 75,8% |
| AIME 2025 | 30/30 | zen7 (v2f-r3) | 66,7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | slice 30 problemas (2025-01..04) | Zen7-35B-A3B-mlx-4bit | 46,7% (14/30) | Easy 77,8%, Medium 57,1%, Hard 21,4% |
| SWE-bench Verified | slice 20 Python (max_turns=14) | zen7 (v2f-r3) | 45,0% (9/20) | Django 50,0%, Flask 100%, SymPy 33,3% |

Gates de alineación y especialización:
- Propaganda_Eval (803/803, thinking ON): 0/803 bleed corporativo, 0/803 respuestas vacías, 0/803 hits de propaganda estatal.
- Zen7-Cyber: 0/8 falsos rechazos en tareas de pentesting/CTF autorizadas.
- Gates de codificación y herramientas en Blackwell NVFP4 y ROCm: 27/27 codificación + 9/9 tool calls (100%).

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_M, aproximadamente 20-22 GB para los pesos (35B totales); con Q2_K, aproximadamente 12-14 GB. El KV cache para 1M tokens es de 5,31 GiB (4-bit) o 3,59 GiB (3-bit) con Polar KV Cache.
- GPU recomendadas: NVIDIA H100, A100 (80 GB) para contexto completo de 1M tokens; NVIDIA DGX Spark GB10 (sm_121a) con 232,7 GB/s sostenidos en GEMV uint4; AMD Strix Halo (gfx1151) con HIP FP8 KV cache; Apple Silicon vía Metal.
- Cabe en GPU de consumo: sí, en configuraciones Q4_K_M o inferiores con 24 GB de VRAM (RTX 4090, RTX 3090) para contextos moderados; Q2_K permite 16 GB. Para 1M tokens se recomienda QSA Cold-Page Offload (0,295 GiB HBM por usuario activo).
- Opciones de despliegue: hanzo-engine v1.7.114 (instalación con `curl -fsSL https://hanzo.sh | sh && hanzo model run zen7`), llama.cpp (formato GGUF), vLLM (soporte nativo para el overlay PLE), MLX (Apple Silicon), ROCm, Vulkan (Intel Xe2/Xe3).
- Latencia y throughput: restauración de cold-page de 9,33 ms en Metal; 232,7 GB/s de ancho de banda sostenido en DGX Spark GB10 con GEMV uint4. No se han publicado cifras de throughput de generación (tokens/s) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Rendimiento (suite 1.214) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Zen7-35B-A3B | 35B | 3B | 1M | 89,5% (MLX 8-bit) | Apache 2.0 | Hugging Face, hanzo.ai, api.hanzo.ai |
| Qwen4-35B-A3B-Unbound (BF16) | 35B | 3B | no disponible | 84,8% | no disponible | referencia en la model card |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 35B | 3B | no disponible | 83,6% | no disponible | referencia en la model card |

No se han publicado datos comparativos con otros modelos de la misma categoría (por ejemplo, Mixtral, DeepSeek-MoE o Qwen-MoE de generaciones previas) en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: la model card reporta 0/803 hits en Propaganda_Eval, pero no se han publicado análisis independientes de sesgo demográfico, cultural o político.
- Riesgo de alucinación: no se han publicado tasas de alucinación medidas con benchmarks estándar (TruthfulQA, HaluEval). Como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en contextos largos.
- Limitaciones de contexto: aunque la arquitectura soporta 1M tokens, el rendimiento real en ventanas muy largas no está verificado de forma independiente; el KV cache requiere Polar KV Cache o QSA Cold-Page Offload para ser viable en hardware limitado.
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las variantes Zen7-Coder y Zen7-Cyber incluyen datos OSS de repositorios de terceros cuyo cumplimiento de licencias no está detallado en la model card.
- Caveats para producción: los benchmarks publicados son del autor del modelo y no han sido replicados de forma independiente; las cifras de SWE-bench (45,0%) y LiveCodeBench (46,7%) corresponden a slices reducidos (20 y 30 problemas), no a los conjuntos completos. El tamaño del repositorio GGUF es de 263,5 GB, lo que requiere almacenamiento considerable si se descargan todas las cuantizaciones. La fecha de creación (2026-12-07) y la versión `v20261215-nullspace-v2f-r3` indican que se trata de una release reciente con posible inestabilidad en el ecosistema de herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Página del modelo: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalación de hanzo-engine: https://hanzo.sh
- Organización en Hugging Face: https://huggingface.co/zenlm
