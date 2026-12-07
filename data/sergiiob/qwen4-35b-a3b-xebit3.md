# SergiioB/Qwen4-35B-A3B-XeBit3

## Resumen

Qwen4-35B-A3B-XeBit3 es una cuantización de 3 bits del modelo Qwen4-35B-A3B, publicada por el usuario SergiioB y orientada específicamente a la inferencia sobre GPUs Intel Arc Xe2 (arquitectura Battlemage). No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado del modelo base de Qwen que comprime los pesos de los 256 expertos enrutados del bloque MoE a 3 bits mediante GPTQ con grupos de 16 elementos, manteniendo en 4 bits las proyecciones sensibles (Gated DeltaNet, atención QSA y expertos compartidos). El objetivo es reducir la huella de VRAM hasta unos 16,24 GiB de safetensors, permitiendo ejecutar un modelo de 35B parámetros totales con 3B activos en tarjetas de 16 GB como la Arc Pro B50.

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas que combina 30 capas de atención lineal Gated DeltaNet con 10 capas de atención dispersa QSA, un MoE de 256 expertos con top-8, Hyper-Connections de 4 flujos y una tabla PLE de n-gramas en la capa 1. Esta cuantización conserva además una cabeza MTP (Multi-Token Prediction) de borrador en 4 bits para decodificación especulativa nativa.

La relevancia de esta ficha radica en que es un ejemplo de cuantización vertical para hardware específico: el checkpoint solo es funcionalmente completo con el runtime `xe-serve` del mismo autor, que implementa kernels nativos para Intel Xe2. Esto lo aleja de los formatos estándar (GGUF, AWQ) y lo convierte en una opción de nicho para quienes despliegan modelos grandes en GPUs Intel Arc de consumo o profesionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 30 capas Gated DeltaNet (atención lineal) + 10 capas QSA Sparse Attention + MoE de 256 expertos top-8 + Hyper-Connections de 4 flujos + cabeza MTP híbrida |
| Parámetros totales | 35B (modelo base); el badge de safetensors muestra 5.343.028.387 elementos empaquetados por el formato de cuantización |
| Parámetros activos | 3B (modelo base, top-8 de 256 expertos) |
| Longitud de contexto | No disponible en la model card (se menciona verificación NIAH a 80K en el runtime) |
| Tipos de cuantización | 3 bits GPTQ-G16 para expertos MoE enrutados (gate_up, down, MTP MoE); 4 bits para GDN, QSA, expertos compartidos y cabeza lm_head_draft; HC almacenado en BF16 y cuantizado a INT8 VNNI en runtime; tabla PLE en INT8 row128 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (5 shards, 16,24 GiB) + tabla PLE `ngram_int8_row128.bin` (19,37 GiB); formato propietario `xebit_qwen4/1` |

## Arquitectura y entrenamiento

El checkpoint no ha sido entrenado: es una cuantización post-entrenamiento del modelo Qwen4-35B-A3B (revisión `849378c8db0d4537b7c6731738147378729d8920`). La arquitectura subyacente es un transformer híbrido de 40 capas donde 30 capas usan Gated DeltaNet (atención lineal con estado recurrente) y cada cuarta capa usa QSA Sparse Attention. El bloque MoE contiene 256 expertos enrutados con top-8, con `moe_intermediate_size=512` y `shared_expert_intermediate_size=512`. Se añaden Hyper-Connections de 4 flujos con rango bajo 256 y una tabla PLE de n-gramas en la capa 1 que actúa como memoria léxica externa.

La cuantización aplica GPTQ con grupos de 16 (`quant_method: hf_int4_g16`) y una rotación Hadamard automática (`HadAutoNoPerm`, bloque 128, semilla 101) con verificación fail-closed del hash de signos de Hadamard para K en {256, 512, 2048, 4096, 8192}. La asignación de bits es selectiva: los expertos enrutados (`gate_up_proj`, `down_proj`) y los pesos MoE de la cabeza MTP se comprimen a 3 bits, mientras que GDN, QSA, expertos compartidos y la cabeza `lm_head_draft` se mantienen en 4 bits. El paquete incluye un manifiesto SHA-256 de 1.702 tensores. En tiempo de carga, el runtime cuantiza las Hyper-Connections y `lm_head` a INT8 VNNI por defecto.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación de código y matemáticas, con el rendimiento esperado del modelo base (no se aportan métricas específicas de esta cuantización).
- Decodificación especulativa nativa mediante cabeza MTP de 1 capa (`--mtp-k 1..2`), con cabeza de borrador en 4 bits.
- Soporte de contexto largo: el runtime reporta verificación NIAH a 80K con 3 códigos (3/3); el contexto máximo del modelo base no se detalla.
- Muestreo top-K de vocabulario completo y grafos grabados por slot para servicio concurrente (características del runtime `xe-serve`).
- Gestión de memoria de la tabla PLE en RAM de host o streaming NVMe con caché acotada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU Intel Arc de 16 GB: el checkpoint está diseñado para ejecutarse en una sola Arc Pro B50 con `--no-mtp` y unos 13,95 GiB de VRAM, lo que permite tener un modelo de 35B-A3B en una tarjeta de gama profesional asequible.
- Servicio concurrente de bajo coste: los grafos grabados por slot y el muestreo top-K completo del runtime permiten atender varias sesiones simultáneas en una sola GPU sin recompilar kernels.
- Contextos largos con memoria limitada: la tabla PLE puede residir en RAM de host (19,37 GiB) o transmitirse por NVMe con unos 4,15 GiB de RSS, lo que hace viable el contexto largo en hosts con 8-16 GB de RAM.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP permite acelerar la generación en flujos multi-paso donde la latencia por token es crítica.
- Evaluación de cuantizaciones de 3 bits: útil para investigadores que comparan la degradación de perplejidad entre los tiers XeBit3, XeBit3.6m y XeBit4 sobre el mismo modelo base.
- Despliegue en entornos con restricciones de VRAM y presupuesto: al ser Apache 2.0, puede integrarse en productos comerciales sobre hardware Intel Arc sin coste de licencia.
- Sustitución de la tabla PLE por la versión LM4 de 9,54 GiB para ahorrar disco y RAM de host manteniendo la misma calidad aproximada (20,09 dB SNR).

## Benchmarks y rendimiento

La model card incluye una evaluación de calidad held-out de 40 capas frente a la referencia BF16, aunque la tabla está truncada en la información disponible. Los datos parciales son:

| Métrica | Referencia BF16 | XeBit3 (Tier D) |
|---|---|---|
| WT2 PPL | 7,3107 | No disponible (tabla truncada) |
| Code PPL | 2,1167 | No disponible (tabla truncada) |
| WT2 Mean KL | — | No disponible (tabla truncada) |
| VRAM sin MTP | — | ~13,95 GiB |
| Safetensors en disco | — | 16,24 GiB |
| NIAH 80K (3 códigos) | — | 3/3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~13,95 GiB sin MTP en una Arc Pro B50 de 16 GB; ~16,24 GiB de safetensors en disco más la tabla PLE.
- GPU recomendadas: Intel Arc Pro B50 (16 GB) para la ruta mini experimental; Arc B60 (24 GB), 2× B580, 2× B50 o B65/B70 (32 GB) para los tiers de mayor fidelidad (XeBit4.3, 4.9, 6.1, 8.6).
- No es compatible con GPUs NVIDIA o AMD: requiere kernels nativos Intel Xe2 y el runtime `xe-serve`.
- Opciones de despliegue: exclusivamente `xe-serve` v0.3.1 (commit `c39b59e`) o superior; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- RAM de host: 19,37 GiB para la tabla PLE INT8 si reside en memoria; ~4,15 GiB de RSS con streaming NVMe en hosts de 8-16 GB.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XeBit3 | 35B totales / 3B activos | No disponible | 3 bits GPTQ-G16 selectivo | Apache 2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B-XeBit4 | 35B totales / 3B activos | No disponible | 4 bits (20,08 GiB) | Apache 2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B-XeBit3.6m | 35B totales / 3B activos | No disponible | Mixta (17,49 GiB) | Apache 2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | BF16 | Apache 2.0 | Multiplataforma |

No se dispone de datos de benchmarks comparativos entre estos tiers en la información proporcionada, salvo la referencia de perplejidad BF16 (WT2 PPL 7,3107; Code PPL 2,1167).

## Limitaciones y advertencias

- Dependencia total del runtime `xe-serve`: el formato `xebit_qwen4/1` no es estándar y no puede cargarse con herramientas convencionales como llama.cpp, vLLM u Ollama.
- Compatibilidad de hardware restringida a GPUs Intel Arc Xe2 (Battlemage); no funciona en NVIDIA, AMD ni en generaciones anteriores de Intel.
- La cuantización a 3 bits de los expertos MoE puede degradar la calidad frente a BF16 o a los tiers superiores; la tabla de evaluación está truncada y no permite cuantificar la pérdida exacta.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe específico.
- La tabla PLE añade 19,37 GiB de disco y requiere gestión de residencia en RAM o NVMe, lo que complica el despliegue en entornos con almacenamiento limitado.
- El checkpoint tiene muy poca adopción (59 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que carece de validación comunitaria extensa.
- Aunque la licencia es Apache 2.0, el uso comercial está sujeto a las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
- Cookbook de inferencia en Arc Pro B70: https://github.com/SergiioB/intel-arc-pro-b70-inference-cookbook
- Colección XeBit para Qwen4-35B-A3B: https://huggingface.co/collections/SergiioB/xe-serve-qwen4-35b-a3b-intel-arc-battlemage-6b13db5dbb20ee56eb44363f
- Tier XeBit4.3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.3
- Tier XeBit4.9: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.9
- Tier XeBit6.1: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit6.1
- Tier XeBit8.6: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit8.6
- Tabla PLE alternativa: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
