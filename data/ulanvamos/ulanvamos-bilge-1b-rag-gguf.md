# ulanvamos/ulanvamos-bilge-1b-rag-gguf

## Resumen

Ulanvamos-Bilge-1B-RAG (GGUF) es una conversión comunitaria a formato GGUF del modelo de embeddings turco `BILGEM-AI/Bilge-embedding-1B`, desarrollado originalmente por TÜBİTAK BİLGEM. El modelo está orientado a la generación de representaciones vectoriales (embeddings) para pipelines de recuperación aumentada por generación (RAG) en turco, y esta variante ha sido exportada y cuantizada por el usuario `ulanvamos` para su uso con `llama.cpp` y con la herramienta TR Flow (`tr-autocomplete`).

La relevancia de esta ficha radica en que permite ejecutar un modelo de embeddings de 1.268 millones de parámetros en CPU o GPU de consumo mediante cuantización de 3 y 4 bits, con ficheros de entre 681,9 MB y 793,4 MB. Se trata de una derivación no oficial: no está avalada ni certificada por TÜBİTAK BİLGEM, y su licencia (Bilge Community License 1.0) impone condiciones específicas de atribución y uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 16 capas, exportado como `LlamaForCausalLM` con `tie_word_embeddings=true` y atención bidireccional preservada |
| Parametros totales | 1.268.058.144 (aproximadamente 1,27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 512`) |
| Tipos de cuantizacion | Q4_K_M (793,4 MB), IQ4_XS (736,8 MB), Q3_K_M (681,9 MB) |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 (`bilge-community-1.0`) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 16 capas con atención bidireccional, diseñado para extracción de características (embeddings) y no para generación autoregresiva. La conversión a GGUF mantiene los pesos completos de 1,27B parámetros, conserva la atención bidireccional y emplea el pre-tokenizador nativo de `llama.cpp` `LLAMA_VOCAB_PRE_TYPE_BILGE` (`tokenizer.ggml.pre = "bilge"`). El pooling recomendado para obtener embeddings es la media (`--pooling mean`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de ajuste. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia conversión a GGUF y la cuantización.

## Capacidades

- Generación de embeddings de texto en turco para búsqueda semántica y recuperación de información.
- Extracción de características vectoriales con pooling por media, apta para pipelines RAG.
- Integración con `llama.cpp` mediante `llama-server --embedding`.
- Compatibilidad con la herramienta TR Flow (`tr-autocomplete`) del autor de la conversión.
- Soporte de cuantización en 3 y 4 bits para ejecución local en CPU y GPU.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento.

## Casos de uso

- Búsqueda semántica en corpus turcos: el modelo genera embeddings de consultas y documentos para recuperar los fragmentos más relevantes en una base vectorial, aprovechando su entrenamiento específico en turco.
- Pipelines RAG en producción: se integra como componente de recuperación mediante `llama-server --embedding --pooling mean`, sirviendo embeddings a un LLM generador posterior.
- Autocompletado en editor de código o texto turco: la variante está pensada para TR Flow (`tr-autocomplete`), que consume los embeddings para sugerencias contextuales.
- Indexación de documentación interna en empresas turcas: al ejecutarse en CPU con ficheros de menos de 800 MB, permite desplegar búsqueda semántica sin GPU dedicada.
- Deduplicación y agrupamiento de documentos: los vectores permiten detectar similitud entre textos turcos para clustering o eliminación de duplicados.
- Sistemas de preguntas y respuestas sobre normativa o documentación legal turca: la recuperación semántica en el idioma nativo mejora la precisión frente a modelos multilingües genéricos.
- Filtrado de contenido en plataformas turcas: comparación de embeddings para clasificación y moderación de textos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-0,8 GB para Q3_K_M, 0,75-0,85 GB para IQ4_XS y 0,8-0,9 GB para Q4_K_M, más el overhead de contexto y del servidor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede usar `-ngl 99` para descargar todas las capas a GPU.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; también funciona íntegramente en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server --embedding --pooling mean`), y cualquier runtime compatible con GGUF que soporte el pre-tokenizador `bilge`.
- Latencia y throughput estimados: no disponibles. El autor recomienda `-c 512` en el ejemplo de servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ulanvamos-Bilge-1B-RAG (GGUF) | 1,27B | No disponible | Turco | Bilge Community 1.0 | GGUF | Conversión comunitaria no oficial |
| BILGEM-AI/Bilge-embedding-1B | 1,27B | No disponible | Turco | Bilge Community 1.0 | Safetensors (base) | Modelo original de TÜBİTAK BİLGEM |
| ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf | No disponible (13 capas, 720 MB en Q4_K_M) | No disponible | Turco | Bilge Community 1.0 | GGUF | Versión podada y destilada para RAG, con mayor Recall@3 y MRR según el autor |

## Limitaciones y advertencias

- Conversión no oficial: no está avalada, certificada ni validada por TÜBİTAK BİLGEM; el autor lo indica explícitamente.
- Licencia restrictiva: Bilge Community License 1.0 impone atribución obligatoria ("Built with Bilge — https://bilge.gov.tr/license") y condiciones específicas que deben revisarse antes de uso comercial.
- Solo turco: no está entrenado ni validado para otros idiomas.
- No es un modelo generativo: no debe usarse para completar texto ni para tareas de generación; su única salida son embeddings.
- Riesgo de sesgos: no se documentan análisis de sesgo del modelo base ni de la conversión.
- Longitud de contexto no documentada: el ejemplo de uso fija `-c 512`, por lo que textos más largos pueden requerir truncado o chunking.
- La cuantización a 3 y 4 bits puede degradar ligeramente la calidad de los embeddings frente a los pesos originales en safetensors.
- No se han publicado benchmarks que permitan validar el rendimiento de esta conversión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/ulanvamos/ulanvamos-bilge-1b-rag-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Versión mini 13 capas: https://huggingface.co/ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf
- Licencia Bilge: https://www.bilge.gov.tr/license/
- Repositorio TR Flow (`tr-autocomplete`): https://github.com/ulanvamos/tr-autocomplete
