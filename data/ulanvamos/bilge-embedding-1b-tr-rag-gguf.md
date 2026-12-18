# ulanvamos/bilge-embedding-1b-tr-rag-gguf

## Resumen

`ulanvamos/bilge-embedding-1b-tr-rag-gguf` es una conversión a formato GGUF del modelo de embeddings `BILGEM-AI/Bilge-embedding-1B`, desarrollado originalmente por TÜBİTAK BİLGEM y convertido por el usuario independiente `ulanvamos` para su uso con `llama.cpp` y el ecosistema TR Flow. Se trata de un modelo de extracción de características (feature-extraction) orientado a la generación de representaciones vectoriales densas de 2048 dimensiones para texto en turco, pensado específicamente para búsqueda semántica local y pipelines de RAG (Retrieval-Augmented Generation).

El modelo cuenta con 1.268.058.144 parámetros (aproximadamente 1,27B) distribuidos en 16 capas, con una dimensión de embedding de 2048. La conversión GGUF conserva el pre-tokenizador nativo `bilge` de `llama.cpp` (`tokenizer.ggml.pre = "bilge"`), lo que permite ejecutar el modelo directamente con `llama-server` en modo embedding sin dependencias adicionales. Es relevante porque ofrece una alternativa cuantizada de menos de 800 MB para RAG en turco completamente local, sin necesidad de GPU de gran tamaño ni de servicios en la nube.

Esta ficha se centra en la versión GGUF de la comunidad; no es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, y la licencia aplicable es la Bilge Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 16 capas, dimensión de embedding 2048 (modelo de embeddings; arquitectura interna detallada no disponible) |
| Parametros totales | 1.268.058.144 (~1,27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso de `llama-server` emplea `-c 512`) |
| Tipos de cuantizacion | Q4_K_M (793 MB), IQ4_XS (737 MB), Q3_K_M (682 MB) |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 (`bilge-community-1.0`) |
| Formato de pesos | GGUF |
| Modelo base | BILGEM-AI/Bilge-embedding-1B |
| Pipeline | feature-extraction |
| Pooling | mean (según ejemplo de uso) |
| Tamano del repositorio | 4,6 GB |

## Arquitectura y entrenamiento

El modelo base `Bilge-embedding-1B` es un modelo de embeddings de 16 capas con 1,27B de parámetros y vectores de salida de 2048 dimensiones. La versión GGUF preserva la arquitectura completa y el pre-tokenizador nativo `bilge` de `llama.cpp`, lo que garantiza compatibilidad con el formato de tokenización original. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o entrenamiento contrastivo específico.

La innovación técnica destacable de esta conversión es la integración del pre-tokenizador `bilge` en `llama.cpp` para modelos de embeddings en turco, junto con la disponibilidad de cuantizaciones de tipo K-quant (Q4_K_M, IQ4_XS, Q3_K_M) que reducen el tamaño del modelo a entre 682 y 793 MB, permitiendo su despliegue en entornos con recursos limitados. El autor menciona también una variante podada de 13 capas con destilación para autocompletado (`ulanvamos-bilge-mini-13l-rag-gguf`), aunque no forma parte de este repositorio.

## Capacidades

- Generación de embeddings densos de 2048 dimensiones para texto en turco.
- Búsqueda semántica local sobre corpus en turco.
- Soporte para pipelines de RAG (Retrieval-Augmented Generation) mediante recuperación vectorial.
- Compatibilidad con `llama.cpp` en modo servidor (`llama-server --embedding`).
- Integración con la aplicación de escritorio TR Flow (`tr-autocomplete`) en la pestaña de memoria y RAG.
- Pooling configurable (el ejemplo de uso emplea `--pooling mean`).
- Ejecución local sin dependencias de servicios en la nube.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; el modelo es exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica en corpus turcos: el modelo genera embeddings de 2048 dimensiones que permiten indexar documentos en turco y recuperar los fragmentos más relevantes por similitud vectorial, con un tamaño de modelo inferior a 800 MB en Q4_K_M.
- Pipeline RAG en aplicaciones locales: integrado con `llama-server --embedding --pooling mean`, puede servir como recuperador en un sistema RAG que combine este modelo con un LLM generador, todo ejecutándose en local sin llamadas a APIs externas.
- Asistentes de documentación en turco: permite construir un índice vectorial de manuales técnicos, normativa o documentación interna en turco para responder consultas con contexto recuperado, aprovechando el pre-tokenizador nativo `bilge` para una tokenización adecuada del turco.
- Autocompletado en TR Flow: el modelo se integra en la aplicación de escritorio `tr-autocomplete` en la pestaña Hafıza & RAG, donde el usuario puede descargar y seleccionar cualquiera de las cuantizaciones en un clic para búsqueda semántica local.
- Deduplicación y agrupamiento de textos en turco: los embeddings generados permiten calcular similitud coseno entre documentos para detectar duplicados o agrupar contenidos temáticamente, con un coste de cómputo reducido gracias a las cuantizaciones de 3 y 4 bits.
- Clasificación zero-shot por similitud: comparando el embedding de una consulta con embeddings de etiquetas o prototipos en turco, se pueden construir clasificadores ligeros sin entrenamiento adicional, útil en entornos con pocos datos etiquetados.
- Búsqueda en bases de conocimiento privadas: al ejecutarse completamente en local con GGUF, es adecuado para escenarios con requisitos de privacidad donde los documentos no pueden enviarse a servicios externos, manteniendo el corpus en turco dentro de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-0,8 GB para las cuantizaciones Q3_K_M (682 MB), IQ4_XS (737 MB) y Q4_K_M (793 MB), más el overhead de contexto y el servidor `llama-server`.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o superiores. En el ejemplo de uso se emplea `-ngl 99`, descargando todas las capas en GPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU con `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), `llama-server` con `--embedding --pooling mean`, y la aplicación TR Flow (`tr-autocomplete`) que gestiona la descarga y selección de cuantizaciones. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| ulanvamos/bilge-embedding-1b-tr-rag-gguf | ~1,27B | No disponible | Turco | Bilge Community 1.0 | GGUF (Q4_K_M, IQ4_XS, Q3_K_M) |
| BILGEM-AI/Bilge-embedding-1B | ~1,27B | No disponible | Turco | Bilge Community 1.0 | Pesos originales (formato no especificado) |
| ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf | No disponible (13 capas podadas) | No disponible | Turco | Bilge Community 1.0 | GGUF |
| ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf | ~5B (según nombre) | No disponible | Turco | Bilge Community 1.0 | GGUF |

La comparativa se limita a variantes del mismo ecosistema Bilge/TR Flow, ya que no se dispone de datos sobre modelos alternativos de embeddings en turco en la información proporcionada. La versión mini de 13 capas está podada y destilada para autocompletado, por lo que es más rápida pero con menor capacidad de representación que la versión completa de 16 capas.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para turco; su rendimiento en otros idiomas no está garantizado y no se documenta.
- Es un modelo de embeddings, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La licencia Bilge Community 1.0 impone atribución obligatoria ("Built with Bilge — https://bilge.gov.tr/license") y puede tener restricciones adicionales para uso comercial; es necesario revisar el texto completo de la licencia antes de desplegarlo en producción.
- Esta conversión GGUF es comunitaria y no oficial; no está respaldada por TÜBİTAK ni TÜBİTAK BİLGEM, por lo que la calidad de la cuantización y la compatibilidad futura con `llama.cpp` dependen del mantenedor `ulanvamos`.
- La longitud de contexto no está documentada; el ejemplo de uso emplea `-c 512`, lo que sugiere que fragmentos largos deben dividirse en chunks de tamaño moderado.
- El pooling debe configurarse explícitamente (`--pooling mean` en el ejemplo); usar un pooling distinto puede degradar la calidad de los embeddings.
- No se han publicado benchmarks que permitan verificar la calidad de recuperación frente a alternativas; se recomienda evaluar en el corpus concreto antes de adoptarlo en producción.
- Riesgo de sesgos y alucinación en el espacio de embeddings: los vectores pueden reflejar sesgos presentes en los datos de entrenamiento del modelo base, y la recuperación puede devolver fragmentos poco relevantes si el corpus o las consultas están fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/ulanvamos/bilge-embedding-1b-tr-rag-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge Community 1.0: https://www.bilge.gov.tr/license/
- Aplicación TR Flow (tr-autocomplete): https://github.com/ulanvamos/tr-autocomplete
- Variante podada 13L RAG: https://huggingface.co/ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf
- LLM 5B de autocompletado: https://huggingface.co/ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf
