# notschmee/Muse-Glimmer-1.5-30B

## Resumen

Muse-Glimmer-1.5-30B es un modelo multimodal de tipo image-text-to-text desarrollado por Meta, distribuido aquí en cuatro builds GGUF cuantizados por el usuario de la comunidad notschmee para su uso con llama.cpp. Se trata de un modelo denso de 30B de parámetros (27.854.794.813 pesos según los metadatos del Hub) diseñado específicamente para programación y uso de herramientas multi-paso, que combina 52 capas de lenguaje con un codificador visual independiente de 1,8B de parámetros.

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, con una ventana de contexto declarada por Meta de más de un millón de tokens, aunque la model card recomienda empezar con 4.096 tokens en local e ir incrementando según la memoria disponible. La relevancia de esta publicación radica en que ofrece variantes cuantizadas (Q6_K, NVFP4, Q3_K_L y Q2_K) que permiten ejecutar un modelo de 30B con capacidades multimodales en hardware de consumo, algo que el checkpoint original en BF16 no permite.

Las cuantizaciones K-quants se generaron a partir del checkpoint BF16 de Meta usando 128 fragmentos de calibración del dataset Bartowski v5 Semantic 25%, con embeddings de tokens y cabeza de salida en Q8_0. La variante NVFP4 reempaqueta el checkpoint NVFP4 original de Meta, y el proyector visual (1,66 GB) proviene directamente de la release GGUF de Meta. La licencia es Apache 2.0, con una política de uso adicional de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas de lenguaje + codificador visual de 1,8B) |
| Parametros totales | 27.854.794.813 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Más de 1.000.000 de tokens según Meta; 4.096 recomendados en local |
| Tipos de cuantizacion | Q6_K, NVFP4, Q3_K_L, Q2_K (más proyector visual INT4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con política de uso de Meta) |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños en disco de cada variante (GB decimales, según la model card):

| Variante | Tamano |
|---|---:|
| Q6_K | 23,52 GB |
| NVFP4 | 17,62 GB |
| Q3_K_L | 15,86 GB |
| Q2_K | 12,00 GB |
| Proyector visual (mmproj) | 1,66 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 30B de parámetros con 52 capas de lenguaje y un codificador visual separado de 1,8B de parámetros. La arquitectura multimodal procesa texto e imágenes mediante un proyector visual (mmproj) que traduce las representaciones del codificador de visión al espacio de embeddings del modelo de lenguaje. La model card indica que el modelo fue diseñado por Meta para programación y uso de herramientas multi-paso, y que soporta una ventana de contexto de más de un millón de tokens.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del cuantizador no incluye esos datos. Sí se documenta el proceso de cuantización: las K-quants se construyeron desde el checkpoint BF16 de Meta con 128 fragmentos de calibración del dataset Bartowski v5 Semantic 25%, manteniendo embeddings de tokens y cabeza de salida en Q8_0; la variante NVFP4 reempaqueta el checkpoint NVFP4 nativo de Meta. El proyector visual procede directamente de la release GGUF de Meta. Se menciona un parámetro de razonamiento (`--reasoning-effort low` en llama-server), lo que sugiere soporte de un modo de razonamiento configurable, aunque no se detalla su funcionamiento interno.

## Capacidades

- Generación de texto conversacional con plantilla de chat embebida en el GGUF.
- Procesamiento de imágenes (pipeline image-text-to-text) mediante el proyector visual INT4 de 1,66 GB.
- Programación y generación de código, según el diseño declarado por Meta.
- Uso de herramientas multi-paso (tool use / function calling) como objetivo principal del modelo.
- Razonamiento multi-paso con parámetro de esfuerzo de razonamiento configurable (`--reasoning-effort`).
- Ventana de contexto de más de un millón de tokens (según Meta), con 4.096 recomendados en local.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y revisar código en un entorno llama.cpp sin conexión a la nube, aprovechando su diseño específico para coding y su ventana de contexto extensa para incluir varios archivos del repositorio en el prompt.
- Agentes con uso de herramientas: su entrenamiento orientado a multi-step tool use lo hace adecuado para pipelines de agentes que encadenan llamadas a funciones, con el parámetro `--reasoning-effort` para controlar la profundidad de razonamiento.
- Análisis de capturas de pantalla y diagramas: con el proyector visual, puede describir interfaces, extraer texto de imágenes o interpretar diagramas de arquitectura en flujos de documentación técnica.
- Atención al cliente multimodal: gestión de conversaciones multi-turno con contexto largo (hasta 1M de tokens según Meta) combinando texto e imágenes enviadas por el usuario, como capturas de error o productos.
- Procesamiento de documentos con imágenes: extracción de información de PDFs escaneados o páginas web renderizadas, combinando OCR visual con razonamiento sobre el contenido.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante Q3_K_L (15,86 GB) o Q2_K (12 GB) permite ejecutar el modelo en GPUs de 16-24 GB de VRAM, útil para prototipado y desarrollo sin infraestructura de servidor.
- Evaluación e investigación de modelos multimodales: las cuatro variantes permiten estudiar el impacto de la cuantización en calidad de razonamiento y percepción visual dentro de un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contexto ni imágenes): Q6_K ~23,5 GB, NVFP4 ~17,6 GB, Q3_K_L ~15,9 GB, Q2_K ~12,0 GB; añadir ~1,66 GB si se usa el proyector visual y memoria adicional para la caché KV según la longitud de contexto.
- GPU recomendadas: para Q6_K se necesita una GPU de 24 GB o superior (RTX 3090/4090, A6000) o varias GPUs; para Q3_K_L y Q2_K caben en GPUs de 16-24 GB (RTX 4080/4090, RTX 3090); NVFP4 requiere runtimes con soporte NVFP4 (GPUs Blackwell o equivalentes con soporte de ese formato).
- Cabe en GPU de consumo: sí, en las variantes Q3_K_L y Q2_K con GPUs de 16 GB o más; Q6_K requiere 24 GB o más.
- Opciones de despliegue: llama.cpp (build con soporte de visión Glimmer 1.5, por ejemplo b13494), llama-server con `--jinja` y `--reasoning-effort`; el formato GGUF es compatible con el ecosistema llama.cpp (Ollama y otros derivados no están confirmados en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La model card recomienda empezar con 4.096 tokens de contexto en local e ir aumentando según la memoria; el contexto de más de un millón de tokens declarado por Meta no es práctico en hardware de consumo.
- Las cuantizaciones agresivas (Q2_K, Q3_K_L) pueden degradar la calidad de razonamiento y la percepción visual respecto al checkpoint BF16 original; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- La variante NVFP4 solo es utilizable en runtimes con soporte NVFP4; en otros entornos hay que usar las K-quants.
- El soporte de visión requiere un build de llama.cpp con soporte Glimmer 1.5 (PR 35153, build b13494 o posterior); builds más antiguos no funcionarán con imágenes.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en tareas de código y matemáticas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano u otros idiomas.
- Licencia Apache 2.0, pero la model card enlaza una política de uso de Meta (`USAGE_POLICY.md`) que debe revisarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de funcionamiento verificado.
- Los tamaños indicados son GB decimales en disco; hay que reservar memoria adicional para contexto e imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/notschmee/Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Checkpoint NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4/tree/10be8b0abc62ea899ac715f7d9ad29517b203604
- Release GGUF de Meta (proyector visual): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/916bf4e6737f6e99751310a7d4c569f21da516aa/mmproj-Muse-Glimmer-1.5-30B-INT4.gguf
- Dataset de calibración: https://huggingface.co/datasets/RemySkye/bartowski_v5_semantic_25p
- PR de llama.cpp con soporte de visión Glimmer 1.5: https://github.com/ggml-org/llama.cpp/pull/35153
- Release de llama.cpp b13494: https://github.com/ggml-org/llama.cpp/releases/tag/b13494
- Checksums SHA-256: https://huggingface.co/notschmee/Muse-Glimmer-1.5-30B/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/notschmee/Muse-Glimmer-1.5-30B/blob/main/LICENSE
