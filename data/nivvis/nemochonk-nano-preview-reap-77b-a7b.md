# nivvis/NemoChonk-Nano-Preview-REAP-77B-A7B

## Resumen

NemoChonk-Nano-Preview-REAP-77B-A7B es una variante podada del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario nivvis. Se trata de un transformer MoE (Mixture of Experts) de 76,9B parámetros en la parte de lenguaje (81,2B en total incluyendo visión y MTP) con 7B parámetros activos por token, al que se ha aplicado una poda REAP del 20,31% de los expertos enrutados (de 512 a 408 expertos en las 28 capas MoE principales más una capa MTP).

La relevancia del modelo radica en su estrategia de compresión: mantiene los pesos nativos de Mistral en MXFP8 para el tronco y MXFP4 empaquetado para los expertos enrutados sin recuantización, reduciendo el tamaño en disco a aproximadamente 49,5 GiB (48,2 GiB de VRAM) para que quepa en 2× RTX 5090 (64 GB) o en una única GPU de 64-96 GB. Además, introduce una mejora metodológica sobre el REAP original de Cerebras: en lugar de la media por token (`sum / freq`), usa `weighted_ean_up_rms_sum`, una suma total de energía ponderada por el router y proyectada a través de `routed_expert_norm` y `W_up`, lo que reduce la divergencia Jensen-Shannon 1,91× y la KL 2,02× respecto al REAP vanilla con la misma tasa de poda.

El modelo soporta 48 idiomas, pipeline image-text-to-text, un contexto de 262.144 tokens y está orientado a despliegue con vLLM mediante un fork específico de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con MTP (Multi-Token Prediction) y componente de visión |
| Parametros totales | 81,2B (76,9B de lenguaje + visión + MTP) |
| Parametros activos | 7B |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MXFP8 (tronco) + MXFP4 empaquetado (expertos enrutados); sin recuantizacion respecto al base |
| Idiomas soportados | 48 (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (3 shards, ~49,5 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de la familia Mistral 5 (NemoChonk). La arquitectura base incluye 28 capas MoE principales más una capa MTP, con 512 expertos enrutados por capa en el modelo original. La poda REAP aplicada en esta variante reduce el número de expertos a 408 (20,31% de reducción) manteniendo la alineación con tensor parallelism hasta TP=8. El tronco conserva el formato nativo MXFP8 de Mistral y los expertos enrutados el MXFP4 empaquetado, sin recuantización, lo que preserva la fidelidad numérica del modelo base.

La metodología de poda introduce una mejora sobre el REAP original de Cerebras: sustituye la media por token (`sum / freq`) por `weighted_ean_up_rms_sum`, que calcula la suma total de la energía ponderada por el router proyectada a través de `routed_expert_norm` y `W_up` (768 → 3072) en el espacio de Gram. Este score evita que expertos raros con valores atípicos superen a expertos de alta frecuencia en un MoE de 512 expertos. La calibración se realizó sobre 1,05M tokens (512 × 2048) en 10 dominios con el formato nativo de Mistral v15. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Razonamiento con niveles configurables mediante `reasoning_effort`: `low`, `high` (por defecto) y `max`.
- Soporte de tool calling y function calling (parser `mistral` en vLLM, con `--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso mediante reasoning parser de Mistral.
- Capacidades multilingües en 48 idiomas.
- Decodificación especulativa mediante MTP con 3 tokens especulativos (`speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`).
- Capacidades de visión integradas (componente de visión incluido en los 81,2B totales).
- Soporte de contexto largo de hasta 262.144 tokens.
- Compatible con vLLM (fork específico de Mistral) y con tensor parallelism hasta TP=8.

## Casos de uso

- Atención al cliente automatizada multilingüe: el modelo puede gestionar conversaciones multi-turno en cualquiera de los 48 idiomas soportados con una ventana de 262.144 tokens, lo que permite mantener historiales largos y contexto de cliente sin truncamiento.
- Generación de código en producción: el soporte de tool calling y el reasoning parser de Mistral permiten integrar el modelo en pipelines de CI/CD para revisión de código, generación de parches y ejecución de herramientas externas mediante function calling.
- Razonamiento matemático y de dominio técnico: los benchmarks de evaluación muestran JSD muy bajos en dominios `math` (0,0012) y `swe` (0,0090), lo que indica que la poda preserva el comportamiento del modelo base en tareas de razonamiento técnico.
- Análisis de documentos con imagen: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para extracción de información y resumen.
- Despliegue en estaciones de trabajo con 2× RTX 5090: el tamaño de 48,2 GiB de VRAM (24,1 GiB por GPU en TP=2) permite ejecutar el modelo en hardware consumer/workstation Blackwell SM120 con el parche `sm120.patch` incluido.
- Agentes autónomos con contexto largo: la combinación de 262.144 tokens de contexto, MTP para decodificación especulativa y tool calling lo hace adecuado para agentes que mantienen estado extenso y ejecutan múltiples herramientas.
- Evaluación de calidad de compresión en investigación: el modelo sirve como referencia para estudiar el impacto de la poda REAP con la nueva ponderación `weighted_ean_up_rms_sum` frente a vanilla REAP en un MoE de gran escala.

## Benchmarks y rendimiento

Evaluación `eval_v3` sobre 73.728 tokens held-out, vocabulario completo de 262k frente al base Nano:

| Variante | Poda % | Disco / VRAM | JSD ↓ | KL ↓ | Top-1 ↑ | term JSD | swe JSD | math JSD | code JSD | c4en JSD | mult JSD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Nano (E=512) | 0,0% | 59,0 / 57,6 GiB | 0,0000 | 0,0000 | 100,00% | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| Vanilla REAP E=408 | 20,3% | 49,5 / 48,2 GiB | 0,0673 | 0,5275 | 80,32% | 0,0051 | 0,0162 | 0,0038 | 0,0019 | 0,0417 | 0,0707 |
| Esta release (E=408, weighted_ean_up_rms_sum) | 20,3% | 49,5 / 48,2 GiB | 0,0352 | 0,2610 | 87,73% | 0,0018 | 0,0090 | 0,0012 | 0,0013 | 0,0144 | 0,0190 |
| REAP-73B-A7B (E=384, weighted_ean_up_rms_sum) | 25,0% | 47,4 / 46,1 GiB | 0,0425 | 0,3141 | 85,94% | 0,0024 | 0,0080 | 0,0020 | 0,0022 | 0,0196 | 0,0287 |

La ponderación `weighted_ean_up_rms_sum` reduce la JSD 1,91× y la KL forward 2,02× respecto al REAP vanilla de Cerebras con la misma tasa de poda del 20,3%.

## Requisitos de hardware

- VRAM estimada: ~48,2 GiB en inferencia (24,1 GiB por GPU en TP=2).
- Tamaño en disco: ~49,5 GiB en 3 shards.
- GPU recomendadas: 2× RTX 5090 (64 GB totales) o 1× GPU de 64-96 GB. GPUs de datacenter H100/H200/B200/GB200 no necesitan el parche SM120.
- Cabe en consumer GPU: sí, en 2× RTX 5090 con el parche `sm120.patch` y CUDA 13.0+.
- Opciones de despliegue: vLLM mediante el fork `mistral/Mistral5-NemoChonk-Preview` (commit `16916ca`). No se mencionan llama.cpp, Ollama ni TGI en la documentación.
- Configuración recomendada en vLLM: `--tensor-parallel-size 2`, `--no-enable-extensible-kv-cache`, `--gpu-memory-utilization 0.94`, `--max-model-len 262144`, `--max-num-seqs 12`, `--max-num-batched-tokens 4096`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser mistral`, `--reasoning-parser mistral`, decodificación especulativa MTP con 3 tokens.
- Notas para GPU de 32 GB: `--no-enable-extensible-kv-cache` evita la reserva de 5,2 GiB al arranque; `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128` y `expandable_segments:True` evitan OOM en prefill de contexto largo. Añadir `--language-model-only` si no se necesita visión.
- Muestreo recomendado: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-Preview-REAP-77B-A7B (este) | 81,2B totales / 7B activos, E=408 | 262.144 | mistral-5-ecosystem-open-weight-license | HF nivvis | JSD 0,0352, KL 0,2610, Top-1 87,73% |
| Base Nano (mistralai/NemoChonk-Nano-95B-A7B-Preview) | 95B totales / 7B activos, E=512 | 262.144 | mistral-5-ecosystem-open-weight-license | HF mistralai | Referencia sin poda, 59,0 GiB en disco |
| NemoChonk-Nano-Preview-REAP-73B-A7B | 73B totales / 7B activos, E=384 | 262.144 | mistral-5-ecosystem-open-weight-license | HF nivvis | Poda 25,0%, 47,4 GiB, JSD 0,0425, 620K KV tokens en 2× RTX 5090 |
| NemoChonk-Flash-Preview-REAP-283B-A24B-MXFP8 | 283B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | HF nivvis | Poda 34,4%, 158,5 GiB, 2× 96 GB GPUs |

## Limitaciones y advertencias

- La poda del 20,31% de expertos implica una pérdida de calidad respecto al modelo base: Top-1 pasa de 100% a 87,73% y la JSD de 0,0000 a 0,0352 en la evaluación `eval_v3`.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación en la información disponible; al ser un modelo derivado de un base con poda, el riesgo es al menos el del modelo original.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y puede imponer condiciones para uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en producción.
- Compatibilidad de despliegue limitada: el modelo requiere el fork `mistral/Mistral5-NemoChonk-Preview` de vLLM (commit `16916ca`); el vLLM upstream no soporta Mistral 5 todavía. En GPUs SM120 (RTX 5090, RTX PRO 6000) es obligatorio aplicar `sm120.patch` y usar CUDA 13.0+.
- En GPUs de 32 GB es necesario ajustar parámetros específicos (`--no-enable-extensible-kv-cache`, `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128`, `expandable_segments:True`) para evitar OOM en prefill de contexto largo.
- El modelo base es un preview (`NemoChonk-Nano-95B-A7B-Preview`), por lo que la estabilidad de la familia puede cambiar en versiones posteriores.
- No se dispone de información sobre sesgos conocidos, limitaciones idiomáticas específicas más allá de los 48 idiomas listados, ni sobre el proceso de entrenamiento del modelo base.
- El número de descargas (37) y likes (0) indica que es una release reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nivvis/NemoChonk-Nano-Preview-REAP-77B-A7B
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release hermana REAP-73B-A7B: https://huggingface.co/nivvis/NemoChonk-Nano-Preview-REAP-73B-A7B
- Release hermana Flash REAP-283B-A24B-MXFP8: https://huggingface.co/nivvis/NemoChonk-Flash-Preview-REAP-283B-A24B-MXFP8
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Licencia: LICENSE.md (referenciado en la model card del repositorio)
