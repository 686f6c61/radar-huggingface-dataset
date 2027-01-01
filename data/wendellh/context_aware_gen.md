# WendellH/Context_Aware_Gen

## Resumen
Context_Aware_Gen es un sistema multimodal de generación de imágenes publicitarias y ranking de CTR desarrollado por WendellH (con código asociado en JD-GenX), presentado como trabajo de AAAI 2027. El modelo parte de Qwen/Qwen3-VL-8B-Instruct y añade componentes propios: un Context Modeling Module (CMM) que extrae características competitivas específicas del producto objetivo a partir de los productos que se muestran junto a él en resultados de búsqueda, y un Context Comparative Strategist (CCS) que, usando esas características, planifica una imagen publicitaria o clasifica imágenes candidatas por CTR. Técnicamente se entrenó con GRPO y usa un adaptador LoRA junto con un decodificador de difusión (Z-Image) para renderizar la imagen final.

Su relevancia radica en que no se limita a generar imágenes a partir de una descripción del producto: incorpora el contexto competitivo de la página de resultados para que el anuncio se diferencie visualmente y mejore el CTR. El repositorio ocupa 57,4 GB y se distribuye mediante la librería diffusers, con pesos en safetensors. La información pública disponible sobre licencia, cuantización y benchmarks no está detallada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal basada en Qwen3-VL-8B-Instruct (vision-language) con Context Modeling Module (CMM), Context Comparative Strategist (CCS), adaptador LoRA entrenado con GRPO y decodificador de difusión Z-Image |
| Parametros totales | No disponible (el modelo base Qwen3-VL-8B-Instruct tiene 8B; el tamaño total del sistema con difusión no está indicado) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh); otros idiomas no disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El sistema combina dos módulos principales sobre el modelo base Qwen3-VL-8B-Instruct. El Context Modeling Module (CMM) procesa el producto objetivo (imagen transparente, atributos textuales y puntos de venta en `sku_des`) junto con los productos co-mostrados en resultados de búsqueda (`parse_image` y `parse_des`) para extraer características competitivas específicas del objetivo. El Context Comparative Strategist (CCS) consume esas características para dos tareas: planificación de la imagen publicitaria (selección del texto en imagen y descripción del fondo) y ranking de imágenes candidatas por CTR predicho.

El entrenamiento incluye un adaptador LoRA optimizado con GRPO (`grpo_context_ar_dm_v2_full/checkpoint-150`), un proyector de difusión y un decodificador de difusión Z-Image (`merged_zimage_for_grpo_v2`). El pipeline de generación proyecta los estados ocultos del plan semántico, el texto en imagen y la imagen del producto objetivo para renderizar el anuncio final. Para el ranking existe un adaptador base (`reward_img_base/checkpoint-10155`) combinado con el CMM y el CCS de ranking. No se han publicado en la model card datos sobre número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO más allá del uso de GRPO.

## Capacidades
- Generación de imágenes publicitarias a partir de producto objetivo y contexto competitivo.
- Planificación semántica de anuncios: texto dentro de la imagen y descripción del fondo.
- Ranking de imágenes candidatas por CTR predicho (formato tipo `B>D>A>C`).
- Extracción de embeddings de contexto competitivo mediante el CMM.
- Procesamiento multimodal: imágenes de producto y texto asociado.
- Integración con Qwen3-VL-8B-Instruct como base de razonamiento visual y lingüístico.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-step: no disponible de forma explícita.
- Capacidades multilingües: únicamente chino declarado.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso
- Optimización de anuncios en resultados de búsqueda: dado un producto y los productos co-mostrados en la misma SERP, el modelo planifica y genera una imagen publicitaria diferenciada que aprovecha el contexto competitivo para destacar visualmente.
- Predicción de CTR para creatividades publicitarias: mediante el CCS de ranking, el sistema ordena un conjunto de imágenes candidatas de un mismo producto y permite priorizar las de mayor CTR esperado antes de lanzar campañas.
- Generación automática de creatividades a escala: el pipeline permite producir imágenes `.png` y planes semánticos `.txt` de forma masiva para catálogos de e-commerce, reduciendo la dependencia de diseñadores gráficos.
- Selección de variantes en pruebas A/B: el módulo de ranking puede integrarse en flujos de experimentación publicitaria para preseleccionar las variantes más prometedoras antes de medirlas en producción.
- Análisis de competitividad de producto: las embeddings del CMM (extraídas con `extract_context_embeddings.py`) pueden reutilizarse como señal para modelos internos de recomendación o análisis de posicionamiento.
- Sistemas de moderación o curación de catálogos visuales: el ranking por CTR combinado con la planificación semántica permite filtrar creatividades con baja probabilidad de rendimiento antes de publicarlas.
- Investigación en generación condicionada por contexto: el modelo sirve como referencia para estudiar cómo integrar contexto competitivo en modelos difusión multimodal mediante GRPO.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card referencia el paper arXiv:2612.44931 pero no incluye cifras concretas de MMLU, HumanEval, GSM8K, CTR, Rank-1 accuracy, Kendall's τ ni nDCG en el texto proporcionado. El script `reward_model/eval.sh` produce métricas (`eval_metrics.json`) que incluyen Rank-1 accuracy, Kendall's τ y nDCG, pero los valores no se han reproducido aquí.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 57,4 GB en disco (pesos completos, probablemente en fp16/bf16 para el backbone de 8B y el decodificador de difusión). Requiere espacio en disco suficiente para el checkpoint completo y, en inferencia, al menos una GPU con ~24-40 GB si se carga el backbone y el decodificador en bf16 sin cuantización.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encajan GPU de datacenter (A100, H100) y, para cargas más ligeras o con cuantización, modelos de 24-48 GB como RTX 4090, RTX 6000 Ada o L40S.
- Cabe en consumer GPU: probablemente sí con cuantización, aunque el autor no publica recetas de cuantización. En RTX 4090 con bf16 podría ser ajustado; conviene verificar con pruebas reales.
- Opciones de despliegue: el autor publica scripts propios en Python (`generation/eval.sh`, `reward_model/eval.sh`, `reward_model/extract_context_embeddings.py`) usando la librería diffusers y flash-attn 2.7.4.post1. No se proporcionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Context_Aware_Gen | Multimodal generación + ranking | 8B base + difusión | No disponible | No disponible | Hugging Face (repo público) |
| Qwen3-VL-8B-Instruct (base) | Vision-language | 8B | No disponible aquí | No disponible aquí | Hugging Face (Qwen) |
| Modelos típicos de generación con planificación (p. ej. pipelines basados en Qwen-VL + SDXL/Flux) | Generación condicionada | 8B + difusión | Depende | Según componentes | Diversos |

No se dispone de una comparativa cuantitativa con modelos equivalentes, ya que no se han publicado benchmarks del sistema y no hay modelos directamente comparables con el mismo enfoque específico (contexto competitivo de búsqueda + generación + ranking CTR) en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor. Al estar entrenado con imágenes de productos y descripciones en chino provenientes presumably de plataformas de comercio electrónico, puede heredar sesgos de estilo, estética y categorías de esos datos.
- Riesgo de alucinación: el sistema genera imágenes a partir de un plan semántico; el texto insertado en la imagen y el fondo pueden no corresponderse exactamente con atributos reales del producto. Conviene revisión humana antes de publicar en producción.
- Limitaciones de contexto o idioma: únicamente se declara chino como idioma soportado; no hay garantías en castellano ni en otros idiomas.
- Restricciones de licencia para uso comercial: la licencia no está declarada en la model card, por lo que el uso comercial no puede asumirse seguro. Es imprescindible contactar con el autor o consultar la licencia del modelo base Qwen3-VL-8B-Instruct, que tiene sus propios términos.
- Requiere el modelo base Qwen3-VL-8B-Instruct para funcionar (dependencia externa).
- Es un trabajo de investigación recién publicado (creado el 29/12/2026, 0 descargas), por lo que la estabilidad de los scripts y la reproducibilidad de resultados no están validadas por la comunidad.
- La model card no especifica pipeline estándar (`pipeline: no disponible`), lo que complica la integración directa con frameworks generativos estándar.
- No se documentan límites de contexto ni comportamiento con entradas largas o número elevado de productos co-mostrados.

## Enlaces
- Hugging Face: https://huggingface.co/WendellH/Context_Aware_Gen
- Repositorio de pesos: https://huggingface.co/WendellH/Context_Aware_Gen/tree/main
- Paper (arXiv): https://arxiv.org/pdf/2612.44931
- Código: https://github.com/JD-GenX/Context_Aware_Gen
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
