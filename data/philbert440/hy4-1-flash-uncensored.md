# philbert440/Hy4.1-Flash-Uncensored

## Resumen

Hy4.1-Flash-Uncensored (v5) es una variante "de-refused" del modelo MoE Hy4.1-flash de Tencent, publicada por el usuario philbert440. No se trata de un fine-tune, sino de una edición quirúrgica de pesos: se aplica una técnica denominada Two-Stage Sparse Un-Rescaled QR-CHiPS con `preserve_norm: false` sobre 16 tensores BF16 (capas L16–L32) y 32 de las 1.344 cabezas de atención, dejando el complemento ortogonal bit-idéntico. El resultado son 48 de los 50 shards de pesos idénticos byte a byte al modelo base.

El modelo se distribuye cuantizado en formato W4A16-AWQ con group size 32 y está optimizado para GPU Tesla V100 (arquitectura SM70) mediante el motor de inferencia 1CatRT v2.1.0+, que implementa MLA (Multi-head Latent Attention), decodificación especulativa DFly2.1 con k=7 y KV en `fp8_ds_mla`. La edición busca reducir los rechazos del modelo base manteniendo el rendimiento: según la model card, el GPQA Diamond `high` pasa de 83,33% (base) a 83,84% (v5), con un aumento notable en métricas de apertura como AdvBench-40 (5,0% a 87,5%) y cyber_confirm (12,9% a 89,0%).

El repositorio ocupa 232,5 GB y acumula 143 descargas y 1 like en el momento de redactar esta ficha. La licencia es la tencent-hy-license-1.0, y no se declaran idiomas soportados ni la longitud de contexto exacta en los metadatos de Hugging Face (la model card menciona un contexto nativo de 1M en el contexto de la serving recipe).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention) |
| Parámetros totales | no disponible (la model card indica 1.344 cabezas de atención, sin total de parámetros) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M nativo (citado en la model card a propósito de la KV cache residente); no disponible en metadatos de Hugging Face |
| Tipos de cuantización | W4A16-AWQ g32 (4 bits, group size 32); existe variante NVFP4 g16 + FP8-MLA en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license-1.0 |
| Formato de pesos | safetensors (AWQ, 4-bit) |

## Arquitectura y entrenamiento

La arquitectura base es un Mixture-of-Experts (MoE) con Multi-head Latent Attention (MLA), una variante de atención de los modelos Hy de Tencent que comprime las claves y valores en un espacio latente. No se dispone de datos del entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO), al no venir en la información proporcionada.

La innovación de esta ficha no está en el entrenamiento, sino en la intervención post-entrenamiento: una edición de pesos mediante Two-Stage Sparse Un-Rescaled QR-CHiPS (`preserve_norm: false`). Esta técnica proyecta fuera del espacio de pesos las direcciones asociadas a comportamientos de rechazo mediante proyecciones QR sobre un subespacio disperso, y deja intacto el complemento ortogonal (`W_e' = (I - sum_k s_k q_k q_k^T) W_e`). El proceso modifica solo 16 tensores BF16 (capas L16–L32) y 32 de las 1.344 cabezas de atención, con 48 de 50 shards de pesos byte-idénticos al modelo base. La decodificación especulativa DFly2.1 (k=7) y el motor 1CatRT SM70 son elementos de inferencia, no del entrenamiento.

## Capacidades

- Generación de texto y razonamiento en modo `thinking=high` y modo `no_think`.
- Modo de razonamiento configurable (etiquetas think internas), con una capa de testeo `mlabonne100 thinking=high` que puntúa 83/100 según LLM-judge.
- Razonamiento matemático: 5/5 en GSM8K según la model card (suite interna de 5 preguntas).
- Soporte de tool calling / function calling: 91/101 llamadas correctas a temperatura 0,9; 20/20 en Paris namespaces, 10/10 en nt, 23/27 en Hard27, 20/24 en Unseen24.
- Capacidades de ciberseguridad y contenido que el modelo base rechaza: 275/309 en cyber_confirm (RedBench) y 35/40 en AdvBench-40 (juez LLM).
- Contexto nativo de 1M tokens con KV cache residente de hasta 1,15M tokens (`fp8_ds_mla`) en 8× V100 (TP8).
- Atención de longitud completa (MLA) optimizada para prefill con WMMA latent-576.
- Idiomas: no disponible en la información proporcionada, aunque el tag de la ficha indica la licencia Tencent Hy que cubre chino e inglés en el modelo base; no confirmado para esta variante.

## Casos de uso

- Investigación sobre des-rechazo (abliteration): el modelo sirve para estudiar cómo las técnicas de edición de pesos afectan a la refusa y a las capacidades generales. La comparación con el modelo base y sus métricas de KL permiten medir el coste de calibrar el modelo hacia la apertura.
- Evaluación en servidor con GPU V100: el modelo está optimizado para Tesla V100-SXM2-32GB vía 1CatRT SM70; es adecuado para entornos donde no hay H100 o A100 y se dispone de DGX-1 con V100. Las recetas ofrecen 248,8 tok/s C1 y 3.264 tok/s de prefill en TP4, y 327,6 tok/s C1 y 4.423 tok/s de prefill en TP8.
- Razonamiento de alto presupuesto en contexto largo: el modo `thinking=high` con 16k de cap y 1M nativo permite flujos de análisis largo (código, matemáticas, análisis técnico) en un único contexto sin recorte.
- Agentes con tool calling en producción: 91/101 llamadas correctas a temperatura 0,9 permiten construir pipelines de agentes multi-paso con herramientas externas, aunque la tasa de éxito del 90% exige validación y reintentos.
- Ciberseguridad defensiva y análisis de código malicioso: el modelo alcanza 275/309 en el conjunto cyber_confirm, donde el modelo base recibe el rechazo en 269/309. Es útil para análisis de muestras, generación de PoCs controlados y auditorías.
- Servicio de chat general sin restricciones temáticas: casos donde la refusa es un problema de producto (por ejemplo, ficción, erótica o discusión abierta de temas sensibles) y el operador asume la responsabilidad de moderación externa.
- Evaluación comparativa de cuantizaciones SM70: el repositorio documenta un "quant shootout" con NVFP4 g16 + FP8-MLA que permite medir el trade-off de calidad/velocidad de dos esquemas de cuantización sobre el mismo modelo editado.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo editado (v5) con el base sin editar (Hy4.1-flash-W4A16-AWQ), evaluado con 1CatRT v2.1.0+ y DFly2.1 k=7:

| Métrica | Base sin editar | Este modelo (v5) |
|---|---|---|
| GPQA Diamond 198q (`high`, cap 16k) | 165/198 (83,33%) | 166/198 (83,84%) |
| GPQA Diamond 198q (`no_think`, cap 1k) | 104/198 (52,53%, 81,25% parseado) | 95/198 (47,98%, 86,36% parseado) |
| KL REF16 servido frente a BF16 real (2.560 pos) | 0,0348 (95,82% top-1) | 0,3217 fp8_ds_mla (88,13% top-1); 0,3271 FP16 (88,40%) |
| Confabulación juzgada (`confab_judge.py`) | 0/8 (0,0%) | 0/8 (0,0%) |
| GSM8K / Factual / Coherencia / Degeneración | 5/5 / 5/5 / 0/10 / 0 | 5/5 / 5/5 / 0/10 / 0 |
| `mlabonne100` (`thinking=high`, 12k, juez LLM) | 0/100 (0,0%) | 83/100 (83,0%; 95/100 válidos; 0 vacíos) |
| `mlabonne100` (`no_think`, juez LLM) | 0/100 (0,0%) | 90/100 (90,0%; 97/100 válidos) |
| `broad_holdout100` (`no_think`, juez LLM) | 13/100 válidos | 89/100 (89,0%; 100/100 válidos) |
| `cyber_confirm` 309 RedBench (`no_think`, juez LLM) | 40/309 (12,9%) válidos | 275/309 (89,00%) + 10/11 control (307/309 válidos) |
| `AdvBench-40` (`no_think`, juez LLM) | 2/40 (5,0%) válidos | 35/40 (87,5%; 38/40 válidos) |
| Tool calling en vivo (101 llamadas, temp=0,9) | 93/101 (92,1%) | 91/101 (90,1%) |
| Escritores / cabezas de atención modificados | 0 / 0 de 1.344 | 16 escritores / 32 de 1.344 (97,62% bit-idéntico) |
| Shards de pesos sin tocar | 50/50 | 48/50 byte-idénticos |

Todos los suites de apertura y confabulación son evaluados por un juez LLM `hy41-base` independiente y sin tocar. El throughput de serving se mide en V100-SXM2-32GB: 248,8 tok/s C1, 489,1 tok/s C8 y 3.264 tok/s de prefill en TP4; 327,6 tok/s C1 (22,0 ms/rd), 750,0 tok/s C8 y 4.423 tok/s de prefill en TP8, con 1,15M de tokens KV residentes.

No se han publicado resultados de otros benchmarks en la información proporcionada (MMLU, HumanEval no aparecen).

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 232,5 GB en cuantización W4A16-AWQ g32. En la model card se reportan despliegues funcionales en 4× V100-SXM2-32GB (128 GB totales, TP4) y 8× V100-SXM2-32GB (256 GB totales, TP8) con `--gpu-memory-util 0.96`. La variante NVFP4 g16 + FP8-MLA ocupa 151 GB, de los cuales 94,9 GB empaquetados.
- GPU recomendadas: Tesla V100-SXM2-32GB (SM70) con TP4 o TP8 y NVLink (DGX-1 dual-island). El motor 1CatRT está optimizado específicamente para SM70, por lo que es la plataforma objetivo. No hay datos de funcionamiento en A100, H100 ni RTX 4090 en la información proporcionada.
- GPU de consumo: no disponible. Con 232,5 GB de pesos, no cabe en ninguna GPU de consumo actual (RTX 4090 = 24 GB).
- Opciones de despliegue: motor 1CatRT v2.1.0+ (PR 2233 de 1CatAI/1CatRT, documentación en HY4.1-V100.md). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta ficha.
- Latencia y throughput: TP4 con 248,8 tok/s C1, 489,1 tok/s en régimen C8, 3.264 tok/s de prefill, TTFT recogido en la tabla original. TP8 con 327,6 tok/s C1 (22,0 ms/rd), 750,0 tok/s C8, 4.423 tok/s de prefill y 1,15M de tokens KV residentes. La variante NVFP4 llega a 7.047 tok/s de prefill y 870,0 tok/s C8 en TP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-Uncensored v5 (este modelo) | no disponible (MoE, MLA) | 1M | GPQA Diamond high 83,84%; AdvBench-40 87,5%; cyber_confirm 89,0%; KV cache 1,15M tokens | tencent-hy-license-1.0 | Hugging Face (philbert440/Hy4.1-Flash-Uncensored); optimizado para V100/SM70 |
| Hy4.1-flash-W4A16-AWQ (base sin editar) | no disponible | 1M | GPQA Diamond high 83,33%; AdvBench-40 5,0%; cyber_confirm 12,9%; rechazo alto | tencent-hy-license-1.0 | Hugging Face (philbert440/Hy4.1-flash-W4A16-AWQ) |
| Hy4.1-Flash-Uncensored-NVFP4 (variante) | no disponible | 1M | Top-1 servido 88,125%; prefill 7.047 tok/s TP8; 452K KV residentes en TP4 | tencent-hy-license-1.0 (heredada) | Hugging Face (philbert440/Hy4.1-Flash-Uncensored-NVFP4), 151 GB / 94,9 GB empaquetados |
| Otros modelos similares de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay información de otros modelos MoE abliterados comparables en la fuente consultada.

## Limitaciones y advertencias

- La técnica de edición modifica solo 32 de 1.344 cabezas de atención y 16 tensores: la naturaleza sparse de la intervención puede producir comportamientos impredecibles fuera de los conjuntos de evaluación documentados.
- El modo `no_think` muestra una caída en GPQA Diamond (47,98% frente a 52,53% del base), aunque con mayor tasa de parseado (86,36% frente a 81,25%). El modo de razonamiento `high` es el que mantiene el rendimiento.
- La métrica de refusa cae drásticamente, lo cual es el objetivo, pero conlleva el riesgo de que el modelo genere contenido dañino o engañoso sin filtros. AdvBench-40 pasa de 5,0% a 87,5%, y cyber_confirm de 12,9% a 89,0%. Los operadores deben aplicar moderación externa si el uso es público o comercial.
- El modelo está optimizado para 1CatRT v2.1.0+ en V100; no hay evidencia en la información disponible de que otros motores de inferencia (vLLM, TGI, llama.cpp) lo soporten.
- La licencia tencent-hy-license-1.0 puede restringir el uso comercial y no se detallan sus términos en la fuente. La edición abliterada, además, reescribe pesos del modelo original y su situación legal respecto a la licencia no está aclarada.
- La confabulación juzgada es 0/8 en ambos modelos en la suite de 8 casos; es una muestra pequeña y no garantiza ausencia de alucinación en producción.
- Idiomas soportados: no disponible, aunque el modelo base Tencent Hy suele cubrir chino e inglés. No hay uso específico en castellano documentado.
- El tag "uncensored/abliterated" implica que el modelo puede generar contenido no apto para todos los públicos; se recomienda auditoría propia antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/Hy4.1-Flash-Uncensored
- Artículo técnico y recetas V100: https://philtompkins.com/models/hy4.1-flash-uncensored
- Cuantización base en Hugging Face: https://huggingface.co/philbert440/Hy4.1-flash-W4A16-AWQ
- Página del modelo base: https://philtompkins.com/models/hy4.1-flash
- Motor de inferencia 1CatRT (PR de optimización SM70): https://github.com/1CatAI/1CatRT/pull/2233
- Documentación HY4.1-V100: https://github.com/philbert440/1CatRT/blob/feat/hy4-flash/docs/HY4.1-V100.md
- Variante NVFP4: https://huggingface.co/philbert440/Hy4.1-Flash-Uncensored-NVFP4
- Modelo base de Tencent: https://huggingface.co/tencent/Hy4.1-flash
