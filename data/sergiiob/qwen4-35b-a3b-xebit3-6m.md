# SergiioB/Qwen4-35B-A3B-XeBit3.6m

## Resumen

Qwen4-35B-A3B-XeBit3.6m es una cuantización mixta de precisión del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario SergiioB el 4 de diciembre de 2026. Se trata de un checkpoint optimizado específicamente para GPUs Intel Arc Xe2 (Battlemage), empaquetado en un formato propietario denominado XeBit y diseñado para ser ejecutado de forma nativa por el runtime xe-serve del mismo autor. El objetivo es reducir la huella de VRAM del modelo base lo suficiente como para que un MoE de 35B parámetros totales con 3B activos quepa en tarjetas Intel Arc de 24–32 GB.

El modelo base emplea una arquitectura híbrida de 40 capas que combina Gated DeltaNet (30 capas de atención lineal) con QSA Sparse Attention (10 capas de atención completa cada cuarta capa), un MoE de 256 expertos con top-8, Hyper-Connections de 4 flujos y una cabeza MTP nativa para decodificación especulativa. La cuantización XeBit3.6m mantiene en 4 bits los pesos densos, atención, expertos compartidos y `down_proj` del MoE, mientras comprime a 3 bits los `gate_up_proj` enrutados y los pesos MoE del cabezal MTP.

La relevancia de este checkpoint es doble: por un lado demuestra la viabilidad de ejecutar modelos MoE de gran tamaño en hardware Intel Arc consumer y profesional; por otro, introduce una tabla n-gram PLE de 20,80 GB que reside en RAM del host, manteniendo el uso de VRAM en el rango de 10–18 GiB. Es un lanzamiento día-cero con optimización activa en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (30 capas atención lineal) + QSA Sparse Attention (10 capas atención completa) + MoE top-8 |
| Parametros totales | 35B (modelo base); 5.678.572.707 elementos safetensors empaquetados |
| Parametros activos | 3B (MoE, top-8 de 256 expertos) |
| Longitud de contexto | Hasta 128K (soporte nativo del modelo base; curvas 0K–128K en optimización) |
| Tipos de cuantizacion | XeBit3.6m mixta: XeBit4 (dense, QSA, shared, MoE down_proj, hc=16) + XeBit3 (MoE gate_up_proj, MTP MoE); GPTQ-G16 group_size=16; runtime INT8 VNNI para hc y lm_head |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 17.49 GiB) + tabla n-gram `ngram_int8_row128.bin` en RAM host (19.37 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B (revisión `849378c8db0d4537b7c6731738147378729d8920`) presenta una arquitectura híbrida de 40 capas: 30 capas de Gated DeltaNet con atención lineal y 10 capas de QSA Sparse Attention (atención completa cada cuarta capa). El componente MoE consta de 256 expertos con activación top-8, `moe_intermediate_size=512` y `shared_expert_intermediate_size=512`. Incorpora además Hyper-Connections de 4 flujos (`hc_count=4`, `hc_lowrank=256`), una tabla PLE n-gram en la capa 1 y una cabeza MTP híbrida de 1 capa con convención `grouped_2048: true, pos_shift: 1`.

La cuantización aplicada por SergiioB usa GPTQ-G16 (`quant_method: hf_int4_g16`, `group_size=16`) con rotación Hadamard `HadAutoNoPerm` (`had_block=128`, `had_seed=101`) y verificación fail-closed de `hadamard_sign_sha256` sobre K ∈ {256, 512, 2048, 4096, 8192}. La asignación mixta de bits es: `dense_bits` gdn=4, qsa=4, shared=4, hc=16; `moe_bits` gate_up=3, down=4; `mtp_moe_bits=3`. Incluye una cabeza `lm_head_draft` sombra en 4 bits para decodificación especulativa multi-token. La integridad se verifica mediante `tensor_sha256_manifest.json` (SHA-256 `d7118266fc304a5fc46fe935da3fe562fcd0f54ed0a8cf610ebda481090837dd`) que cubre 1.702 tensores. En tiempo de carga, xe-serve cuantiza a INT8 VNNI por filas las proyecciones Hyper-Connection y `lm_head`.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Qwen4-35B-A3B.
- Generación de código y matemáticas (el modelo base reporta PPL de código de 2.1167 en BF16).
- Decodificación especulativa nativa mediante cabeza MTP (`--mtp-k 1` o `2`), con cabeza draft en 4 bits.
- Servido compatible con OpenAI con batching continuo (`--serve --max-concurrent 8`).
- Ejecución multi-GPU con tensor parallelism (`--tp 2`).
- Contexto largo de hasta 128K tokens (curvas de rendimiento en evaluación).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de un MoE de 35B en GPUs Intel Arc de 24–32 GB: el checkpoint reduce los pesos en VRAM a 17,49 GiB y mantiene la tabla n-gram en RAM host, permitiendo ejecutar el modelo completo en una sola Arc Pro B70 o en dos con `--tp 2`.
- Servicio de API compatible con OpenAI en producción: xe-serve expone batching continuo con hasta 8 peticiones concurrentes, adecuado para desplegar un endpoint de chat o generación sobre hardware Intel.
- Generación de código en pipelines de CI/CD: el modelo base muestra PPL de código baja (2.1167 en BF16, 2.3081 en esta cuantización) y la decodificación MTP acelera la generación de parches y revisiones automáticas.
- Asistentes conversacionales de contexto largo: la ventana de hasta 128K tokens permite mantener historiales extensos o procesar documentos completos en una sola pasada.
- Evaluación de cuantizaciones en hardware Intel: sirve como referencia intermedia entre XeBit4 (máxima fidelidad) y XeBit3 (mínima huella) para medir el impacto de la compresión en KL y perplejidad.
- Prototipado de agentes multi-paso: la combinación de razonamiento del modelo base y decodificación especulativa reduce la latencia en cadenas de razonamiento largas.
- Investigación sobre atención lineal híbrida: al conservar Gated DeltaNet y QSA en 4 bits, permite estudiar el comportamiento de arquitecturas híbridas cuantizadas en tareas de lenguaje y código.

## Benchmarks y rendimiento

Evaluación held-out de 40 capas frente a la referencia BF16 (`WT2 PPL = 7.3107`, `Code PPL = 2.1167`):

| Tier | Safetensors | WT2 Mean KL ↓ | WT2 PPL ↓ | WT2 Top-1 ↑ | Code Mean KL ↓ | Code PPL ↓ | Code Top-1 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | — | — | 7.3107 | 100% | — | 2.1167 | 100% |
| XeBit4 | 20.08 GiB | 0.0708 | 7.3060 | 88.65% | 0.1375 | 2.2096 | 91.54% |
| XeBit3.6m (este repo) | 17.49 GiB | 0.1225 | 7.3968 | 86.74% | 0.2036 | 2.3081 | 89.92% |
| XeBit3 | 16.24 GiB | 0.1525 | 7.4219 | 84.69% | 0.2573 | 2.4182 | 89.53% |

Rendimiento en vivo (Intel Arc Pro B70, 32 GB, 230 W, sampling T=1.0/top_p=0.95/top_k=20, prompt de código de 256 tokens, prefill frío 8K con `--prefill-chunk 2048`): **208,1 tok/s** en `2× B70 (--tp 2)` con `--mtp-k 2`, y **5.921 tok/s** de prefill frío a 8K (dato truncado en la información disponible).

## Requisitos de hardware

- VRAM estimada: ~10–18 GiB para los pesos en GPU; la tabla n-gram de 20,80 GB reside en RAM host.
- RAM del host: recomendado ≥ 32 GB, cómodo con 64 GB.
- GPU objetivo: Intel Arc Xe2 / Battlemage, incluida Arc Pro B70 de 32 GB; funciona también en tarjetas de 24 GB.
- Multi-GPU: soporte de tensor parallelism con `--tp 2` sobre dos Arc Pro B70.
- No está pensado para GPUs NVIDIA o AMD: requiere el runtime xe-serve y kernels Xe2 nativos.
- Opciones de despliegue: xe-serve (servidor compatible con OpenAI, batching continuo, MTP especulativo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 208,1 tok/s de decodificación en 2× B70 con MTP-k=2; prefill frío 8K de 5.921 tok/s.
- Latencia y curvas completas 0K–128K: en optimización activa, no disponibles todavía.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XeBit3.6m | 35B totales / 3B activos | hasta 128K | XeBit3.6m mixta | apache-2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B-XeBit4 | 35B totales / 3B activos | hasta 128K | XeBit4 | apache-2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B-XeBit3 | 35B totales / 3B activos | hasta 128K | XeBit3 | apache-2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | hasta 128K | BF16 | apache-2.0 | GPU de datacenter |

Frente a XeBit4, este checkpoint sacrifica 0,0517 de KL en WT2 y 0,0661 en código a cambio de ahorrar 2,59 GiB de VRAM. Frente a XeBit3, gana 0,0300 de KL en WT2 y 0,0537 en código con 1,25 GiB adicionales. Es el punto intermedio de la familia y el de mayor throughput en TP=2 según las mediciones iniciales.

## Limitaciones y advertencias

- Lanzamiento día-cero: la optimización de kernels Xe2, el escalado multi-GPU y los benchmarks completos de contexto 0K–128K siguen en curso; el rendimiento puede cambiar.
- Requiere hardware Intel Arc Xe2 y el runtime xe-serve; no es portable a otras plataformas sin conversión.
- La tabla n-gram PLE de 20,80 GB debe residir en RAM host, lo que impone un mínimo práctico de 32 GB de RAM.
- La cuantización mixta introduce pérdida medible: KL de 0,1225 en WT2 y 0,2036 en código frente a BF16, con Top-1 del 86,74% y 89,92% respectivamente.
- El badge de tamaño de Hugging Face muestra 5.678.572.707 elementos porque los pesos de 3 y 4 bits se empaquetan en int32; el conteo lógico real es de 35B.
- Idiomas soportados, sesgos y tasas de alucinación no están documentados en la información disponible.
- Sin descargas ni likes en el momento de la ficha; proyecto de un único autor, sin validación comunitaria.
- Licencia apache-2.0 permite uso comercial, pero la dependencia de xe-serve condiciona el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3.6m
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante XeBit4: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4
- Variante XeBit3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
- Cookbook de inferencia Intel Arc Pro B70: https://github.com/SergiioB/intel-arc-pro-b70-inference-cookbook
