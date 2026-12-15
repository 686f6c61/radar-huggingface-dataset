# ulanvamos/bilge-embedding-1b-tr-rag-gguf

## Resumen

`ulanvamos/bilge-embedding-1b-tr-rag-gguf` es una cuantización comunitaria en formato GGUF del modelo de embeddings densos en turco `BILGEM-AI/Bilge-embedding-1B`, desarrollado originalmente por TÜBİTAK BİLGEM. El modelo produce representaciones vectoriales de 2048 dimensiones orientadas a recuperación de información y generación aumentada por recuperación (RAG) en lengua turca, y esta variante está empaquetada específicamente para ejecutarse con `llama.cpp` y `llama-server`.

El aporte principal de esta publicación no es el modelo base, sino el parcheo del encabezado GGUF `tokenizer.ggml.pre` (de `bilge` a `gpt-2`), que permite cargar el modelo con `llama-server --embedding` sin errores. Se distribuye en tres niveles de cuantización (Q4_K_M, IQ4_XS y Q3_K_M) con tamaños de entre 715 MB y 832 MB, lo que facilita su despliegue en equipos de escritorio con Windows y en pipelines locales de RAG.

El modelo cuenta con 1.268.058.144 parámetros y está licenciado bajo `bilge-community-1.0`, una variante de Apache 2.0 con términos adicionales de TÜBİTAK BİLGEM. No es una publicación oficial de TÜBİTAK BİLGEM, sino una cuantización comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings densos, base transformer) |
| Parametros totales | 1.268.058.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 512`) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q3_K_M |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (Apache 2.0 + términos TÜBİTAK BİLGEM) |
| Formato de pesos | GGUF |
| Dimension de embedding | 2048 |
| Tamano del repo | 2.3 GB |
| Libreria | gguf (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `BILGEM-AI/Bilge-embedding-1B` en la documentación proporcionada. Se trata de un modelo de embeddings densos de aproximadamente 1.268 millones de parámetros que genera vectores de 2048 dimensiones, orientado a tareas de recuperación en turco.

Tampoco se han publicado en la información disponible detalles sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La única innovación técnica documentada en esta publicación es el parcheo del encabezado GGUF `tokenizer.ggml.pre` para compatibilidad con `llama.cpp`, junto con el uso de pooling por media (`--pooling mean`) en el servidor de embeddings.

## Capacidades

- Generación de embeddings densos de 2048 dimensiones para texto en turco.
- Recuperación semántica y búsqueda vectorial orientada a pipelines de RAG.
- Compatibilidad con `llama.cpp` y `llama-server --embedding` tras el parcheo del tokenizador.
- Integración con el motor de memoria personal y Auto-RAG de la aplicación de escritorio TR Flow (`ulanvamos/tr-autocomplete`), junto con recuperación híbrida RRF en turco y caché de consultas en RAM.
- Soporte de pooling por media (`--pooling mean`) para agregación de representaciones.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, ya que es un modelo exclusivamente de extracción de características.
- Capacidad multilingüe limitada al turco según los metadatos del modelo.

## Casos de uso

- Búsqueda semántica en corpus turcos: el modelo genera embeddings de 2048 dimensiones que permiten indexar y recuperar documentos por similitud semántica en bases vectoriales locales, aprovechando su cuantización compacta (715-832 MB) para despliegues en escritorio.
- RAG local en aplicaciones de escritorio: integrado en TR Flow (`tr-autocomplete`) como motor de memoria personal y Auto-RAG, combinado con recuperación híbrida RRF en turco y caché de consultas en RAM para respuestas contextualizadas sin conexión a servicios en la nube.
- Autocompletado contextual en turco: el modelo alimenta la recuperación de fragmentos relevantes que después se pasan a un modelo generador (`Kumru-2B` o `Kumru-Mini-15L`) para completar texto en editores o IDE.
- Sistemas de preguntas y respuestas sobre documentación interna: indexación de manuales, políticas o bases de conocimiento en turco para recuperar los pasajes más relevantes antes de la generación.
- Deduplicación y agrupación de documentos: el vector de 2048 dimensiones permite calcular similitud entre textos turcos para detectar duplicados o agrupar contenidos por temática.
- Filtrado y clasificación semántica de contenidos: uso de los embeddings como características de entrada para clasificadores posteriores en tareas de moderación, enrutamiento o etiquetado en turco.
- Servicio de embeddings autoalojado: despliegue con `llama-server --embedding --pooling mean -c 512 -ngl 99` para exponer un endpoint compatible con clientes de embeddings en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.7-0.9 GB según la cuantización (Q3_K_M 715 MB, IQ4_XS 773 MB, Q4_K_M 832 MB), más overhead del runtime de `llama.cpp`.
- GPU recomendadas: no se especifican modelos concretos en la documentación; por el tamaño del modelo, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente, incluidas GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 3060, RTX 4060 o superiores, y también en equipos con memoria unificada (Apple Silicon, iGPU con suficiente memoria compartida).
- Opciones de despliegue: `llama.cpp` y `llama-server --embedding` (documentados); también es compatible con la aplicación TR Flow (`ulanvamos/tr-autocomplete`) en Windows. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- El ejemplo de uso recomienda `-ngl 99` (descargar todas las capas a GPU) y `-c 512` como longitud de contexto de trabajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ulanvamos/bilge-embedding-1b-tr-rag-gguf` | 1.268.058.144 | no disponible | 2048 | bilge-community-1.0 | GGUF en Hugging Face |
| `BILGEM-AI/Bilge-embedding-1B` (modelo base) | 1.268.058.144 | no disponible | 2048 | bilge-community-1.0 | Pesos originales en Hugging Face |
| Otros modelos de embeddings en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco; no se documenta soporte para otros idiomas.
- Es un modelo de embeddings, no de generación: no produce texto, no razona ni ejecuta tool calling.
- No es una publicación oficial de TÜBİTAK BİLGEM, sino una cuantización comunitaria; la calidad puede diferir de los pesos originales.
- La licencia `bilge-community-1.0` incluye términos adicionales de TÜBİTAK BİLGEM más allá de Apache 2.0; es necesario revisar el texto completo en https://www.bilge.gov.tr/license/ antes de uso comercial.
- El parcheo del encabezado `tokenizer.ggml.pre` (de `bilge` a `gpt-2`) es una modificación manual del GGUF; conviene validar la calidad de los embeddings frente a los pesos originales.
- No se han publicado benchmarks que permitan verificar la calidad de recuperación de esta cuantización.
- La longitud de contexto efectiva no está documentada; el ejemplo de uso emplea `-c 512`, por lo que textos más largos pueden requerir truncado o chunking.
- Riesgo de alucinación no aplicable directamente al ser un modelo de embeddings, pero sí afecta a los sistemas RAG que lo utilicen si la recuperación devuelve pasajes irrelevantes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/ulanvamos/bilge-embedding-1b-tr-rag-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://www.bilge.gov.tr/license/
- Sitio de Bilge: https://bilge.gov.tr/license
- Repositorio TR Flow (`tr-autocomplete`): https://github.com/ulanvamos/tr-autocomplete
