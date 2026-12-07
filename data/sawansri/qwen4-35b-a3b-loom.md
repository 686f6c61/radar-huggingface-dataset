# sawansri/Qwen4-35B-A3B-loom

## Resumen

Qwen4-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` más una tarjeta `model.json`) generado por el usuario sawansri a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su cuantización `UD-Q4_K_XL`. No es un modelo nuevo: es un artefacto de empaquetado y optimización de inferencia para el runtime Loom sobre hardware AMD, concretamente una APU Ryzen AI Max+ 395 "Strix Halo" con GPU integrada Radeon 8060S (gfx1151). El modelo subyacente es un Qwen4 de 35 mil millones de parámetros totales con 3 mil millones activos (arquitectura MoE, según el nombre A3B) y capacidades multimodales de imagen-texto.

La relevancia de este paquete es de ingeniería de sistemas más que de modelado: incluye decodificación especulativa mediante MTP (multi-token prediction), un preset `vision-mtp` y mediciones comparativas frente a llama.cpp ROCm y llama.cpp Vulkan sobre el mismo GGUF. Según la model card, Loom alcanza 93,1 tok/s en decodificación de prompt corto frente a 51,4 tok/s de llama.cpp ROCm (+72 %), y 3.359,9 tok/s en prefill de 2k frente a 1.100,8 tok/s (+205 %).

El repositorio tiene un tamaño de 0,0 GB, lo que sugiere que los pesos no están alojados directamente o se materializan al vuelo mediante `loom-fetch`. La licencia declarada es Apache 2.0, heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto (según nombre A3B y pipeline image-text-to-text) |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre A3B) |
| Longitud de contexto | Hasta 73.728 tokens en la configuración de referencia de llama.cpp (`-c 73728`); no confirmado como máximo del modelo |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (checkpoint empaquetado); borrador MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards: `Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf`), empaquetado como artefacto `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos de 35B parámetros totales y 3B activos, con torre visual para entrada de imagen (pipeline `image-text-to-text`). El paquete Loom no modifica los pesos: envuelve el GGUF de Unsloth en programas `.loom` y una tarjeta de modelo para el runtime Loom sobre ROCm/IREE. Incluye un preset `vision-mtp` que combina capacidades multimodales con decodificación especulativa.

La innovación técnica central del paquete es el uso de MTP (multi-token prediction) como mecanismo de decodificación especulativa: se emplea un borrador `mtp-Qwen4-35B-A3B-Q8_0.gguf` con profundidad de borrador 3 en Loom, alcanzando una tasa de aceptación de tokens del 69 % (72 % en la medición de prompt corto). El runtime Loom se sirve con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo pero reduce latencia. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y conversación multi-turno vía API compatible con OpenAI (`/v1/chat/completions`).
- Entrada de imagen junto con texto (image-text-to-text), con preset específico `vision-mtp`.
- Modo de razonamiento opcional, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Decodificación especulativa con MTP para acelerar la generación.
- Servicio concurrente: la configuración de referencia soporta 4 streams paralelos (`-np 4`).
- Contexto largo: la configuración medida usa hasta 73.728 tokens de ventana en llama.cpp.
- Idiomas soportados: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o multi-step reasoning: no disponible.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: desplegar un modelo MoE de 35B con capacidades de visión en un equipo de sobremesa con Ryzen AI Max+ 395 y 128 GB de memoria unificada, usando `loom-serve` con el preset `vision-mtp` y obteniendo 93 tok/s de decodificación.
- Procesamiento de documentos largos: el prefill medido de 3.359 tok/s a 2k y 3.276 tok/s a 32k permite ingerir documentos extensos con latencia de prompt reducida, adecuado para resumen y extracción sobre contratos o informes.
- Asistentes con entrada visual: clasificación y descripción de imágenes combinadas con texto conversacional, aprovechando el pipeline image-text-to-text y el preset de visión.
- Servicio multi-usuario ligero: con 4 streams agregados (~101 tok/s sin borrador según la línea de llama.cpp, valor de referencia del mismo hardware), puede atender un pequeño equipo interno mediante la API compatible con OpenAI.
- Evaluación comparativa de runtimes: usar el paquete como banco de pruebas reproducible de Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y los mismos prompts.
- Prototipado de decodificación especulativa: experimentar con profundidad de borrador MTP y medir tasas de aceptación (69 % reportado) para ajustar latencia en producción.

## Benchmarks y rendimiento

Mediciones sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Ubuntu 24.04, modo de 123 W, mismo GGUF en todos los motores. Medianas de 1 a 3 sesiones.

| Métrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 51,4 | 93,1 (IC 95 %: 90,6–94,5; aceptación 72 %) | +72 % | 149,8 | 62 % | 54,0 |
| Decode tok/s, contexto 32k | 42,4 | no medido | — | 137,8 | — | 45,5 |
| Prefill tok/s, documento 2k | 1.100,8 | 3.359,9 | +205 % | 8.329,1 | 40 % | 934,8 |
| Prefill tok/s, documento 8k | 1.125,8 | 3.328,0 | +196 % | 8.103,8 | 41 % | 976,5 |
| Prefill tok/s, documento 32k | 960,2 | 3.276,1 | +241 % | 8.060,5 | 41 % | 866,9 |
| 4 streams, agregado tok/s (sin borrador) | 101,3 | no medido | — | 190,9 | — | 101,0 |
| Tokens borrador aceptados (especulativa) | — | 69 % | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU objetivo: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151, Strix Halo), con memoria unificada; el paquete está generado y medido en ese hardware.
- AMD Radeon AI PRO R9700 (gfx1201, 32 GB): no soportada por este paquete; las variantes de kernel RDNA4 están en progreso y no validadas a fecha de 3 de diciembre de 2026 según el autor.
- VRAM/memoria estimada: no disponible de forma explícita; un GGUF Q4_K_XL de 35B requiere aproximadamente 18–22 GB, pero no se confirma en la información.
- Despliegue: `loom-serve` con `--preset=vision-mtp`; requiere `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch` para materializar el paquete.
- Host estándar con memlock de 8 MiB: arrancar con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o elevar `ulimit -l`.
- Throughput medido: 93,1 tok/s decode (prompt corto), 3.359,9 tok/s prefill (2k), 3.276,1 tok/s prefill (32k) en el hardware de referencia a 123 W.
- No se dispone de datos de latencia ni throughput en otras GPU (NVIDIA, A100, H100, RTX 4090).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-loom | 35B totales / 3B activos | hasta 73.728 tokens (config. medida) | Apache 2.0 | Hugging Face (paquete Loom) | Optimizado para Strix Halo con Loom y MTP |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Checkpoint base sin empaquetar; sirve en llama.cpp, Ollama, etc. |
| llama.cpp ROCm/Vulkan sobre el mismo GGUF | 35B totales / 3B activos | 73.728 tokens en la config. medida | Apache 2.0 (software) | Amplia | Referencia de rendimiento: 51,4 tok/s decode, 1.100,8 tok/s prefill 2k |

No se dispone de comparación con otros modelos de la misma categoría (por ejemplo, otros MoE de ~30-40B) en la información proporcionada.

## Limitaciones y advertencias

- El paquete está diseñado y medido exclusivamente para AMD Strix Halo (gfx1151); no hay validación en RDNA4 ni en GPU NVIDIA.
- El repositorio ocupa 0,0 GB: los pesos probablemente no están alojados y dependen de `loom-fetch` y del checkpoint de Unsloth; verificar disponibilidad antes de desplegar.
- Las mediciones comparativas usan 1 a 3 sesiones y configuraciones por defecto sin barrido de ajustes; los márgenes pueden no reproducirse en otros entornos.
- El baseline de llama.cpp se midió el 3 de diciembre de 2026 y Loom se re-midió ese mismo día; las condiciones de energía (123 W) difieren de los runners de AMD DevLab (85 W).
- No hay datos publicados de sesgos, tasas de alucinación ni evaluación de calidad del modelo subyacente.
- Idiomas soportados no confirmados; no asumir cobertura multilingüe amplia.
- Licencia Apache 2.0 permite uso comercial, pero el paquete Loom y el runtime `hrx-loom` tienen sus propias condiciones que deben revisarse.
- El modo de espera activa (`completion_spin_ns=4294967295`) consume CPU durante la inferencia; puede afectar a despliegues con CPU limitada.
- En hosts con memlock de 8 MiB es necesario un arranque especial vía `systemd-run` o elevar `ulimit -l`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sawansri/Qwen4-35B-A3B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
