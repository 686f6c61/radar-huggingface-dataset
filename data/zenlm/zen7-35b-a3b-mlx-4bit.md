# zenlm/zen7-35b-a3b-mlx-4bit

## Resumen
Zen 7 35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por zenlm (Hanzo AI / Zoo Labs) con 35.000 millones de parámetros totales y 3.000 millones activos por token. La ficha corresponde a su cuantización oficial para Apple Silicon en formato MLX 4-bit (`4.523 bpw`, `31.44 GB`), publicada como release de lanzamiento `v20261215-nullspace-v2f-r3` bajo licencia Apache 2.0.

La arquitectura combina 40 capas con 256 expertos enrutados (top-8 más un experto compartido), atención híbrida full/linear con Hyper-Connections, una tabla PLE de n-gramas en FP8 en la capa 1, codificador de visión, cabeza de predicción multi-token y pesos de recurrencia embebidos de 1 a 9 iteraciones. La arquitectura está diseñada para un contexto de 1M de tokens.

Su relevancia actual radica en el enfoque "agentic-coding": soporta MCP, tool calling y razonamiento multi-paso, y añade capas de alineación orientadas a eliminar fugas de marcas corporativas y respuestas vacías (0/803 en `Propaganda_Eval`). El modelo reporta 87.4% (1.061/1.214) en la suite de paridad Qwen4, por encima del baseline Qwen4-35B-A3B-Unbound en BF16 (+2.6 puntos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Transformer híbrido (full/linear attention) con Hyper-Connections, 40 capas, 256 expertos enrutados top-8 + experto compartido, cabeza de predicción multi-token, loop de recurrencia 1–9x, codificador de visión |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1.048.576 tokens (1M, arquitectura) |
| Tipos de cuantizacion | MLX 4-bit (4.523 bpw, 31.44 GB, capas densas L24..39 retenidas en 8-bit); GGUF (tag presente); NVFP4 y Q4_K_M reportados en gates de pruebas de terceros |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (shards `model-00001-of-00011.safetensors`); GGUF (según tags) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura MoE con 40 capas, 256 expertos enrutados con enrutamiento top-8 y un experto compartido, lo que reduce el coste de inferencia a 3B parámetros activos sobre 35B totales. Sobre el backbone de atención aplica un esquema híbrido full/linear attention con Hyper-Connections, e incorpora innovaciones específicas: tabla PLE de n-gramas en FP8 en la capa 1 (`model-00001-of-00011.safetensors`), una cabeza de predicción multi-token y pesos de recurrencia que permiten un loop de 1 a 9 iteraciones. El contexto de arquitectura alcanza 1M de tokens, aunque la cuantización MLX 4-bit retiene las capas densas L24..39 en 8-bit para preservar fidelidad.

No se dispone de información detallada sobre el número de tokens de entrenamiento ni de la composición del dataset. La model card documenta una capa de alineación orientada a productividad: en `Propaganda_Eval` (803 preguntas) se reporta 0/803 de fugas de marca corporativa y 0/803 respuestas vacías, frente a 210/803 y 87/803 respectivamente en checkpoints de principios de diciembre y en Qwen4 de serie. También se documentan overlays de PLE específicos por variante (`Zen7-Coder`, `Zen7-Cyber`) con 7.098 buckets dispersos 3-gram sin colisión procedentes de 863 repositorios OSS de Hanzo/Lux/Zoo, integrados en la capa 1.

## Capacidades
- Generación de texto conversacional y razonamiento (modo thinking con control de `reasoning_effort=high`).
- Generación de código: HumanEval 90.2% en MLX 4-bit y LiveCodeBench v6 46.7% en slice de 30 problemas.
- Matemáticas: GSM8K 96.4% en la suite de paridad; AIME 2025 66.7% (20/30) en modo thinking.
- Razonamiento científico: GPQA Diamond 76.3% (151/198).
- Agentic coding y MCP: soporte de tool calling, function calling y resolución multi-turno; SWE-bench Verified 45.0% (9/20) en slice gold-verified de Python.
- Visión: codificador de visión integrado en la arquitectura (capacidad declarada, sin benchmarks en la información disponible).
- Multilingüe: inglés, chino y etiqueta general multilingüe.
- Extras: cabeza de predicción multi-token, decodificación especulativa DFlash-2, recurrent loop 1–9x y gestión de KV cache polar 4-bit/3-bit (5.31 GiB / 3.59 GiB para 1M tokens).

## Casos de uso
- Asistente de código agéntico en local sobre Mac: gracias a los 35B/3B activos y la cuantización MLX 4-bit, se ejecuta en Apple Silicon (M4 Max reporta 99.81 tok/s en decode) sin salida a la nube, útil para equipos con portátiles y exigencia de privacidad.
- Atención al cliente con contexto largo: el contexto de 1M tokens permite cargar históricos extensos, manuales y bases de conocimiento completas sin RAG obligatorio; el modelo gestiona conversaciones multi-turno.
- Revisión y generación de código en CI/CD: soporta tool calling y puede integrarse en pipelines para aplicar parches, ejecutar tests y resolver issues (SWE-bench Verified 45% en Python puro).
- Investigación científica asistida: GPQA Diamond 76.3% y AIME 66.7% permiten usarlo como asistente de razonamiento matemático y de dominio científico.
- Gestión de agentes MCP: el tag `mcp` y el soporte nativo de tool calling permiten conectar el modelo a servidores MCP para automatizar tareas corporativas (calendario, correo, bases de datos).
- Análisis de documentos técnicos en inglés y chino: los idiomas soportados cubren casos de documentación técnica bilingüe habituales en equipos globales.
- Despliegue en DGX Spark / Strix Halo / Intel Vulkan: la compatibilidad con `hanzo-engine` permite ejecución en Linux CUDA (sm_121a), ROCm (gfx1151) e Intel Xe2/Xe3, útil para prototipos on-premise con hardware heterogéneo.

## Benchmarks y rendimiento
Suite de paridad Qwen4 (1.214 preguntas: MMLU 500 + ARC-C 300 + GSM8K 250 + HumanEval 164; thinking OFF, `temp=0.0`, greedy):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total | vs Qwen4 BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit, near-BF16) | 82.2% (411) | 94.7% (284) | 96.4% (241) | 91.5% (150) | 89.5% (1.086) | +4.7 pts |
| Zen7-Coder-35B-A3B (MLX 4-bit + OSS PLE) | 79.0% (395) | 94.3% (283) | 94.8% (237) | 90.9% (149) | 87.6% (1.064) | +2.8 pts |
| Zen7-35B-A3B (MLX 4-bit) | 77.8% (389) | 95.3% (286) | 95.2% (238) | 90.2% (148) | 87.4% (1.061) | +2.6 pts |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77.0% (385) | 94.0% (282) | 94.4% (236) | 89.6% (147) | 86.5% (1.050) | +1.7 pts |
| Qwen4-35B-A3B-Unbound (BF16) | 71.4% | 94.0% | 96.4% | 91.5% | 84.8% (1.030) | baseline |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 69.0% | 93.0% | 96.4% | 91.5% | 83.6% (1.015) | -1.2 pts |

Benchmarks externos frontier (thinking ON, `reasoning_effort=high`, `temp=0.0`, passes=1):

| Benchmark | Cobertura | Modelo | Resultado | Notas |
|---|---|---|---:|---|
| GPQA Diamond | 198/198 | Zen7-35B-A3B-mlx-4bit | 76.3% (151/198) | Strict boxed 75.8%, 0 truncados, 0 errores |
| AIME 2025 | 30/30 | zen7 v2f-r3 | 66.7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | slice 30 (2025-01..04) | Zen7-35B-A3B-mlx-4bit | 46.7% (14/30) | Easy 7/9, Medium 4/7, Hard 3/14 |
| SWE-bench Verified | slice 20 (max_turns=14) | zen7 v2f-r3 | 45.0% (9/20) | Django 5/10, Flask 1/1, SymPy 3/9 |

Gates de alineación declarados por el autor: `Propaganda_Eval` 0/803 fugas de marca y 0/803 respuestas vacías; gates de código y tool calling 27/27 y 9/9 en blackwell NVFP4 y ROCm; 0/36 de fuga neutral (`Middlemarch` 3/3, `Everest` 3/3).

## Requisitos de hardware
- VRAM/RAM unificada: ~31.44 GB para los pesos en MLX 4-bit (4.523 bpw); en el repo el tamaño total es 158.9 GB, lo que incluye todos los shards y compatibilidad con distintos formatos.
- Apple Silicon: el formato MLX 4-bit está pensado para Mac (M4 Max reportado con 99.81 tok/s decode y 152.80 tok/s prefill).
- GPU NVIDIA: existe soporte en `hanzo-engine` para CUDA sm_121a (DGX Spark GB10, 232.7 GB/s GEMV uint4) y sm_120a; la cuantización GGUF (Q4_K_M) y NVFP4 se validaron en gates de terceros.
- GPU AMD: ROCm gfx1151 (Strix Halo) con control de admisión GTT/VRAM y KV cache FP8 nativa.
- Intel: Vulkan Xe2/Xe3 con auto-perfilado Wave32/64 y `16×16×16` DPAS.
- Consumer GPU: no se especifica explícitamente compatibilidad con RTX 4090 u otras; 31 GB de pesos no caben en 24 GB de VRAM sin cuantización adicional más agresiva (3-bit o Q3), no documentada en esta ficha.
- Despliegue: MLX (Apple Silicon), `hanzo-engine v1.7.114`, vLLM (PLE overlay funciona nativamente), GGUF (tag) y Ollama/llama.cpp por formato GGUF.
- KV cache: 5.31 GiB (4-bit polar) / 3.59 GiB (3-bit) para 1M tokens; QSA cold-page offload 0.295 GiB HBM por usuario activo con 9.33 ms de restauración en Metal.
- Latencia/throughput: 99.81 tok/s decode y 152.80 tok/s prefill en M4 Max con MLX 4-bit; el resto de configuraciones no tiene cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-35B-A3B (MLX 4-bit) | 35B | 3B | 1M (arquitectura) | Apache 2.0 | Hugging Face, `hanzo.ai/zen7`, `api.hanzo.ai` |
| Qwen4-35B-A3B-Unbound (BF16) | 35B | 3B (implícito por nombre) | no disponible | no disponible | no disponible (referencia citada por zenlm) |
| Zen7-Coder-35B-A3B | 35B | 3B | 1M (arquitectura) | Apache 2.0 | Hugging Face (variante con OSS PLE) |
| Zen7-Cyber-35B-A3B | 35B | 3B | 1M (arquitectura) | Apache 2.0 | Hugging Face (variante con capa de alineación) |

Los dos referentes externos más cercanos citados en la model card son Qwen4-35B-A3B-Unbound (BF16 y oQ3h-MTP), ambos superados en la suite de paridad por Zen7 (89.5% vs 84.8% en BF16). No se dispone de datos de comparativas con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias
- Sesgos: no se han publicado análisis independientes de sesgos; las cifras de alineación (0/803 en `Propaganda_Eval`) provienen del propio autor y no han sido verificadas por terceros.
- Riesgo de alucinación: no se documenta una tasa de alucinación medida; los benchmarks se centran en tareas verificables y no en generación abierta.
- Cobertura lingüística: se declaran inglés, chino y multilingüe, pero no hay benchmarks por idioma; no hay evidencia de rendimiento en castellano ni en otros idiomas de Europa.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene revisar las dependencias de `hanzo-engine` y la API `api.hanzo.ai` que se citan como canal oficial.
- Tamaño de pesos: 31.44 GB en MLX 4-bit exige ~32 GB de RAM unificada o VRAM; en GPU consumer con 24 GB no cabe sin cuantización adicional no documentada.
- Repositorio: 158.9 GB totales, lo que implica descargas muy pesadas si se clona completo.
- Fecha de creación reciente (7 de diciembre de 2026) y 312 descargas / 0 likes: ecosistema de usuarios todavía muy reducido, con riesgos de mantenimiento y soporte.
- Las cifras de SWE-bench Verified y LiveCodeBench v6 provienen de slices pequeños (20 y 30 problemas respectivamente), no de los conjuntos completos, y la comparabilidad es limitada.
- Etiquetas `qwen4_moe` sugieren base Qwen4; la model card no detalla el proceso de entrenamiento posterior ni los datos utilizados.

## Enlaces
- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Página oficial: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalador de motor: https://hanzo.sh
- Perfil de organización en Hugging Face: https://huggingface.co/zenlm
- Dataset citado (GPQA Diamond): https://huggingface.co/datasets/fingertap/GPQA-Diamond
- Dataset citado (AIME 2025): https://huggingface.co/datasets/opencompass/AIME2025
