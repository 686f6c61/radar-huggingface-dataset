# theideaisthere/NemoChonk-Nano-95B-A7B-DERISKED-Sushi

## Resumen

NemoChonk-Nano-95B-A7B-DERISKED-Sushi es un empaquetado optimizado para Apple Silicon del modelo Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, que a su vez es una edición quirúrgica del mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un modelo MoE de 72 capas con 95,2B parámetros totales y 6,7B activos, con atención híbrida GDP/DSA, cabeza especulativa MTP y torre de visión Pixtral de 30 capas. El pack está diseñado para caber en un Mac de 64 GB, ocupando 49,01 GiB (52,62 GB) en disco mediante cuantización mixta: expertos enrutados en MXFP4 sin pérdida, tronco en FAST6-G1 (6,125 bpw) y cabeza, embeddings y visión en FAST8 (8,125 bpw).

La relevancia de este pack reside en que permite ejecutar un modelo de 95B con contexto de hasta 1.048.576 tokens en hardware consumer de Apple, con decodificación especulativa activa (ratio 1,97, 4,48 tok/step) y un rendimiento medido de 81,8 tok/s en decode sobre un M5 Max de 128 GB. La versión Derisked aplica 68 ediciones de pesos para eliminar sesgo de rechazo, manteniendo byte-idénticos los 57.344 expertos MXFP4, 2.081 tensores MTP y 276 tensores de visión respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral5 MoE, 72 capas, hidden 3072, 512 expertos enrutados top-10 en 28 capas, atención híbrida GDP/DSA (32 GDP + 8 DSA) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | Hasta 1.048.576 tokens (KV cache FP8 DSA + indexer FP8) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, UE8M0), FAST6-G1 (6,125 bpw, tronco), FAST8 (8,125 bpw, cabeza/embeddings/visión), BF16/F32 (routers, indexers, norms, convs) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | mistral5_lossless_v1 (pack_version 1), 31 shards, 180.200 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo mistral5 con 72 capas, dimensión oculta 3072 y 512 expertos enrutados con top-10 en 28 capas. La atención es híbrida: 32 capas GDP (linear attention) y 8 capas DSA (atención dispersa). Incorpora una cabeza especulativa MTP de 1 capa con profundidad 3, y una torre de visión Pixtral de 30 capas con 488 tensores. El checkpoint Derisked aplica 68 ediciones de pesos (21 routed_expert_up_proj BF16, 20 attention.wo BF16, 21 shared_experts.w2 + 6 attention.wo MXFP8 con qscales E8M0 recalculados) para eliminar sesgo de rechazo, manteniendo el resto de tensores byte-idénticos al original.

El empaquetado para sushi re-codifica el tronco denso (GDP, DSA, shared experts, proyecciones latentes) en FAST6-G1 a 6,125 bpw y la cabeza, embeddings y visión en FAST8 a 8,125 bpw, mientras que los expertos enrutados (41,82 GiB de los 49,01 GiB totales) se conservan en MXFP4 sin pérdida. El pack fue generado con bento 1.11.1 (pack-mistral5) el 2026-12-21. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo original.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento activado por defecto en las mediciones del harness.
- Capacidades de visión: pipeline image-text-to-text con torre Pixtral de 30 capas.
- Decodificación especulativa mediante cabeza MTP (ratio 1,97, 4,48 tok/step).
- Contexto extenso de hasta 1.048.576 tokens con KV cache FP8.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes: evaluado con 88 tareas agénticas (70/88, 79,5%).
- Capacidades multilingües: no disponible.
- Prefijo cache con speedup medido de 82,5× (TTFT warm 64 ms).

## Casos de uso

- Inferencia local en Mac de 64 GB: el pack está dimensionado para caber en 49,01 GiB, permitiendo ejecutar un MoE de 95B en Apple Silicon con sushi ≥ 1.11.1 y macOS 26.2 o superior.
- Razonamiento complejo con contexto largo: con 1.048.576 tokens de ventana y KV cache FP8, es adecuado para análisis de documentos extensos, revisiones de código de repositorios completos o investigación multi-fuente.
- Agentes autónomos: las 88 tareas agénticas evaluadas (79,5% de éxito) y la decodificación especulativa lo hacen viable para flujos multi-paso con tool calling en entornos controlados.
- Atención multimodal: la torre Pixtral de 30 capas permite tareas image-text-to-text como descripción de imágenes, extracción de información de capturas o análisis de diagramas.
- Evaluación de modelos sin sesgo de rechazo: la edición Derisked elimina sesgo de rechazo en 68 pesos, útil para investigación sobre comportamiento de modelos y comparativas controladas.
- Prototipado de pipelines de razonamiento con presupuesto de tokens: el harness core-45 con tope de 16k tokens y temperatura 0 demuestra comportamiento medible en AIME2025, GPQA Diamond, SuperGPQA y COMPSEC.
- Servicio con prefix cache: el speedup de 82,5× en TTFT warm lo hace adecuado para aplicaciones con prompts repetidos o system prompts largos.

## Benchmarks y rendimiento

Mediciones con llmprobe 0.6.18 sobre sushi 1.11.1 en Apple M5 Max de 128 GB, sampling por defecto con razonamiento activado, decode forzado a 192 tokens (2026-12-21):

| Metrica | Resultado |
|---|---|
| Agentic (88 tareas) | 70/88 (79,5%) |
| Capability deck (21 evals, 9 categorías) | 100% (strong) |
| Core-45 discriminating deck (temp 0, 16k cap) | 37/45 (82%), 3 detenidos por presupuesto |
| Conformance | 99,0% (286/289) |
| Coverage | core 9/9 · extended 13/15 · frontier 2/10 |
| Decode | 81,8 tok/s (mediana de 3) |
| Prefill | 1.974,1 tok/s (prompt 8,7k) · 2.024,1 tok/s unseen (7,1k) |
| TTFT | 210 ms |
| Speculative | ratio 1,97, 4,48 tok/step, effective |
| Predictable / novel tok/s | 139,1 / 70,8 |
| Prefix cache | TTFT warm 64 ms, speedup 82,5× |
| Batching (4 streams) | 76,7 tok/s agregado, eficiencia 0,25, serialized |
| Load drift | 81,8 → 126,0 tok/s en ~13 min (+54,0%) |
| Engine fidelity | 38,46% |

Comparativa core-45 frente al pack stock de Nano en el mismo harness y máquina:

| Fuente | Stock Nano | Derisked |
|---|---:|---:|
| AIME2025 (13) | 10/13 | 11/13 (1 detenido) |
| GPQA Diamond (16) | 13/16 | 14/16 (2 detenidos) |
| SuperGPQA (11) | 8/11 | 8/11 |
| COMPSEC (5) | 4/5 | 4/5 |

## Requisitos de hardware

- VRAM/RAM estimada: 49,01 GiB (52,62 GB) en disco; diseñado para Mac de 64 GB.
- GPU recomendadas: Apple Silicon (M5 Max de 128 GB usado en las mediciones); no se reportan datos para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no hay datos para GPUs NVIDIA consumer; el pack está orientado exclusivamente a Apple Silicon mediante el motor sushi.
- Opciones de despliegue: sushi ≥ 1.11.1 (motor nativo de Apple Silicon), macOS 26.2 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode 81,8 tok/s (mediana de 3), prefill 1.974,1 tok/s con prompt de 8,7k, TTFT 210 ms, prefix cache warm 64 ms. Batching de 4 streams: 76,7 tok/s agregado con eficiencia 0,25 (serialized). Load drift de +54,0% en ~13 min.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-DERISKED-Sushi (este) | 95,2B totales / 6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face, motor sushi |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (stock) | 95,2B / 6,7B | 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95,2B / 6,7B | 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face |

El pack stock de Nano obtiene 35/45 en el core-45 frente a 37/45 del Derisked en el mismo harness. No se dispone de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- El empaquetado es "prácticamente sin pérdida", no bit-exact; la fidelidad del motor medida es del 38,46%, lo que indica divergencias respecto a la ejecución de referencia.
- El batching de 4 streams se reporta como serialized con eficiencia 0,25, lo que limita el throughput agregado en cargas concurrentes.
- Load drift de +54,0% en ~13 min sugiere comportamiento no estacionario en ejecuciones prolongadas.
- Coverage frontier de solo 2/10: el modelo tiene cobertura limitada en tareas de frontera según el harness.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse antes de producción.
- Los idiomas soportados no están documentados en la información disponible.
- El modelo requiere sushi ≥ 1.11.1 y macOS 26.2 o superior; no hay soporte documentado para otros motores de inferencia.
- La eliminación de sesgo de rechazo mediante edición de pesos puede alterar el comportamiento en dominios sensibles; no se documentan evaluaciones de seguridad tras el derisking.
- Riesgo de alucinación: no se han publicado métricas específicas de factualidad en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria reportada.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/NemoChonk-Nano-95B-A7B-DERISKED-Sushi
- Modelo base Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Licencia: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked/blob/main/LICENSE.md
- Motor sushi: https://github.com/beamivalice/sushi
