# tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B

## Resumen

Tencent-Yuanbao-Reranker-v1.5-0.4B es un modelo de reranking denso y pointwise desarrollado por Tencent, diseñado para puntuar pares de consulta y documento y devolver la probabilidad de que el documento sea relevante para la consulta. Se obtiene podando estructuralmente a lo largo de los ejes de anchura de la FFN y de profundidad un checkpoint entrenado de Yuanbao-Reranker v1 (0,596B y 28 capas), y recuperando después la calidad de ranking mediante un objetivo de entrenamiento consciente del ranking a la profundidad original.

El resultado es un modelo de 0,410B parámetros con 18 capas, anchura intermedia de FFN de 2560 y arquitectura Qwen3 estándar sin máscaras ni kernels dispersos, por lo que se carga con el flujo habitual de `transformers` y se sirve en cualquier stack compatible con Qwen3. Emplea un formato de cross-encoder con plantilla de prompt fija y lee la probabilidad `P(yes)` en el último token real del prompt.

Su relevancia actual radica en que ofrece un reranker de calidad competitiva con menos del 70 % de los parámetros y cerca del 59 % de los FLOPs de decodificación del modelo fuente a `T = 2048`, lo que abarata la segunda fase de pipelines de recuperación aumentada (RAG) y búsqueda híbrida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso Qwen3 (cross-encoder pointwise) |
| Parametros totales | 410.155.520 (0,410B, embedding atado contado una vez) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (usados en todas las evaluaciones de la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | tencent-yuanbao-reranker-license (license: other) |
| Formato de pesos | safetensors (0,76 GiB, repo de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Yuanbao-Reranker v1, un checkpoint de 0,596B y 28 capas, y se poda de forma estructurada: el tamaño intermedio de la FFN se reduce de 3072 a 2560 y se conservan las primeras 18 capas (prefijo contiguo, descartando el sufijo). El tamaño oculto (1024), la dimensión de cabeza (128), las 16 cabezas de consulta y 8 de clave/valor, y el vocabulario de 151.669 tokens se mantienen sin cambios. Tras la poda se aplica un objetivo de ranking a la profundidad original del modelo fuente para recuperar la calidad perdida, junto con destilación de conocimiento (etiqueta `knowledge-distillation`).

No es un modelo generativo de propósito general: se entrena como clasificador binario sí/no sobre la plantilla fija de Yuanbao-Reranker v1, con supervisión tanto del bloque de etiquetas think como del token `yes`/`no` posterior. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se usaron técnicas de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Reranking de pares consulta-documento mediante puntuación `P(yes)` en el último token real del prompt.
- Clasificación binaria de relevancia guiada por una instrucción (`<Instruct>`) adicional.
- Soporte multilingüe (inglés, chino y otros idiomas).
- Integración directa con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) sin código personalizado.
- Compatible con endpoints (tag `endpoints_compatible`).
- No es un modelo de generación de texto abierto ni de razonamiento libre: su salida útil es el logit de `yes`/`no`.
- No dispone de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Segunda fase de RAG: tras recuperar los Top-100 candidatos con un modelo de embeddings (por ejemplo Qwen3-Embedding-0.6B), el reranker reordena y deja los más relevantes para el generador. Su tamaño de 0,4B permite ejecutarlo en la misma GPU que el retriever.
- Búsqueda empresarial sobre corpus en inglés y chino: el soporte multilingüe y la ventana de 8192 tokens permiten puntuar pasajes largos sin truncar agresivamente.
- Filtrado de resultados de búsqueda web: la plantilla incluye una instrucción configurable que permite adaptar el criterio de relevancia (por ejemplo, "recupera pasajes que respondan a la consulta") sin reentrenar.
- Evaluación automática de respuestas: usando la instrucción adecuada, el modelo puntúa si un documento satisface un requisito, lo que sirve como juez binario en pipelines de QA.
- Deduplicación y priorización de documentos en pipelines de ingesta: ordenar candidatos por probabilidad de relevancia antes de indexarlos o enviarlos a un LLM.
- Servicio de reranking de baja latencia en producción: al ser un decoder Qwen3 estándar sin kernels personalizados, se despliega con vLLM o TGI y se escala horizontalmente con relativa facilidad.
- Búsqueda en código (MTEB-Code): la evaluación incluye el panel MTEB-Code, por lo que puede emplearse para reordenar fragmentos de código recuperados.

## Benchmarks y rendimiento

La model card describe el protocolo de evaluación (cinco paneles de Yuanbao-Reranker v1: rerank de los Top-100 candidatos recuperados por Qwen3-Embedding-0.6B, MTEB v1.38.9, inferencia FP16, nDCG@10 × 100) y comienza una tabla con columnas CMTEB-R, MMTEB-R, BEIR, MLDR y MTEB-Code, pero los valores numéricos no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,8-1,0 GB para los pesos, más memoria de activaciones proporcional al batch y a la longitud de secuencia (hasta 8192 tokens).
- Cabe holgadamente en GPUs de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090, así como en GPUs de datacenter (A100, H100, L40S).
- Despliegue: `transformers` (ruta oficial), vLLM o TGI para servir como clasificador, y cualquier stack compatible con Qwen3.
- La model card no publica latencia ni throughput medidos; no disponibles.
- El ejemplo oficial usa `device_map="auto"` y `torch.bfloat16`, con `use_cache=False`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tencent-Yuanbao-Reranker-v1.5-0.4B | 0,410B | 8192 | tencent-yuanbao-reranker-license | Poda de Yuanbao-Reranker v1, 18 capas |
| Yuanbao-Reranker v1 (fuente) | 0,596B | no disponible | tencent-yuanbao-reranker-license | 28 capas, FFN 3072 |
| Yuanbao-Reranker-8B | 8B (aprox.) | no disponible | no disponible | Referenciado en la model card como mismo layout de prompt |
| Qwen3-Embedding-0.6B | 0,6B (aprox.) | no disponible | no disponible | Usado como retriever de primera fase en la evaluación |

No se dispone de resultados comparativos numéricos en la información proporcionada.

## Limitaciones y advertencias

- La puntuación depende críticamente de la plantilla exacta: cualquier cambio en el sufijo del turno del asistente (por ejemplo, sustituir el bloque de etiquetas think por cuatro saltos de línea) desplaza la posición de lectura y produce puntuaciones sin sentido sin lanzar error.
- Eliminar las etiquetas `<Instruct>`, `<Query>` o `<Document>` degrada la calidad de forma más suave pero igualmente apreciable.
- Es un modelo binario de relevancia, no un generador: no debe usarse para producir texto ni para tareas fuera del ranking.
- Riesgo de sesgo heredado del corpus de entrenamiento y del modelo fuente; la model card no documenta sesgos conocidos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede asignar alta probabilidad a documentos plausibles pero incorrectos si el par consulta-documento es ambiguo.
- La licencia `tencent-yuanbao-reranker-license` es de tipo "other": es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Los datos de entrenamiento, composición del dataset y proceso de alineación no están documentados.
- El contexto máximo verificado en las evaluaciones es de 8192 tokens; no se garantiza comportamiento fuera de ese rango.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B
- Modelo fuente citado en la model card: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-8B
- Licencia (archivo LICENSE del repo): https://huggingface.co/tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B/blob/main/LICENSE
- Sitio de Tencent: https://www.tencent.com/
- Wikipedia (Tencent): https://en.wikipedia.org/wiki/Tencent
