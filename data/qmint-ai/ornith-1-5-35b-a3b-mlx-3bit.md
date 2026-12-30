# qmint-ai/Ornith-1.5-35B-A3B-MLX-3bit

## Resumen

Ornith-1.5-35B-A3B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Ornith-1.5-35B-A3B, publicada por qmint-ai el 27 de diciembre de 2026. El modelo base es un transformer híbrido de tipo MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, diseñado para generación de texto y conversación. Esta versión comprimida ocupa 14,37 GiB en disco y está pensada para ejecutarse en Macs con Apple Silicon y 24 GB o más de memoria unificada dentro de los límites de Metal por defecto de macOS.

La relevancia de esta versión radica en su estrategia de cuantización mixta: mantiene las proyecciones siempre activas (Gated DeltaNet, atención, shared expert y router) en 8 bits, `embed_tokens` y `lm_head` en 6 bits y comprime únicamente los 256 expertos enrutados del MoE a 3 bits con grupo de 128. Según el autor, esto produce un peso un 18,8 % menor que la versión oficial MLX-4bit (18,17 GiB) y una KLD de Wiki inferior (0,1221 frente a 0,1503), con velocidades medidas de 74,3 t/s en mlx-lm y 87,1 t/s en oMLX sobre un M5 Pro de 24 GB. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (30 capas Gated DeltaNet + 10 capas de atención GQA, 256 expertos) |
| Parámetros totales | 35B (etiqueta del modelo) |
| Parámetros activos | 3B (etiqueta A3B) |
| Longitud de contexto | 32.768 tokens (verificado con NIAH 5/5 a 32K) |
| Tipos de cuantización | MLX: 8 bits (spine activo, g=64), 6 bits (`embed_tokens`, `lm_head`, g=64), 3 bits (expertos enrutados, g=128, afín); formatos GGUF alternativos del mismo autor: QM-IQ2_XXS y QM-IQ2_S |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (4 shards, 15.434.652.984 bytes en total, 14,37 GiB) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B tiene 40 capas: 30 emplean Gated DeltaNet (una aproximación lineal al mecanismo de atención con estado recurrente) y 10 usan atención GQA clásica, combinadas con una MoE de 256 expertos. Esta mezcla híbrida reduce el coste cuadrático de atención en secuencias largas mientras conserva atención completa en una fracción de las capas.

La versión MLX-3bit ha sido calibrada con un único GPU (RTX 5090) sobre logits para ajustar la cuantización de los expertos. El autor especifica 390 proyecciones en el "spine activo" cuantizadas a 8 bits (150 de Gated DeltaNet, 40 de atención, 160 de shared expert y 40 del router) y 120 proyecciones de expertos enrutados a 3 bits. No consta información sobre tokens de entrenamiento, composición del dataset ni técnicas de RLHF o DPO, ya que se trata de una cuantización de un modelo base preexistente.

## Capacidades

- Generación de texto, conversación multi-turno y razonamiento, con modo de pensamiento activado por defecto (etiquetas think).
- Generación de código: la model card muestra un ejemplo de implementación de un ring buffer sin locks con pruebas unitarias.
- Tool calling / function calling: verificado con 99/100 en la prueba del autor.
- Razonamiento de múltiples pasos y uso en agentes dentro de CLI como OpenCode y Claude Code (compatibilidad con `/v1/messages` de Anthropic vía oMLX).
- Capacidad de recuperación en contexto largo: NIAH 5/5 a 32.768 tokens.
- Multilingüismo: no disponible, no se declaran idiomas soportados.
- Compatible con OpenAI API (`mlx_lm.server`) y Anthropic Messages API (`oMLX`).

## Casos de uso

- **Asistente de programación en local con Mac**: ejecutable en un Mac de 24 GB con LM Studio, mlx-lm u OpenCode; encaja en el límite de 17,76 GiB de Metal sin recurrir a swap agresivo.
- **Servidor de inferencia local compatible con OpenAI y Anthropic**: `mlx_lm.server` o `omlx serve` exponen los endpoints que usan herramientas como OpenCode o Claude Code, sin enviar datos a terceros.
- **Procesamiento de documentos largos de hasta 32K tokens**: la ventana de 32.768 tokens y el NIAH verificado permiten tareas de resumen y extracción de información sobre contratos, informes o codebases medianas.
- **Automatización de tool calling en pipelines internos**: 99/100 en tool call permiten enrutar llamadas a herramientas o APIs desde un agente local sin depender de un servicio cloud.
- **Análisis de código en modo agentic en estaciones de trabajo con Apple Silicon**: integración verificada con OpenCode v2.6.7 usando `mlx_lm.server` como backend compatible con OpenAI.
- **Prototipado y evaluación comparativa en investigación**: la cuantización mixta (spine 8-bit, expertos 3-bit) ofrece un punto de estudio para medir el impacto de comprimir solo los expertos enrutados.
- **Despliegue en entornos con GPU de 16-24 GB fuera de Apple Silicon**: aunque el formato MLX es de Apple Silicon, el mismo autor publica GGUF IQ2_XXS (9,54 GiB) e IQ2_S (12,53 GiB) ejecutables con llama.cpp.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (verificados en Apple M5 Pro, 24 GB):

| Métrica | QM-MLX-3bit | MLX-4bit oficial (ornith-ai) |
|---|---|---|
| Peso en disco | 14,37 GiB | 18,17 GiB |
| Pico Metal | 15,34-15,68 GiB | Supera el tope de 17,76 GiB en 24 GB |
| Velocidad `mlx-lm` | 74,3 t/s | no disponible |
| Velocidad `oMLX` | 87,1 t/s | no disponible |
| Velocidad Anthropic `/v1/messages` | 86,6 t/s | no disponible |
| Wiki KLD frente a Q8_0 | 0,1221 (-18,8 %) | 0,1503 |
| 3-Bench (sobre 740) | 533/740 (72,0 %) | no disponible |
| Tool-Call | 99/100 | no disponible |
| 32K NIAH | 5/5 | no disponible |
| Prefill en 4K needle | 1.809,6 t/s | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada recomendada**: 24 GB en Mac con Apple Silicon (pico medido 15,34-15,68 GiB con mlx-lm, 14,74 GiB cargados en Metal con oMLX).
- **Compatible con Mac de 24 GB o más a los límites por defecto de Metal (17,76 GiB)**: requiere fijar `--memory-guard-gb 17` en Macs de 24 GB con aplicaciones de escritorio abiertas.
- **Alternativa para Mac de 16 GB o GPUs de 12-16 GB**: GGUF QM-IQ2_XXS (9,54 GiB, 36,3 t/s, 9,77 GiB Metal a 32K en M4 16 GB) o QM-IQ2_S (12,53 GiB).
- **GPU consumer**: no aplicable a MLX (solo Apple Silicon); para GPUs NVIDIA consumer se recomienda recurrir a los GGUF con llama.cpp.
- **Opciones de despliegue**: `mlx-lm >= 0.31.0`, oMLX >= 0.8.10, LM Studio, llama.cpp (con GGUF), servidor OpenAI-compatible (`mlx_lm.server`) y Anthropic `/v1/messages` (oMLX).
- **Latencia y throughput**: 74,3 t/s en mlx-lm y 87,1 t/s en oMLX sobre M5 Pro 24 GB; 1.809,6 t/s de prefill y 75,0 t/s de decode en 4K needle.
- **Espacio en SSD**: mantener al menos 15 GiB libres para el swap de carga en frío.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| QM-MLX-3bit (este) | 35B totales / 3B activos | 32K | 3-bit pesos + 8-bit spine | MIT | Apple Silicon (MLX) |
| Ornith-1.5-35B-A3B MLX-4bit oficial | 35B / 3B | 32K (no especificado) | 4-bit | MIT | Apple Silicon |
| Ornith-1.5-35B-A3B GGUF QM-IQ2_XXS | 35B / 3B | 32K | IQ2_XXS (~9,54 GiB) | MIT | llama.cpp (multi-GPU/CPU) |
| Ornith-1.5-35B-A3B GGUF QM-IQ2_S | 35B / 3B | 32K | IQ2_S (~12,53 GiB) | MIT | llama.cpp (multi-GPU/CPU) |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks de la model card proceden del propio autor y de una sola máquina (M5 Pro 24 GB); no hay verificación independiente.
- La cuantización a 3 bits de los expertos enrutados puede degradar la calidad en tareas sensibles; la KLD de 0,1221 es superior a una cuantización sin pérdida y conviene validar en el caso de uso concreto.
- No se declaran idiomas soportados; no se puede asumir cobertura multilingüe.
- Formato MLX: no ejecutable en GPUs NVIDIA o AMD sin recurrir al GGUF alternativo del mismo autor.
- Riesgo de alucinación estándar en modelos de 35B con MoE; no consta evaluación de sesgos ni de seguridad en la información disponible.
- Requiere macOS 15 o superior y `mlx-lm >= 0.31.0`; versiones anteriores no cargarán correctamente.
- Licencia MIT: permite uso comercial sin restricciones, siempre que se mantenga la atribución de copyright.
- En Macs de 24 GB con aplicaciones de escritorio abiertas, oMLX puede rechazar la carga con HTTP 507 si no se fija `--memory-guard-gb 17`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qmint-ai/Ornith-1.5-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Cuantización MLX-4bit oficial: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-MLX-4bit
- GGUF del mismo autor: https://huggingface.co/qmint-ai/Ornith-1.5-35B-A3B-GGUF
- oMLX (repositorio): https://github.com/jundot/omlx
