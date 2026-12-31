# nilp0inter/NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-head-radiance

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-head-radiance es una conversión cuantizada del checkpoint NemoChonk-Nano-95B-A7B-Preview-Derisked, derivado a su vez de Mistral AI NemoChonk-Nano-95B-A7B-Preview. Se trata de un modelo multimodal de 95.000 millones de parámetros totales con 7.000 millones activos (arquitectura MoE), con torre de visión Pixtral y capacidad image-text-to-text.

El contenedor lo publica nilp0inter en formato Radiance `.rad`, construido con Radiance 2.14.0 `rad-convert` sobre CPU usando una receta de 21 reglas IQ8R-head con `--max-spec 7`, lo que incluye el peso `mtp.draft_head.weight` en 2 bits necesario para el decodificado especulativo con acoplamiento de draft. El modelo base incorpora el tratamiento "derisked" de Blackfrost AI y está orientado a despliegue en hardware AMD mediante la librería Radiance, con decodificado especulativo MTP, cuantización W8A8 con transformada FWHT128 y expertos enmascarados en MXFP4 nativo.

Es relevante ahora porque demuestra una ruta de cuantización agresiva (int8 rotado para líneas troncales, MXFP4 para expertos enrutados, draft head en 2 bits) que reduce el peso del contenedor a 55,15 GiB manteniendo precisión bf16 en la torre de visión, normas, sesgos y embeddings, con soporte declarado para ventanas de contexto de hasta 1.048.576 tokens en la configuración de servicio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con torre de visión Pixtral y bloque MTP (multi-token prediction) |
| Parámetros totales | 95B (según nombre del modelo) |
| Parámetros activos | 7B (según nombre del modelo, A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración de servicio (`max-model-len: 1048576`) |
| Tipos de cuantización | IQ8R-head (int8 rotado FWHT128, grupo 128, escala bf16) en tronco y lineales del bloque MTP; lm_head en int8 sin rotar; expertos enrutados en OCP MXFP4 nativo; draft head MTP en 2 bits (U2); torre de visión, normas, biases y embeddings en bf16 |
| Idiomas soportados | en (inglés) |
| Licencia | mistral-5-ecosystem-open-weight-license (incluye términos de Model-as-a-Service y licencia comercial en la sección 2) |
| Formato de pesos | Contenedor Radiance `.rad` (55,15 GiB / 59.214.630.912 bytes); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo es un MoE multimodal heredado de Mistral AI NemoChonk-Nano-95B-A7B-Preview: tronco transformer denso con capas de expertos enrutados, torre de visión Pixtral para entrada de imagen, y bloque MTP (multi-token prediction) destinado a decodificado especulativo mediante acoplamiento de draft (`draft-coupling`). La versión "Derisked" aplica un tratamiento DWM (desconocido en detalle; no disponible) realizado por Blackfrost AI sobre el checkpoint original de Mistral.

Esta conversión no reentrena el modelo: es una cuantización posterior del checkpoint Derisked (revisión `1871c11f1f0132a62c12be506f7b08cff56868df`). El proceso aplica una receta de 21 reglas IQ8R-head: lineales del tronco y del bloque MTP con int8 rotado (`transform=fwht128`, `group=128`, `scale=bf16`, `clamp=sym`, `rule=search`), `output.weight` en int8 sin rotar, `mtp.draft_head.weight` en 2 bits derivado de `output.weight`, y expertos enrutados conservados byte a byte en MXFP4 nativo respecto al upstream. La torre de visión, normas, biases y embeddings permanecen en bf16. Tokenizer Tekken v15 y plantilla de chat MistralLarge5. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades
- Generación de texto y razonamiento en inglés con modo de esfuerzo de razonamiento (`reasoning_effort` configurable en `high` o `max` según la documentación del checkpoint).
- Entrada multimodal image-text-to-text mediante torre de visión Pixtral.
- Decodificado especulativo MTP con `draft-coupling`, hasta 7 tokens especulativos (`num-speculative-tokens: 7`) y profundidad adaptativa (`draft-depth: adaptive`, parada al 0.90, híbrido activado).
- Soporte de conversaciones multi-turno (`pipeline_tag: image-text-to-text`, `conversational`).
- Capacidad de contexto extendido: la configuración de servicio fija `max-model-len` en 1.048.576 tokens.
- No hay evidencia en la información disponible de soporte de tool calling, function calling o agentes multipaso.

## Casos de uso
- Atención al cliente automatizada con historial largo: el modelo admite conversaciones multi-turno y una ventana configurable de hasta 1.048.576 tokens, lo que permite mantener hilos extensos con adjuntos de imagen gracias a la torre Pixtral.
- Análisis documento-imagen en inglés: la pipeline image-text-to-text y la torre de visión en bf16 sin cuantizar (para preservar calidad visual) lo hacen adecuado para extracción y resumen de contenido visual junto a texto.
- Despliegue en clúster AMD con Radiance: el contenedor `.rad` y la configuración de servicio con `tp: 2`, `placement: expert_tiered`, `vision-tower-placement: ram` y `embedding-placement: ram` están pensados para servir el modelo en hardware AMD con memoria host limitada (flake de 6.144 MiB de pool host).
- Generación asistida con decodificado especulativo: los 7 tokens especulativos con acoplamiento de draft y profundidad adaptativa reducen la latencia de generación sin sacrificar el head de salida en bf16.
- Inferencia de largo contexto: el límite de 1.048.576 tokens con caché KV en fp8 (`kv-cache-dtype: fp8`) permite tareas de resumen sobre documentos extensos o análisis de trazas largas.
- Servicio multimodal en producción con licencia comercial: el modelo se distribuye bajo la Mistral 5 Ecosystem Open-Weight License, que incluye términos explícitos de Model-as-a-Service y comerciales en la sección 2, relevantes para despliegues gestionados.
- Evaluación comparativa de cuantizaciones: al ser una receta determinista de 21 reglas con checksums SHA-256 publicados, sirve como referencia reproducible para estudios de impacto de la cuantización IQ8R/MXFP4 frente al checkpoint en bf16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra métrica en la model card.

## Requisitos de hardware
- VRAM estimada: el contenedor ocupa 55,15 GiB en disco. La configuración de servicio recomendada usa tensor parallelism de 2 (`tp: 2`) con `placement: expert_tiered`, `kv-cache-dtype: fp8` y pool host de 6.144 MiB; no se da una cifra de VRAM por GPU en la información disponible.
- GPUs recomendadas: el modelo y la librería Radiance están etiquetados para hardware AMD. No se listan modelos concretos (Instinct, etc.) en la información disponible.
- Consumer GPU: no hay evidencia de que el modelo (55,15 GiB, tp 2) quepa en una GPU de consumo; con tensor parallelism de 2, el peso se reparte entre dos aceleradores, y no se especifica el mínimo de VRAM por dispositivo.
- Despliegue: servidor Radiance 2.14.0 (librería `radiance`), con soporte de `tp`, `tp-wire: exact`, `expert_tiered`, offload de torre de visión y embeddings a RAM host, `max-num-seqs: 8`, `max-num-batched-tokens: 4096`, `prefill-span: 4` y decodificado especulativo activado. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración activa decodificado especulativo con 7 tokens de draft, lo que debería mejorar el throughput frente a decodificado autoregresivo puro, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-head-radiance) | 95B totales / 7B activos | 1.048.576 (config de servicio) | Radiance `.rad` (IQ8R + MXFP4 + draft head 2 bits) | Mistral 5 Ecosystem Open-Weight | Hugging Face, 0 descargas, 0 likes |
| `jack-ti/NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-radiance` | 95B / 7B (mismo base) | No disponible | Radiance (mencionado como fuente de tokenizer y plantilla) | Mistral 5 Ecosystem Open-Weight | Hugging Face (revisión `71c9ff28e175cfdc7ccab3cd79f70095848827c5`) |
| `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked` | 95B / 7B | No disponible | Checkpoint bf16 (base) | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / 7B | No disponible | Checkpoint oficial Mistral | Mistral 5 Ecosystem Open-Weight | Hugging Face (revisión `9cd610c3f4de49ebdaed5ca745acee74757713d6`) |

Las alternativas comparables son, en la práctica, las distintas versiones de la misma familia: el checkpoint original de Mistral, el Derisked de Blackfrost y la conversión Radiance de `jack-ti`. La diferencia de este contenedor es la receta IQ8R-head con `--max-spec 7`, que incluye el head MTP en 2 bits para decodificado especulativo acoplado.

## Limitaciones y advertencias
- Solo soporta inglés (`language: en`). No hay evidencia de capacidades multilingües.
- No hay datos de benchmarks ni de evaluaciones de calidad tras la cuantización; el impacto de IQ8R, MXFP4 y el draft head en 2 bits sobre la precisión no está documentado.
- El modelo base es un "Preview", lo que implica que no es una versión estable de producción.
- La licencia Mistral 5 Ecosystem Open-Weight incluye términos de Model-as-a-Service y comerciales en la sección 2; es necesario revisar `LICENSE.md` antes de ofrecer el modelo como servicio.
- El contenedor es una obra derivada no oficial: no es un lanzamiento de Mistral ni de Blackfrost.
- Riesgo de bucles de razonamiento si se usan temperaturas bajas o `top_p` agresivo, según las pruebas de Blackfrost; se recomienda `temperature = 1.0`, `top_p = 1.0`, `min_p = 0.005` y `reasoning_effort` en `high` o `max`.
- Contenedores que omitan `mtp.draft_head.weight` fallan al declarar con el error `--draft-coupling on requires mtp.draft_head.weight (U2)`.
- Compatibilidad de despliegue limitada a la librería Radiance 2.14.0; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- La torre de visión y los embeddings se colocan en RAM host (`vision-tower-placement: ram`, `embedding-placement: ram`), lo que puede añadir latencia en el primer uso.
- El modelo no tiene descargas ni likes en el momento de la consulta (0/0) y su actualización es del 2026-12-31: es una publicación reciente sin validación comunitaria.
- No hay información sobre sesgos conocidos, ni sobre datos de entrenamiento del modelo original.

## Enlaces
- Repositorio Hugging Face de este modelo: https://huggingface.co/nilp0inter/NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-head-radiance
- Modelo base (Derisked): https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Conversión Radiance fuente de tokenizer y plantilla: https://huggingface.co/jack-ti/NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-radiance
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
