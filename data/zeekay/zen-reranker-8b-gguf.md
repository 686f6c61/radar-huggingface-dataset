# zeekay/zen-reranker-8B-GGUF

## Resumen

Zen Reranker 8B GGUF es un modelo de reranking basado en cross-encoder, publicado en formato GGUF y orientado a puntuación de relevancia de alta precisión en pipelines de recuperación de información y RAG. Lo publica Zen LM, proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, una entidad 501(c)(3). Esta ficha concreta, `zeekay/zen-reranker-8B-GGUF`, es una edición de investigación personal derivada del repositorio canónico `zenlm/zen-reranker-8B-GGUF`.

El modelo cuenta con 8.188.548.096 parámetros según los metadatos del Hub, se distribuye bajo licencia Apache-2.0 y soporta inglés y chino. Su pipeline declarado es `text-classification`, y su función es puntuar pares consulta-documento para reordenar candidatos recuperados por un motor de búsqueda o un retriever vectorial.

Es relevante porque ofrece una alternativa open weight de 8B parámetros en formato GGUF, lo que facilita su despliegue en infraestructura local o en servidores con GPU modestas sin depender de servicios externos de reranking. No obstante, la información disponible sobre el modelo es muy limitada: no se detallan datos de arquitectura interna, composición del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en Qwen3 (según tag `qwen3`); detalles internos no disponibles |
| Parámetros totales | 8.188.548.096 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (no se detallan los niveles concretos publicados) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card describe el modelo como un cross-encoder para reranking de alta precisión en pipelines de RAG y recuperación. El tag `qwen3` sugiere una base derivada de la familia Qwen3, y el campo `base_model_relation: finetune` indica que este repositorio es un ajuste fino del modelo canónico `zenlm/zen-reranker-8B-GGUF`.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. Tampoco se especifica si el modelo emplea un cabezal de clasificación binaria o regresión para la puntuación de relevancia.

## Capacidades

- Puntuación de relevancia de pares consulta-documento mediante arquitectura cross-encoder.
- Reranking de resultados recuperados en pipelines de búsqueda y RAG.
- Clasificación de texto según el pipeline declarado (`text-classification`).
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad conversacional declarada en los tags (`conversational`), aunque su función principal es el reranking.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los k documentos más similares con un retriever vectorial, el modelo puntúa cada par consulta-documento y reordena los candidatos antes de pasarlos al generador, mejorando la precisión de las respuestas.
- Búsqueda empresarial interna: integrar el modelo como etapa de segunda fase en un motor de búsqueda sobre documentación corporativa, donde el retriever inicial devuelve cientos de resultados y el reranker reduce a los más relevantes.
- Atención al cliente con base de conocimiento: seleccionar los fragmentos de documentación más pertinentes a la consulta del usuario antes de construir el prompt de respuesta, reduciendo alucinaciones por contexto irrelevante.
- Sistemas de preguntas y respuestas sobre documentación técnica: reordenar pasajes extraídos de manuales o referencias de API para priorizar los que contienen la respuesta.
- Evaluación de calidad de recuperación: usar las puntuaciones del modelo para medir y monitorizar la relevancia de un corpus indexado en tareas de evaluación offline.
- Filtrado de resultados en aplicaciones de comercio electrónico o catálogos: puntuar descripciones de producto frente a la consulta del usuario para ordenar la presentación de resultados.
- Investigación académica en recuperación de información: servir como baseline open weight de 8B parámetros para experimentos comparativos de reranking en inglés y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.188.548.096 parámetros, en cuantización Q4 rondaría aproximadamente 5-6 GB de pesos; en Q8 aproximadamente 8-9 GB; en FP16 aproximadamente 16 GB. No se especifican los niveles de cuantización publicados en el repositorio.
- GPU recomendadas: para FP16, GPU con 16-24 GB como RTX 4090, A10G o L4; para cuantizaciones Q4/Q8, GPU consumer de 8-12 GB como RTX 3060, RTX 4070 o RTX 4080.
- Cabe en GPU consumer: sí, en cuantizaciones Q4 y Q8 con GPU de 8 GB o más.
- Opciones de despliegue: el modelo se distribuye en GGUF, compatible con llama.cpp y Ollama. La model card menciona `hanzo-engine serve -m zeekay/zen-reranker-8B-GGUF --port 36900` como comando de despliegue. El tag `endpoints_compatible` indica compatibilidad con endpoints. No se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zeekay/zen-reranker-8B-GGUF | 8,19 B | No disponible | Apache-2.0 | GGUF | Ficha actual |
| zenlm/zen-reranker-8B-GGUF | 8,19 B (presumible, mismo linaje) | No disponible | Apache-2.0 | GGUF | Modelo base canónico del que deriva esta ficha |
| Otros rerankers open weight de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas concretas en la información proporcionada |

No se dispone de datos de rendimiento que permitan comparar cuantitativamente este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Información muy escasa: la model card no detalla arquitectura interna, longitud de contexto, niveles de cuantización ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Cobertura lingüística limitada a inglés y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo ni evaluaciones de robustez. Al ser un cross-encoder, su salida es una puntuación de relevancia y no texto generado, pero la puntuación puede verse sesgada por los datos de entrenamiento no documentados.
- Repositorio de edición personal: esta ficha es un fork de investigación de `zeekay`, con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y conservación de avisos. Debe revisarse el archivo `NOTICE` del repositorio.
- La etiqueta `conversational` en los tags puede llevar a confusión sobre la función principal del modelo, que es el reranking y no la generación conversacional.
- No se documenta el tamaño máximo de par consulta-documento admitido; en cross-encoders, pares demasiado largos pueden truncarse y degradar la puntuación.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen-reranker-8B-GGUF
- Modelo base canónico: https://huggingface.co/zenlm/zen-reranker-8B-GGUF
- Colección Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Blog del autor: https://blog.zeekay.io
- Sitio del autor: https://zeekay.io
- Script de instalación mencionado en la model card: https://hanzo.sh
