# orca-zhang/SonicJev-2B

## Resumen

SonicJev-2B es un modelo de decisión multimodal y enrutamiento de herramientas (tool routing) desarrollado por orca-zhang, destilado del modelo Cloudflare/clef-2 (57B) sobre un backbone Qwen3.5-2B. No es un modelo generativo de propósito general, sino un clasificador de decisiones diseñado para edge AI: recibe una entrada (texto o imagen) y devuelve una ruta de herramienta o una categoría de decisión en una sola pasada.

El modelo se distribuye en formato GGUF con cuantización mixta de precisión guiada por sensibilidad ARQ (plan IQ2_XS, 2,75 bpw), lo que reduce el peso a 902,5 MiB más 637,3 MiB del proyector multimodal (`mmproj`). Está pensado para despliegues en dispositivos con recursos muy limitados donde no cabe un LLM completo pero sí se necesita enrutamiento fiable entre herramientas o clasificación multimodal.

Su relevancia actual radica en la combinación de destilación desde un modelo grande (57B) a un backbone de 2B con cuantización agresiva, manteniendo un 63,6% en tool-routing y un 95% en decisión visual sobre benchmarks no vistos, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-2B) con proyector multimodal |
| Parámetros totales | 1.881.825.088 (~1,88B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ARQ IQ2_XS (plan 2,75 bpw), IQ3_XS (plan 3,55 bpw para la variante 0.8B) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo + `mmproj` en f16) |

## Arquitectura y entrenamiento

El modelo parte de un backbone Qwen3.5-2B y se obtiene mediante destilación desde Cloudflare/clef-2 (57B), un modelo de decisión de gran tamaño. La destilación transfiere la capacidad de enrutamiento de herramientas y clasificación de decisiones a un backbone mucho más pequeño. Adicionalmente incorpora un proyector multimodal (`mmproj`) que permite procesar entradas de imagen junto con texto.

La compresión se realiza con ARQ (Sensitivity-Guided Mixed-Precision Quantization), una técnica de cuantización mixta que asigna precisión según la sensibilidad de cada capa. Para el 2B se usa un plan IQ2_XS de 2,75 bits por peso, lo que lleva el GGUF a 902,5 MiB. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Enrutamiento de herramientas (tool routing): selecciona la herramienta adecuada entre un conjunto dado en una sola pasada.
- Clasificación de decisiones generales sobre texto (evaluado en `ag_news` y `sst2`).
- Clasificación de decisiones sobre imagen (evaluado en `beans` y `cifar10`).
- Procesamiento multimodal texto+imagen mediante el proyector `mmproj`.
- Inferencia en una sola pasada, orientada a baja latencia en dispositivos edge.
- Compatible con `llama.cpp` / `llama-server` y con el cliente `mocon`.
- No es un modelo conversacional generativo de propósito general: su salida es una decisión o ruta, no texto libre extenso.

## Casos de uso

- Enrutamiento de herramientas en asistentes locales: dado un mensaje del usuario y un catálogo de herramientas, el modelo devuelve qué herramienta invocar. Adecuado porque está específicamente destilado y evaluado en tool-routing (7/11 en `eval.json`).
- Clasificación de intención en dispositivos edge: en un asistente de voz o chat embebido, decide si la consulta es búsqueda, cálculo, control de dispositivo, etc., con 902 MiB de peso.
- Decisión visual en cámaras inteligentes: clasifica imágenes entrantes (tipo `beans`/`cifar10`) en una pasada, con 95% de acierto en decisión visual, apto para Raspberry Pi o dispositivos con poca VRAM.
- Filtrado y enrutamiento de tickets en pipelines de soporte: clasifica texto entrante (`ag_news`/`sst2`-style) para dirigirlo al departamento o herramienta correcta, con 80% en decisión general.
- Pre-filtro en pipelines de agentes: actúa como router barato antes de invocar un LLM grande, reduciendo coste y latencia al decidir qué sub-agente o herramienta usar.
- Clasificación multimodal en borde para moderación o etiquetado: combina texto e imagen en una sola inferencia para decidir categoría o acción.

## Benchmarks y rendimiento

| Modelo | Base | Cuantización ARQ | GGUF | `mmproj` | Tool-Route (`eval.json`) | Decisión general (`ag_news`+`sst2`) | Decisión visual (`beans`+`cifar10`) |
|---|---|---|---|---|---|---|---|
| SonicJev-0.8B | Qwen3.5-0.8B | IQ3_XS (3,55 bpw) | 448,2 MiB | 195,5 MiB | 6/11 (54,5%) | 17/20 (85,0%) | 20/20 (100,0%) |
| **SonicJev-2B** | Qwen3.5-2B | IQ2_XS (2,75 bpw) | 902,5 MiB | 637,3 MiB | 7/11 (63,6%) | 16/20 (80,0%) | 19/20 (95,0%) |
| SonicJev-4B | Qwen3.5-4B | IQ2_XS (2,65 bpw) | 1784,1 MiB | 641,3 MiB | 7/11 (63,6%) | 15/20 (75,0%) | 19/20 (95,0%) |

Los resultados proceden de benchmarks no vistos según la model card. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,9 GB para el GGUF del modelo más ~0,64 GB del `mmproj`, en torno a 1,5-2 GB en total con overhead de contexto.
- Cabe en GPUs consumer de gama baja y en CPU: RTX 3060, GTX 1650, integradas con suficiente RAM, y en dispositivos edge tipo Raspberry Pi 4/5 o Jetson.
- Despliegue mediante `llama.cpp` / `llama-server` (comando de ejemplo en la model card con `--mmproj`, `--embedding`, `-ngl 99`) y cliente `mocon`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool-routing | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonicJev-2B | ~1,88B | no disponible | 7/11 (63,6%) | Apache 2.0 | GGUF en HF |
| SonicJev-0.8B | ~0,8B | no disponible | 6/11 (54,5%) | Apache 2.0 | GGUF en HF |
| SonicJev-4B | ~4B | no disponible | 7/11 (63,6%) | Apache 2.0 | GGUF en HF |
| Cloudflare/clef-2 (profesor) | 57B | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparación con modelos de enrutamiento de herramientas de terceros (p. ej. clasificadores dedicados) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de decisión, no un generador: no debe usarse para conversación libre ni generación de texto extensa.
- Rendimiento modesto en tool-routing (63,6%, 7/11): no es fiable para enrutamiento crítico sin validación adicional.
- La cuantización IQ2_XS (2,75 bpw) es agresiva y puede degradar la precisión frente al modelo sin cuantizar.
- No hay información sobre idiomas soportados; probablemente orientado a inglés por los benchmarks (`ag_news`, `sst2`).
- Longitud de contexto no documentada; no asumir ventanas largas.
- Riesgo de sesgo y alucinación en clasificación no evaluado en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el modelo profesor (clef-2) tiene términos no documentados aquí; conviene verificar antes de producción.
- Descargas y likes en 0 en el momento de la consulta: modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/orca-zhang/SonicJev-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
