# raumzeit77/lupe-multilingual-reranker-small-GGUF

## Resumen
`raumzeit77/lupe-multilingual-reranker-small-GGUF` es una cuantización en formato GGUF (Q8_0) del modelo de reranking multilingüe `syntriq/lupe-multilingual-reranker-small`, publicada por el usuario raumzeit77 para su uso directo con `llama.cpp` y `llama-server` en modo reranking. El modelo tiene 140.641.921 parámetros (~141 M) y se distribuye en un único archivo de 157 MiB (~164 MB), lo que lo hace apto para ejecución en CPU o en GPUs de gama media y baja.

Su propósito es puntuar pares consulta-documento para reordenar resultados de recuperación en canalizaciones RAG y motores de búsqueda, un componente habitual en pipelines de generación aumentada por recuperación. La conversión se realizó desde los safetensors originales con `convert_hf_to_gguf.py` (outtype f16) y se cuantizó a Q8_0, heredando la licencia Apache-2.0 del modelo base. La publicación es muy reciente (30 de diciembre de 2026) y no cuenta con datos de descargas ni de rendimiento publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reranking para extracción de características; familia arquitectónica no detallada en la model card) |
| Parámetros totales | 140.641.921 (~141 M) |
| Parámetros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso de `llama-server` configura `-c 12288` (12.288 tokens) |
| Tipos de cuantización | Q8_0 (única cuantización publicada) |
| Idiomas soportados | no disponible (etiquetado como "multilingual" por el autor, sin lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
La model card del repositorio GGUF no detalla la arquitectura interna, los datos de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO. Lo que sí documenta es el proceso de conversión: partiendo de los safetensors de `syntriq/lupe-multilingual-reranker-small`, se aplicó `convert_hf_to_gguf.py` con `--outtype f16` y posteriormente `llama-quantize` con el tipo Q8_0. El resultado es un único GGUF (`lupe-multilingual-reranker-small-q8_0.gguf`) con SHA-256 `660c4c9f21e111f7e2486218cb3444959e38ad4f08639e2900529312cf04bf17`.

El pipeline declarado en el Hub es `text-ranking` y la etiqueta funcional es `feature-extraction`, lo que indica que el modelo produce puntuaciones de relevancia para pares consulta-documento en lugar de texto generativo. No se documentan innovaciones técnicas adicionales (atención lineal, decodificación especulativa, modos de razonamiento, etc.) en la información disponible.

## Capacidades
- Reranking de pares consulta-documento: puntuación de relevancia para reordenar candidatos recuperados en pipelines de búsqueda y RAG.
- Etiquetado multilingüe según el autor, aunque no se especifica la lista de idiomas cubiertos.
- Integración con `llama.cpp` mediante el modo `--reranking` de `llama-server`, con parámetros de fragmentación de prompt (`-b`, `-ub`) y paralelismo (`-np`).
- Procesamiento de contexto largo en la configuración de ejemplo (12.288 tokens con `-c 12288`).
- Compatible con endpoints del Hub (`endpoints_compatible`) para despliegue gestionado.
- No es un modelo generativo: no produce texto, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un reranker).

## Casos de uso
- RAG sobre documentación técnica: se recuperan los 50-100 fragmentos más cercanos con un retriever vectorial y se rerankean con este modelo para quedarse con los 5-10 más relevantes antes de pasarlos al LLM generador; su tamaño de 141 M permite ejecutarlo en CPU sin cuello de botella.
- Búsqueda empresarial multilingüe: en corpus con documentos en varios idiomas, el reranker puntúa consultas y pasajes en el mismo espacio semántico, mejorando el orden de resultados frente a la similitud coseno pura.
- Motor de búsqueda en sitios web pequeños: con 164 MB de peso y Q8_0, se puede servir con `llama-server --reranking` en un contenedor modesto para reordenar resultados de búsqueda por palabra clave o BM25.
- Sistemas de preguntas y respuestas sobre bases documentales: reordenar pasajes candidatos extraídos de manuales o normativas para reducir alucinaciones del modelo generador aguas abajo.
- Deduplicación y selección de contexto en agentes: cuando un agente acumula muchos fragmentos recuperados de distintas fuentes, el reranker prioriza los más relevantes para la consulta actual y recorta el contexto enviado al LLM.
- Evaluación offline de retrievers: usar el modelo para calcular métricas de ranking (nDCG, MRR) sobre conjuntos de evaluación propios sin depender de APIs externas, gracias a la licencia Apache-2.0 y a la ejecución local.
- Filtrado de candidatos en catálogos: reranking de descripciones de producto frente a la consulta del usuario en un motor de comercio electrónico, con latencia baja al ejecutarse en una sola GPU o en CPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~164 MB para los pesos en Q8_0, más overhead de la ventana de contexto; con `-c 12288` la memoria adicional de la caché KV dependerá de la arquitectura, no detallada en la model card.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el autor indica `-ngl 99`, es decir, cargar todas las capas en GPU, lo que funciona en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (por ejemplo, RTX 2060 o superior, e incluso iGPU con memoria compartida suficiente).
- Ejecución en CPU: viable por el tamaño del modelo; `llama-server` admite CPU sin `-ngl`.
- Opciones de despliegue: `llama.cpp` (`llama-server --reranking`), y cualquier runtime compatible con GGUF que soporte reranking (Ollama y TGI no están documentados para este caso).
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones. La configuración de ejemplo usa `-b 2048 -ub 2048 -np 4` como punto de partida para el batching.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada. La comparación se limita a los metadatos disponibles:

| Modelo | Parámetros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| raumzeit77/lupe-multilingual-reranker-small-GGUF | 141 M | no disponible (ejemplo con 12.288) | Apache-2.0 | GGUF (Q8_0) | Cuantización comunitaria del modelo base |
| syntriq/lupe-multilingual-reranker-small | 141 M | no disponible | Apache-2.0 | safetensors | Modelo base original |
| Otras alternativas de reranking multilingüe | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias
- La model card no documenta sesgos, composición del dataset ni evaluación de calidad; no hay garantía empírica de rendimiento.
- Al ser un reranker, no genera texto: no debe usarse como modelo conversacional ni como generador de respuestas.
- El etiquetado "multilingual" procede del autor sin lista explícita de idiomas; conviene validar el comportamiento en los idiomas de interés antes de producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de puntuaciones erróneas en dominios muy especializados o con jerga fuera de la distribución de entrenamiento.
- La cuantización Q8_0 introduce una pérdida mínima pero no nula respecto a los safetensors originales; para evaluaciones sensibles al ranking conviene comparar con el modelo base en f16.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no obstante, el repo es una conversión comunitaria (raumzeit77) y no está publicada por el autor original del modelo base, por lo que la trazabilidad de cambios depende del hash SHA-256 publicado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- La ventana de contexto real del modelo base no está confirmada en la model card; el valor de 12.288 del ejemplo de `llama-server` es una configuración de servidor, no una especificación oficial.

## Enlaces
- Repositorio GGUF: https://huggingface.co/raumzeit77/lupe-multilingual-reranker-small-GGUF
- Modelo base: https://huggingface.co/syntriq/lupe-multilingual-reranker-small
- Documentación de `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Script de conversión: `convert_hf_to_gguf.py` en el repositorio de `llama.cpp`
- Paper, blog o demo: no disponibles en la información proporcionada
