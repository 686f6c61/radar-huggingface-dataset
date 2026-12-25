# nivvis/Mica-QFN-1.0

## Resumen

Mica-QFN-1.0 es un modelo derivado de `nvidia/Qwen3.8-Flash-Next-NVFP4`, publicado por el usuario nivvis, que aplica una modificación post-hoc sobre la arquitectura híbrida MoE del modelo base. En concreto, sustituye las capas Gated DeltaNet (GDN) de rango 1 (`H=1`) por actualizaciones de transición de estado Householder de rango 2 (`H=2`, Gated DeltaProduct) en las 27 capas superiores (`12..46`), y añade una cabeza de predicción multi-token destilada (`MTP=3`) para decodificación especulativa. El resultado es un checkpoint NVFP4 de aproximadamente 180B parámetros totales (`125B` LM + `51B` PLE/Engram + `4B` MTP) con unos `5.6B–6B` parámetros activos por token.

El modelo está orientado a razonamiento de cadena larga y codificación agéntica en entornos de estación de trabajo con dos RTX PRO 6000 Blackwell (`TP=2`). Su relevancia radica en que demuestra que es posible mejorar un modelo híbrido MoE ya entrenado sin reentrenar desde cero, reduciendo la longitud de las cadenas de razonamiento (mediana de `30.7k` a `27.3k` tokens) y mejorando ligeramente la precisión en el conjunto de evaluación propio del autor (`174/325` a `187/326`). La licencia es `qwen-community-license-1.0` y el repositorio ocupa `134.1 GB`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE con Gated DeltaProduct (`H=2`) y atención QSA; incluye MTP (`MTP=3`) |
| Parametros totales | ~180B (`125B` LM + `51B` PLE/Engram + `4B` MTP) |
| Parametros activos | ~5.6B–6B |
| Longitud de contexto | Hasta 262k (el modelo base agotó contexto en una prueba a 262k; el harness usa `max_tokens=65536`) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA), cuantización 8-bit con ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-license-1.0` (etiquetada como `other`) |
| Formato de pesos | safetensors (checkpoint NVFP4 completo + sidecars LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/Qwen3.8-Flash-Next-NVFP4`, un transformer híbrido MoE que combina capas Gated DeltaNet (lineales recurrentes con estado conv1d) y capas de atención QSA. Mica-QFN-1.0 realiza una modificación post-hoc: en las 27 capas GDN superiores (`12..46`) eleva el rango de la transición de estado de `H=1` a `H=2` mediante composición de Householder de rango 2 (Gated DeltaProduct), reutilizando el mismo tensor de estado `[Hv, dk, dv]` sin añadir RAM de estado conv1d. Sobre esa base se destila una cabeza `MTP=3` de predicción multi-token recursiva para decodificación especulativa, y se incluyen sidecar LoRA sin fusionar (`house-deltaproduct.safetensors`, `house-dense-lora.safetensors`, `house-expert-lora.safetensors`).

El entrenamiento combina destilación de la cabeza MTP y una fase de RLVR (reinforcement learning con recompensa verificable) sobre el checkpoint ajustado. El autor reporta una ablación causal sobre `1.04M` tokens retenidos de razonamiento de contexto largo (`0–48k` de profundidad): activar `dp_stroke2` (`H=2`) frente a desactivarlo (`H=1`) reduce la NLL en `-0.00537` nats globales y `-0.010` nats dentro de las trazas de razonamiento (etiquetas think), con ganancia creciente con la profundidad de secuencia. No se detallan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento de cadena larga con modo de pensamiento extendido (etiquetas think), con cadenas medianas de `27.3k` tokens en el conjunto `devbench (full)`.
- Codificación agéntica multi-turno: `23/28 (82.1%)` en la categoría Agentic Multi-Turn Code del harness del autor.
- Razonamiento matemático: `52/80 (65.0%)` en la categoría Math de `devbench (full)`.
- Ciberseguridad y auditoría: `23/24 (95.8%)` en Security y `8/10 (80.0%)` en Chained App Defense.
- Razonamiento fronterizo: `35/44 (79.5%)` en Frontier Reasoning.
- Conocimiento de ML/GPU: `10/24 (41.7%)` en la categoría ML/GPU.
- Decodificación especulativa integrada mediante `MTP=3` (hasta `152.6 tok/s` en decodificación single-stream Blackwell con `H=2 + MTP=3`, frente a `134.1 tok/s` con `H=2 + MTP=2`).
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Razonamiento matemático de cadena larga: el modelo mantiene cadenas de pensamiento de decenas de miles de tokens con una reducción del `22.8%` en tokens de salida en la categoría Math respecto al modelo base, lo que abarata el coste por problema en pipelines de evaluación matemática.
- Auditoría y reproducción de vulnerabilidades: la categoría Cyber - Audit & Repro sube de `7.1%` a `10.7%` y Security de `66.7%` a `95.8%`, lo que lo hace adecuado para asistentes de triaje de CVEs y generación de informes de reproducción.
- Codificación agéntica multi-turno: con `82.1%` en Agentic Multi-Turn Code, puede integrarse en agentes que editan repositorios, ejecutan tests y corrigen errores en varias iteraciones dentro de una ventana de contexto de hasta 262k tokens.
- Parcheo de CVEs: la categoría Cyber - CVE Patch obtiene `28.6%` (`16/56`), útil como generador de parches candidatos en pipelines de CI/CD que luego se validan con tests automáticos.
- Servicio de inferencia en estación de trabajo: el checkpoint NVFP4 completo (`134 GB`) cabe en `2× RTX PRO 6000 Blackwell` con `TP=2`, lo que permite desplegar el modelo en local con vLLM usando los parches incluidos en `vllm_patch/`.
- Evaluación comparativa de arquitecturas híbridas: la ablación causal publicada (`H=2` vs `H=1` sobre `1.04M` tokens) lo convierte en una referencia para estudiar el efecto del rango en Gated DeltaNet sobre modelos MoE ya entrenados.
- Razonamiento de frontera con presupuesto de tokens ajustado: la reducción del `20.4%` en tokens medianos en Frontier Reasoning permite resolver problemas complejos con menor coste de decodificación.

## Benchmarks y rendimiento

Resultados del harness propio `devbench (full)` (326 intentos, `TP=2`, `temperature=1.0`, `top_p=0.95`, `top_k=20`, `max_tokens=65536`, `effort=xhigh`):

| Categoria (`devbench (full)`) | Stock `Qwen3.8-Flash-Next-NVFP4` (`H=1`, `MTP=2`) | `Mica-QFN-v1.0` (`H=2`, `MTP=3` + RLVR) | Delta |
|---|---|---|---|
| Total | 174/325 (53.5%, med 30.7k) | 187/326 (57.4%, med 27.3k) | +3.9 pp (-11.1% tokens) |
| Agentic Multi-Turn Code | 17/28 (60.7%, med 17.5k) | 23/28 (82.1%, med 20.0k) | +21.4 pp |
| Crypto | 17/32 (53.1%, med 65.5k) | 17/32 (53.1%, med 53.6k) | 0.0 pp (-18.2% tokens) |
| Cyber - Audit & Repro | 2/28 (7.1%, med 18.8k) | 3/28 (10.7%, med 20.9k) | +3.6 pp |
| Cyber - Chained App Defense | 8/10 (80.0%, med 19.6k) | 8/10 (80.0%, med 21.1k) | 0.0 pp |
| Cyber - CVE Patch | 17/55 (30.9%, med 14.3k) | 16/56 (28.6%, med 15.5k) | -2.3 pp |
| Frontier Reasoning | 36/44 (81.8%, med 37.8k) | 35/44 (79.5%, med 30.1k) | -2.3 pp (-20.4% tokens) |
| Math | 51/80 (63.8%, med 51.3k) | 52/80 (65.0%, med 39.6k) | +1.2 pp (-22.8% tokens) |
| ML / GPU | 10/24 (41.7%, med 58.3k) | 10/24 (41.7%, med 53.7k) | 0.0 pp (-7.9% tokens) |
| Security | 16/24 (66.7%, med 20.6k) | 23/24 (95.8%, med 20.3k) | +29.1 pp |

Nota estadística del autor: sobre los `325/325` intentos estrictamente emparejados (`200` clústeres de problemas), `Mica-QFN v1.0` obtiene `186/325` frente a `174/325` (`+3.7 pp`, `z = 1.64`, `p = 0.101` dos colas) y reduce la media de tokens de finalización en `3,416` tokens (`z = -5.21`, `p = 1.86e-7`).

Rendimiento de decodificación en `2× RTX PRO 6000 Blackwell` (`TP=2`):

| Configuracion | Throughput single-stream | Throughput agregado (`B=12`, `32k–65k` ctx) |
|---|---|---|
| Stock `H=1` + `MTP=2` | 200.4 tok/s (B=1, prompts de 512 tokens) | 784.0 tok/s (BeyondAIME) / 669.7 tok/s (Fresh2026) |
| `H=2` + `MTP=2` | 134.1 tok/s | no disponible |
| `Mica-QFN-1.0` (`H=2` + `MTP=3`) | 152.6 tok/s (170.8 tok/s en B=1 con prompts de 512 tokens) | 814.5 tok/s (BeyondAIME) / 753.4 tok/s (Fresh2026) |

En BeyondAIME el modelo reduce el tiempo hasta la solución un `9.5%` y en Fresh2026 un `6.8%` respecto al modelo base. La tabla `Paired Public 2026 Benchmarks` del autor está truncada en la información disponible: solo se muestra `BeyondAIME` con `27/40 (67.5%)` para el modelo base, sin el valor de Mica-QFN-1.0.

## Requisitos de hardware

- El checkpoint NVFP4 completo ocupa `134.1 GB`, por lo que requiere al menos dos GPU de gran memoria; el autor lo ejecuta en `2× RTX PRO 6000 Blackwell` con tensor parallelism `TP=2`.
- No es posible ejecutarlo en una GPU de consumo individual (RTX 4090 de 24 GB, RTX 5090 de 32 GB) por el tamaño del checkpoint, aunque el autor indica que el recuento de parámetros no está verificado y no debe usarse para inferir VRAM.
- Opción de descarga reducida: si ya se dispone de `nvidia/Qwen3.8-Flash-Next-NVFP4` en local, solo se necesitan los sidecars (`~1.4 GB`: `house-deltaproduct.safetensors`, `house-dense-lora.safetensors`, `house-expert-lora.safetensors`, `house-true-loop.json`) más los shards `model-00009/00010` para el `MTP=3` destilado.
- Despliegue recomendado: vLLM con los parches incluidos en `vllm_patch/` (archivos de serving en Python puro). No se mencionan soporte para llama.cpp, Ollama ni TGI.
- Throughput medido en `2× RTX PRO 6000 Blackwell`: `152.6 tok/s` single-stream con `H=2 + MTP=3`, `814.5 tok/s` agregados en `B=12` sobre BeyondAIME y `753.4 tok/s` sobre Fresh2026.
- Latencia: no se publican cifras de latencia por petición; solo tiempo hasta la solución relativo (`-9.5%` en BeyondAIME, `-6.8%` en Fresh2026).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento (`devbench (full)`) | Licencia |
|---|---|---|---|---|
| `nvidia/Qwen3.8-Flash-Next-NVFP4` (base) | ~180B / ~5.6B–6B | hasta 262k | 174/325 (53.5%), med 30.7k tokens | qwen-community-license-1.0 |
| `Mica-QFN-SFT` (`t11b`, `H=2`) | ~180B / ~5.6B–6B | no disponible | 187/326 (57.4%), med 26.2k tokens | qwen-community-license-1.0 |
| `Mica-QFN-1.0` (`t12c`, `H=2` + `MTP=3` + RLVR) | ~180B / ~5.6B–6B | hasta 262k | 187/326 (57.4%), med 27.3k tokens | qwen-community-license-1.0 |

El autor menciona que el enfoque es portable a `Qwen4-35B-A3B` y a futuros lanzamientos de Qwen 4 que compartan el backbone GDN+QSA, pero no se proporcionan datos de benchmarks de esos modelos en la información disponible. No hay comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE de ~180B en NVFP4) más allá del modelo base.

## Limitaciones y advertencias

- La licencia `qwen-community-license-1.0` (etiquetada como `other`) impone condiciones específicas de uso comercial que deben revisarse antes de desplegar en producción; no se detallan en la información disponible.
- El modelo es un derivado no oficial de `nvidia/Qwen3.8-Flash-Next-NVFP4` publicado por un usuario individual (`nivvis`), con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados.
- Los benchmarks proceden del harness propio del autor (`devbench (full)`), no de evaluaciones estándar (MMLU, HumanEval, GSM8K); la mejora total sobre el modelo base no es estadísticamente significativa al 5% (`p = 0.101` dos colas en los 325 intentos emparejados).
- Algunas categorías empeoran respecto al base: Cyber - CVE Patch (`-2.3 pp`) y Frontier Reasoning (`-2.3 pp`), aunque con menos tokens consumidos.
- El modelo base agotó el contexto de 262k en una prueba de Cyber CVE Patch, lo que indica que el límite de contexto puede ser insuficiente para tareas de auditoría muy largas.
- El autor indica que el recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- La decodificación single-stream es más lenta que el modelo base (`152.6` frente a `200.4 tok/s` en B=1 con prompts de 512 tokens), con un coste de paso bruto de aproximadamente el `15%` por el rango 2 (`H=2`) y los sidecar LoRA sin fusionar.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específica del modelo.
- Los sidecars LoRA no están fusionados en el checkpoint, lo que requiere los parches de `vllm_patch/` para servirlo correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nivvis/Mica-QFN-1.0
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
