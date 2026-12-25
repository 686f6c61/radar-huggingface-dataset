# ulanvamos/bilge-embedding-1b-tr-rag-gguf

## Resumen

TRFlow-Bilge-1B-RAG (GGUF) es una conversión comunitaria a formato GGUF del modelo de embeddings `BILGEM-AI/Bilge-embedding-1B`, desarrollado por TÜBİTAK BİLGEM y empaquetado por el usuario `ulanvamos` para su uso con `llama.cpp` y la aplicación de escritorio TRFlow (`tr-autocomplete`). El modelo está diseñado para búsqueda semántica y pipelines RAG en turco, produciendo representaciones vectoriales de 2048 dimensiones a partir de un transformer de 16 capas y 1.268.058.144 parámetros.

La relevancia de esta ficha radica en que permite ejecutar un modelo de embeddings específicamente entrenado para turco en hardware de consumo, algo poco habitual: la mayoría de los modelos multilingües de embeddings optimizan para inglés o cubren el turco como idioma secundario. Al estar en GGUF con cuantizaciones de 3 y 4 bits (entre 682 MB y 793 MB), el modelo cabe en cualquier GPU moderna e incluso en CPU, y se integra directamente en `llama-server` con la opción `--embedding`.

No es un modelo generativo: su pipeline es `feature-extraction` y su salida son vectores de embedding, no texto. La conversión no es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, sino un trabajo independiente de la comunidad con 736 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 16 capas (encoder de embeddings), dimensión de salida 2048 |
| Parametros totales | 1.268.058.144 (1,27 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 512`) |
| Tipos de cuantizacion | Q4_K_M (793 MB), IQ4_XS (737 MB), Q3_K_M (682 MB) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License) |
| Formato de pesos | GGUF (también existe el modelo base en safetensors en `BILGEM-AI/Bilge-embedding-1B`) |

Otros metadatos: tamaño del repositorio 4,6 GB; librería `gguf`; pipeline `feature-extraction`; pre-tokenizador nativo `bilge` en upstream `llama.cpp` (`tokenizer.ggml.pre = "bilge"`); creado el 2026-12-14 y actualizado el 2026-12-25.

## Arquitectura y entrenamiento

El modelo base `Bilge-embedding-1B` es un transformer de 16 capas con 1.268.058.144 parámetros que produce embeddings de 2048 dimensiones. La conversión GGUF preserva las 16 capas completas del modelo original (a diferencia de la variante `TRFlow-Bilge-Mini-13L-RAG-GGUF`, que poda a 13 capas y destila para autocompletado) y emplea el pre-tokenizador nativo `bilge` añadido a `llama.cpp` en upstream, lo que permite tokenizar turco de forma coherente con el entrenamiento original.

No se dispone de información sobre el corpus de entrenamiento (número de tokens, composición del dataset, uso de objetivos contrastivos, RLHF o DPO) en los datos proporcionados. Tampoco se detalla si el modelo base emplea una estrategia de pooling específica; el ejemplo oficial de despliegue invoca `llama-server` con `--embedding --pooling mean`, lo que indica que el pooling por media es el modo de uso recomendado para esta conversión.

La innovación técnica destacable de esta publicación es el empaquetado: cuantizaciones Q4_K_M, IQ4_XS y Q3_K_M compatibles con `llama.cpp` y `llama-server`, con el pre-tokenizador `bilge` integrado, lo que elimina la necesidad de dependencias Python para servir embeddings en producción.

## Capacidades

- Generación de embeddings de texto en turco con dimensión de salida 2048 para búsqueda semántica, deduplicación y recuperación.
- Soporte nativo de `llama.cpp` y `llama-server` mediante el modo `--embedding` con pooling por media.
- Integración de un clic en la aplicación de escritorio TRFlow (`tr-autocomplete`), pestaña "Hafıza & RAG".
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Cuantizaciones ligeras que permiten inferencia en CPU y en GPU de consumo.
- Orientado específicamente a turco: el pre-tokenizador `bilge` y el modelo base están optimizados para ese idioma.
- No es un modelo generativo: no realiza generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No dispone de modo de pensamiento ni etiquetas think.
- No soporta agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica local en turco: servir el modelo con `llama-server -m trflow-bilge-1b-rag-Q4_K_M.gguf --embedding --pooling mean` y construir un índice vectorial sobre documentación interna en turco. La cuantización Q4_K_M de 793 MB permite desplegarlo en una estación de trabajo sin GPU dedicada.
- Pipeline RAG para asistentes en turco: generar embeddings de fragmentos de documentos y de consultas de usuario, y recuperar los fragmentos más similares antes de pasarlos a un LLM generativo. El modelo está etiquetado explícitamente para RAG y su tamaño de 1,27 B reduce el coste de indexación frente a alternativas multilingües de mayor tamaño.
- Deduplicación de corpus en turco: calcular embeddings de artículos, tickets o registros y agrupar por similitud coseno para eliminar duplicados antes de entrenar o almacenar. La dimensión 2048 ofrece suficiente granularidad para distinguir documentos cercanos.
- Autocompletado y sugerencias en editores en turco: integrado en TRFlow (`tr-autocomplete`), el modelo alimenta la recuperación de contexto relevante para el autocompletado del editor, aprovechando la variante Mini-13L para el modo más rápido.
- Clasificación y clustering de textos turcos: usar los embeddings como características de entrada para clasificadores ligeros (regresión logística, SVM) o para clustering (k-means) en tareas de moderación, triaje de tickets o análisis de opiniones.
- Búsqueda federada en dispositivos: al caber en 682-793 MB, el modelo puede ejecutarse en portátiles y equipos de borde para búsqueda semántica offline sobre datos locales en turco, sin enviar documentos a servicios en la nube.
- Evaluación de similitud en sistemas de recomendación: generar embeddings de ítems y usuarios para recuperación por vecinos más cercanos en catálogos en turco, con latencia baja gracias al tamaño reducido y a la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-0,8 GB con Q4_K_M (793 MB de pesos), 0,74 GB con IQ4_XS (737 MB) y 0,68 GB con Q3_K_M (682 MB), más el overhead de contexto y el índice vectorial en el proceso cliente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; el ejemplo oficial usa `-ngl 99` para descargar todas las capas. Funciona sin problemas en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque en estas dos últimas el modelo estará infrautilizado.
- Cabe en GPU de consumo: sí, en toda la gama actual (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y también en CPU con `llama.cpp`.
- Opciones de despliegue: `llama.cpp`, `llama-server` (con `--embedding --pooling mean`), la aplicación de escritorio TRFlow (`tr-autocomplete`) y la variante Mini-13L (`TRFlow-Bilge-Mini-13L-RAG-GGUF`) para el modo más rápido. No se indica soporte de vLLM, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRFlow-Bilge-1B-RAG (GGUF) | 1,27 B (16 capas, 2048 dim) | no disponible (ejemplo con `-c 512`) | GGUF Q4_K_M / IQ4_XS / Q3_K_M | bilge-community-1.0 | Hugging Face, TRFlow |
| TRFlow-Bilge-Mini-13L-RAG-GGUF | 13 capas (poda del base) | no disponible | GGUF | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-embedding-1B | 1,27 B (modelo base) | no disponible | safetensors | bilge-community-1.0 | Hugging Face |
| TRFlow-Bilge-5B-WSP-GGUF | 5 B (autocompletado, no embeddings) | no disponible | GGUF | bilge-community-1.0 | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con modelos de embeddings multilingües de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado solo en turco, no debe esperarse un rendimiento fiable en otros idiomas.
- Riesgo de alucinación: no aplica directamente por ser un modelo de embeddings, pero los vectores recuperados pueden devolver fragmentos irrelevantes si el corpus o la consulta están fuera del dominio turco cubierto por el entrenamiento.
- Limitaciones de contexto: la longitud máxima no está documentada; el ejemplo oficial usa `-c 512`, por lo que fragmentos más largos pueden truncarse y degradar la calidad del embedding.
- Restricciones de licencia: `bilge-community-1.0` (TÜBİTAK Bilge Community License) con atribución obligatoria "Built with Bilge — https://bilge.gov.tr/license" y referencia a `LICENSE`; es una licencia `other`, no estándar, por lo que conviene revisar sus términos antes de uso comercial en producción.
- No es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM: es una conversión comunitaria y puede no reflejar el comportamiento exacto del modelo base en `safetensors`.
- Al ser una cuantización de 3-4 bits, la calidad del embedding puede degradarse frente a la versión en punto flotante del modelo base; se recomienda validar la recuperación con un conjunto de evaluación propio.
- Requiere un `llama.cpp` en upstream con el pre-tokenizador `bilge` (`tokenizer.ggml.pre = "bilge"`); versiones antiguas pueden fallar al cargar el modelo.
- El repositorio pesa 4,6 GB por contener varias cuantizaciones; descargar solo el archivo `.gguf` deseado para evitar transferencias innecesarias.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/ulanvamos/bilge-embedding-1b-tr-rag-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Variante Mini-13L RAG: https://huggingface.co/ulanvamos/TRFlow-Bilge-Mini-13L-RAG-GGUF
- Variante 5B autocompletado: https://huggingface.co/ulanvamos/TRFlow-Bilge-5B-WSP-GGUF
- Aplicación de escritorio TRFlow: https://github.com/ulanvamos/tr-autocomplete
- Licencia Bilge Community: https://www.bilge.gov.tr/license/
