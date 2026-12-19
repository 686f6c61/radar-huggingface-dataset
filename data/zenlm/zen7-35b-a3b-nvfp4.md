# zenlm/zen7-35b-a3b-nvfp4

## Resumen

Zen 7 35B-A3B NVFP4 es una cuantización W4A4 en formato NVFP4 (vía NVIDIA ModelOpt) del modelo base `zenlm/zen7-35b-a3b`, desarrollado por zenlm (Hanzo AI / Zoo Labs). Se trata de un Mixture-of-Experts multimodal con 35.000 millones de parámetros totales y 3.000 millones activos por token, pensado para ejecutarse en GPU Blackwell (RTX PRO 6000, RTX 5090 y DGX Spark GB10) con un peso total de 46,93 GB repartido en 11 shards.

El modelo combina atención híbrida (full y linear), Hyper-Connections, 256 expertos enrutados con top-8 más un experto compartido, encoder de visión, cabeza de predicción multi-token y pesos de recurrencia embebidos de 1 a 9 iteraciones. Su arquitectura soporta hasta 1 millón de tokens de contexto. La cuantización NVFP4 mantiene en mayor precisión la atención, el experto compartido, la atención linear, la visión, el MTP y los pesos de bucle, dejando solo los expertos enrutados en W4A4.

Es relevante porque demuestra inferencia FP4 nativa en hardware Blackwell con licencia Apache 2.0, orientada a cargas de codificación agéntica, tool calling y flujos MCP, con resultados publicados en benchmarks de razonamiento, código y matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) híbrida: 40 capas, 256 expertos enrutados con top-8 + experto compartido, atención full/linear con Hyper-Connections, encoder de visión, cabeza MTP, pesos de recurrencia 1-9x |
| Parametros totales | 35B (aproximado, según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (aproximado, según nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens (arquitectura de 1M) |
| Tipos de cuantizacion | NVFP4 W4A4 (ModelOpt); el modelo base admite otras cuantizaciones (MLX 4-bit/8-bit, Q4_K_M, MIXED-v2) |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,93 GB); librería transformers |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas y 256 expertos enrutados con enrutamiento top-8 más un experto compartido, lo que da 3B parámetros activos sobre 35B totales. Incorpora atención híbrida (capas de atención completa combinadas con atención linear), Hyper-Connections, una tabla PLE (n-gram) en FP8 en la capa 1, encoder de visión para entrada image-text-to-text, cabeza de predicción multi-token (MTP) y pesos de bucle de recurrencia embebidos de 1 a 9 iteraciones. La arquitectura está diseñada para 1M tokens de contexto.

Esta versión NVFP4 aplica cuantización W4A4 con NVIDIA ModelOpt sobre los expertos enrutados, manteniendo en mayor precisión el resto de componentes (atención, experto compartido, atención linear, visión, MTP y bucle). La tabla PLE en FP8 se pagina bajo demanda desde la RAM del host (0 GiB de VRAM en GPU). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto multimodal (image-text-to-text) con encoder de visión.
- Razonamiento con modo "thinking" (etiquetas think) y `reasoning_effort=high`.
- Codificación agéntica y tool calling / function calling, con soporte explícito de MCP.
- Razonamiento multi-paso y flujos de agentes.
- Capacidades multilingües (inglés, chino y otros).
- Decodificación con predicción multi-token (MTP).
- Recurrencia configurable de 1 a 9 iteraciones mediante pesos de bucle embebidos.
- Contexto de hasta 1M tokens.

## Casos de uso

- Codificación agéntica en pipelines de CI/CD: con soporte de tool calling, MCP y 45% en SWE-bench Verified (slice de 20 problemas Python), puede integrarse en flujos de resolución automática de issues y generación de parches.
- Asistente de programación en IDE: sus 3B parámetros activos permiten latencia baja en GPU Blackwell y su ventana de 1M tokens facilita trabajar sobre repositorios completos.
- Atención al cliente multi-turno: la ventana de 1M tokens y el modo de razonamiento permiten mantener conversaciones largas con historial extenso.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas y documentos escaneados.
- Evaluación de matemáticas y razonamiento: con 96,4% en GSM8K y 66,7% en AIME 2025, es adecuado para tutoría y verificación de problemas.
- Despliegue en estaciones de trabajo Blackwell: al estar cuantizado en NVFP4 para sm_120a/sm_121a, encaja en RTX PRO 6000, RTX 5090 y DGX Spark GB10 para inferencia local de agentes.
- Investigación en seguridad ofensiva autorizada: la variante Zen7-Cyber reporta 0/8 falsos rechazos en tareas de pentest y CTF.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (thinking OFF, temp=0.0):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Benchmarks externos (thinking ON, reasoning_effort=high, temp=0.0):

| Benchmark | Cobertura | Modelo | Resultado |
|---|---|---|---:|
| GPQA Diamond | 198/198 | Zen7-35B-A3B-mlx-4bit | 76,3% (151/198) |
| AIME 2025 | 30/30 | zen7 (v2f-r3) | 66,7% (20/30) |
| LiveCodeBench v6 | slice de 30 | Zen7-35B-A3B-mlx-4bit | 46,7% (14/30) |
| SWE-bench Verified | slice de 20 | zen7 (v2f-r3) | 45,0% (9/20) |

Nota: los benchmarks publicados corresponden a variantes MLX 4-bit/8-bit y al checkpoint v2f-r3, no específicamente a la versión NVFP4. No se han publicado resultados de benchmarks específicos de la cuantización NVFP4 en la información disponible.

## Requisitos de hardware

- Peso total de la cuantización NVFP4: 46,93 GB en 11 shards; requiere GPU Blackwell con soporte FP4 (sm_120a o sm_121a).
- GPUs objetivo: RTX PRO 6000, RTX 5090 (sm_120a) y DGX Spark GB10 (sm_121a).
- La tabla PLE en FP8 se pagina desde RAM del host (0 GiB de VRAM en GPU).
- KV cache con cuantización Polar 4-bit: 5,31 GiB para 1M tokens; 3-bit: 3,59 GiB.
- QSA Cold-Page Offload: 0,295 GiB de HBM por usuario activo de 1M tokens, con 9,33 ms de restauración en Metal.
- Ancho de banda sostenido en DGX Spark GB10 con GEMV uint4: 232,7 GB/s.
- Despliegue: `hanzo-engine v1.7.114` (instalación con `curl -fsSL https://hanzo.sh | sh`), compatible con vLLM y `hanzoai/engine`; también existen variantes MLX (macOS Apple Silicon), ROCm (gfx1151 Strix Halo) y Vulkan/Intel Xe2/Xe3.
- No se dispone de datos de latencia o throughput por token en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Total 1.214) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Zen7-35B-A3B NVFP4 | 35B total / 3B activos | 1M | 89,5% (variante 8-bit) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound | 35B total / 3B activos | no disponible | 84,8% (BF16) | no disponible | referencia |
| Zen7-Coder-35B-A3B | 35B total / 3B activos | 1M | 87,6% | Apache 2.0 | Hugging Face |
| Zen7-Cyber-35B-A3B | 35B total / 3B activos | 1M | 86,5% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks publicados corresponden a variantes MLX 4-bit/8-bit y al checkpoint v2f-r3; no hay resultados específicos verificados para la cuantización NVFP4.
- La cuantización W4A4 en expertos enrutados puede introducir degradación de precisión frente a BF16, no cuantificada en la información disponible.
- El recuento de parámetros (35B/3B) no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo está orientado a hardware Blackwell; en GPUs sin soporte FP4 requerirá otras variantes (MLX, ROCm, Vulkan) o cuantizaciones alternativas.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo reporta 0% de respuestas vacías y 0% de bleed corporativo en Propaganda_Eval (803/803), pero estos datos provienen del autor.
- Idiomas principales inglés y chino; el rendimiento en otros idiomas no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de las dependencias (hanzo-engine, ModelOpt) antes de producción.
- El modelo base es `zenlm/zen7-35b-a3b`; la versión NVFP4 hereda sus limitaciones.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Página del modelo: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalación del motor: https://hanzo.sh
