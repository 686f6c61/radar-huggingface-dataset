# sakrasilicon/sakra-v180m-ocr

## Resumen
`sakra-v180m-ocr` es un modelo de visión y OCR ligero desarrollado por `sakrasilicon`, primera entrega de la serie `v` de la familia Sakra Silicon. Parte de `microsoft/Florence-2-base-ft` como plano arquitectónico y se obtiene mediante poda estructural de profundidad (de 231,4M a 181,8M parámetros) y destilación por divergencia KL en dos etapas desde `microsoft/Florence-2-large-ft` (770,2M). El objetivo es ofrecer OCR de documentos en indonesio e inglés con localización de cajas, conversión a Markdown y extracción estructurada a JSON en un modelo mucho más pequeño que su profesor.

La propuesta diferencial es mantener intacta la torre de visión DaViT (90,37M parámetros, resolución nativa 768×768) y podar únicamente el stack de lenguaje BART (de 6+6 a 3+3 capas), de modo que no se pierde legibilidad en fuentes pequeñas de recibos y facturas. El modelo expone siete tareas mediante prompts, incluyendo dos tareas nuevas propias (`<OCR_MD>` y `<KV_JSON>`), y se distribuye en safetensors BF16 (347,1 MB) y módulos ONNX INT8 verificados en CPU. Su relevancia actual radica en que demuestra que un modelo de 181,8M puede superar a Florence-2-base en OCR de documentos indonesios siendo un 21,4% más pequeño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Florence-2 (DaViT vision encoder + BART encoder-decoder), con poda estructural de profundidad |
| Parámetros totales | 181.948.761 (181,80M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (safetensors), ONNX INT8 |
| Idiomas soportados | Indonesio (`id`), inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, 347,11 MB), ONNX (INT8) |

## Arquitectura y entrenamiento
El modelo conserva el encoder de visión DaViT de Florence-2-base al 100% (90,37M parámetros, 768×768) y reduce el stack de lenguaje BART de 6+6 capas a 3+3 capas con dimensión 768, inicializadas desde las capas `[0, 3, 5]` de `Florence-2-base-ft`. El vocabulario se mantiene en 51.289 tokens para permitir alineación exacta de logits con el profesor. El tamaño total pasa de 231,41M a 181,80M parámetros (-21,4% frente a base, 4,24× menor que el profesor de 770,17M). Se incluye código remoto de Florence-2 parcheado (`_supports_sdpa`, `GenerationMixin` y correcciones de `save_pretrained` en DaViT) para compatibilidad con versiones modernas de `transformers`.

El entrenamiento se realizó en una NVIDIA A100-SXM4-40GB en BF16 con TF32, 3.236 pasos de optimizador, batch efectivo de 32 y 86,7 minutos totales. La destilación es white-box por divergencia KL con temperatura T=2,0 y máscara sobre `labels != -100`: α=0,50 en tareas OCR/región, α=0,70 en replay de visión COCO y α=0,0 en las tareas nuevas `<OCR_MD>` y `<KV_JSON>` (cross-entropy con `label_smoothing=0.02` para no degradar la sintaxis JSON/Markdown con un profesor no entrenado en ellas). El currículo tiene dos etapas: la etapa 1 congela DaViT y repara el stack de lenguaje (1 época, lr=2,5e-4), bajando la CE de validación en CORD-v2 de 8,1185 a 0,5254; la etapa 2 descongela todo con lr diferenciado (`lr_lang=1,2e-4`, `lr_vision=3,5e-5`) durante 3 épocas, mejorando la CE a 0,4869, 0,4452 y 0,4429. El corpus suma 25.900 muestras multitarea: CORD-v2 (800 recibos reales expandidos a 4 tareas, peso 2×), DocVQA single-page (2.200 páginas), COCO captions (1.500 fotos pseudo-etiquetadas por el profesor) y 14.800 documentos sintéticos indonesios de seis familias (recibos, facturas, resguardos, transferencias, tablas de menú y formularios).

## Capacidades
- OCR de página completa en indonesio e inglés mediante el prompt `<OCR>` (recibos, facturas, etiquetas de envío, transferencias, formularios, escaneos).
- OCR a nivel de línea con cajas delimitadoras cuádruples cuantizadas de 8 puntos (`<loc_0>`–`<loc_999>`) mediante `<OCR_WITH_REGION>`.
- Conversión de documentos y tablas a Markdown limpio (encabezados, viñetas, tablas alineadas) mediante `<OCR_MD>`, tarea nueva de Sakra.
- Extracción estructurada de pares clave-valor a JSON compacto mediante `<KV_JSON>` (ítems, subtotal, impuestos, total, campos de recibo/factura/guía).
- Generación de descripciones cortas (`<CAPTION>`) y detalladas (`<DETAILED_CAPTION>`) de imágenes naturales, preservadas por destilación del profesor.
- Detección general de objetos con cajas y etiquetas (`<OD>`).
- `no_repeat_ngram_size` por defecto a 0, seguro para claves JSON y tablas Markdown.
- Soporte multilingüe limitado a indonesio e inglés.
- No se ha documentado soporte de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso
- Digitalización de recibos y facturas indonesias: usar `<KV_JSON>` para extraer ítems, subtotal, impuestos y total directamente a JSON, aprovechando el entrenamiento específico en CORD-v2 y en la suite sintética de documentos indonesios.
- Procesamiento de resguardos de envío y comprobantes de transferencia: aplicar `<OCR>` o `<KV_JSON>` sobre imágenes de etiquetas y transferencias para alimentar sistemas de logística o conciliación bancaria.
- Conversión de tablas y menús a Markdown: emplear `<OCR_MD>` para transformar catálogos y tablas de menú en Markdown estructurado listo para ingestión en bases de conocimiento o wikis.
- Indexación de documentos escaneados: combinar `<OCR_WITH_REGION>` con las cajas cuádruples para conservar la posición de cada línea y habilitar búsqueda con resaltado sobre el documento original.
- Despliegue en CPU o entornos sin GPU: usar los módulos ONNX INT8 preexportados para servir OCR en servidores modestos o dispositivos edge, dado el tamaño reducido del modelo (181,8M parámetros).
- Etiquetado y moderación de imágenes naturales: aprovechar `<CAPTION>`, `<DETAILED_CAPTION>` y `<OD>` para generar metadatos y detecciones en pipelines de catálogo o accesibilidad.
- Extracción de formularios administrativos: aplicar `<KV_JSON>` sobre formularios indonesios (`dokumen_formulir_id`) para poblar bases de datos sin transcripción manual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento (CE de validación en CORD-v2: 8,1185 → 0,5254 en etapa 1 y 0,4869 → 0,4452 → 0,4429 en etapa 2) y la comparación de tamaños frente a Florence-2-base y Florence-2-large, sin cifras de MMLU, HumanEval, GSM8K ni métricas OCR estándar.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 0,7-1,0 GB de pesos más activaciones; el archivo `model.safetensors` ocupa 347,11 MB en BF16.
- VRAM estimada en ONNX INT8: inferior a 0,5 GB de pesos, verificado en CPU.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 2-4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en A100/H100 para lotes grandes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM.
- Opciones de despliegue: `transformers` con código remoto parcheado, ONNX Runtime (módulos INT8 incluidos), y potencialmente llama.cpp/Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `sakra-v180m-ocr` | 181,80M | No disponible | MIT | OCR indonesio/inglés, Markdown y JSON, ONNX INT8 |
| `microsoft/Florence-2-base-ft` | 231,41M | No disponible | MIT | Plano arquitectónico; sin tareas `<OCR_MD>` ni `<KV_JSON>` |
| `microsoft/Florence-2-large-ft` | 770,17M | No disponible | MIT | Profesor; 4,24× mayor, sin especialización indonesia |
| `naver-clova-ix/donut-base` | No disponible | No disponible | MIT | OCR de documentos; no comparable en datos disponibles |

La comparación se limita a tamaño y licencia porque no hay resultados de benchmarks publicados en la información proporcionada. Frente a Florence-2-base, el modelo es un 21,4% más pequeño y añade dos tareas estructuradas; frente a Florence-2-large, es 4,24× menor.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible; el entrenamiento se centra en documentos indonesios, lo que puede limitar el rendimiento en otros idiomas o formatos.
- Riesgo de alucinación: no evaluado; en tareas de extracción JSON y Markdown conviene validar la salida antes de usarla en producción.
- Limitaciones de contexto o idioma: solo indonesio e inglés; la longitud de contexto no está especificada.
- Restricciones de licencia: MIT, permite uso comercial con atribución; los datasets de entrenamiento tienen licencias propias (CORD-v2 CC-BY-4.0, DocVQA MIT) que deben respetarse.
- Caveats para producción: requiere código remoto de Florence-2 parcheado, por lo que conviene fijar la versión de `transformers`; las métricas de rendimiento en benchmarks estándar no están publicadas; el modelo tiene 0 descargas y 0 likes en el Hub, sin validación externa conocida.

## Enlaces
- Hugging Face: https://huggingface.co/sakrasilicon/sakra-v180m-ocr
- Modelo base: https://huggingface.co/microsoft/Florence-2-base-ft
- Modelo profesor: https://huggingface.co/microsoft/Florence-2-large-ft
- Dataset CORD-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Dataset DocVQA single-page: https://huggingface.co/datasets/pixparse/docvqa-single-page-questions
- Dataset COCO captions: https://huggingface.co/datasets/jxie/coco_captions
