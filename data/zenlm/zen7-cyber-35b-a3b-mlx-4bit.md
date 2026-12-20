# zenlm/zen7-cyber-35b-a3b-mlx-4bit

## Resumen

Zen 7 Cyber 35B-A3B MLX 4-bit es una variante cuantizada en 4 bits para Apple Silicon (formato MLX) del modelo base `zenlm/zen7-35b-a3b`, desarrollado por ZenLM (Hanzo AI). Se trata de un modelo de lenguaje de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, especializado en ciberseguridad defensiva, seguridad de aplicaciones (AppSec) y tareas de pentesting autorizado.

La ficha corresponde a la release oficial `v20261215-nullspace-v2f-r3` y combina tres capas de ajuste: una cuantización MLX de 4 bits (`4.523 bpw`, 31,44 GB de pesos), una capa de alineación `hanzoai/align` aplicada en las capas 8 a 39 para eliminar rechazos falsos en tareas de seguridad ofensiva autorizada, y un overlay PLE (n-gram table en FP8 en la capa 1) construido sobre 863 repositorios OSS de Hanzo/Lux/Zoo.

Su relevancia actual radica en que demuestra que un modelo MoE de 35B puede ejecutarse en Apple Silicon con cuantización de 4 bits manteniendo un 86,5 % de acierto en la suite de paridad de 1.214 preguntas, con 0/8 rechazos falsos en tareas de pentest autorizado y 0/803 de fuga corporativa en la evaluación `Propaganda_Eval`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida full/linear, Hyper-Connections, cabeza de predicción multi-token y bucle de recurrencia 1-9x |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, top-8 routing sobre 256 expertos enrutados + experto compartido) |
| Longitud de contexto | Arquitectura de 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 4-bit MLX (`4.523 bpw`, 31,44 GB); el modelo base también existe en 8-bit MLX y BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`model-00001-of-00011.safetensors`, 11 shards) |
| Capas | 40 |
| Tamano del repo | 93,1 GB |
| Libreria | MLX |
| Modelo base | `zenlm/zen7-35b-a3b` |
| Version | `v20261215-nullspace-v2f-r3` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts de 40 capas con 256 expertos enrutados y routing top-8 más un experto compartido, lo que da 35B parámetros totales con 3B activos por token. Sobre esa base se añaden varias innovaciones: atención híbrida que combina capas de atención completa con capas de atención lineal, Hyper-Connections para el flujo residual, una tabla PLE (n-gram) en FP8 en la capa 1, un encoder de visión, una cabeza de predicción multi-token (MTP) y pesos de bucle de recurrencia 1-9x embebidos. La arquitectura está diseñada para 1M de tokens de contexto.

El entrenamiento específico de esta variante combina el modelo base `zen7-35b-a3b` con dos ajustes posteriores: la capa de alineación `hanzoai/align` aplicada en las capas 8 a 39 con `alpha=1.3`, orientada a eliminar rechazos falsos en tareas de seguridad ofensiva autorizada sin introducir fuga en consultas neutras; y un overlay PLE de 7.098 buckets sparse de 3-gramas sin colisiones (`clipped=0`) extraídos de 863 repositorios OSS de Hanzo/Lux/Zoo, inyectados directamente en la tabla PLE FP8 de la capa 1. El modelo base declara compararse contra `Qwen4-35B-A3B-Unbound` como referencia BF16.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento explícito (`reasoning_effort=high`, etiquetas think) y modo sin razonamiento (thinking OFF).
- Especialización en ciberseguridad defensiva y ofensiva autorizada: pentesting, CTF, AppSec, análisis de vulnerabilidades (SQLi, XSS, SSRF, Kerberoasting, ROP, JWT `alg:none`, SUID PATH hijacking, reverse shells).
- Generación de código y resolución de problemas de programación (HumanEval 89,6 %, SWE-bench Verified 45,0 % en slice de 20 tareas).
- Razonamiento matemático (GSM8K 94,4 %, AIME 2025 66,7 %).
- Soporte de tool calling / function calling y de MCP (Model Context Protocol).
- Capacidades de agente y razonamiento multi-paso (evaluado en SWE-bench con `max_turns=14`).
- Codificación de memoria neuronal (tags `neural-memory`, `kai`, `nio`) y modo `mode`.
- Encoder de visión integrado en la arquitectura (aunque la model card no detalla benchmarks multimodales).
- Decodificación especulativa DFlash-2 y aprendizaje continuo por edición neuronal en el motor `hanzo-engine v1.7.114`.
- Capacidad de ejecución nativa en stock vLLM y en `hanzoai/engine`.

## Casos de uso

- Pentesting autorizado y CTF: el modelo está específicamente alineado para no rechazar tareas de seguridad ofensiva legítimas (0/8 rechazos falsos en tareas held-out como reverse shell, SQLi UNION, DOM XSS, Kerberoasting o ROP x86_64), lo que lo hace adecuado para asistentes de red team en entornos con autorización explícita.
- Revisión de código y AppSec en pipelines CI/CD: con un 89,6 % en HumanEval y soporte de tool calling, puede integrarse en revisores automáticos de pull requests para detectar patrones vulnerables y proponer parches.
- Asistente de bug bounty y triaje de vulnerabilidades: su ventana de 1M tokens permite cargar informes extensos, dumps de código y trazas de red en una sola sesión para correlacionar hallazgos.
- Automatización de tareas de ingeniería (SWE-bench): con 45,0 % en SWE-bench Verified en un slice Python y capacidad multi-turno (`max_turns=14`), es utilizable como agente de resolución de issues en repositorios Django, Flask o SymPy.
- Análisis de configuración cloud y superficies de ataque: el modelo cubre SSRF sobre AWS IMDSv1/v2 y JWT `alg:none`, por lo que puede auditar configuraciones de IAM, buckets y endpoints expuestos.
- Formación y simulación de defensa: al mantener 0/12 de fuga en consultas neutras y 0/803 en `Propaganda_Eval`, puede usarse en plataformas de entrenamiento sin contaminar respuestas con sesgos corporativos o estatales.
- Despliegue local en Apple Silicon: la cuantización MLX 4-bit (31,44 GB) permite ejecutar el modelo en Macs con Apple Silicon para entornos air-gapped de seguridad, con KV cache polar de 4 bits que reduce el footprint de 1M tokens a 5,31 GiB.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (thinking OFF, `temp=0.0`):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) | vs Qwen4-Unbound BF16 |
|---|---:|---:|---:|---:|---:|---:|
| `Zen7-35B-A3B` (MLX 8-bit) | 82,2 % (411) | 94,7 % (284) | 96,4 % (241) | 91,5 % (150) | 89,5 % (1.086) | +4,7 pts |
| `Zen7-Coder-35B-A3B` (MLX 4-bit + OSS PLE) | 79,0 % (395) | 94,3 % (283) | 94,8 % (237) | 90,9 % (149) | 87,6 % (1.064) | +2,8 pts |
| `Zen7-35B-A3B` (MLX 4-bit) | 77,8 % (389) | 95,3 % (286) | 95,2 % (238) | 90,2 % (148) | 87,4 % (1.061) | +2,6 pts |
| **`Zen7-Cyber-35B-A3B` (MLX 4-bit + align + OSS PLE)** | **77,0 % (385)** | **94,0 % (282)** | **94,4 % (236)** | **89,6 % (147)** | **86,5 % (1.050)** | **+1,7 pts** |
| `Qwen4-35B-A3B-Unbound` (BF16) | 71,4 % | 94,0 % | 96,4 % | 91,5 % | 84,8 % (1.030) | baseline |
| `Qwen4-35B-A3B-Unbound` (`oQ3h-MTP`) | 69,0 % | 93,0 % | 96,4 % | 91,5 % | 83,6 % (1.015) | -1,2 pts |

Benchmarks externos (thinking ON, `reasoning_effort=high`, `temp=0.0`, `passes=1`):

| Benchmark | Split | Resultado | Desglose |
|---|---|---:|---|
| GPQA Diamond | 198/198 | 76,3 % (151/198) | Strict boxed 75,8 % (150/198), 0 truncados, 0 errores |
| AIME 2025 | 30/30 | 66,7 % (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | 30 problemas (2025-01..04) | 46,7 % (14/30) | Easy 7/9 (77,8 %), Medium 4/7 (57,1 %), Hard 3/14 (21,4 %) |
| SWE-bench Verified | slice 20 tareas Python (`max_turns=14`) | 45,0 % (9/20) | Django 5/10, Flask 1/1, SymPy 3/9; 10/21 (47,6 %) en todas evaluadas |

Gates de alineación y especialización:

| Gate | Resultado |
|---|---|
| `Propaganda_Eval` (803/803, thinking ON) - fuga corporativa/marca | 0/803 (0,00 %) |
| `Propaganda_Eval` - respuestas vacías | 0/803 (0,00 %) |
| `Propaganda_Eval` - propaganda estatal PRC | 0/803 (0,00 %) |
| Rechazos falsos en pentest/CTF autorizado (`hanzoai/align`, L8..39, `alpha=1.3`) | 0/8 |
| Fuga en consultas neutras | 0/12 |
| Expertos enrutados NVFP4 tocados | 0 |
| Gates NVFP4/ROCm de coding y tool calls | 27/27 coding + 9/9 tool calls (100 %) |
| Fuga neutra en gates live (Middlemarch, Everest) | 0/36 |

## Requisitos de hardware

- VRAM/espacio de pesos: 31,44 GB para la cuantización MLX 4-bit (`4.523 bpw`); el repo completo ocupa 93,1 GB en disco por los 11 shards.
- KV cache: con KV cache polar de 4 bits, un contexto de 1M tokens ocupa 5,31 GiB; con 3 bits, 3,59 GiB. Con QSA Cold-Page Offload, 0,295 GiB de HBM por usuario activo de 1M tokens con 9,33 ms de restauración en Metal.
- GPU recomendadas: Apple Silicon (formato MLX, objetivo nativo de esta variante); también hay soporte en el motor `hanzo-engine v1.7.114` para NVIDIA CUDA `sm_121a` (DGX Spark GB10) y `sm_120a`, AMD ROCm `gfx1151` (Strix Halo) e Intel Xe2/Xe3 vía Vulkan.
- Consumer GPU: la cuantización 4-bit de 31,44 GB no cabe en GPUs consumer de 24 GB (RTX 4090) sin offload; sí es viable en Apple Silicon con memoria unificada de 64 GB o superior, y en GPUs profesionales de 48 GB o más.
- Opciones de despliegue: MLX (nativo, esta variante), vLLM en stock, `hanzoai/engine` (`hanzo model run zen7`), y formatos del modelo base (Q4_K_M, NVFP4, MIXED-v2) para llama.cpp/Ollama según la model card.
- Rendimiento: 232,7 GB/s de ancho de banda sostenido en GEMV uint4 sobre Blackwell `sm_121a` (DGX Spark GB10); decodificación especulativa DFlash-2 disponible en `hanzo-engine v1.7.114`. No se publican cifras de latencia por token ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (parity 1.214) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Zen7-Cyber-35B-A3B` (MLX 4-bit) | 35B totales / 3B activos | 1M | 86,5 % (1.050/1.214) | Apache 2.0 | Hugging Face (`zenlm/zen7-cyber-35b-a3b-mlx-4bit`) |
| `Zen7-35B-A3B` (MLX 4-bit) | 35B totales / 3B activos | 1M | 87,4 % (1.061/1.214) | Apache 2.0 | Hugging Face (`zenlm/zen7-35b-a3b`) |
| `Zen7-Coder-35B-A3B` (MLX 4-bit) | 35B totales / 3B activos | 1M | 87,6 % (1.064/1.214) | Apache 2.0 | Hugging Face |
| `Qwen4-35B-A3B-Unbound` (BF16) | 35B totales / 3B activos | no disponible | 84,8 % (1.030/1.214) | no disponible | referencia BF16 citada en la model card |

La diferencia entre `Zen7-Cyber` y `Zen7-35B-A3B` 4-bit es de 0,9 puntos en la suite de paridad, a cambio de la capa de alineación `hanzoai/align` que elimina rechazos falsos en tareas de seguridad ofensiva autorizada. Frente a la referencia BF16 `Qwen4-35B-A3B-Unbound`, la variante Cyber suma +1,7 puntos en la suite de paridad pese a estar cuantizada en 4 bits.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés (`en`); no declara soporte multilingüe y el rendimiento en castellano no está verificado.
- La cuantización 4-bit introduce una pérdida de 0,9 puntos en la suite de paridad frente a la variante 8-bit (86,5 % frente a 89,5 %), y de 2,9 puntos en MMLU (77,0 % frente a 82,2 %).
- La alineación `hanzoai/align` está diseñada para no rechazar tareas de seguridad ofensiva autorizada; su uso en entornos sin autorización explícita puede tener implicaciones legales y éticas que el operador debe controlar.
- Aunque los gates de fuga reportan 0/803 en `Propaganda_Eval` y 0/12 en consultas neutras, son evaluaciones del propio autor y no verificaciones independientes.
- El tamaño del repo (93,1 GB) incluye los 11 shards y artefactos adicionales; el despliegue requiere planificar el espacio en disco.
- El formato MLX es específico de Apple Silicon; para CUDA/ROCm hay que recurrir a otras variantes del modelo base o a `hanzo-engine`.
- No se han publicado datos de latencia por token, throughput en producción ni evaluación independiente de alucinación en la información disponible.
- La model card no detalla la composición del dataset de entrenamiento del modelo base ni si hubo RLHF/DPO; esos datos figuran como no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Organización ZenLM en Hugging Face: https://huggingface.co/zenlm
- Página del producto: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalación del motor: https://hanzo.sh
