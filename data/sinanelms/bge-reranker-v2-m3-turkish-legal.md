# sinanelms/bge-reranker-v2-m3-turkish-legal

## Resumen

bge-reranker-v2-m3-turkish-legal es un modelo de reordenación (reranker) de tipo cross-encoder especializado en derecho turco, desarrollado por el usuario sinanelms. Se construye mediante un ajuste fino con LoRA sobre el modelo base BAAI/bge-reranker-v2-m3, un cross-encoder multilingüe basado en arquitectura XLM-RoBERTa. El problema que resuelve es la baja precisión de los rerankers genéricos al ordenar pasajes jurídicos en turco dentro de pipelines de recuperación aumentada por generación (RAG): el modelo base obtiene una accuracy por pares de 0,436 sobre el conjunto de evaluación del autor, mientras que la versión ajustada alcanza 1,000.

El modelo tiene 567.755.777 parámetros (aproximadamente 568 millones) y se distribuye en formato safetensors con pesos en FP16 tras fusionar el adaptador LoRA. Su función es puntuar pares consulta-documento para reordenar los resultados de un retriever previo, no generar texto. Está pensado para integrarse como segunda etapa en sistemas de búsqueda jurídica en turco, donde la terminología legal, las referencias a artículos y las fechas de vigencia (as_of) requieren un tratamiento específico.

Es relevante para desarrolladores que construyen asistentes legales, buscadores de legislación o sistemas de pregunta-respuesta sobre normativa turca, ya que ofrece una mejora medible en la precisión de recuperación de artículos concretos frente a un reranker multilingüe genérico, con una licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (bge-reranker-v2-m3) |
| Parametros totales | 567.755.777 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en el ejemplo de inferencia) |
| Tipos de cuantizacion | FP16 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de clasificación de secuencias: recibe un par (consulta, documento) y produce una puntuación de relevancia. Parte de BAAI/bge-reranker-v2-m3, construido sobre XLM-RoBERTa, y se ajusta con LoRA de rango r=16 y alpha=32 sobre 24.000 pares de preferencia y negativos duros derivados del dataset sinanelms/hukukisorularV2, específico de derecho turco. Tras el ajuste, los pesos del adaptador se fusionan en los pesos completos en FP16.

El entrenamiento se orienta a la clasificación de relevancia jurídica: distinguir el artículo o pasaje correcto frente a negativos difíciles (artículos de leyes distintas pero léxicamente próximos). El autor reporta una evaluación sobre 1.000 pares (reranker_eval.json) y una prueba de recuperación de legislación en producción con 30 consultas jurídicas turcas, con y sin fecha as_of.

## Capacidades

- Puntuación de relevancia consulta-documento para reordenación en pipelines RAG.
- Clasificación de pasajes jurídicos en turco con distinción entre artículos de leyes diferentes.
- Manejo de consultas con referencias a artículos concretos (por ejemplo, "TMK m. 506").
- Soporte de consultas con fecha de vigencia (as_of) según la prueba de producción reportada.
- Integración con transformers mediante AutoModelForSequenceClassification.
- Compatible con text-embeddings-inference y endpoints según los tags del repositorio.
- No genera texto; no soporta tool calling ni razonamiento multi-paso por sí mismo.
- Capacidad multilingüe limitada al turco según la model card.

## Casos de uso

- Búsqueda de legislación turca: reordenar los artículos recuperados por un retriever (por ejemplo, E5) para colocar en primer lugar el artículo correcto; el autor reporta 30/30 aciertos top-1 en su prueba de producción.
- Asistentes legales de pregunta-respuesta: usar el reranker como segunda etapa antes de pasar el contexto a un LLM generador (los modelos de la familia Turkish-Legal-QA del mismo autor), reduciendo el ruido en el contexto.
- Sistemas RAG sobre jurisprudencia y normativa: filtrar pasajes irrelevantes antes de la generación para disminuir alucinaciones basadas en artículos incorrectos.
- Búsqueda interna en despachos y departamentos jurídicos: ordenar resultados de un corpus propio de contratos, sentencias o circulares en turco.
- Verificación de vigencia normativa: emplear consultas con fecha as_of para priorizar la versión aplicable de una norma.
- Evaluación y monitorización de pipelines de recuperación: usar las puntuaciones del cross-encoder como señal para medir la calidad del retriever subyacente.

## Benchmarks y rendimiento

Datos reportados por el autor sobre reranker_eval.json (n=1.000 pares):

| Modelo | Pairwise accuracy | Mean margin | ROC-AUC |
|---|---:|---:|---:|
| BAAI/bge-reranker-v2-m3 (base) | 0,436 | -0,059 | 0,4726 |
| bge-reranker-v2-m3-turkish-legal | 1,000 | +14,0867 | 0,9979 |

Resultados adicionales reportados por el autor:
- Prueba de recuperación de legislación en producción (30 consultas turcas, con y sin fecha as_of): 30/30 aciertos top-1, 0 emparejamientos de ley incorrectos.
- Efecto en pipeline RAG v5 (test_100): Exact Article F1 pasa de 0,574 a 0,585 al añadir el reranker sobre E5.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; estos no aplican a un modelo de ranking.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 1,2 GB para los pesos, más overhead de activaciones y tokenizador; con lotes pequeños cabe en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequeños; A100, H100 o RTX 4090 para alto throughput y lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con suficiente VRAM.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints compatibles; el uso con llama.cpp u Ollama no está indicado en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bge-reranker-v2-m3-turkish-legal | 567.755.777 | 512 tokens (uso indicado) | Reranker jurídico en turco | Apache 2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | Reranker multilingüe genérico | no disponible | Hugging Face |
| Rerankers multilingües genéricos (por ejemplo, familia bge-reranker) | variable | variable | Ranking general | variable | Hugging Face |

La comparación cuantitativa disponible se limita al modelo base: sobre el conjunto de evaluación del autor, la versión ajustada mejora la accuracy por pares de 0,436 a 1,000 y la ROC-AUC de 0,4726 a 0,9979. No se dispone de comparaciones con otros rerankers jurídicos en turco en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación es del propio autor y de dominio específico; la accuracy de 1,000 puede no generalizar a otros corpus jurídicos o estilos de consulta.
- Entrenado exclusivamente para turco; su rendimiento en otros idiomas no está garantizado.
- Longitud de contexto de 512 tokens en el ejemplo de uso; documentos más largos deben truncarse o dividirse.
- Riesgo de sesgo derivado del dataset hukukisorularV2 y de la cobertura normativa del mismo; no se documentan análisis de sesgo.
- Es un modelo de ranking, no un generador: no responde preguntas por sí mismo y debe combinarse con un retriever y, opcionalmente, un LLM.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del dataset de origen.
- No se documentan limitaciones sobre alucinación porque el modelo no genera texto; el riesgo recae en el pipeline completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/bge-reranker-v2-m3-turkish-legal
- Dataset: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Modelo de QA Gemma4-E2B-v4-GGUF: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Modelo de QA Qwen3-4B-2507-v4-GGUF: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Modelo de QA Qwen3-4B-v1: https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1
- Modelo de QA Qwen3-1.7B-v1: https://huggingface.co/sinanelms/Qwen3-1.7B-Turkish-Legal-QA-v1
