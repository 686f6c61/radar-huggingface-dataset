# unnest-wintenboy/korean-law-kure-v2

## Resumen

`korean-law-kure-v2` es un modelo de recuperación de información legal en coreano basado en la arquitectura ModernBERT y en la técnica ColBERT de interacción tardía (late interaction), desarrollado por el usuario de Hugging Face `unnest-wintenboy`. Se construye mediante un ajuste fino con LoRA sobre `nlpai-lab/KURE-v2` (Korea University NLP & AI Lab), posteriormente fusionado en los pesos finales, con el objetivo de localizar fragmentos relevantes dentro de artículos legales extensos.

El modelo resuelve un problema concreto: la búsqueda de pasajes dentro de textos normativos largos (hasta 8.192 tokens por documento) donde una representación densa única pierde matices. Para ello emplea representaciones multi-vector por token y la puntuación MaxSim característica de ColBERT, lo que permite comparar pregunta y artículo a nivel de token.

Es relevante porque cubre un nicho poco atendido (retrieval jurídico en coreano) con una licencia permisiva Apache 2.0, un tamaño moderado (≈148,7 M de parámetros) y un formato directamente compatible con la librería PyLate. El entrenamiento se realizó con 39.414 pares de pregunta y artículo de referencia extraídos del Centro de Información Legal Nacional de Corea (법제처) a través del proyecto `legalize-kr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza ColBERT de interacción tardía |
| Parametros totales | 148.733.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens para documentos; 64 tokens por defecto para consultas |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `nlpai-lab/KURE-v2`, un encoder basado en ModernBERT especializado en coreano, y le añade la funcionalidad de ColBERT: cada token de la consulta y del documento genera un vector, y la similitud se calcula mediante MaxSim (para cada token de la consulta se toma el máximo de similitud con los tokens del documento y se suman). Este esquema de interacción tardía permite representar documentos largos sin colapsarlos en un único vector.

El ajuste se realizó una sola vez sobre el modelo base con LoRA y los pesos LoRA se fusionaron posteriormente en el modelo final. El conjunto de entrenamiento consta de 39.414 pares pregunta–artículo generados a partir de textos del Centro de Información Legal Nacional de Corea (법제처) mediante el proyecto `legalize-kr`. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de preferencia (RLHF/DPO). El uso previsto es el de un modelo de selección (reranker) en un pipeline de búsqueda SLS (search/late-interaction selection).

## Capacidades

- Recuperación de pasajes legales en coreano a nivel de token mediante interacción tardía (ColBERT/MaxSim).
- Codificación diferenciada de consultas (`is_query=True`) y documentos (`is_query=False`).
- Manejo de documentos largos de hasta 8.192 tokens, adecuado para artículos legales extensos.
- Puntuación de similitud pregunta–pasaje para reordenar candidatos de un sistema de búsqueda.
- Integración nativa con la librería PyLate 1.6.0 (`models.ColBERT`).
- Ejecución en CPU por defecto (según indica la model card), sin requerir GPU.
- No es un modelo generativo: no produce texto, razonamiento ni código; su salida son representaciones vectoriales y puntuaciones de similitud.

## Casos de uso

- Búsqueda de artículos legales relevantes: dado un artículo extenso de la legislación coreana, el modelo identifica los fragmentos (tokens) que mejor responden a una consulta, gracias a su ventana de 8.192 tokens y a la puntuación MaxSim.
- Reranking en un pipeline de recuperación jurídica: se usa como etapa de selección sobre los candidatos devueltos por un retriever denso o léxico, reordenándolos según la similitud pregunta–pasaje.
- Asistentes legales en coreano: alimenta la fase de recuperación de un sistema RAG que responde consultas sobre normativa, aportando los artículos de referencia antes de la generación.
- Sistemas de consulta sobre bases normativas (법제처): permite localizar disposiciones concretas dentro de corpus legales voluminosos sin necesidad de GPU.
- Herramientas de análisis documental para despachos y equipos jurídicos: comparación de consultas con cláusulas o artículos para localizar precedentes o normativa aplicable.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU y con 148,7 M de parámetros, es viable en servidores modestos o en pipelines de alto volumen con latencia controlada.
- Evaluación y benchmarking de recuperación legal en coreano: sirve como modelo de referencia para medir la calidad de sistemas de búsqueda jurídica en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 148,7 M de parámetros y pesos en fp32 el modelo ocupa aproximadamente 0,6 GB, por lo que cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en memoria RAM de CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU por defecto según la model card. Cualquier GPU con al menos 1–2 GB de VRAM libre es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: PyLate 1.6.0 (`models.ColBERT`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo ColBERT de recuperación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| korean-law-kure-v2 | 148,7 M | 8.192 tokens (doc.) | Retrieval legal coreano (ColBERT) | Apache 2.0 | Hugging Face |
| nlpai-lab/KURE-v2 (base) | no disponible | no disponible | Embeddings coreano general | no disponible | Hugging Face |
| Otros modelos ColBERT coreanos | no disponible | no disponible | Retrieval coreano | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El orden de los resultados de búsqueda no garantiza la aplicabilidad ni la vigencia de los artículos recuperados; la model card recomienda verificar fechas de entrada en vigor y excepciones en la fuente original del 법제처.
- Riesgo de alucinación no aplica directamente (no es generativo), pero sí de recuperar artículos derogados o no aplicables al caso.
- Soporte exclusivo de coreano; no se documenta rendimiento en otros idiomas.
- La longitud de consulta por defecto es de 64 tokens, lo que puede limitar consultas muy largas.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribución más allá de las estándar de dicha licencia.
- No hay información sobre sesgos, evaluación de calidad ni métricas de rendimiento publicadas; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Al ser un ajuste con LoRA fusionado sobre KURE-v2, hereda las limitaciones del modelo base, que no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/unnest-wintenboy/korean-law-kure-v2
- Modelo base KURE-v2: https://huggingface.co/nlpai-lab/KURE-v2
- Proyecto legalize-kr: https://github.com/legalize-kr/legalize-kr
- Centro de Información Legal Nacional de Corea (법제처): https://www.law.go.kr/
