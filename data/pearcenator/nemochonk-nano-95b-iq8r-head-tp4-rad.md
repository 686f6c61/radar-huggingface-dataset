# Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD

## Resumen

NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD es un contenedor de pesos cuantizados en formato `.rad` (Radiance) del modelo multimodal Mistral 5 Nano, derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario Pearcenator, no Mistral AI: es una receta de conversion y empaquetado orientada a inferencia en aceleradores AMD RDNA4 (`gfx1201`) bajo ROCm 10.1 y Clang 24, preparada para despliegue con paralelismo tensorial de grado 4 (TP4) sobre cuatro GPUs R9700 de 32 GB.

El modelo base es una arquitectura Mixture-of-Experts con 100,16 B de parametros totales y aproximadamente 6,7 B activos por token, e incorpora una torre de vision Pixtral de 30 capas y una cabeza MTP (multi-token prediction) para decodificacion especulativa. El contenedor empaqueta los expertos enroutados en MXFP4 nativo, el tronco y la MTP en IQ8R con rotacion `group=128`, y la cabeza LM en `int8`, todo ello con un total de 58,98 GB (54,93 GiB), es decir, 4,71 bits por peso.

Su relevancia practica es la de permitir servir un MoE de ~100 B con ventana de contexto de hasta 512K tokens y capacidades de vision y tool calling sobre hardware AMD de consumo profesional, con verificacion de calidad frente a un oraculo BF16 y metricas de rendimiento publicadas para 4x R9700.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atencion latente (`ffn_latent_out`), torre de vision Pixtral y cabeza MTP |
| Parametros totales | 100,16 B (95,2 B activos+MoE, segun la model card; 100,16 B con MTP y vision) |
| Parametros activos | 6,7 B |
| Longitud de contexto | Hasta 524.288 tokens (512K) segun el preset TP4 publicado |
| Tipos de cuantizacion | MXFP4 nativo (expertos enrutados), IQ8R `group=128` con `gdp_out` rotado (tronco y MTP), `int8` `group=128` (cabeza LM), BF16 (normas, embeddings, torre de vision); 4,71 bpw |
| Idiomas soportados | no disponible (la model card no publica lista de idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | Contenedor `.rad` (Radiance), 58.977.361.920 bytes, mas `nemochonk-draft-vocab.txt` para la cabeza draft MTP |
| Libreria asociada | radiance |
| Tarea | image-text-to-text (multimodal con tools) |
| Repo | 118,0 GB en disco, 8.389 descargas, creado 18/12/2026, actualizado 28/12/2026 |

## Arquitectura y entrenamiento

El contenedor no incluye un entrenamiento propio: es una conversión cuantizada de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La arquitectura del base es Mixture-of-Experts con 512 expertos enrutados, procesados con reparto por anchura (`expert-split: width`) en TP4, un tronco con proyecciones `gdp_out` y `ffn_latent_out`, y una torre de vision Pixtral de 30 capas en BF16 que admite entrada imagen+texto. Además, el modelo dispone de una cabeza MTP de predicción multi-token que se usa como borrador en decodificación especulativa, acoplada al tronco (`draft-coupling: on`).

La innovación técnica del contenedor es la adaptación de la receta de cuantización a TP4: las recetas IQ8R estándar con `group=256` fallan al arrancar en 4 GPUs porque `gdp_out` (`K = 1.536`) se shardea a `K / 4 = 384` por tarjeta y `384 % 256 != 0`. Usando `group=128` rotado sobre `*blk.*.gdp_out.weight` se mantiene el WMMA `i8a8h` activo en TP1, TP2 y TP4. Se cuantizan además `ffn_latent_out`, `ffn_down_shexp`, `mtp.blk.72.*` y `output.weight`, y se añade una lista de vocabulario draft de 65.536 IDs de tokens ordenados por frecuencia (con `49.152` por defecto en servicio), lo que reduce las lecturas de la cabeza MTP unas 10,7 veces sin pérdida en la verificación del tronco. La model card no detalla datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es `image-text-to-text`; la model card indica reconocimiento de imágenes con la torre Pixtral verificado.
- Razonamiento con control de esfuerzo: template `mistrallarge5.jinja` con niveles `low`, `high` y `max` de `reasoning_effort`, más un mapa de equivalente a valores de cliente OpenAI (`off`, `none`, `minimal`, `medium`, `auto`, `xhigh`).
- Tool calling estructurado: salida con marcador `[TOOL_CALLS]` verificada en las pruebas publicadas.
- Decodificación especulativa con MTP: cabeza draft acoplada con `num-speculative-tokens: 4` y `draft-verify: traversal`.
- Agentes y razonamiento multi-paso: soportado por el contexto de 512K y la decodificación especulativa con aceptación adaptativa (`draft-depth: adaptive`).
- Multilingüe: no disponible (sin lista de idiomas publicada); la plantilla de chat se denomina `mistrallarge5`.
- Capacidades específicas de servicio: caché de prefijos de 16.384 MiB, reanudación de prefijo `nearest`, `kv-cache-dtype: fp8` y `max-num-seqs: 16`.

## Casos de uso

- Atención al cliente automatizada con imágenes adjuntas: el modelo acepta entrada imagen-texto y mantiene conversaciones multi-turno con 512K tokens de ventana, lo que permite adjuntar capturas o documentos largos y mantener el historial completo sin truncar.
- Generación de código asistida en producción: el preset publicado rinde 392,7 tok/s en la categoría `code` y 426,7 tok/s en `file_edit`, y soporta `[TOOL_CALLS]` para invocar herramientas de edición y compilación dentro de pipelines de CI/CD.
- Edición de ficheros y parches automatizados: con la cabeza MTP y 4 tokens especulativos, la categoría `file_edit` alcanza 426,7 tok/s, adecuada para agentes que reescriben ficheros completos en bucles cortos.
- Servicio de razonamiento sobre documentación extensa (RAG de contexto largo): el prefill en frío de 64K rinde 12.784,8 tok/s y el prefijo se cachea (16.384 MiB), por lo que el coste de reutilizar un mismo documento entre consultas baja apreciablemente.
- Asistentes matemáticos y de análisis estructurado: 395,7 tok/s en `math` y 426,5 tok/s en `json`, útil para pipelines que exigen salida JSON estricta o resolución simbólica con tool calling.
- Despliegue on-premise sobre hardware AMD: al estar empaquetado para RDNA4 `gfx1201` con ROCm 10.1 y TP4, encaja en entornos que no pueden usar GPUs NVIDIA y aun así necesitan un MoE de ~100B con visión.
- Evaluación de modelos por investigadores: la model card publica verificación frente a un oráculo BF16 (KLD, acuerdo top-1, perplejidad) y 300/300 respuestas idénticas en greedy, lo que sirve como línea base reproducible para medir degradación por cuantización.
- Clasificación y extracción multimodal de imagen+texto a escala: la torre de visión se puede colocar en RAM (`vision-tower-placement: ram`), liberando VRAM para pesos y KV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU o HumanEval en la información disponible. La model card sí publica métricas de calidad frente al oráculo BF16 y de rendimiento del sistema de servicio:

| Metrica de calidad (vs oraculo BF16, 539 posiciones, 16 docs) | Valor |
|---|---|
| KLD media | 0,008149 nats (objetivo <= 0,035) |
| Acuerdo top-1 | 94,25 % |
| Perplejidad | 14,2059 frente a 14,0727 (1,0095x) |
| Determinismo TP4 | 300/300 respuestas greedy idénticas |
| Verificacion multimodal y tools | Pixtral y `[TOOL_CALLS]` correctos |

| Metrica de servicio (4x R9700 TP4, 210 W, -70 mV, ctx 512K) | Valor |
|---|---|
| Decodificacion combinada | 377,5 tok/s |
| Por categoria | file_edit 426,7 / json 426,5 / math 395,7 / code 392,7 / summarization 390,5 / reasoning 326,7 / prose 324,5 / chat 324,2 tok/s |
| TTFT p50 | 41,1 ms |
| Actualizacion de stream | p50 7,0 ms, p99 9,3 ms |
| Concurrencia | c=4: 747,2 tok/s; c=8: 943,6 tok/s agregados (48/48 OK) |
| Prefill en frio | 2K 10.471,6 / 8K 12.577,9 / 16K 12.842,4 / 32K 12.874,5 / 64K 12.784,8 tok/s |

## Requisitos de hardware

- VRAM estimada: 58,98 GB de pesos en total. Configuración publicada `all_vram` en 4x R9700 32 GB: aproximadamente 13,0 GiB de pesos por tarjeta con la torre de visión en RAM, más espacio para KV FP8 hasta 512K de contexto y 96 MiB de margen (`gpu-headroom-mib`).
- Configuración alternativa: 2x R9700 32 GB más 128 GB de RAM con `expert_tiered` (expertos enroutados por niveles entre VRAM y RAM).
- GPU compatibles: la receta está dirigida específicamente a AMD RDNA4 `gfx1201` (R9700); requiere ROCm 10.1, Clang 24, ABI 53 y Radiance v2.13.0 con TP4-Lab. No se documenta soporte para NVIDIA ni para otras gamas de AMD.
- Cabe en GPU de consumo: sí, repartido entre varias tarjetas (cuatro R9700 de 32 GB, o dos más RAM); no cabe en una única GPU de consumo.
- Opciones de despliegue: servidor propio Radiance (`configs/nemochonk-nano-tp4-allvram.yaml`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput: TTFT p50 de 41,1 ms, actualización de stream p50 7,0 ms, 377,5 tok/s de decodificación combinada y 943,6 tok/s agregados con 8 secuencias concurrentes, medidos con BetterBench `26.12.2.2` bajo límite estricto de 210 W y -70 mV.
- Avisos del autor para multi-GPU RDNA4: mantener `mistrallarge5.shortcut-overlap: "off"` y `mistrallarge5.weight-prefetch: "off"` para evitar bloqueos de arbitraje de doble cola en el MES.

## Comparativa con modelos similares

No se han publicado datos comparativos frente a otros modelos en la información disponible. La única referencia interna es el modelo base:

| Modelo | Parametros | Contexto | Relevancia | Licencia |
|---|---|---|---|---|
| NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD (este) | 100,16 B totales / 6,7 B activos | 512K (hasta 524.288 en el preset) | Cuantizado MXFP4/IQ8R/int8 a 4,71 bpw, 58,98 GB | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 100,16 B con MTP y vision | no disponible | Oracilo de comparación BF16; KLD 0,008149 nats frente a este | mistral-5-ecosystem-open-weight-license |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo propio de Pearcenator: es una conversión cuantizada del preview de Mistral. Los sesgos del modelo base no se evalúan en la ficha.
- Cuantización con pérdida controlada: acuerdo top-1 del 94,25 % y perplejidad 1,0095 veces la del oráculo BF16. En tareas sensibles a la precisión, conviene validar antes de pasar a producción.
- Riesgo de alucinación inherente a modelos generativos; no se publican evaluaciones de factibilidad ni de sesgo.
- Idiomas soportados no documentados: no hay lista de cobertura lingüística en la model card, por lo que el comportamiento fuera del inglés o de los idiomas de entrenamiento de Mistral no está garantizado.
- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license` con fichero `LICENSE.md` propio y etiqueta `other`. Hay que revisar los términos concretos antes de uso comercial; el texto no se reproduce en la información disponible.
- Acoplamiento fuerte al stack: requiere Radiance v2.13.0 + TP4-Lab, ROCm 10.1, Clang 24, ABI 53 y GPUs RDNA4 `gfx1201`. No hay ruta de despliegue documentada para NVIDIA ni para otras generaciones de AMD.
- Restricciones de la plantilla de chat: `mistrallarge5.jinja` acepta solo `low`, `high` o `max` en `reasoning_effort`. Sin `reasoning-effort-map`, clientes compatibles con OpenAI que envíen `off`, `none`, `minimal`, `medium`, `auto` o `xhigh` reciben HTTP 400.
- Limitación específica de TP4: las recetas IQ8R con `group=256` rompen el arranque en 4 GPUs por la partición de `gdp_out` (`384 % 256 != 0`), lo que exige el formato `group=128` rotado de este contenedor.
- Consumo energético y térmico: los números de rendimiento publicados se midieron con límite estricto de 210 W y -70 mV por tarjeta; sin ese ajuste el rendimiento puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del stack de servicio: https://github.com/Pearcenator/RadianceTP4-Lab
- Ficheros citados dentro del repo del modelo: `SHA256SUMS.txt`, `configs/nemochonk-nano-tp4-allvram.yaml`, `nemochonk-draft-vocab.txt`, `LICENSE.md`
- Papers, blogs y demos: no disponible
