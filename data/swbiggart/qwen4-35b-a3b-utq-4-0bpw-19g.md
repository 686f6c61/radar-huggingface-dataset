# swbiggart/Qwen4-35B-A3B-UTQ-4.0bpw-19G

## Resumen

Qwen4-35B-A3B-UTQ-4.0bpw-19G es una cuantización de tipo Unified Trellis Quantization (UTQ 0.1.0, formato de cable `utq.v1`) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario swbiggart. El checkpoint se distribuye como un único archivo `.safetensors` que, según el autor, funciona sin recodificación tanto en NVIDIA CUDA (vLLM, Transformers) como en Apple Silicon (utq omlx serve, utq.mlx). El modelo base es un MoE de Qwen con 35B de parámetros totales y aproximadamente 3B activos, según la nomenclatura A3B.

La relevancia de esta ficha radica en que propone un formato de cuantización híbrido (4.00 bpw en expertos enrutados, 5.0 bpw en capas densas, 6.0 bpw en `lm_head`, con NF4 para PLE y MTP e int8 para escalas) que reduce el peso descargable a 29.17 GiB (17.78 GiB de payload de texto puro, 19.04 GiB sin PLE) y permite ejecutar el modelo completo en una GPU de 32 GB (RTX 5090) o en Apple Silicon de 36–48 GB. Es un ejemplo de cuantización "multi-backend" orientada a despliegue en hardware de consumo.

No obstante, conviene señalar que el autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni datos de entrenamiento del modelo base; las métricas disponibles son de fidelidad de cuantización (KL frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer, según el tag `qwen4_moe` del repo |
| Parametros totales | 35B (según nomenclatura del nombre; no verificado por el autor) |
| Parametros activos | ~3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de despliegue usa `--max-model-len 16384`; el autor menciona 260K KV / 138K MTP en RTX 5090) |
| Tipos de cuantizacion | UTQ 0.1.0 (`utq.v1`): 4.00 bpw enrutado, 5.0 bpw denso, 6.0 bpw `lm_head`, NF4 PLE, NF4 MTP, int8 scales gs64, FP64 scale refit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de cable `utq.v1`), librería mlx |
| Tamano del repo | 31.3 GB |
| Tamano de descarga | 29.17 GiB (incluye 10.13 GiB de NF4 PLE) |
| Payload de texto puro | 17.78 GiB (19.04 GiB sin PLE) |
| Modelo base | Qwen/Qwen4-35B-A3B (commit `849378c8db0d4537b7c6731738147378729d8920`) |
| Descargas / likes | 18 / 0 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts (MoE), según la nomenclatura y el tag `qwen4_moe`. La nomenclatura "35B-A3B" indica 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, aunque el autor no verifica el recuento de parámetros ("Alcance del recuento de parámetros sin verificar"). No se proporcionan datos sobre tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

La innovación técnica de esta ficha es la cuantización UTQ (Unified Trellis Quantization) versión 0.1.0 con formato `utq.v1`. El esquema aplica cuantización por experto con K=2, 4.00 bits por peso (bpw) en los expertos enrutados, 5.0 bpw en capas densas y 6.0 bpw en `lm_head`, con NF4 para PLE (probablemente "positional language embedding" o similar) y MTP (multi-token prediction), escalas int8 con grupo 64 y un refit de escalas en FP64. El autor reporta una evaluación de fidelidad frente a un control BF16 con KL multi-dominio de 0.01315 (control) / 0.01370 (NF4 PLE desplegado) nats, y KL en WikiText-2 de 0.04848 / 0.05257 nats, sobre una caché de profesor congelada de 2026-12-20 (360 documentos multi-dominio / 253K tokens y 580 documentos de WikiText-2 / 148K tokens, con `max|Δteacher_nll| = 0.0`).

## Capacidades

- Generación de texto autoregresiva (modelo de lenguaje base).
- Razonamiento y matemáticas: capacidades inferidas del modelo base Qwen4, no verificadas en esta ficha.
- Generación de código: el ejemplo de quickstart genera una caché LRU en Python.
- Multimodal (VLM): el autor menciona "Full VLM" en el apartado de encaje en RTX 5090, lo que sugiere soporte de visión en el modelo base, aunque no se detalla.
- Multi-token prediction (MTP): el checkpoint incluye componentes MTP (NF4 MTP gs64) y el autor reporta throughput con MTP-1 (342.6 tok/s en RTX 5090, 117.4 tok/s en M5 Max).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo "thinking": no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: el modelo cabe en una RTX 5090 de 32 GB con contexto KV de 260K (o 138K con MTP) y 15.5 GiB de RSS, según el autor. Adecuado para desarrolladores que quieren ejecutar un MoE de 35B en hardware de escritorio.
- Inferencia en Apple Silicon: el checkpoint está diseñado para `utq omlx serve` y `utq mlx`, con encaje en 36–48 GB (M4 Pro, 53 tok/s) y 64–128 GB (M5 Max, 103.1 tok/s OFF / 117.4 con MTP, 0 MB de swap). Útil para equipos Mac de gama alta sin GPU NVIDIA.
- Servicio con vLLM en producción: el autor indica compatibilidad con `vllm serve --trust-remote-code` y reporta 238.3 tok/s (OFF) / 333.6 tok/s (MTP-1) en PRO 6000 de 96 GB con `vllm:nightly`, y 226.0 / 293.9 en `vllm:qwen4`. Adecuado para servir el modelo en clústeres con GPUs profesionales.
- Generación de código asistida: el quickstart de MLX incluye un ejemplo de generación de una caché LRU en Python; el modelo base Qwen4 está orientado a tareas de código.
- Evaluación de técnicas de cuantización: el checkpoint sirve como referencia reproducible para comparar UTQ frente a otras cuantizaciones (GGUF, AWQ, GPTQ) usando el panel público `swbiggart/utq-eval-public-v1`.
- Investigación en formatos multi-backend: al ejecutarse sin recodificación en CUDA y Apple Silicon, es útil para estudiar portabilidad de checkpoints cuantizados entre ecosistemas vLLM/Transformers y MLX.
- Presupuestos de CPU personalizados y mezcla de dominios: el autor enlaza `swbiggart/Qwen4-35B-A3B-UTQ-Sources` para ajustar presupuestos y mezclas, lo que permite experimentar con configuraciones de cuantización a medida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de fidelidad de cuantización y throughput:

| Metrica | Valor |
|---|---|
| KL multi-dominio (control BF16 PLE) | 0.01315 nats |
| KL multi-dominio (NF4 PLE desplegado) | 0.01370 nats |
| KL WikiText-2 (control BF16 PLE) | 0.04848 nats |
| KL WikiText-2 (NF4 PLE desplegado) | 0.05257 nats |
| Throughput RTX 5090 (32 GB) | 248.0 tok/s OFF / 342.6 tok/s MTP-1 |
| Throughput PRO 6000 96 GB (`vllm:nightly`) | 238.3 / 333.6 tok/s |
| Throughput PRO 6000 96 GB (`vllm:qwen4`) | 226.0 / 293.9 tok/s |
| Throughput M4 Pro (36–48 GB) | 53.0 tok/s |
| Throughput M5 Max (64–128 GB) | 103.1 OFF / 117.4 MTP tok/s |
| Contexto KV en RTX 5090 | 260K (OFF) / 138K (MTP) |
| RSS en RTX 5090 | 15.5 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 32 GB para el modelo completo con VLM en RTX 5090; 24 GB en modo LM-only; 96 GB para PRO 6000 con vLLM.
- GPU recomendadas: RTX 5090 (32 GB), PRO 6000 (96 GB); el autor no menciona A100 ni H100 explícitamente.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB (modelo completo con VLM) y en modo LM-only en 24 GB.
- Apple Silicon: 36–48 GB (M4 Pro) y 64–128 GB (M5 Max), con 0 MB de swap en M5 Max.
- Opciones de despliegue: vLLM (`vllm serve --trust-remote-code`), Transformers, `utq omlx serve`, `utq mlx`, y verificación local con `utq verify --strict-align --check-sha256`.
- Latencia y throughput: ver tabla de benchmarks (248–342.6 tok/s en RTX 5090; 53 tok/s en M4 Pro; 103.1–117.4 tok/s en M5 Max).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada para establecer una comparativa rigurosa. Como referencia estructural, el propio autor menciona el control BF16 del mismo modelo base (Qwen/Qwen4-35B-A3B) como punto de comparación de fidelidad (KL de 0.01315 vs 0.01370 nats). No se han encontrado alternativas cuantizadas del mismo modelo base (GGUF, AWQ, GPTQ) en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UTQ-4.0bpw-19G | 35B (A3B, no verificado) | No disponible (ejemplo 16384; KV 260K en RTX 5090) | Apache 2.0 | safetensors `utq.v1` | KL 0.01370 nats (multi-dominio) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (A3B) | No disponible | Apache 2.0 | safetensors | KL 0.01315 nats (control) |
| Alternativas cuantizadas del mismo base | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, ~3B activos) no está verificado por el autor; se infiere de la nomenclatura del nombre del modelo.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar la calidad del modelo tras la cuantización.
- La cuantización a 4.00 bpw en expertos introduce una degradación medible frente al control BF16 (KL multi-dominio 0.01370 vs 0.01315 nats; KL WikiText-2 0.05257 vs 0.04848 nats), aunque el autor la considera aceptable.
- El formato `utq.v1` es propietario y requiere el paquete `utq==0.1.0` (con `--trust-remote-code`), lo que añade una dependencia externa y riesgo de seguridad en producción.
- La compatibilidad con vLLM depende de versiones concretas (`vllm:nightly`, `vllm:qwen4`); no se garantiza en versiones estables.
- No se especifican idiomas soportados ni sesgos conocidos.
- El modelo tiene muy pocas descargas (18) y 0 likes, lo que sugiere una adopción muy limitada y poca validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales no detalladas en esta ficha.
- El autor menciona "Full VLM" pero no detalla capacidades de visión ni su calidad.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-4.0bpw-19G
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio UTQ y benchmarks completos: https://github.com/swbiggart/utq
- Presupuestos de CPU y mezcla de dominios: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-Sources
- Panel de evaluación público: https://huggingface.co/datasets/swbiggart/utq-eval-public-v1
