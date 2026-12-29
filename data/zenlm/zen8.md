# zenlm/zen8

## Resumen

Zen 8 Genesis (`zenlm/zen8`) es un modelo fundacional multimodal de tipo Mixture-of-Experts disperso, desarrollado por Hanzo AI, Inc. junto con Zoo Labs Foundation, y publicado bajo licencia Apache 2.0. Deriva de `zenlm/zen7-35b-a3b` y, en última instancia, de la arquitectura Qwen4-35B-A3B. Cuenta con 56.823.261.843 parámetros totales según metadatos del Hub (la model card declara 35B totales y 3B activos por token) y una longitud de contexto nativa de 1.048.576 tokens.

Su propuesta principal es la combinación de una topología híbrida de 40 capas (30 Gated DeltaNet y 10 Query-Sparse Attention en proporción 3:1), expansión autónoma de expertos de 256 a 264 o más sin FLOPs adicionales de inferencia, y un mecanismo opcional de memoria adaptativa (`adaptive_zen8`) mediante ficheros `.plebank` firmados con ML-DSA-65 y `mmap` sobre NVMe con 0 GiB de VRAM. Está orientado a razonamiento de largo horizonte, programación agéntica y entrenamiento RLVR distribuido por la comunidad.

Es relevante ahora porque publica los pesos canónicos en BF16 (106 GiB, 33 shards) y una variante MLX 4-bit (29 GiB) mientras mantiene en pipeline NVFP4, especialistas Coder y Cyber, y un GGUF ternario `PTQ1_0` de 1,75 bpw. El repositorio se actualizó el 29 de diciembre de 2026 y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE disperso multimodal; 40 capas (30 Gated DeltaNet + 10 Query-Sparse Attention, híbrido 3:1) |
| Parámetros totales | 56.823.261.843 (metadatos Hub); la model card declara 35B |
| Parámetros activos | 3B por token (top-8 expertos activos) |
| Longitud de contexto | 1.048.576 tokens (1M nativa) |
| Tipos de cuantización | BF16 canónico, MLX 4-bit; NVFP4 (W4A4) y GGUF ternario `PTQ1_0` (1,75 bpw, tipo GGML 143) en pipeline |
| Idiomas soportados | Inglés (`en`), chino (`zh`), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); MLX 4-bit; GGUF en pipeline |

## Arquitectura y entrenamiento

El modelo emplea un backbone MoE disperso con 40 capas que combinan 30 capas Gated DeltaNet (atención lineal de estado) y 10 capas de Query-Sparse Attention, en ratio 3:1. La model card describe además una evolución de doble superficie: expertos MoE compartidos en los tramos L24..39 (o L32..39) más proyecciones densas de razonamiento en L24..35, fusionadas en BF16 canónico. La expansión de capacidad permite pasar de 256 a 264 o más expertos (top-8 por token) mediante splits hijos de 48 MiB en BF16, declarando 0 FLOPs extra de inferencia.

El régimen de entrenamiento es «BF16-first» como maestro de 16 bits, con recuperación QAT a partir del profesor BF16 únicamente para formatos de bit extremo. Toda la cadena de herramientas es Rust puro (`hanzod`, `hanzo-engine`, `mugen-runner`, `zen7-qat`, `hanzo-evo`, `hanzo-packager`, `hanzo-gate`, `gen-bench`). La model card cita un libro mayor post-cuántico ML-DSA-65 con identificador `4fb270ffe3b0a957` y una auditoría de procedencia de datos con resultado PASS (1.471 filas limpias, 0 solapamiento con «gates», 0 con propaganda, 0 filas de repositorios privados). No se detalla el volumen de tokens de entrenamiento ni la composición de dataset, ni si hubo RLHF o DPO.

Existe un aviso explícito de retractación: un recibo previo `SEI v1.0` de doble superficie está cuarentenado en `RETRACTION_LEDGER.json` por digests de checkpoint idénticos y veredicto `INCONCLUSIVE` según las reglas HIP-0311.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con ventana nativa de 1M tokens.
- Entrada de imagen y texto (`image-text-to-text`), es decir, capacidades multimodales de visión-lenguaje.
- Programación agéntica (`agentic-coding`) y soporte de MCP (Model Context Protocol).
- Expansión autónoma de expertos de 256 a 264 o más sin FLOPs adicionales de inferencia.
- Memoria adaptativa opcional (`adaptive_zen8`): `.plebank` firmado, `BitDelta` de 1 bit, `HMEM` y `TTT` en tiempo de ejecución con 0 GiB de VRAM sobre `mmap` NVMe.
- Soporte multilingüe con inglés y chino declarados de forma explícita.
- Integración con vLLM por compatibilidad de endpoints declarada (`endpoints_compatible`).
- Entrenamiento RLVR distribuido por la comunidad como flujo habilitado por el release.
- No se documenta soporte de audio, tool calling estándar ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Razonamiento sobre repositorios y bases de código extensas: con 1M de contexto nativo y configuración agéntica, puede ingestir árboles de proyecto completos y mantener estado a lo largo de tareas multi-paso.
- Asistentes de programación con MCP: el soporte declarado de MCP permite conectar el modelo a servidores de herramientas y gestionar flujos que requieren lectura y escritura sobre sistemas externos.
- Despliegue en Apple Silicon: la variante MLX 4-bit (29 GiB, 7 shards) permite inferencia local en equipos Mac con memoria unificada amplia sin GPU dedicada.
- Memoria persistente sin GPU: `adaptive_zen8` con `.plebank` y `mmap` sobre NVMe ofrece 0 GiB de VRAM, apto para nodos CPU o entornos de memoria limitada donde se prioriza el contexto largo.
- Entrenamiento RLVR comunitario: el release incluye pesos BF16 canónicos, sumas SHA256 y `data_provenance.json`, lo que permite a operadores de nodos ejecutar RL verificable y aportar `BitDelta` o splits de expertos.
- Análisis de documentos e imágenes: al ser `image-text-to-text`, puede combinarse entrada visual con instrucciones en inglés o chino para extracción y resumen.
- Evaluación en formato compacto: el GGUF ternario `PTQ1_0` previsto a 1,75 bpw apunta a GPUs de 12 a 16 GB y a CUDA, Metal, ROCm, Vulkan y CPU.

## Benchmarks y rendimiento

La model card declara dos cifras sin detalle de metodología comparativa: `95,67` en `RSI-I v1.0` Grand Pareto y `70,45` verificado en `adaptive_zen8` con 0,0 GiB de VRAM. También menciona recibos `SEI v1.0` y `hanzo-gate` 12/12 en L24..39, pero el recibo previo de `SEI v1.0` está retractado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

| Evaluación | Resultado declarado | Notas |
|---|---|---|
| `RSI-I v1.0` Grand Pareto | 95,67 | Metodología no detallada |
| `adaptive_zen8` | 70,45 | 0,0 GiB VRAM, `mmap` NVMe |
| `SEI v1.0` (L24..39) | En curso | Recibo previo retractado y en cuarentena |
| MMLU / HumanEval / GSM8K | No disponible | — |

## Requisitos de hardware

- VRAM para BF16: los pesos ocupan unos 106 GiB repartidos en 33 shards, por lo que la inferencia BF16 completa requiere más de 100 GB de memoria entre GPU y CPU.
- VRAM para MLX 4-bit: 29 GiB en 7 shards, viable en Apple Silicon con memoria unificada de 48 GiB o superior.
- GGUF ternario `PTQ1_0` (en pipeline): 1,75 bpw, orientado a GPUs de 12 a 16 GB y a memoria unificada.
- NVFP4 (en pipeline): orientado a NVIDIA Blackwell y Hopper.
- GPU recomendadas: no se especifican modelos concretos; Blackwell y Hopper aparecen como destino de NVFP4, y A100/H100 serían la clase necesaria para BF16 dado el tamaño del repo (113,7 GB).
- Modo sin VRAM: `adaptive_zen8` declara 0,0 GiB de VRAM con `mmap` sobre NVMe.
- Despliegue: la librería es `transformers` con `endpoints_compatible`; se cita `hanzo-engine`, `mlx-lm` y GGUF CUDA/Metal/ROCm/Vulkan/CPU. No se confirma soporte de vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| `zenlm/zen8` | 56.823.261.843 totales / 3B activos (según model card y metadatos) | 1.048.576 | Apache 2.0 | safetensors, MLX 4-bit |
| `zenlm/zen7-35b-a3b` | 35B totales / 3B activos (declarado) | No disponible | No disponible | BF16 |
| Qwen4-35B-A3B | 35B totales / 3B activos (declarado) | No disponible | Apache 2.0 | No disponible |

No se dispone de rendimiento comparativo frente a estos modelos en la información proporcionada. `zen8` se posiciona como evolución de `zen7-35b-a3b` y hereda la arquitectura base de Qwen4-35B-A3B, ampliando el contexto a 1M y añadiendo expansión de expertos y memoria adaptativa.

## Limitaciones y advertencias

- Discrepancia de cifras: los metadatos del Hub (56,8B parámetros, 113,7 GB) no coinciden con la model card (35B totales, 106 GiB). Conviene verificar antes de dimensionar despliegue.
- Incertidumbre de calidad: la model card carece de resultados en benchmarks estándar comparables, y hay un recibo `SEI v1.0` retractado y en cuarentena por digests idénticos y veredicto `INCONCLUSIVE`.
- Estado de artefactos: NVFP4, especialistas Coder y Cyber y GGUF ternario no están disponibles todavía; solo BF16 y MLX 4-bit son descargables.
- Repositorio con 0 descargas y 0 valoraciones: no hay evidencia pública de uso en producción.
- Idiomas: solo inglés, chino y etiqueta genérica multilingüe; no se documenta calidad en castellano.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar la atribución al upstream en el fichero NOTICE.
- Riesgo de alucinación: no se han publicado tasas de error ni evaluaciones de seguridad en la información disponible.
- Mecanismos opcionales como `adaptive_zen8`, `.plebank` y `BitDelta` dependen de una cadena de herramientas Rust propia y no documentada en detalle; su portabilidad es una incógnita.
- Las menciones de auditoría de procedencia de datos no especifican composición ni volumen de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen8
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen8-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Agente Zen LM: https://zenlm.io
- Benchmarks Zen LM: https://zenlm.io/benchmarks
- Hanzo AI: https://hanzo.ai
- Benchmarks Hanzo: https://hanzo.ai/benchmarks
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Model Registry: https://api.hanzo.ai/v1/zoo
- Hanzo Mugen: https://git.hanzo.ai/hanzoai/mugen
- Upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
