# zenlm/zen7-35b-a3b-mlx-2bit

## Resumen

Zen 7 35B-A3B MLX 2-bit Mixed es una cuantización mixta de 2 bits (3,363 bits por peso, 23,38 GB) del modelo Zen 7 35B-A3B, desarrollado por zenlm (Hanzo AI / Zoo Labs) y distribuida en formato MLX para Apple Silicon. El modelo base es un Mixture-of-Experts de 35.000 millones de parámetros totales con 3.000 millones activos, 40 capas, 256 expertos enrutados con top-8 más un experto compartido, atención híbrida full/linear con Hyper-Connections, tabla PLE n-gram en FP8 y arquitectura de contexto de 1 millón de tokens.

La relevancia de esta versión concreta es su huella de memoria: 23,38 GB en disco, con expertos `switch_mlp` a 2 bits, capas densas de alineación L24–L39 a 8 bits y atención/shared a 4 bits. Está orientada a inferencia local en equipos Apple Silicon, con etiquetas que apuntan a *agentic-coding*, MCP y tool calling. El autor advierte en la propia model card de que esta versión ha sido superada por `zenlm/zen7-35b-a3b-mlx-2bit-r1`, que reasigna bits (tablas n-gram a 3 bits y tercer bit para los expertos de las capas 15–39) y obtiene mejores puntuaciones con 0,04 GiB menos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas, 256 expertos enrutados top-8 + experto compartido), atención híbrida full/linear con Hyper-Connections, tabla PLE n-gram en FP8 en capa 1, encoder de visión, cabeza de predicción multi-token y pesos de bucle de recurrencia 1–9x |
| Parametros totales | 35B (según model card; recuento sin verificar por el repositorio) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (arquitectura de 1M) |
| Tipos de cuantizacion | MLX mixed 2-bit (3,363 bpw): expertos `switch_mlp` a 2 bits, capas densas L24–L39 a 8 bits, atención y shared a 4 bits; etiquetas adicionales de GGUF |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 48,4 GB de tamaño de repositorio; etiqueta GGUF en el modelo |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B totales y 3B activos con 40 capas y 256 expertos enrutados mediante top-8 más un experto compartido. Combina capas de atención full y linear, incorpora Hyper-Connections, una tabla PLE n-gram en FP8 en la capa 1, un encoder de visión, una cabeza de predicción multi-token y pesos de bucle de recurrencia de 1 a 9 pasos. La arquitectura está diseñada para 1M de tokens de contexto.

La model card menciona variantes especializadas: `Zen7-Coder` y `Zen7-Cyber`, que añaden un overlay PLE con 7.098 buckets dispersos de 3-gramas sin colisión extraídos de 863 repositorios OSS de Hanzo/Lux/Zoo, integrados directamente en la tabla PLE FP8 de la capa 1. `Zen7-Cyber` aplica además `hanzoai/align` en las capas L8–L39 con alpha 1.3. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El release se identifica como `v20261215-nullspace-v2f-r3` con `hanzo-engine v1.7.114`.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking y `reasoning_effort=high` (evaluado en GPQA Diamond, AIME 2025 y LiveCodeBench v6).
- Generación de código y resolución de tareas de repositorio (evaluado en HumanEval y SWE-bench Verified).
- Soporte de tool calling / function calling y MCP, según las etiquetas del modelo y los tests de tool calls reportados (9/9).
- Capacidades de agente y razonamiento multi-paso (etiqueta *agentic-coding*, evaluación de SWE-bench con `max_turns=14`).
- Visión, mediante encoder de visión incluido en la arquitectura.
- Multilingüe con foco en inglés y chino.
- Decodificación con cabeza de predicción multi-token y bucle de recurrencia configurable de 1 a 9 pasos.
- Ajuste de alineación con gates anti-bleed y anti-propaganda reportados por el autor (0/803 en `Propaganda_Eval`).

## Casos de uso

- Asistente de código en local sobre Apple Silicon: con 23,38 GB de pesos y 3B parámetros activos, el modelo cabe en equipos con memoria unificada amplia y permite autocompletado, refactorización y explicación de código sin salir del portátil o del Mac Studio.
- Agente de resolución de incidencias sobre repositorios: el soporte de tool calling y MCP, junto a un contexto de 1M tokens, permite cargar ficheros completos y ejecutar bucles multi-paso de edición y verificación; el autor reporta 45,0% en un slice de 20 casos de SWE-bench Verified.
- Atención al cliente multi-turno: la ventana de 1M tokens permite mantener historiales largos y documentación de producto en el mismo contexto sin truncar.
- Análisis de documentos extensos y bases de código completas: útil para resúmenes, búsqueda semántica y preguntas sobre corpus que superan con creces los 128K tokens habituales.
- Tareas de razonamiento matemático y científico: el modelo reporta 66,7% en AIME 2025 y 76,3% en GPQA Diamond en modo thinking, adecuado para asistencia en investigación y verificación de cálculos.
- Automatización de tareas de seguridad ofensiva autorizada: la variante `Zen7-Cyber` reporta 0/8 falsos rechazos en tareas de pentest y CTF, lo que la hace apta para entornos de evaluación controlados.
- Prototipado de pipelines de agentes con visión: el encoder de visión permite incorporar capturas de pantalla o diagramas en flujos de automatización.
- Despliegue en equipos con memoria limitada: la cuantización mixta de 2 bits y el KV cache polar de 4/3 bits (5,31 GiB / 3,59 GiB para 1M tokens según el autor) reducen el coste de memoria frente a versiones BF16.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (thinking OFF, `temp=0.0`), según la model card del autor:

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit, near-BF16) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE OSS) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16 referencia) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP referencia) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% |

Benchmarks externos (thinking ON, `reasoning_effort=high`, `temp=0.0`, `passes=1`):

| Benchmark | Cobertura | Modelo evaluado | Resultado | Desglose |
|---|---|---|---:|---|
| GPQA Diamond | 198/198 | Zen7-35B-A3B-mlx-4bit | 76,3% (151/198) | Strict boxed 75,8% (150/198) |
| AIME 2025 | 30/30 | zen7 (v2f-r3) | 66,7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | slice de 30 problemas (2025-01..04) | Zen7-35B-A3B-mlx-4bit | 46,7% (14/30) | Easy 7/9, Medium 4/7, Hard 3/14 |
| SWE-bench Verified | slice de 20 casos Python | zen7 (v2f-r3) | 45,0% (9/20) | Django 5/10, Flask 1/1, SymPy 3/9 |

Nota: los benchmarks externos se reportan sobre versiones mlx-4bit o `zen7` genérico, no específicamente sobre esta cuantización MLX 2-bit. No se han publicado en la información disponible resultados de benchmarks de la cuantización 2-bit concreta.

## Requisitos de hardware

- Peso en disco: 23,38 GB según la model card (el repositorio ocupa 48,4 GB, probablemente por incluir múltiples ficheros o variantes).
- VRAM/memoria unificada estimada para inferencia: al menos ~24 GB solo para pesos; con KV cache polar de 4 bits (5,31 GiB para 1M tokens) o 3 bits (3,59 GiB), el total para contexto máximo ronda los 27–29 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (formato MLX). El autor menciona despliegue en Linux CUDA `sm_121a` (DGX Spark GB10) y `sm_120a`, Linux ROCm `gfx1151` (Strix Halo) y Vulkan/Intel Xe2 y Xe3 mediante `hanzo-engine v1.7.114`.
- Cabe en GPU de consumo: sí en Apple Silicon de gama alta (Mac Studio, MacBook Pro con 32/64/96 GB); en NVIDIA de consumo (RTX 4090 de 24 GB) queda muy justo y requeriría cuantizaciones GGUF adicionales.
- Opciones de despliegue: `hanzo-engine` (`curl -fsSL https://hanzo.sh | sh` y `hanzo model run zen7`), MLX en macOS, vLLM (el overlay PLE funciona en vLLM estándar según el autor), GGUF mediante llama.cpp/Ollama (etiqueta GGUF presente).
- Rendimiento reportado: 232,7 GB/s de ancho de banda sostenido en GEMV uint4 sobre DGX Spark GB10; 9,33 ms de restauración de página fría en Metal; offload de páginas frías QSA con 0,295 GiB de HBM por usuario activo a 1M tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite 1.214) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-35B-A3B MLX 2-bit (este) | 35B totales / 3B activos | 1M | No disponible para 2-bit; 8-bit: 89,5% | Apache 2.0 | Hugging Face (mlx, gguf) |
| Zen7-35B-A3B MLX 4-bit | 35B / 3B | 1M | 87,4% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound BF16 | 35B / 3B | no disponible | 84,8% | no disponible | Referencia del autor |
| Zen7-35B-A3B MLX 2-bit-r1 | 35B / 3B | 1M | Superior a este según el autor (sin cifras en la información disponible) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La model card advierte explícitamente de que esta versión está superada por `zenlm/zen7-35b-a3b-mlx-2bit-r1`, más pequeña (0,04 GiB menos) y con mejores puntuaciones; se recomienda usar la r1.
- El recuento de parámetros no está verificado por el repositorio; el tamaño de pesos y la VRAM no deben inferirse del campo de parámetros.
- La cuantización de 2 bits en los expertos puede degradar la calidad frente a las versiones 4-bit y 8-bit; los benchmarks publicados corresponden a 4-bit, 8-bit o `zen7` genérico, no a esta cuantización.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks reportados son del propio autor y no han sido verificados de forma independiente.
- El modelo está orientado a Apple Silicon (MLX); el despliegue en otras plataformas depende de `hanzo-engine` o de conversiones a GGUF.
- Cobertura lingüística declarada limitada a inglés, chino y multilingüe genérico; no hay evaluación por idioma.
- Licencia Apache 2.0 permite uso comercial, pero las variantes `Zen7-Coder` y `Zen7-Cyber` incorporan overlays PLE de repositorios OSS de terceros cuyas licencias no se detallan.
- Los gates de alineación (0/803 en `Propaganda_Eval`, 0/8 falsos rechazos en tareas de ciberseguridad) son mediciones del autor y no constituyen garantía en producción.
- El contexto de 1M tokens requiere KV cache polar y offload de páginas frías para ser viable en memoria; sin esas técnicas el consumo de memoria crece de forma significativa.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Versión recomendada r1: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit-r1
- Organización en Hugging Face: https://huggingface.co/zenlm
- Página del modelo: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalador de hanzo-engine: https://hanzo.sh
