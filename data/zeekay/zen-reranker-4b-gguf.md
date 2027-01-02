# zeekay/zen-reranker-4B-GGUF

## Resumen

Zen Reranker 4B GGUF es un modelo de reranking de tipo cross-encoder en formato GGUF pensado para puntuar la relevancia de pares consulta-documento en pipelines de recuperación y RAG. Lo publica el proyecto Zen LM, desarrollado conjuntamente por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organización 501(c)(3)); esta ficha concreta corresponde a `zeekay/zen-reranker-4B-GGUF`, una edición de investigación personal derivada del maestro canónico `zenlm/zen-reranker-4B-GGUF`.

El modelo cuenta con 4.410.057.216 parámetros de pesos completos según los metadatos del Hub, se etiqueta con el pipeline `text-classification` y declara soporte para inglés y chino. La arquitectura declarada en las etiquetas es Qwen3, aunque la model card no detalla la configuración interna, los datos de entrenamiento ni la ventana de contexto.

Su relevancia práctica reside en que es un reranker ligero de aproximadamente 4B parámetros distribuido ya cuantizado en GGUF (tamaño de repositorio de 2,7 GB), lo que permite ejecutarlo en GPUs de consumo o incluso en CPU para reordenar resultados tras una primera fase de recuperación. La licencia Apache-2.0 facilita su integración en entornos comerciales. El repositorio es muy reciente (creado el 1 de enero de 2027) y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (según etiquetas del Hub); cross-encoder para reranking |
| Parametros totales | 4.410.057.216 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye en GGUF, sin detallar los niveles de cuantización incluidos) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un cross-encoder de reranking para puntuación de relevancia en pipelines de RAG y recuperación de alta precisión. Las etiquetas del Hub apuntan a la familia Qwen3, aunque la model card no especifica la configuración de capas, cabezales, dimensiones de atención ni el mecanismo de agregación de la puntuación de relevancia.

No se han publicado datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el proceso de entrenamiento (supervisado, RLHF, DPO) ni innovaciones técnicas concretas. El repositorio figura como derivado mediante ajuste fino (`base_model_relation: finetune`) del modelo canónico `zenlm/zen-reranker-4B-GGUF`, por lo que se desconoce en qué difiere exactamente esta edición personal de investigación respecto al maestro.

## Capacidades

- Reranking de pares consulta-documento: devuelve una puntuación de relevancia para reordenar candidatos de una fase de recuperación previa.
- Integración en pipelines RAG: diseñado explícitamente para la fase de scoring posterior al retrieval (por ejemplo, tras una búsqueda vectorizada o léxica).
- Clasificación de texto: el repositorio declara el pipeline `text-classification`.
- Soporte multilingüe limitado a inglés y chino (en, zh).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` figura en los metadatos del Hub.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento, visión ni audio.

## Casos de uso

- Reranking en pipelines RAG empresariales: tras una recuperación inicial con un bi-encoder (por ejemplo, kilometraje top-50), el modelo puntúa cada par consulta-chunk y permite recuperar los 5-10 fragmentos más relevantes para el LLM generador, mejorando la precisión factual de las respuestas.
- Búsqueda en documentación técnica interna: reordenar resultados de búsqueda sobre distintas bases de conocimiento (wikis, manuales) para priorizar las secciones relevantes en una interfaz de consulta.
- Atención al cliente basada en base de conocimiento: dado el soporte declarado de inglés y chino, puede emplearse en sistemas de soporte bilingües para seleccionar los artículos más relevantes a la pregunta del usuario antes de generar la respuesta.
- Evaluación y filtrado de conjuntos de datos: puntuar la relevancia de pares (pregunta, pasaje) para depurar datasets de entrenamiento o validación de modelos de búsqueda.
- Sistemas de recomendación de contenido textual: reordenar candidatos recuperados según la afinidad entre una descripción de interés o histórico de consultas y los documentos candidatos.
- Deduplicación y priorización de referencias en un asistente de investigación: puntuar resúmenes o abstracts candidatos frente a una consulta compleja para priorizar los que se incluyen en una síntesis.
- Prefiltrado en pipelines de clasificación de corpus: en combinación con un modelo generador, filtrar documentos candidatos antes de aplicar evaluaciones más costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación (nDCG, MRR, MAP), ni resultados en conjuntos como BEIR, MS MARCO o C-MTEB.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio empaqueta 4,41B parámetros en un total de 2,7 GB; dependiendo de la cuantización concreta de cada fichero GGUF dentro del repo (no detallada), la huella en memoria rondará los 2,5-4 GB en cuantizaciones de 4-6 bits y en torno a 8-9 GB si se ejecuta en FP16.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4070, RTX 4090) es suficiente para cuantizaciones de 4 bits; A100 y H100 permiten procesar lotes amplios de pares para reranking masivo.
- Consumer GPU: sí, cabe en GPUs de consumo modernas (RTX 3060+); con GGUF también puede ejecutarse en CPU o en Apple Silicon vía llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y servidores compatibles con GGUF; la model card muestra el arranque mediante `hanzo-engine serve -m zeekay/zen-reranker-4B-GGUF --port 36900` instalando el cliente con `hanzo.sh`. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints estándar.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de modelos comparables en la información disponible que permitan elaborar una comparativa sólida con métricas. Como referencia estructural, los rerankers open-weight de tamaño similar (cross-encoders de ~3-7B) suelen publicarse con licencias permisivas y soporte GGUF, pero no se han aportado números concretos de ninguno en el material disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| zeekay/zen-reranker-4B-GGUF | 4,41B | no disponible | Apache-2.0 | GGUF | no disponible |
| zenlm/zen-reranker-4B-GGUF | no disponible | no disponible | Apache-2.0 (repo maestro) | GGUF | no disponible |

## Limitaciones y advertencias

- Esta ficha corresponde a una edición personal de investigación (Zach Kelling), derivada del maestro `zenlm/zen-reranker-4B-GGUF`; no se documenta el alcance del ajuste fino realizado ni sus posibles regresiones respecto del original.
- El repositorio es de reciente creación (1 de enero de 2027) y no registra descargas ni valoraciones, por lo que carece de validación comunitaria documentada.
- Idiomas: solo se declaran inglés y chino; no hay garantías para otros idiomas.
- Contexto y cuantizaciones: no están documentados los límites de longitud de entrada ni los niveles GGUF incluidos en el repositorio.
- Riesgo de sesgos y de alucinación en las puntuaciones: no se han publicado evaluaciones de sesgo ni análisis de errores en el reranking.
- Licencia Apache-2.0: permite uso comercial con las condiciones estándar del texto de la licencia; conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio.
- No se documentan procedimientos de evaluación ni métricas de calidad, lo que dificulta justificar su elección en producción frente a alternativas más evaluadas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/zeekay/zen-reranker-4B-GGUF
- Modelo base canónico: https://huggingface.co/zenlm/zen-reranker-4B-GGUF
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Sitio y blog del autor de la edición: https://zeekay.io · https://blog.zeekay.io
- Colección Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
