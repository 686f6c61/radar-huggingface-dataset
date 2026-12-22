# swbiggart/Qwen4-35B-A3B-UTQ-4.7bpw-22G

## Resumen

Qwen4-35B-A3B-UTQ-4.7bpw-22G es una cuantización del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador) publicada por el usuario swbiggart. Utiliza el esquema Unified Trellis Quantization (UTQ 0.1.0, formato de cableado congelado `utq.v1`), que produce un único checkpoint en `.safetensors` ejecutable sin recodificación tanto en NVIDIA CUDA (vLLM, Transformers) como en Apple Silicon (utq omlx serve, utq.mlx).

El objetivo de esta ficha es ofrecer una alternativa de cuantización de bajo peso (4,72 bits por peso en los expertos enrutados, 6,0 bpw en capas densas y `lm_head`) que reduce el peso descargable a 32,02 GiB (20,62 GiB de texto puro) manteniendo una divergencia KL frente al modelo BF16 de 0,01059 nats en Multi-domain y 0,04025 nats en WikiText-2. Es relevante para desarrolladores que necesitan desplegar un modelo MoE de 35B en GPUs de 32 GB (RTX 5090) o en Apple Silicon de 48–64+ GB sin perder calidad de forma apreciable.

La ficha se basa únicamente en la información pública del repositorio de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según identificador `qwen4_moe`; detalles internos no disponibles) |
| Parametros totales | 35B (según identificador del modelo base; no verificado) |
| Parametros activos | 3B (según identificador del modelo base; no verificado) |
| Longitud de contexto | No disponible (el ejemplo de vLLM usa `--max-model-len 16384`; la model card menciona 158K KV en RTX 5090) |
| Tipos de cuantizacion | UTQ 4.72 bpw rutado / 6.0 bpw denso / 6.0 bpw lm_head; formatos `nf4_ple_gs64`, `int8_gs64`, `nf4_mtp_gs64`, FP64 scale refit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `utq.v1`), compatible con MLX, vLLM y Transformers |

Datos adicionales del checkpoint:

| Propiedad | Valor |
|---|---|
| Modelo base | Qwen/Qwen4-35B-A3B (commit `849378c8db0d4537b7c6731738147378729d8920`) |
| Peso texto puro | 20,62 GiB |
| Peso sin PLE | 21,88 GiB |
| Descarga completa (con PLE NF4 de 10,13 GiB) | 32,02 GiB |
| Tamaño del repo | 34,4 GB |
| KL Multi-domain (control BF16 / NF4 desplegado) | 0,01010 / 0,01059 nats |
| KL WikiText-2 (control BF16 / NF4 desplegado) | 0,03508 / 0,04025 nats |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la convención de nombres del identificador. No se dispone de información pública en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicó RLHF, DPO u otras técnicas de alineación.

La innovación principal de esta ficha es el esquema de cuantización UTQ (Unified Trellis Quantization) versión 0.1.0, con formato de cableado congelado `utq.v1`. Emplea una combinación de `nf4_ple_gs64` (cuantización NF4 con group size 64 para las capas PLE), `int8_gs64` (INT8 con group size 64) y `nf4_mtp_gs64` (NF4 para las cabezas de predicción multi-token), más un refit de escalas en FP64. La estructura es por experto con `K=2` y un presupuesto de 4,72 bpw en los expertos enrutados, 6,0 bpw en capas densas y 6,0 bpw en `lm_head`. La evaluación se realizó sobre una caché de profesor único congelada el 2026-12-20 (360 documentos Multi-domain / 253K tokens y 580 documentos WikiText-2 / 148K tokens, con `max|Δteacher_nll| = 0.0`).

## Capacidades

- Generación de texto en modo texto puro (20,62 GiB de payload no PLE).
- Capacidades VLM (visión-lenguaje) mencionadas en la model card: "Full VLM" y "VLM PASS" en RTX 5090.
- Decodificación multi-token (MTP) con presupuesto de 346,4 tokens/s en modo MTP-1 sobre RTX 5090 (según la model card).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible (idiomas no listados).
- Modo thinking / etiquetas think: no disponible.
- Ejecución dual: NVIDIA CUDA (vLLM, Transformers) y Apple Silicon (utq omlx serve, utq.mlx) sin recodificación.

## Casos de uso

- Despliegue en GPU de 32 GB: el checkpoint cabe en una RTX 5090 con 158K de KV cache en modo OFF y 74K en modo MTP, lo que permite servir un MoE de 35B en una única GPU consumer de gama alta.
- Inferencia local en Apple Silicon: con 48–64+ GB de memoria unificada (M4/M5 Max 64–128 GB, M5 Ultra), se puede ejecutar el modelo vía `utq omlx serve` o `utq mlx` sin necesidad de GPU dedicada.
- Servicio de API compatible con OpenAI: el comando `vllm serve ... --trust-remote-code --max-model-len 16384` expone el modelo con la pila de vLLM, lo que facilita integrarlo en aplicaciones existentes que consumen APIs de chat.
- Generación de código asistida: el ejemplo de la model card (`utq mlx generate ... -p "Write a Python LRU cache." -n 128`) muestra que el modelo está pensado para tareas de generación de código con decodificación controlada.
- Evaluación de calidad de cuantización: los datos de KL Multi-domain (0,01059 nats) y WikiText-2 (0,04025 nats) permiten usar el checkpoint como referencia reproducible en estudios de compresión de MoE.
- Pipelines VLM en producción: la model card reporta "VLM PASS" en RTX 5090, lo que habilita tareas de visión-lenguaje (descripción de imágenes, VQA) en hardware de 32 GB.
- Verificación local de integridad: el comando `utq verify ./models/... --strict-align --check-sha256` permite auditar el checkpoint en entornos con requisitos de reproducibilidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos cuantitativos disponibles son métricas de divergencia KL frente al modelo base en BF16:

| Metrica | Control BF16 PLE | NF4 PLE desplegado |
|---|---|---|
| KL Multi-domain (nats) | 0,01010 | 0,01059 |
| KL WikiText-2 (nats) | 0,03508 | 0,04025 |

Evaluado sobre la caché de profesor único congelada el 2026-12-20 (360 documentos Multi-domain / 253K tokens; 580 documentos WikiText-2 / 148K tokens; `max|Δteacher_nll| = 0.0`).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 32,02 GiB de descarga completa (incluye 10,13 GiB de PLE NF4); 20,62 GiB de texto puro; 21,88 GiB sin PLE.
- GPU recomendadas: RTX 5090 (32 GB) validada con 158K de KV cache en modo OFF y 74K en modo MTP, 15,2 GiB de RSS, 246,4 tokens/s en OFF y 346,4 tokens/s en MTP-1.
- Apple Silicon: 48–64+ GB de memoria unificada (M4/M5 Max 64–128 GB, M5 Ultra).
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB). No se indica compatibilidad con GPUs de 24 GB.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 16384`), Transformers, `utq omlx serve` (wrapper oMLX 0.8.7), `utq mlx generate` (MLX standalone).
- Latencia y throughput: 246,4 tokens/s en modo OFF y 346,4 tokens/s en modo MTP-1 sobre RTX 5090 (según la model card).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card no incluye comparativas frente a otras cuantizaciones del mismo modelo base (por ejemplo, GGUF Q4_K_M, AWQ o GPTQ) ni frente a otros MoE de tamaño similar. Los únicos puntos de referencia son el propio modelo base en BF16 (control) y las métricas KL reportadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; el modelo base Qwen4-35B-A3B no incluye datos de alucinación en esta ficha.
- Limitaciones de contexto o idioma: los idiomas soportados no están listados; el contexto máximo no está documentado (el ejemplo de vLLM limita a 16.384 tokens, aunque la model card menciona 158K de KV en RTX 5090).
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- Dependencia de código personalizado: requiere `--trust-remote-code` en vLLM y el paquete `utq==0.1.0`; el formato `utq.v1` está congelado, pero la librería es de un único autor y con 10 descargas en el momento de la ficha, lo que implica un riesgo de mantenimiento.
- Reproducibilidad: la evaluación KL se basa en una caché de profesor único congelada en una fecha concreta (2026-12-20); no se reportan intervalos de confianza ni evaluaciones en otros dominios.
- Alcance del recuento de parámetros: la model card advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Uso en producción: el modelo tiene 0 likes y 10 descargas en el momento de la ficha; se recomienda validar `utq verify --strict-align --check-sha256` antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-4.7bpw-22G
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio UTQ y benchmarks completos: https://github.com/swbiggart/utq
- Fuentes de presupuestos CPU y mezcla de dominios: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-Sources
- Panel de evaluación público: https://huggingface.co/datasets/swbiggart/utq-eval-public-v1
