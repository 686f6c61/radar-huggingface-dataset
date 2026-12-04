# ryusuke8318/JRAG-PathRR-pr45

## Resumen

JRAG-PathRR-pr45 es un modelo de reranking (reordenación de candidatos) especializado en tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés. Lo desarrolla el usuario ryusuke8318 y se construye sobre cl-nagoya/ruri-v3-reranker-310m, un reranker japonés de la familia ModernBERT con 315 millones de parámetros. Su función concreta es puntuar los candidatos de la segunda etapa de un pipeline de recuperación multietapa, donde una primera búsqueda amplia devuelve documentos que deben refinarse antes de pasarlos al generador.

El modelo se creó para el concurso final del curso "LLM講座2 2026", en el que un LLM (Qwen3.5-0.8B) debía responder preguntas consultando Wikipedia en japonés. La innovación principal no está en la arquitectura, sino en la estrategia de entrenamiento: los pesos finales son una media lineal de tres variantes (ruri-v3-reranker-310m con peso 0,64, "pr4" con 0,16 y "pr5" con 0,2), donde pr4 y pr5 se entrenaron con pérdida BCE sobre candidatos generados por un pipeline de recuperación de dos etapas con consultas sintéticas construidas por reglas.

Es relevante como ejemplo de ajuste fino eficiente para dominios y pipelines concretos: parte de un reranker base Apache-2.0, añade datos sintéticos derivados de JSQuAD, JaQuAD, JEMHopQA y auto-wiki-qa, y publica los pesos en safetensors. No es un modelo generativo, sino un clasificador de relevancia (cross-encoder) que devuelve una puntuación por par consulta-documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base ruri-v3-reranker-310m) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del reranker base cl-nagoya/ruri-v3-reranker-310m, un encoder transformer con 315 millones de parámetros diseñado para puntuar pares consulta-documento (cross-encoder). No se trata de un modelo generativo ni de un MoE: produce una puntuación de relevancia que se usa para reordenar candidatos en la segunda etapa de un pipeline de recuperación.

El entrenamiento combina varias fuentes: los pesos finales son una media lineal de ruri-v3-reranker-310m (0,64), pr4 (0,16) y pr5 (0,2), donde pr5 a su vez es una mezcla de pr4s2 (0,8) y pr5 (0,2). Las variantes pr4 y pr5 se ajustaron con pérdida BCE sobre candidatos generados al ejecutar consultas sintéticas de dos etapas (construidas por reglas y plantillas, uniendo términos por título de artículo) a través del mismo pipeline de recuperación usado en producción. Los datos de origen son JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa y el conjunto de chunks distribuido en el curso (todos CC BY-SA). El autor declara que las preguntas y chunks de su propio conjunto de evaluación y el fichero de preguntas del concurso no se incluyeron en el entrenamiento. No se documenta RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Puntuación de relevancia consulta-documento (cross-encoder) para reranking en pipelines RAG.
- Reordenación de candidatos en la segunda etapa de una recuperación multietapa sobre Wikipedia en japonés.
- Manejo de consultas compuestas de dos etapas (consultas encadenadas por título de artículo), según el diseño del entrenamiento.
- Entrenado sobre pares pregunta-respuesta y chunks de JSQuAD, JaQuAD, JEMHopQA y auto-wiki-qa.
- No genera texto: no soporta tool calling, function calling, agentes ni razonamiento multi-paso por sí mismo.
- Capacidad multilingüe limitada al japonés; no se declaran otros idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reranking en RAG sobre Wikipedia japonesa: dado un conjunto de chunks recuperados por un retriever de primera etapa, el modelo puntúa cada par consulta-chunk y permite reordenar y filtrar los más relevantes antes de pasarlos al LLM generador.
- Segunda etapa de recuperación multietapa: para consultas complejas que requieren descomposición en subconsultas encadenadas, el modelo puntúa candidatos procedentes de varias rondas de búsqueda, tal como se diseñó en su entrenamiento.
- Filtrado de contexto para modelos pequeños: en pipelines con generadores de pocos parámetros (por ejemplo, Qwen3.5-0.8B), reduce el número de chunks enviados al generador y mitiga el ruido en la ventana de contexto.
- Sistemas de preguntas y respuestas sobre documentación interna en japonés: reutilizable como reranker de dominio si los documentos comparten estilo con Wikipedia, previa validación con un conjunto propio.
- Evaluación de retrievers: sirve como juez de relevancia para comparar configuraciones de búsqueda (BM25, embeddings, híbridos) midiendo la calidad del reordenamiento.
- Base para ajuste fino adicional: al ser Apache-2.0 y estar en safetensors, puede partirse de él para entrenar un reranker específico de otro corpus japonés con pérdida BCE sobre candidatos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos (315 M de parámetros); en fp16 unos 0,65 GB; en int8 unos 0,35 GB. A ello hay que sumar memoria para activaciones y lote.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para lotes moderados; A100/H100 no son necesarias para este tamaño, aunque aceleran el throughput en evaluación masiva.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: al ser un cross-encoder ModernBERT, se integra de forma natural en sentence-transformers/Transformers (CrossEncoder), y puede servirse con Text Embeddings Inference (TEI) o con frameworks de inferencia que soporten ModernBERT. No se documenta soporte específico en vLLM, llama.cpp u Ollama para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| JRAG-PathRR-pr45 | 315 M | no disponible | japonés | Apache-2.0 | Reranker ajustado para RAG multietapa en Wikipedia ja |
| cl-nagoya/ruri-v3-reranker-310m | ~310 M | no disponible | japonés | Apache-2.0 | Modelo base; reranker generalista ja |
| cl-nagoya/ruri-v3-310m | ~310 M | no disponible | japonés | Apache-2.0 | Variante de embeddings (bi-encoder) de la misma familia |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un reranker, no un generador: no responde preguntas ni produce texto; su salida es una puntuación de relevancia.
- Entrenado exclusivamente para japonés y sobre datos derivados de Wikipedia; su rendimiento fuera de ese dominio o idioma no está validado.
- Los datos de entrenamiento son en parte sintéticos (consultas de dos etapas generadas por reglas y plantillas), lo que puede introducir sesgos hacia ese formato de consulta concreto.
- Riesgo de sobreajuste al pipeline de recuperación del curso: los candidatos de entrenamiento provienen de una configuración de búsqueda específica, y el comportamiento puede degradarse con otros retrievers.
- Riesgo de alucinación no aplica directamente (no genera texto), pero una puntuación errónea puede propagar documentos irrelevantes al generador y aumentar el riesgo de respuestas incorrectas en el sistema completo.
- Longitud máxima de contexto no documentada: consultas o documentos largos pueden truncarse sin aviso.
- Licencia Apache-2.0 permite uso comercial, pero los datos de origen (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa, chunks del curso) son CC BY-SA; conviene revisar las obligaciones de atribución y compartir-igual si se redistribuyen derivados de esos datos.
- Modelo con muy pocas descargas y sin likes: no hay evidencia de uso en producción ni validación externa.
- No se documentan resultados de benchmarks propios ni comparaciones con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr45
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
