# sinanelms/bge-reranker-v2-m3-turkish-statutes-v1

## Resumen

bge-reranker-v2-m3-turkish-statutes-v1 es un cross-encoder de reordenación (reranker) especializado en legislación turca, desarrollado por el usuario sinanelms a partir del modelo multilingüe BAAI/bge-reranker-v2-m3. Su función es puntuar pares consulta–pasaje para reordenar los resultados de un sistema de recuperación (RAG) en el dominio legal turco, de modo que los artículos de ley más relevantes aparezcan en las primeras posiciones antes de pasarlos a un generador.

El modelo parte de la arquitectura XLM-RoBERTa de BGE (567,8 millones de parámetros, formato safetensors) y se ha ajustado mediante fine-tuning supervisado sobre aproximadamente 30.000 pares pregunta–artículo extraídos de leyes turcas, combinando 10.500 pares positivos con negativos duros generados por ley y por BM25. El entrenamiento se realizó en una GPU A100 en BF16 y alcanzó una pérdida de validación de 0,2402.

Es relevante para equipos que construyen asistentes jurídicos o sistemas de consulta normativa en turco: un reranker genérico multilingüe no distingue bien entre artículos de leyes distintas ni entre redacciones muy parecidas, mientras que este ajuste está orientado explícitamente a ese tipo de discriminación fina. La licencia MIT y el reducido tamaño del checkpoint facilitan su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (BAAI/bge-reranker-v2-m3) |
| Parametros totales | 567.755.777 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el formato GGUF no consta) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,2 GB |
| Tarea | Reordenación de pares consulta–pasaje (text classification / cross-encoder) |
| Modelo base | BAAI/bge-reranker-v2-m3 |
| Perdida de validacion (eval_loss) | 0,2402 |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe el par (consulta, pasaje) de forma conjunta y produce una puntuación de relevancia, en lugar de comparar embeddings independientes como haría un bi-encoder. La columna vertebral es la de BAAI/bge-reranker-v2-m3, una arquitectura XLM-RoBERTa de 567,8 millones de parámetros adaptada por BAAI para reordenación multilingüe, que aquí se ha afinado para el dominio legal turco.

El ajuste se realizó sobre aproximadamente 30.000 pares pregunta–artículo de leyes turcas, con 10.500 pares positivos y negativos duros construidos a partir del mismo cuerpo legal y de recuperación BM25. El entrenamiento se ejecutó en una NVIDIA A100 con precisión BF16. La model card no detalla la composición exacta del corpus, el número de épocas, la tasa de aprendizaje ni la longitud máxima de secuencia empleada.

## Capacidades

- Reordenación de pasajes legales: asigna una puntuación de relevancia a cada par consulta–artículo de ley para reordenar candidatos recuperados previamente.
- Discriminación entre artículos de leyes distintas: los negativos duros por ley entrenan al modelo para no confundir normativas diferentes con redacciones similares.
- Discriminación entre artículos próximos de la misma ley: los negativos BM25 fuerzan a distinguir pasajes léxicamente parecidos pero semánticamente distintos.
- Integración en pipelines RAG: se usa como segunda etapa tras un retriever (bi-encoder o BM25) para mejorar la precisión del contexto entregado al generador.
- Dominio monolingüe turco: no está entrenado ni evaluado para otros idiomas.
- No consta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido; es un modelo de clasificación de pares, no un generador.

## Casos de uso

- Asistente de consulta normativa: el usuario formula una pregunta en turco, un retriever obtiene los 50–100 artículos candidatos y este reranker los reordena para que el generador reciba solo los 3–5 más pertinentes, reduciendo el ruido de contexto.
- Búsqueda jurídica interna para despachos: indexación de códigos y leyes turcas con una etapa de reordenación que prioriza el artículo exacto aplicable frente a artículos del mismo capítulo con redacción parecida.
- Verificación de citas legales: dado un fragmento de texto y una lista de artículos candidatos, el modelo puntúa cuál respalda mejor la afirmación, útil en revisión documental.
- Atención al ciudadano en portales administrativos: respuestas automatizadas sobre obligaciones, plazos y procedimientos, donde la precisión del artículo citado es crítica y un reranker genérico multilingüe falla en matices terminológicos.
- Generación de resúmenes con trazabilidad: pipelines que exigen adjuntar la referencia exacta del artículo; el reranker actúa como filtro de evidencia antes de la generación.
- Evaluación y depuración de sistemas RAG legales: el modelo sirve como juez de relevancia para medir la calidad de un retriever existente sobre un conjunto de preguntas legales turcas.
- Clasificación de consultas por normativa aplicable: puntuar la correspondencia entre una consulta y artículos de distintos códigos para enrutarla al área legal correcta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida de validación del fine-tuning (eval_loss = 0,2402); no hay métricas de reordenación como nDCG@10, MRR o MAP, ni comparaciones con otros rerankers.

## Requisitos de hardware

- VRAM estimada: en BF16/FP16, aproximadamente 1,2 GB de pesos más memoria de activaciones; con secuencias cortas (512 tokens) y lotes pequeños, cabe holgadamente en 4–6 GB. En FP32, unos 2,3 GB solo de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB para lotes moderados; A100 o H100 para indexación masiva por lotes. Una RTX 4090 o RTX 3090 permite procesar cientos de pares por segundo.
- GPU de consumo: sí, cabe en tarjetas consumer de gama media como RTX 3060 (12 GB) o superiores.
- Opciones de despliegue: al ser un cross-encoder de Hugging Face Transformers, se sirve con Text Embeddings Inference (TEI), con un servidor FastAPI propio sobre transformers, o con ONNX Runtime para reducir latencia. No consta conversión a GGUF, por lo que llama.cpp u Ollama no son vías directas sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del número de pares a reordenar y de la longitud de los pasajes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| bge-reranker-v2-m3-turkish-statutes-v1 | 567,8 M | no disponible | tr | MIT | Cross-encoder legal turco |
| BAAI/bge-reranker-v2-m3 | 567,8 M | no disponible | multilingüe | MIT (según modelo base) | Cross-encoder multilingüe genérico |
| bge-reranker-base | no disponible | no disponible | multilingüe | MIT | Cross-encoder genérico, menor tamaño |

La ventaja diferencial frente al modelo base es la especialización en negativos duros del dominio legal turco; el coste es la pérdida de cobertura multilingüe. No se dispone de comparaciones cuantitativas de rendimiento entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado solo con legislación turca; su rendimiento fuera del ámbito legal o en otros idiomas no está validado.
- Sin métricas de calidad publicadas: no hay nDCG, MRR ni comparaciones con el modelo base, por lo que la mejora real frente a BAAI/bge-reranker-v2-m3 no está cuantificada.
- Riesgo de sesgo del corpus: al derivarse de un conjunto concreto de leyes, puede priorizar artículos de las normativas sobrerrepresentadas en el entrenamiento.
- Longitud de contexto no documentada: pasajes largos pueden truncarse; conviene fragmentar los artículos antes de reordenar.
- No es un generador: no produce respuestas ni citas; solo puntúa relevancia. Cualquier salida textual debe venir de un modelo generativo aparte.
- Licencia MIT: permite uso comercial, pero conviene conservar la atribución al autor y al modelo base según las prácticas habituales.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación por terceros.
- Fecha de creación registrada en 2026: verificar la procedencia y vigencia del checkpoint antes de integrarlo en un sistema crítico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/bge-reranker-v2-m3-turkish-statutes-v1
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
