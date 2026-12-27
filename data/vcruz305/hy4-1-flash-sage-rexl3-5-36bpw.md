# vcruz305/Hy4.1-Flash-SAGE-REXL3-5.36bpw

## Resumen
Hy4.1-Flash-SAGE-REXL3-5.36bpw es una cuantización de precisión mixta del modelo tencent/Hy4.1-flash, publicada por el usuario vcruz305 en Hugging Face. El modelo base es un MoE de 220.000 millones de parámetros totales (incluidos 64.000 millones de parámetros Engram) con 12.000 millones de parámetros activos por token, ventana de contexto de hasta 1M de tokens y capacidad nativa de entrada de texto e imagen. La cuantización SAGE-REXL3 reduce los pesos a 5,36 bits por peso (bpw) mediante EXL3, un formato nativo de inferencia con cuantización ternaria trellis en CUDA, y preserva en BF16/F16/F32 routers, proyecciones de atención, bottlenecks compartidos, hyper-connections y normas. El resultado son 101,42 GiB en shards GPU EXL3 más 60,24 GiB en un sidecar Engram que se carga por mmap desde NVMe sin consumir VRAM, lo que permite ejecutar un modelo de 220B en hardware de un solo nodo con la librería exllamav3. La cuantización mantiene un 97,57% de acuerdo top-1 y una KLD media de 0,005138 nats frente al profesor BF16, y supera a la cuantización INT4 oficial del upstream en todas las categorías evaluadas (pooled top-1 97,29% frente a 93,68%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer de 42 capas (1 capa densa + 41 MoE) con 5 capas de draft head especulativo DFly2.1 y 4 capas Engram |
| Parametros totales | 220B en el modelo base (54.441.891.373 en los pesos del checkpoint cuantizado REXL3) |
| Parametros activos | 12B por token (modelo base) |
| Longitud de contexto | Hasta 1M de tokens (modelo base) |
| Tipos de cuantizacion | EXL3 SAGE 5,36 bpw en el trunk; F8_E4M3 con escalas F32 en el sidecar Engram; BF16/F16/F32 en routers, proyecciones de atencion y nodos criticos |
| Idiomas soportados | No disponible (la model card no lista idiomas; la evaluacion incluye una categoria multilingue) |
| Licencia | tencent-hy-license (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors EXL3/loRA de exllamav3; 13 shards GPU + 2 shards sidecar Engram para mmap NVMe |

## Arquitectura y entrenamiento
El modelo base Hy4.1-flash usa un backbone de lenguaje de 42 capas que combina una capa feed-forward densa con 41 capas MoE, además de hyper-connections de identidad (iHC) para el flujo de información entre capas y un codificador de visión para entradas imagen. El checkpoint cuantizado conserva las 42 capas del trunk más el lm_head y añade una draft head DFly2.1 de 5 capas para decodificación especulativa. Los parámetros Engram (64B en el modelo base) se guardan aparte en un sidecar F8_E4M3 con escalas F32 para las capas L01, L11, L21 y L31, alineado a 64 bytes para mmap sin copia desde NVMe.

La cuantización SAGE es un método propietario de precisión mixta para EXL3 cuyo desarrollo no se ha publicado; el autor no da detalles sobre el algoritmo. Se aplicó con el cuantizador REXL3 (encoder CUDA trellis nativo) sobre el commit 0db369642c550cab91645d0c4a6bc1739da2ac0c del modelo base. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO en el modelo base.

## Capacidades
- Generación de texto y conversación multi-turno con ventana de hasta 1M de tokens.
- Razonamiento matemático y de propósito general: la evaluación de cuantización cubre las categorías math, reasoning, gpqa_stem y mmlu_pro con top-1 de 97-99%.
- Generación y parcheo de código (categorías code y swe_patch) con top-1 del 98,33% y 98,58% en heldout.
- Entrada de imagen nativa: el modelo base incluye un codificador de visión y acepta entradas texto e imagen.
- Capacidades multilingües: existe una categoría de evaluación multilingüe (95,96% top-1 heldout), aunque la lista concreta de idiomas no está disponible.
- Decodificación especulativa integrada mediante la draft head DFly2.1 de 5 capas incluida en los shards GPU.
- La model card del upstream menciona mejoras en "computer use" y desarrollo frontend; no se detalla si existe soporte explícito de tool calling o function calling.
- No se menciona un modo de razonamiento con etiquetas think ni soporte de audio.

## Casos de uso
- Despliegue de un MoE de 220B en un único servidor con GPU: los shards GPU ocupan 101,42 GiB y el sidecar Engram de 60,24 GiB se carga por mmap desde NVMe, por lo que un nodo con dos o tres GPUs de 80 GB puede servir el modelo sin offload a RAM del sistema.
- Atención al cliente con conversaciones largas: la ventana de hasta 1M de tokens del modelo base permite mantener historiales extensos y documentos de referencia en el mismo contexto sin truncar.
- Asistencia de programación y parcheo de repositorios: la cuantización obtiene un 98,58% de acuerdo top-1 en swe_patch (heldout) frente al profesor BF16, lo que la hace adecuada para pipelines de generación de parches donde no se requiere idéntica precisión bit a bit.
- Evaluación de modelos razonadores en entornos con VRAM limitada: math (99,02% top-1) y gpqa_stem (98,51%) son las categorías con menor degradación, útiles para prototipos de razonamiento científico.
- Procesamiento de documentos e imágenes combinados: el codificador de visión del modelo base permite tareas de extracción o preguntas sobre imágenes junto con texto largo.
- Investigación sobre cuantización: el checkpoint sirve para estudiar la relación entre bpw y degradación de KL por categoría, con métricas publicadas frente a la cuantización INT4 oficial.
- Servicio de generación con API compatible con OpenAI: la model card del upstream documenta despliegue mediante vLLM y SGLang, aunque este checkpoint concreto está orientado a exllamav3.

## Benchmarks y rendimiento

La model card publica evaluación de calidad de la cuantización (acuerdo top-1 y KLD frente a los logits del profesor BF16 tencent/Hy4.1-flash) en vocabulario completo de 120.832 tokens, comparando con la cuantización INT4 oficial del upstream:

| Conjunto / metrica | SAGE-REXL3 5.36bpw | INT4 oficial |
|---|---:|---:|
| Top-1 agreement global | 97,57% | no disponible |
| Mean KLD global | 0,005138 nats | no disponible |
| Pooled Top-1 heldout | 97,29% | 93,68% |
| Pooled KLD heldout | 0,011164 | 0,036544 |
| Macro Top-1 heldout | 97,22% | 94,05% |
| Macro KLD heldout | 0,021237 | 0,043039 |
| Pooled Top-1 independent | 92,62% | 87,60% |
| Pooled KLD independent | 0,160071 | 0,340048 |
| Macro Top-1 independent | 94,23% | 90,01% |
| Macro KLD independent | 0,116062 | 0,252564 |

Desglose por categoría en heldout (SAGE 5.36bpw vs INT4): math 99,02% vs 98,18%; swe_patch 98,58% vs 96,17%; gpqa_stem 98,51% vs 95,32%; reasoning 98,49% vs 96,58%; code 98,33% vs 96,07%; general 97,66% vs 93,53%; mmlu_pro 97,40% vs 94,42%; ifeval 96,76% vs 92,35%; prose_narrative 96,56% vs 90,74%; multilingual 95,96% vs 90,24%; cyber 92,20% vs 90,94%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM mínima para la inferencia: 101,42 GiB (108,90 GB) de shards GPU EXL3 + BF16, más overhead de KV cache para la ventana de contexto usada.
- Espacio en NVMe: 60,24 GiB adicionales para el sidecar Engram, que se mapea en memoria sin consumir VRAM; el repo completo ocupa 173,6 GB.
- GPU recomendadas: no cabe en GPU de consumo de 24 GB (RTX 4090) ni en una sola GPU de 80 GB (A100/H100) por el tamaño de los shards GPU; requiere configuración multi-GPU o de mayor capacidad, y no se especifica en la model card.
- Opciones de despliegue: exllamav3 (librería nativa para EXL3, obligatoria para este formato); el modelo base upstream documenta vLLM y SGLang, pero no se indica compatibilidad con este checkpoint. El formato no es GGUF, por lo que llama.cpp y Ollama no son aplicables.
- Latencia y throughput: no disponibles. La inclusión de la draft head DFly2.1 apunta a acelerar la decodificación mediante especulación, pero no hay cifras publicadas en la información disponible.

## Comparativa con modelos similares

| Aspecto | SAGE-REXL3 5.36bpw (este) | tencent/Hy4.1-flash BF16 | tencent/Hy4.1-flash-INT4 |
|---|---|---|---|
| Parametros del modelo base | 220B (12B activos) | 220B (12B activos) | 220B (12B activos) |
| Precision | EXL3 SAGE mixta 5,36 bpw + Engram F8 | BF16 | INT4 oficial |
| Contexto | hasta 1M tokens | hasta 1M tokens | hasta 1M tokens |
| Top-1 heldout (pooled) frente al profesor | 97,29% | 100% (referencia) | 93,68% |
| KLD heldout (pooled) | 0,011164 | 0 | 0,036544 |
| Licencia | tencent-hy-license | tencent-hy-license | tencent-hy-license |
| Disponibilidad | repo comunitario vcruz305 (553 descargas) | repo oficial tencent | repo oficial tencent |
| Framework | exllamav3 | Transformers, vLLM, SGLang | no especificado en la información disponible |

No se dispone de comparación con otros modelos de la misma categoría fuera de la familia Hy4.1-flash.

## Limitaciones y advertencias
- El método de cuantización SAGE no está publicado; su reproducibilidad o inspección independiente no es posible, por lo que debe tratarse con cautela en producción.
- El checkpoint es una publicación comunitaria de un solo autor (vcruz305), no oficial de Tencent; conviene verificar integridad y procedencia antes de un despliegue.
- Riesgo de alucinación: no evaluado en la información disponible; las cifras publicadas miden fidelidad al profesor BF16, no veracidad.
- Sesgos: no se dispone de evaluaciones de sesgo.
- Idiomas: la lista de idiomas soportados no está disponible; la métrica multilingüe de la cuantización no sustituye una evaluación por idioma.
- La degradación crece en conjuntos independent (pooled top-1 92,62%, KLD 0,160071), con caídas notables en ifeval (83,82%) y prose_narrative (84,53%), lo que sugiere pérdida de instruccionalidad y estilos en dominios fuera de distribución.
- Requisitos de hardware: más de 100 GiB de VRAM en shards GPU y NVMe rápido para el sidecar Engram; no apto para GPUs de consumo.
- Licencia: tencent-hy-license, con restricciones de uso comercial; revisar sus términos antes de un uso comercial.
- No se dispone de datos de contexto efectivo real ni de rendimiento a 1M de tokens con esta cuantización.

## Enlaces
- Hugging Face del checkpoint: https://huggingface.co/vcruz305/Hy4.1-Flash-SAGE-REXL3-5.36bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Model card en chino del base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
