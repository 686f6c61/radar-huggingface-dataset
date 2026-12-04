# quant-mind/Qwen4-35B-A3B-SM86-Fast

## Resumen

Qwen4-35B-A3B-SM86-Fast es una compilación comunitaria no oficial del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario quant-mind. No se trata de un modelo nuevo entrenado desde cero, sino de una cuantización y optimización del checkpoint Qwen4-35B-A3B orientada a decodificación rápida en un solo stream sobre dos GPU RTX 3090 (arquitectura Ampere, sm_86) con vLLM 0.34.0 parcheado, tensor-parallel 2 y una ventana de contexto de 262.144 tokens.

El punto de partida es palmfuture/Qwen4-35B-A3B-GPTQ-Int4, que ya cuantiza los expertos enrutados en GPTQ INT4. Sobre esa base, el autor introduce dos cambios: un `lm_head` también en GPTQ INT4 recalibrado con 10 millones de filas de estados ocultos finales capturados del propio modelo, y una cabeza draft de 65.536 filas para el drafter MTP (multi-token prediction), de modo que cada token borrador puntúa el 26% del vocabulario en lugar de las 248.320 filas completas. La verificación sigue ejecutándose sobre la cabeza objetivo completa, por lo que la decodificación permanece exacta y solo cambia la tasa de aceptación.

La relevancia de esta ficha es doble: por un lado, documenta una receta concreta de optimización de inferencia para hardware consumer de gama alta (dos RTX 3090) con cifras medidas de throughput, VRAM y calidad; por otro, advierte de que requiere un parche sobre vLLM y de que es una build no afiliada a Qwen/Alibaba, vLLM ni palmfuture. El repositorio ocupa 65,7 GB y los pesos safetensors suman 56.957.479.571 parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, Gated DeltaNet, hyper-connections, capa MTP y encoder de vision (familia Qwen4, clase `Qwen4ExpForConditionalGeneration` / `qwen4_exp`) |
| Parametros totales | 56.957.479.571 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | 262.144 tokens (`--max-model-len 262144`) |
| Tipos de cuantizacion | GPTQ INT4, group 128, simétrico, W4A16 (expertos enrutados y `lm_head`); resto en BF16 |
| Idiomas soportados | no disponible en la model card (los benchmarks incluyen PT-BR y EN) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que combina capas de atención con Gated DeltaNet, hyper-connections, una capa MTP para decodificación especulativa y un encoder de visión. Esta compilación no reentrena el modelo: parte de una cuantización GPTQ INT4 de los expertos enrutados (40 capas × 256 expertos, group 128, simétrico) y conserva en BF16 la atención, Gated DeltaNet, expertos compartidos, routers, hyper-connections, embeddings, capa MTP, encoder de visión y una tabla n-gram de 20.000 millones de parámetros (41 GB) que se lee desde disco en tiempo de ejecución.

Las dos innovaciones técnicas son: (1) un `lm_head` en GPTQ INT4 recalibrado sobre 10,0 millones de filas de estados ocultos finales capturados mientras el modelo respondía a 8.469 prompts generados por él mismo; y (2) una cabeza draft de 65.536 filas para el drafter MTP, construida a partir de los tokens más frecuentes del mismo texto autogenerado (8,0 millones de tokens), con los ids en `mtp_draft_vocab_ids.pt`. Con el paso de borrador más barato, dos tokens draft MTP resultan rentables (en el checkpoint de origen dos empatan y tres pierden). La verificación se mantiene sobre la cabeza objetivo completa, de modo que la salida es exacta y solo se modifica la tasa de aceptación. Requiere un parche sobre dos ficheros de `vllm/models/qwen4_exp/nvidia` (`reproduce/qwen4_exp-quant-head-draft-vocab.patch`), ya que vLLM 0.34.0 de serie construye el `lm_head` sin configuración de cuantización y no tiene cabeza draft podada.

## Capacidades

- Generación de texto conversacional y continuaciones de código y prosa en un solo stream.
- Razonamiento con modos configurables mediante `reasoning_effort`: `xhigh`, `high` (por defecto), `low` y `off`.
- Tool calling / function calling, con `--enable-auto-tool-choice` y parser `qwen3_coder`; los benchmarks reportan 4/4 en llamada forzada y 10/10 en llamada opcional (10 necesarias / 10 no necesarias).
- Capacidades multimodales por herencia del modelo base (encoder de visión en BF16), aunque la model card indica "text only" en las mediciones.
- Decodificación especulativa MTP con dos tokens draft y cabeza podada de 65.536 filas.
- Soporte de contexto largo: hasta 262.144 tokens, con pruebas a 224.132 tokens de prompt.
- Capacidades multilingües parcialmente evidenciadas: los benchmarks incluyen prosa en portugués de Brasil y en inglés.

## Casos de uso

- Asistencia de código en local sobre dos RTX 3090: el modelo alcanza 221-243 tok/s en decodificación de código (temperatura 1.0 y greedy) con contexto largo, adecuado para autocompletado y generación de parches en un puesto de trabajo con hardware consumer de gama alta.
- Procesamiento de repositorios completos: con 262.144 tokens de contexto y 197-214 tok/s a 224.132 tokens de prompt, permite razonar sobre bases de código extensas sin trocear en exceso.
- Agentes con tool calling: el soporte de `--enable-auto-tool-choice` y el parser `qwen3_coder`, junto con los resultados 10/10 en llamadas opcionales, lo hacen apto para pipelines de agentes que invocan herramientas de shell o APIs.
- Generación de documentación técnica multilingüe: los benchmarks en PT-BR y EN y el modo `reasoning_effort` permiten ajustar profundidad de razonamiento según la tarea.
- Servicio de inferencia de un solo stream con vLLM: con `--max-num-seqs 1` y KV pool de 714.434 tokens en TP2, encaja en escenarios de baja concurrencia y alta latencia tolerable (30 s hasta el primer token en prefill frío de 224.132 tokens).
- Evaluación y reproducción de recetas de cuantización: el repositorio incluye `reproduce/` con plugin de captura, constructores de cabeza y draft-head, constructor de vocabulario y scripts de benchmark y gates, útil para investigadores que quieran replicar la metodología.
- Prototipado de decodificación especulativa MTP: sirve como referencia práctica de cómo podar la cabeza draft y medir el impacto en tasa de aceptación y throughput.

## Benchmarks y rendimiento

Datos medidos por el autor sobre dos RTX 3090 a 270 W, PCIe P2P sin NVLink, TP2, KV cache fp8, texto, un stream, runtime HyperQwen `de39ebdf` (vLLM 0.34.0 + parches):

| Metrica | Fuente (1 draft token) | Esta build (2 draft tokens) |
|---|---|---|
| Código T 1.0 (tok/s) | 181,0 / 177,4 | 221,4 |
| Código greedy (tok/s) | 191,1 / 191,7 | 243,6 |
| Prosa PT-BR (tok/s) | 176,0 / 173,2 | 214,3 |
| Prosa EN (tok/s) | 173,1 / 168,9 | 211,3 |
| Geomean (tok/s) | 180,2 / 177,6 | 222,3 |
| Drafts aceptados | 81% / 79% | 62% |

| Metrica adicional | Valor |
|---|---|
| Decodificación a prompt de 224.132 tokens | 197-214 tok/s (cuatro ejecuciones) |
| Prefill frío de 224.132 tokens | ~7.400 tok/s, 30 s hasta el primer token |
| KV pool en TP2 | 714.434 tokens |
| VRAM pico | 18,9 / 18,8 GiB con `--gpu-memory-utilization 0.82` |
| Pesos residentes en GPU | 11,78 GiB por tarjeta |

| Calidad | Fuente | Esta build |
|---|---|---|
| Perplejidad, 36.465 tokens de Go | 2,2504 | 2,2545 (+0,18%) |
| Acuerdo top-1 con la fuente | — | 96,7% |
| GSM8K, 200 preguntas, greedy | 197 | 198 |
| Copia verbatim de 10 ficheros, greedy | 9 | 9 (falla el mismo) |
| Tool call forzada con comando hostil | 4/4 | 4/4 |
| Tool call opcional (10/10) | 9 + 1 malformada / 10 | 10 / 10 |

El autor reporta aproximadamente +24% sobre el checkpoint de origen y +13,9% en una ejecución pareada solo con los cambios de cabeza (un draft token en ambos lados, 3 ejecuciones cada uno), con prefill frío y tiempo hasta el primer token sin cambios.

## Requisitos de hardware

- VRAM estimada: 18,9 / 18,8 GiB pico por tarjeta con `--gpu-memory-utilization 0.82`; pesos residentes en GPU de 11,78 GiB por tarjeta en TP2.
- GPU recomendadas: dos RTX 3090 (Ampere, sm_86) a 270 W, PCIe P2P sin NVLink, que es el hardware objetivo de la build.
- Cabe en GPU consumer: sí, en dos RTX 3090; no se documenta funcionamiento en una sola tarjeta.
- Almacenamiento: el repositorio ocupa 65,7 GB y la tabla n-gram de 41 GB se lee desde disco en tiempo de ejecución (`disk_offload`), por lo que se recomienda NVMe.
- Opciones de despliegue: vLLM 0.34.0 con el parche `reproduce/qwen4_exp-quant-head-draft-vocab.patch`; el autor midió sobre la build HyperQwen `de39ebdf`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 221-243 tok/s en decodificación de código, 211-214 tok/s en prosa, 197-214 tok/s a contexto de 224.132 tokens; prefill frío de ~7.400 tok/s y 30 s hasta el primer token en ese contexto.
- Configuración de servicio clave: `--tensor-parallel-size 2`, `--distributed-executor-backend mp`, `--dtype bfloat16`, `--max-model-len 262144`, `--max-num-seqs 1`, `--max-num-batched-tokens 4096`, `--kv-cache-dtype fp8`, `--language-model-only`, `--speculative-config '{"method":"mtp","num_speculative_tokens":2,"index_share_for_mtp_iteration":true}'`, `--enable-prefix-caching`.
- Variables de entorno: `CUDA_DEVICE_ORDER=PCI_BUS_ID` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:False` (este último ligado al custom all-reduce de vLLM en TP2; con `--disable-custom-all-reduce` se deja el allocator por defecto).
- Comprobaciones en el log de arranque: debe mostrar `Qwen4 MTP drafter uses a 65536-token draft head` y `Using MARLIN WNA16 MoE backend`; `MTP_DRAFT_VOCAB=0` revierte a la cabeza completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SM86-Fast (esta build) | 56.957.479.571 totales | 262.144 | GPTQ INT4 W4A16 + BF16 parcial | apache-2.0 | Hugging Face, requiere parche vLLM |
| palmfuture/Qwen4-35B-A3B-GPTQ-Int4 (fuente) | no disponible | no disponible | GPTQ INT4 en expertos enrutados | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 original | no disponible | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks de los modelos base o de la fuente más allá de las comparaciones internas del autor (perplejidad, GSM8K, acuerdo top-1 y throughput), por lo que no se pueden ofrecer comparativas frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Build comunitaria no oficial: no está afiliada a Qwen/Alibaba, vLLM ni palmfuture; el autor lo declara explícitamente.
- Requiere un vLLM parcheado: vLLM 0.34.0 de serie no construye el `lm_head` con configuración de cuantización ni tiene cabeza draft podada; sin el parche el modelo no funciona como se describe. El parche se probó sobre la build HyperQwen, no sobre stock 0.34.0.
- Los números se midieron solo en la build HyperQwen `de39ebdf`; el autor indica que stock 0.34.0 con el parche no se ejecutó.
- Licencia apache-2.0, que en principio permite uso comercial, pero conviene verificar la licencia del modelo base y del checkpoint fuente antes de producción.
- Idiomas soportados no declarados en la model card; las evidencias se limitan a PT-BR y EN en los benchmarks, sin garantías para otras lenguas.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad; la perplejidad y el acuerdo top-1 no miden veracidad.
- La cuantización introduce una degradación pequeña pero medible: +0,18% de perplejidad y 96,7% de acuerdo top-1 con la fuente.
- La tasa de aceptación del drafter baja del 81%/79% al 62%, lo que implica más verificaciones por token generado; el beneficio neto depende del hardware y del tipo de prompt.
- La tabla n-gram de 41 GB se lee desde disco en tiempo de ejecución: sin NVMe la latencia puede degradarse notablemente.
- Configuración pensada para un solo stream (`--max-num-seqs 1`); no se documenta comportamiento con alta concurrencia.
- Las mediciones son de texto; aunque el modelo base incluye encoder de visión, la build se midió con `--language-model-only`.

## Enlaces

- Hugging Face: https://huggingface.co/quant-mind/Qwen4-35B-A3B-SM86-Fast
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint fuente: https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4
- Runtime HyperQwen: https://github.com/syv-ai/HyperQwen
- Parche vLLM: `reproduce/qwen4_exp-quant-head-draft-vocab.patch` (dentro del repositorio)
- Procedencia y receta: `PROVENANCE.md` (dentro del repositorio)
- Scripts de reproducción: `reproduce/` (dentro del repositorio)
