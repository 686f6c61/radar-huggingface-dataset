# TriPrism/TriPrism-Lite-V3

## Resumen

TriPrism-Lite-V3 es un modelo cross-encoder de reordenación (reranker) de documentos desarrollado por TriPrism, pensado para la segunda etapa de pipelines de recuperación de información. Se construye sobre el modelo base `TriPrism/triprism-minilm-reranker-scifact` y emplea una arquitectura BERT con cabeza de clasificación de secuencia (`BertForSequenceClassification`) que procesa conjuntamente la consulta y el pasaje candidato para emitir una puntuación única de relevancia.

Con 22.713.601 parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto orientado a despliegue ligero. La longitud máxima de secuencia es de 256 tokens, lo que limita su uso a pasajes cortos. Fue ajustado con 4.656 ejemplos etiquetados de pares consulta-pasaje y 858 de evaluación, empleando pérdida de entropía cruzada binaria y precisión FP16.

Su relevancia actual radica en que permite integrarse como reordenador de bajo coste en sistemas RAG o motores de búsqueda, mejorando el orden de los resultados devueltos por un recuperador de primera etapa sin requerir hardware especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertForSequenceClassification, cross-encoder) |
| Parametros totales | 22.713.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés y chino (etiquetas de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo BERT en configuración cross-encoder: la consulta y el pasaje candidato se concatenan y se procesan conjuntamente, y una cabeza de clasificación de secuencia produce una única puntuación de relevancia. A diferencia de los bi-encoders, este enfoque permite modelar interacciones token a token entre consulta y documento, a cambio de un coste de inferencia mayor por par evaluado.

El ajuste fino se realizó sobre el checkpoint `TriPrism/triprism-minilm-reranker-scifact` con 4.656 muestras de entrenamiento y 858 de evaluación, durante 2 épocas, con batch size 32 (64 en evaluación), tasa de aprendizaje 1.5e-5, optimizador AdamW Fused, scheduler lineal, precisión FP16 y semilla 42. La pérdida final de validación registrada fue 0.3219. El conjunto de datos contiene los campos `query`, `passage` y `label` (relevancia binaria 0.0 o 1.0). En las primeras 100 muestras de entrenamiento, las consultas tienen una media de 20,67 tokens (máximo 29) y los pasajes una media de 237,51 tokens, con un máximo de 256, lo que indica que muchos pasajes se truncan al límite de secuencia. El tiempo de entrenamiento reportado fue de 18,6 minutos.

## Capacidades

- Reordenación neuronal de documentos: estima la relevancia conjunta de consulta y pasaje y devuelve una puntuación por par.
- Puntuación semántica consciente del contexto: el cross-encoder captura interacciones entre consulta y documento.
- Salida de puntuaciones sin calibrar: el modelo devuelve scores de ranking en bruto, no probabilidades calibradas.
- Integración en pipelines de recuperación en dos etapas: diseñado como reordenador de segunda fase tras un recuperador inicial.
- Clasificación binaria de relevancia subyacente, aunque la tarea declarada es text-ranking.
- Compatibilidad con la librería `sentence-transformers` mediante la clase `CrossEncoder`.
- Compatibilidad declarada con `text-embeddings-inference` y endpoints.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Reordenación en pipelines RAG: tras recuperar los k candidatos con un retriever vectorial o BM25, el modelo puntúa cada par consulta-pasaje y reordena los fragmentos antes de pasarlos al LLM generador, reduciendo el ruido en el contexto.
- Búsqueda documental corporativa: en un motor de búsqueda interno, se usa como segunda etapa para mejorar la precisión de los resultados mostrados al usuario final.
- Preguntas frecuentes y atención al cliente: dado un conjunto de respuestas candidatas de una base de conocimiento, el modelo selecciona la más relevante para la consulta del usuario antes de mostrarla o de pasarla a un sistema generativo.
- Filtrado de contexto para asistentes: en asistentes conversacionales con memoria documental, el modelo descarta pasajes irrelevantes antes de construir el prompt, ahorrando tokens de contexto.
- Evaluación de sistemas de recuperación: sirve como componente de referencia para medir la mejora de un reordenador neuronal frente a un recuperador de primera etapa en conjuntos de evaluación propios.
- Clasificación de pares consulta-documento: aunque la tarea principal es ranking, la salida puede umbralizarse para decidir si un pasaje es relevante o no en tareas de filtrado.
- Despliegue en entornos con recursos limitados: al tener 22,7 millones de parámetros y un repositorio de 0,1 GB, puede ejecutarse en CPU o en GPU de gama media para servicios de búsqueda de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento (pérdida de entrenamiento y validación por época, con una pérdida final de validación de 0.3219), sin métricas de evaluación como NDCG, MRR o MAP.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 45 MB para los pesos (22,7 M de parámetros), más overhead de activaciones y batch; el consumo total depende del tamaño de batch y de la longitud de secuencia (máximo 256 tokens).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también es viable en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), `text-embeddings-inference` (compatibilidad declarada en los tags) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles. El coste por par es proporcional al número de pares consulta-pasaje evaluados, ya que el cross-encoder requiere una pasada por cada par.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en `TriPrism/triprism-minilm-reranker-scifact`, de la misma familia, pero no se han facilitado sus especificaciones completas para una comparación rigurosa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TriPrism-Lite-V3 | 22.713.601 | 256 tokens | Text ranking (cross-encoder) | no disponible | Hugging Face |
| TriPrism/triprism-minilm-reranker-scifact | no disponible | no disponible | Reranker | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo relevante para producción.
- Longitud máxima de 256 tokens: los pasajes más largos se truncan, lo que puede degradar la puntuación de documentos extensos (en las muestras de entrenamiento la media de pasajes era de 237,51 tokens, muy cerca del límite).
- Las puntuaciones devueltas no están calibradas como probabilidades; no deben interpretarse como confianza absoluta sin un umbral ajustado en datos propios.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica directamente al ser un modelo de ranking, pero sí puede producir ordenaciones erróneas en dominios alejados de los datos de entrenamiento.
- Idiomas: la model card declara inglés y chino, pero el entrenamiento parece centrado en inglés; el rendimiento en chino no está verificado con benchmarks.
- Tamaño del conjunto de entrenamiento reducido (4.656 muestras), lo que limita la generalización a dominios muy específicos.
- El modelo está diseñado exclusivamente como reordenador de segunda etapa; no debe usarse como recuperador de primera etapa ni como generador.
- No se han publicado métricas de evaluación estándar (NDCG, MRR), por lo que su calidad relativa frente a alternativas no está cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/TriPrism/TriPrism-Lite-V3
- Modelo base: https://huggingface.co/TriPrism/triprism-minilm-reranker-scifact
- Librería sentence-transformers: https://www.sbert.net/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
