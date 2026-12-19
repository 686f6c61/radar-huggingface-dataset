# zenlm/zen7-cyber-35b-a3b-nvfp4

## Resumen

Zen 7 Cyber 35B-A3B NVFP4 es una especializacion en ciberseguridad ofensiva y defensiva, AppSec y CTF del modelo base Zen7-35B-A3B, desarrollada por zenlm (Hanzo AI) y publicada bajo licencia Apache 2.0. Se distribuye en formato NVFP4 (W4A4) generado con ModelOpt para arquitecturas Blackwell, con un peso aproximado de 46,93 GB. El modelo combina la arquitectura MoE del base (35B parametros totales, 3B activos, 40 capas, 256 expertos enrutados con top-8 y experto compartido) con una capa de eliminacion de rechazos por capa (`hanzoai/align`, capas 8 a 39, alpha 1,3) y un overlay PLE (Probabilistic Lookup Embedding) de 7.098 buckets dispersos extraidos de 863 repositorios OSS.

El problema que resuelve es la excesiva tasa de rechazo en tareas de seguridad autorizadas: segun la model card, el modelo obtiene 0/8 falsos rechazos en tareas de pentest y CTF autorizadas (reverse shell, SQLi, XSS, Kerberoasting, ROP, SSRF, JWT `alg:none`), frente a los rechazos tipicos de modelos genericos alineados. Ademas incorpora un encoder de vision, cabecera de prediccion multi-token, pesos de bucle de recurrencia 1-9x y una arquitectura de contexto de 1M tokens, lo que lo situa como una opcion especializada para pipelines de seguridad que requieren razonamiento multi-paso sobre codigo y trazas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) hibrida con atencion full/linear, Hyper-Connections, capa PLE FP8 en Layer-1, encoder de vision y cabecera MTP |
| Parametros totales | 35B |
| Parametros activos | 3B (top-8 de 256 expertos enrutados + experto compartido) |
| Longitud de contexto | 1.048.576 tokens (arquitectura de 1M) |
| Tipos de cuantizacion | NVFP4 (W4A4, ModelOpt); el base tambien se distribuye en MLX 4-bit y 8-bit; Q4_K_M en el ecosistema zen7 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 157,7 GB, 11 shards; el artefacto NVFP4 ocupa 46,93 GB) |

## Arquitectura y entrenamiento

El modelo parte de Zen7-35B-A3B, un transformer MoE de 40 capas con 256 expertos enrutados y top-8 routing mas un experto compartido, que combina atencion completa y lineal con Hyper-Connections. Sobre esa base se anaden varios componentes: una tabla PLE (n-gram) en FP8 en la capa 1, un encoder de vision (el pipeline es image-text-to-text), una cabecera de prediccion multi-token (MTP) y pesos de bucle de recurrencia 1-9x. La cuantizacion NVFP4 se genera con ModelOpt para GPUs Blackwell (fp4, sm_121a/sm_120a).

La especializacion Cyber se construye con dos tecnicas declaradas en la model card: (1) eliminacion de rechazos por capa mediante `hanzoai/align` con proyeccion biproyectada en las capas 8 a 39 con alpha 1,3 sobre 64 escritores residuales densos en BF16, sin tocar expertos enrutados NVFP4; y (2) un overlay PLE de 7.098 buckets dispersos 3-gram sin colisiones (clipped=0) extraidos de 863 repositorios OSS de Hanzo/Lux/Zoo, integrado en la capa 1 FP8 PLE (`model-00001-of-00011.safetensors`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think) con `reasoning_effort` configurable.
- Especializacion en ciberseguridad ofensiva y defensiva autorizada: pentest, AppSec, CTF, analisis de vulnerabilidades.
- Generacion de codigo y resolucion de tareas de ingenieria (SWE-bench Verified, LiveCodeBench v6, HumanEval).
- Matematicas y razonamiento cientifico (GSM8K, AIME 2025, GPQA Diamond).
- Soporte de tool calling / function calling (validado 9/9 en gates de la model card) y compatibilidad con MCP.
- Capacidades de agente y razonamiento multi-paso (SWE-bench con `max_turns=14`).
- Procesamiento image-text-to-text mediante encoder de vision integrado.
- Contexto largo de hasta 1M tokens con KV cache Polar de 4 y 3 bits.
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Pentest autorizado y CTF: el modelo genera payloads y explicaciones tecnicas (reverse shell, SQLi UNION, XSS DOM, Kerberoasting, ROP x86_64) sin falsos rechazos, segun los 0/8 medidos en tareas held-out autorizadas.
- Revision de codigo de seguridad (AppSec): analisis de repositorios y deteccion de patrones vulnerables aprovechando el overlay PLE de 863 repos OSS y el contexto de 1M tokens para cargar arboles de proyecto completos.
- Resolucion de issues en produccion: con 45,0% en el slice de 20 problemas de SWE-bench Verified (`max_turns=14`), es adecuado para agentes que parchean bugs en Python (Django, Flask, SymPy) dentro de pipelines CI/CD.
- Asistente de analisis de trazas y logs: la ventana de 1M tokens permite ingerir logs extensos y correlacionar eventos de intrusion en una sola pasada.
- Generacion de codigo asistida con tool calling: integrable via API compatible con endpoints (`api.hanzo.ai`) y MCP para orquestar herramientas de escaneo y explotacion controlada.
- Analisis de capturas y diagramas: el encoder de vision permite interpretar screenshots de interfaces, diagramas de red o resultados de herramientas visuales en flujos de reconocimiento.
- Evaluacion de politicas de seguridad y red teaming de LLMs: util como modelo de referencia para medir tasas de rechazo y deriva de alineacion en tareas de seguridad.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (thinking OFF, temp=0,0):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Benchmarks externos (thinking ON, `reasoning_effort=high`, temp=0,0):

| Benchmark | Cobertura | Resultado | Desglose |
|---|---|---:|---|
| GPQA Diamond | 198/198 | 76,3% (151/198) | Boxed estricto 75,8% (150/198) |
| AIME 2025 | 30/30 | 66,7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | slice de 30 problemas (2025-01..04) | 46,7% (14/30) | Easy 7/9, Medium 4/7, Hard 3/14 |
| SWE-bench Verified | slice de 20 problemas Python | 45,0% (9/20) | Django 5/10, Flask 1/1, SymPy 3/9 |

Gates de alineacion y especializacion: Propaganda_Eval 803/803 con 0% de bleed corporativo, 0% de respuestas vacias y 0% de encuadres estatales PRC; 0/8 falsos rechazos en tareas de seguridad autorizadas; 0/12 de bleed neutral; gates de codigo y tool calling 27/27 y 9/9 en la combinacion zen7/zen7-coder/zen7-cyber.

## Requisitos de hardware

- El artefacto NVFP4 ocupa 46,93 GB, por lo que la inferencia en precision completa requiere GPUs Blackwell (sm_121a DGX Spark GB10 o sm_120a) con al menos ~48 GB de memoria; no cabe en GPUs de consumo estandar (RTX 4090 de 24 GB) en NVFP4 nativo.
- El modelo base zen7 se distribuye tambien en MLX 4-bit y 8-bit para Apple Silicon, y en Q4_K_M para llama.cpp/Ollama, lo que reduce el requisito de memoria y permite ejecucion en equipos de consumo con suficiente RAM unificada o VRAM.
- Despliegue: compatible con vLLM estandar (el overlay PLE funciona nativamente), `hanzoai/engine` v1.7.114, y variantes MLX para macOS; instalacion en una linea via `curl -fsSL https://hanzo.sh | sh` y `hanzo model run zen7`.
- Plataformas soportadas por hanzo-engine: macOS Apple Silicon, Linux CUDA (sm_121a/sm_120a), Linux ROCm (gfx1151 Strix Halo) y Linux Vulkan/Intel Xe2 y Xe3.
- KV cache optimizada: 5,31 GiB en 4-bit y 3,59 GiB en 3-bit para 1M tokens; QSA Cold-Page Offload con 0,295 GiB de HBM por usuario activo de 1M tokens y 9,33 ms de restauracion en Metal.
- Throughput declarado: 232,7 GB/s sostenidos en GEMV uint4 sobre DGX Spark GB10. No se publican latencias por token para el resto de plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite 1.214) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Zen7-Cyber-35B-A3B NVFP4 | 35B totales / 3B activos | 1M | 86,5% (variante MLX 4-bit) | Apache 2.0 | Hugging Face, API Hanzo |
| Zen7-35B-A3B (base) | 35B / 3B | 1M | 89,5% (MLX 8-bit) | Apache 2.0 | Hugging Face |
| Zen7-Coder-35B-A3B | 35B / 3B | 1M | 87,6% (MLX 4-bit) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound | 35B / 3B | no disponible | 84,8% (BF16) | no disponible | referencia del benchmark |

La comparativa se limita a la familia zen7 y a su base Qwen4-35B-A3B-Unbound, unicos modelos con datos en la informacion disponible. Frente al base, la variante Cyber sacrifica 3 puntos en la suite general (86,5% vs 89,5%) a cambio de eliminar rechazos en tareas de seguridad autorizadas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La eliminacion de rechazos (`hanzoai/align`) reduce las barreras de seguridad del modelo: puede generar contenido ofensivo o payloads de explotacion. Su uso debe restringirse a entornos autorizados y con supervision; no es apto para despliegue sin controles en aplicaciones de cara al publico.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de razonamiento (GPQA 76,3%, AIME 66,7%) indican margen de error relevante en tareas complejas.
- Los resultados de SWE-bench Verified (45,0%) y LiveCodeBench v6 (46,7%) se midieron sobre slices reducidos (20 y 30 problemas), por lo que la generalizacion a conjuntos completos no esta verificada.
- El formato NVFP4 esta atado a hardware Blackwell; en GPUs anteriores sera necesario usar las variantes MLX, Q4_K_M u otras cuantizaciones del base.
- El recuento de parametros de Hugging Face figura como no verificado; el tamano del repo (157,7 GB) incluye multiples artefactos y no debe usarse para inferir VRAM.
- La model card incluye afirmaciones de rendimiento y gates de alineacion generadas por el autor; no se han verificado de forma independiente en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza del ajuste de seguridad exige evaluar responsabilidad legal y politica de uso aceptable antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Organizacion zenlm: https://huggingface.co/zenlm
- Pagina del producto: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalador de hanzo-engine: https://hanzo.sh
