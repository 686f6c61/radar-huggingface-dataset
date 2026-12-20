# PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF

## Resumen

Qwen4-35B-A3B-Vector12G-262K-GGUF es una cuantizacion GGUF de Qwen/Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen y cuantizado por Unsloth con su metodo Dynamic (`UD-IQ3_XXS`). La variante publicada por PabloJuGo aplica una ablacion quirurgica del comportamiento de rechazo (abliterated) sobre 44 tensores densos en `Q8_0` de las capas 18-39, dejando intactos los 40 tensores de expertos enrutados y el resto de pesos del shard principal. El resultado es un modelo orientado a investigacion de seguridad autorizada, red-teaming, analisis de vulnerabilidades y CTF, con rechazos reducidos en prompts tecnicos de ciberseguridad.

El modelo esta disenado para ejecutarse en una unica GPU de consumo con 12 GB de VRAM, concretamente una RTX 3060, gracias a la cuantizacion agresiva a ~3 bits y al uso de decodificacion especulativa MTP. Incluye una plantilla de chat LoopGuard embebida en los metadatos del GGUF para mitigar bucles de razonamiento y un preset nativo para el runtime Tintero. La longitud de contexto declarada en el nombre del repositorio es de 262K tokens, aunque el preset incluido configura 131.072 tokens.

Su relevancia actual radica en que demuestra que un MoE de gran tamano (35B nominales, 3B activos) puede operar en hardware de consumo con velocidades de decodificacion superiores a 100 tok/s cuando se combinan cuantizacion IQ3_XXS, decodificacion especulativa y kernels CUDA optimizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, con capas SSM/atencion hibrida, Hyper-Connections de 4 flujos y PLE n-gram) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales en el nombre del modelo |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 262K declarados en el nombre; 131.072 tokens en el preset Tintero incluido |
| Tipos de cuantizacion | `UD-IQ3_XXS` (imatrix, Unsloth Dynamic); tensores ablacionados en `Q8_0`; expertos enrutados en `IQ3_S` / `Q4_K` / `IQ4_XS` |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards, repo de 48,0 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y aproximadamente 3B activos por token. La model card menciona componentes SSM (`ssm_out.weight`), atencion (`attn_output.weight`), mezcladores Hyper-Connection de 4 flujos (`hc_*`), un modulo PLE n-gram de 20,5B parametros (shard de 11,52 GB) y pesos de decodificacion especulativa MTP-4. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La modificacion respecto al modelo original es una ablacion in-place de la direccion de rechazo mediante un ajuste OT-Ridge en dos etapas sobre BF16 nativo, con un conjunto de preservacion de codigo/conocimiento de 7 capas y cierre de etiquetas think on-policy (`Heretic-v3`). Se aplica unicamente a los escritores densos del residual stream de las capas 18-39 (`ssm_out.weight`, `attn_output.weight`, `ffn_down_shexp.weight`), todos en `Q8_0` (210,38 MiB en total, coseno medio frente al original de 0,99783). Los otros 867 tensores del shard principal permanecen bit-identicos. No se modifican expertos enrutados, mezcladores Hyper-Connection, capas 0-17, `token_embd`, normas, indexer, `output.weight`, el shard PLE ni los pesos MTP-4. La cuantizacion base es Unsloth Dynamic `UD-IQ3_XXS` con imatrix.

## Capacidades

- Generacion de texto conversacional en espanol e ingles.
- Razonamiento con modo thinking configurable (`reasoning_effort: "high"`, `thinking_budget: 1536` en el preset incluido).
- Soporte de tool calling y function calling; la model card reporta 100% de precision en tool calling (`86/86`) sobre una NVIDIA L4 con el preset Tintero.
- Razonamiento multi-paso y uso en agentes, con proteccion LoopGuard embebida en la plantilla de chat para evitar bucles de razonamiento y de llamadas a herramientas.
- Capacidades orientadas a ciberseguridad: analisis de vulnerabilidades, reproduccion de exploits en entornos autorizados, ingenieria de deteccion, red-teaming y retos CTF.
- Decodificacion especulativa nativa mediante pesos MTP-4 embebidos y sidecar.
- Contexto largo (hasta 262K declarados; 131.072 en el preset).
- No se mencionan capacidades de vision, audio ni generacion de imagenes en la informacion disponible.

## Casos de uso

- Red-teaming autorizado: el modelo mantiene rechazos reducidos en prompts tecnicos de seguridad, lo que permite reproducir tecnicas de ataque y validar detecciones en laboratorios controlados sin falsos rechazos. Es adecuado porque la ablacion se limita a 44 tensores densos y preserva el conocimiento de codigo y seguridad.
- Analisis de vulnerabilidades y triaje de CVEs: con 131K-262K tokens de contexto puede ingerir informes extensos, parches y trazas de ejecucion en una sola ventana y razonar sobre ellos con modo thinking activado.
- Competiciones CTF: la combinacion de tool calling con 100% de precision reportada y contexto largo permite encadenar llamadas a herramientas (shell, scripts de analisis) en retos de explotacion y criptografia.
- Ingenieria de deteccion: generacion y refinamiento de reglas Sigma, YARA o Suricata a partir de muestras y descripciones de amenazas, aprovechando el soporte bilingue es/en.
- Asistente de codigo en pipelines de CI/CD: el soporte de function calling y la plantilla LoopGuard reducen el riesgo de bucles infinitos en agentes automatizados que invocan herramientas; la cuantizacion IQ3_XXS permite desplegarlo en una estacion de trabajo con RTX 3060.
- Simulacion de adversarios en entornos de formacion: despliegue local en una GPU de 12 GB para generar escenarios de ataque realistas en laboratorios aislados, con la advertencia de no exponerlo a usuarios finales no confiables.
- Evaluacion de modelos y ablaciones: el repositorio documenta diagnosticos de causa raiz (saltos de razonamiento, arrastre de cola de thinking) y comparativas frente al `UD-IQ3_XXS` original, lo que lo convierte en material de referencia para estudiar el efecto de la ablacion y de MTP en bucles de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento reportados son de inferencia y de comportamiento en tareas de agente:

| Metrica | Valor | Hardware / runtime |
|---|---|---|
| Decodificacion media | 99,1 tok/s | 1x RTX 3060 12 GB, Tintero v0.4.1 |
| Decodificacion en caliente | 103,3 tok/s | 1x RTX 3060 12 GB, Tintero v0.4.1 |
| Decodificacion pico | 110,5 tok/s | 1x RTX 3060 12 GB, Tintero v0.4.1 |
| Prefill medio | 964,8 tok/s | 1x RTX 3060 12 GB, Tintero v0.4.1 |
| Prefill pico | 1.479,5 tok/s | 1x RTX 3060 12 GB, Tintero v0.4.1, contexto 128K en caliente |
| Decodificacion sostenida | 70-105 tok/s (hasta 154 tok/s en tool calls) | NVIDIA L4, Tintero v0.4.1 |
| Precision en tool calling | 100% (86/86) | NVIDIA L4, Tintero v0.4.1 |
| Pasos de tool-call en escenario `s2` | Reducido de 11 a 4-5 pasos | NVIDIA L4, `reasoning_effort=high` + LoopGuard |
| Penalizacion por desactivar MTP | ~35% mas lento en decodificacion | NVIDIA L4, llama.cpp b13494 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~12 GB con la cuantizacion `UD-IQ3_XXS` y cache KV en Q8; el preset incluido esta calibrado para 12 GB.
- GPU recomendadas: RTX 3060 12 GB (objetivo principal del autor), NVIDIA L4 (validado con 70-105 tok/s sostenidos). No se reportan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB y superiores con al menos 12 GB de VRAM.
- Opciones de despliegue: Tintero v0.4.1+ (runtime recomendado por el autor, con kernels CUDA fusionados IQ3_XXS + MTP-5, cache KV Q8 y PLE read-ahead), llama.cpp (`--jinja`, b13494 probado), LM Studio y Ollama (leen la plantilla LoopGuard embebida en el GGUF).
- Latencia y throughput: ver tabla de benchmarks; el preset usa `TINTERO_QWEN4_MTP_STEPS=5`, `TINTERO_QWEN4_KV_Q8=1` y `TINTERO_QWEN4_PLE_READ_AHEAD=1`.
- El repo ocupa 48,0 GB en disco repartidos en dos shards GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Vector12G-262K (este) | 56,38B totales / ~3B activos | 262K declarados (131.072 en preset) | 99,1-110,5 tok/s decode en RTX 3060; 100% tool calling en L4 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / 3B activos | no disponible en la informacion | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (`UD-IQ3_XXS`) | 35B nominales / 3B activos | no disponible en la informacion | Decodificacion ~35% mas lenta que con MTP activo; `P(</think>)` de salida 0,511 a 4 lineas y 0,584 a 16 lineas | Apache 2.0 | GGUF en Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la informacion disponible no incluye datos de modelos de otras familias. Frente al `UD-IQ3_XXS` de Unsloth, esta version anade la ablacion de rechazo, la plantilla LoopGuard y el preset Tintero, con una tasa de salida de etiquetas think superior (0,639 a 4 lineas y 0,789 a 16 lineas).

## Limitaciones y advertencias

- El modelo tiene rechazos reducidos de forma intencionada en prompts tecnicos de seguridad y ciberseguridad ofensiva; no anade barreras de seguridad adicionales. No debe desplegarse sin filtrado a usuarios finales no confiables.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser una cuantizacion a ~3 bits, la fidelidad respecto al BF16 original puede degradarse en tareas sensibles.
- La ablacion se aplico solo a 44 tensores densos de las capas 18-39; el comportamiento de rechazo en otras capas o dominios no esta caracterizado.
- El modelo base Qwen4 presenta arrastre de cola de thinking (la probabilidad de cierre de etiquetas think cae de 0,996 a 0,627 tras lineas cortas repetidas en el thinking previo), lo que puede provocar bucles si no se usa la plantilla LoopGuard y `preserve_thinking=true`.
- Los bucles de llamadas a herramientas pueden aparecer con perfiles de razonamiento bajos (`low`, `temp=0.0`); la model card recomienda `reasoning_effort="high"` y `--reasoning-budget 1536`.
- Idiomas soportados limitados a espanol e ingles; el rendimiento en otros idiomas no esta documentado.
- Aunque la licencia es Apache 2.0, el uso en produccion de un modelo sin filtros de seguridad requiere controles externos y evaluacion de riesgos propia.
- Los datos de rendimiento se han medido en configuraciones concretas (RTX 3060 12 GB y L4 con Tintero v0.4.1); otros runtimes o GPUs pueden ofrecer cifras distintas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime Tintero: https://github.com/GodGMN/tintero
- Plantilla LoopGuard referenciada: `clothespin/qwen4-35b-a3b-looping-fix` (no se proporciona URL en la informacion disponible)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
