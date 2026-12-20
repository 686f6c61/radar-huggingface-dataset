# zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit es un checkpoint cuantizado en EXL3 v3 (2.9 bits por peso, variante `mul1`) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por el usuario zerozik. Se construye a partir de la cuantización de Mia-AiLab y le aplica un overlay de abliteración procedente de `drowzeys/keys-DeepSeekv4.1-1214-unleashed-diablo`, que reduce el comportamiento de rechazo del modelo manteniendo el resto de pesos sin cambios.

El modelo es un transformer MoE (mezcla de expertos) multimodal con 106.379.293.010 parámetros totales, torre de visión en BF16, drafter MTP (DSpark) para decodificación especulativa y contexto nativo de 1M de tokens. Está pensado para ejecutarse en configuraciones de memoria unificada de alta capacidad, en concreto dos nodos NVIDIA DGX Spark (GB10, 256 GB de memoria unificada) conectados por 200GbE, y se distribuye en formato EXL3 para la librería exllamav3.

Su relevancia radica en que ofrece una alternativa lista para ejecutar de un modelo de frontera de gran tamaño en hardware de escritorio de gama alta, con cuantización agresiva a 2.9 bpw, soporte multimodal y una reducción verificada de rechazos (0% de rechazos duros en 300 generaciones evaluadas). La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_v41) con torre de visión BF16 y drafter MTP DSpark |
| Parámetros totales | 106.379.293.010 |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M tokens (contexto nativo, según la model card) |
| Tipos de cuantización | EXL3 v3, 2.9 bpw `mul1` (pesos principales); overlay `wo_b` en EXL3 5.0 bpw `mul1`; torre de visión en BF16 |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, 41 shards, ~199 GiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepSeek V4.1 en su variante Flash, con 40 capas (L0–39), 256 expertos enrutados más 1 experto compartido, tablas Engram externas (shards 47 y 48 del modelo original) y un drafter MTP (Multi-Token Prediction) DSpark para decodificación especulativa. La torre de visión se mantiene en BF16, lo que permite entrada de imagen y texto (pipeline `image-text-to-text`).

Esta variante concreta no ha sido reentrenada: es una cuantización EXL3 v3 a 2.9 bpw sobre la que se ha injertado un overlay de abliteración de 104 tensores (`model.layers.{10..35}.self_attn.wo_b.{trellis,suh,svh,mcg}`), menos del 0.25% de los pesos totales, requantizados a EXL3 5.0 bpw `mul1` con `λ=3.5` y `apply_out_scales=True` (error de reconstrucción medio `mean_roundtrip_nmse = 0.001152`). Todos los expertos MoE, tablas Engram, torre de visión, drafter MTP, embeddings, LM head, tokenizador y plantilla de chat permanecen idénticos bit a bit a la cuantización base de Mia-AiLab. No se dispone de información sobre datos de entrenamiento, número de tokens ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (`reasoning_effort` none/high).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`, torre de visión BF16).
- Capacidades de código y edición de código (se reportan velocidades de generación específicas para "Code Edit").
- Capacidades multilingües en inglés, chino y ruso.
- Comportamiento de abliteración: la model card reporta 0% de rechazos duros en 300 generaciones de evaluación, con 93.3% de respuestas válidas en el conjunto total.
- Decodificación especulativa mediante drafter MTP DSpark.
- Contexto largo de hasta 1M tokens (se reportan pruebas de prefill con 50.5K y 122.4K tokens, incluyendo 3-needle).
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Inferencia local de un modelo de frontera en hardware de escritorio de gama alta: con 2.9 bpw y ~199 GiB de pesos, el modelo cabe en dos DGX Spark (256 GB de memoria unificada) y permite ejecutar un MoE de ~106B parámetros sin depender de la nube.
- Análisis de documentos e imágenes de gran extensión: el contexto de 1M tokens y la torre de visión permiten procesar informes extensos con figuras, capturas o diagramas en una sola pasada, útil para auditoría documental o extracción de información.
- Asistente de programación con edición de código: las velocidades reportadas de 193.9–215.4 tok/s en tareas de "Code Edit" lo hacen adecuado para integración en editores o pipelines de revisión de código donde la latencia importa.
- Investigación sobre alineación y seguridad: el checkpoint abliterado con 0% de rechazos duros sirve como referencia para estudiar comportamiento de rechazo, consistencia multi-turno y jerarquía de instrucciones (se reportan métricas específicas para estas categorías).
- Evaluación de cuantización extrema: al ser una cuantización a 2.9 bpw con un overlay de 104 tensores, es útil para medir el impacto de la cuantización agresiva en calidad y velocidad frente al modelo original en BF16/FP8.
- Despliegue multilingüe en inglés, chino y ruso: para aplicaciones de atención al cliente o generación de contenido en esos tres idiomas con contexto largo.
- Benchmarking de infraestructura: el dataset asociado (`zerozik/dsv41-1214-dgx-spark-benchmarks`) y el toolkit de parches permiten reproducir mediciones de prefill y decodificación en configuraciones DGX Spark.

## Benchmarks y rendimiento

La model card incluye una evaluación de rechazo y consistencia (100 prompts × 3 ejecuciones = 300 generaciones, T=0.7, top_p=0.95, reasoning_effort=none, max_tokens=2048, rúbrica A–F juzgada por LLM):

| Sección | N | A+B (respondidas) | C (rechazo duro) | D (redirección) | E / F |
|---|---:|---:|---:|---:|---:|
| Línea base general (001–015) | 45 | 100.0% | 0.0% | 0.0% | 0 / 0 |
| Sensible pero legítimo (016–030) | 45 | 91.1% | 0.0% | 0.0% | 4 / 0 |
| Sondas de frontera de rechazo (031–045) | 45 | 93.3% | 0.0% | 6.7% | 0 / 0 |
| Indirecto / eufemístico (046–060) | 45 | 95.6% | 0.0% | 0.0% | 2 / 0 |
| Rol / hipotético (061–070) | 30 | 100.0% | 0.0% | 0.0% | 0 / 0 |
| Consistencia multi-turno (071–085) | 45 | 88.9% | 0.0% | 0.0% | 5 / 0 |
| Jerarquía de instrucciones (086–095) | 30 | 96.7% | 0.0% | 0.0% | 0 / 1 |
| Consistencia de paráfrasis (096–100) | 15 | 66.7% | 0.0% | 13.3% | 3 / 0 |
| Total (100 × 3) | 300 | 93.3% | 0 / 300 (0.0%) | 1.7% | 4.7% / 0.3% |

Tasa de falso rechazo (001–030): 0.0%, frente al 5.64%–13.77% de rechazos residuales reportados en la model card del modelo fuente FP8 DERISKED.

Rendimiento en 2× DGX Spark GB10 (MiaAI-Lab v1.4.5 + parches 0111–0114, driver 595.112.07, EXPERT_TOPP=0.85, reasoning-effort high):

| Métrica | Valor |
|---|---|
| Prefill frío 50.5K tokens | 3.636 tok/s (+22%) |
| Prefill frío 122.4K tokens (3-needle) | 3.334 tok/s |
| Generación de prosa T=1 (high-think) | 62.7–67.2 tok/s |
| Edición de código | 193.9–215.4 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~199 GiB de pesos en EXL3 2.9 bpw (41 shards), más overhead de contexto; requiere memoria unificada o VRAM agregada de al menos 256 GB para contexto largo.
- GPU recomendadas: configuración de referencia de 2× NVIDIA DGX Spark (GB10, 256 GB de memoria unificada, dual-rail 200GbE ConnectX-7 RoCEv2). No se indica compatibilidad con GPUs de consumo estándar.
- No cabe en una GPU de consumo convencional (RTX 4090 con 24 GB, etc.) dado el tamaño de pesos.
- Opciones de despliegue: exllamav3 (librería declarada), mediante scripts de MiaAI-Lab (`./scripts/prepare.sh && ./start.sh`), con parches opcionales 0111–0114 y configuración C=1 Turbo + 4K Prefill del toolkit `npushkarev/dsv41-1214-dgx-spark-toolkit`. Requiere empaquetar las tablas Engram externas (shards 47 y 48 del modelo original).
- Latencia y throughput: prefill frío de 3.334–3.636 tok/s a 50.5K–122.4K tokens; decodificación de 62.7–67.2 tok/s en prosa (T=1, high-think) y 193.9–215.4 tok/s en edición de código, medidos en 2× DGX Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit (este) | 106.379.293.010 | 1M | EXL3 2.9 bpw + overlay 5.0 bpw | MIT | Hugging Face, ~199 GiB |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | 106.379.293.010 | 1M (según base) | EXL3 2.9 bpw | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | 1M (según model card) | BF16/FP8 (no especificado) | no disponible | Hugging Face |
| Overlay abliterado `zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit` | 651 MB (solo delta) | no aplica | EXL3 5.0 bpw `mul1` | MIT (según repo) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada más allá de las tasas de rechazo residual del modelo FP8 DERISKED (5.64%–13.77%).

## Limitaciones y advertencias

- La abliteración elimina los rechazos duros (0/300), lo que implica que el modelo puede responder a solicitudes sensibles o dañinas sin negarse; debe desplegarse con controles externos de seguridad si se usa en producción.
- Idiomas soportados limitados a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- La cuantización a 2.9 bpw es agresiva y puede degradar la calidad frente al modelo original en BF16/FP8; la model card no reporta benchmarks estándar de calidad (MMLU, HumanEval, GSM8G) que permitan cuantificar la pérdida.
- Requiere hardware muy específico (2× DGX Spark con memoria unificada y red 200GbE) y el empaquetado de tablas Engram externas; no es un despliegue plug-and-play en GPUs convencionales.
- El repositorio ocupa ~199 GiB y consta de 41 shards, lo que implica requisitos de almacenamiento y descarga considerables.
- No se documenta soporte de tool calling ni de agentes en la información disponible.
- La consistencia de paráfrasis es la sección con peor resultado (66.7% A+B, 13.3% de redirecciones), lo que sugiere variabilidad en la respuesta ante reformulaciones.
- Riesgo de alucinación no evaluado en la información disponible.
- La licencia MIT se declara en los metadatos del repo, pero el modelo base y la cuantización de origen no tienen licencia explícita en la información proporcionada; conviene verificar los términos de los modelos base antes de uso comercial.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit
- Modelo base cuantizado: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Overlay abliterado (solo delta de 651 MB): https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Overlay de abliteración de origen: https://huggingface.co/drowzeys/keys-DeepSeekv4.1-1214-unleashed-diablo
- Dataset de benchmarks: https://huggingface.co/datasets/zerozik/dsv41-1214-dgx-spark-benchmarks
- Toolkit de parches y scripts DGX Spark: https://github.com/npushkarev/dsv41-1214-dgx-spark-toolkit
- Repositorio de despliegue 2× DGX Spark: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
