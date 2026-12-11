# NYSgpt/44b-reranker-minilm-l6

## Resumen

El modelo `NYSgpt/44b-reranker-minilm-l6` es un cross-encoder de reordenamiento (reranker) desarrollado por el usuario NYSgpt y publicado en Hugging Face. Se trata de un fine-tuning del conocido `cross-encoder/ms-marco-MiniLM-L6-v2`, un transformer BERT de tipo MiniLM con 22,7 millones de parámetros, adaptado específicamente a la tarea de reordenar documentos científicos y resultados de búsqueda en el contexto de revisión por pares y recuperación de información académica.

Su función es recibir un par consulta-documento y devolver una puntuación de relevancia, lo que lo convierte en la segunda etapa típica de un pipeline de búsqueda (retrieval + reranking). Al partir de una base MiniLM-L6, el modelo mantiene un coste computacional muy bajo en comparación con cross-encoders de mayor tamaño, lo que permite reordenar decenas o cientos de candidatos en milisegundos incluso sobre CPU.

La relevancia actual del modelo es limitada y muy específica: cuenta con solo 5 descargas y 1 like en el momento de la consulta, tiene acceso restringido (gated) y su licencia es CC-BY-NC-4.0, lo que impide el uso comercial. Es, por tanto, un artefacto de nicho orientado a experimentación académica en recuperación de literatura científica, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT tipo MiniLM (cross-encoder), 6 capas |
| Parametros totales | 22.713.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la base MiniLM-L6 suele estar limitada a 512 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | safetensors |
| Tarea | text-ranking (cross-encoder reranker) |
| Modelo base | cross-encoder/ms-marco-MiniLM-L6-v2 |
| Tamano del repo | 0.1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT MiniLM, una variante destilada de BERT con 6 capas y dimensión oculta reducida, diseñada para ser eficiente en inferencia. A diferencia de los bi-encoders (que generan embeddings independientes de consulta y documento), un cross-encoder procesa conjuntamente el par consulta-documento a través de la atención, produciendo una puntuación de relevancia más precisa a costa de no poder precomputar representaciones.

El fine-tuning se realizó sobre `cross-encoder/ms-marco-MiniLM-L6-v2`, que a su vez fue entrenado sobre el dataset MS MARCO para ranking de pasajes. Según los tags del repositorio, el ajuste se orienta a documentos científicos, recuperación de información y revisión por pares. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (inusuales en cross-encoders de ranking). Tampoco se documentan innovaciones técnicas adicionales más allá del propio fine-tuning supervisado sobre la base MiniLM.

## Capacidades

- Reordenamiento de pares consulta-documento: asigna una puntuación de relevancia a cada par, permitiendo reordenar una lista de candidatos recuperados previamente.
- Recuperación de información científica: ajustado para literatura académica y contextos de revisión por pares.
- Integración en pipelines de búsqueda de dos etapas: primer retrieval (bi-encoder o BM25) y segundo reranking con este cross-encoder.
- Compatibilidad con `sentence-transformers` y `text-embeddings-inference` (endpoints compatibles según los tags).
- Inferencia eficiente en CPU y GPU de gama baja gracias a sus 22,7 M de parámetros.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de ranking.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Reordenamiento de resultados en buscadores académicos: tras un primer retrieval con BM25 o embeddings, el modelo puntúa los 50-100 candidatos y reordena por relevancia, mejorando la precisión en la primera página de resultados.
- Búsqueda de revisores y literatura relacionada: dado un resumen o título de un artículo, reordenar candidatos del corpus para identificar trabajos afines en un flujo de revisión por pares.
- Asistencia a la revisión sistemática: filtrar y priorizar miles de abstracts recuperados en una búsqueda bibliográfica, reduciendo el número que un revisor humano debe examinar.
- Enriquecimiento de bases de conocimiento internas: reordenar documentos científicos indexados en una intranet de I+D para consultas de investigadores.
- Evaluación de calidad de recuperación: usar las puntuaciones del cross-encoder como señal para comparar distintos sistemas de retrieval en experimentos de IR.
- Prototipado de bajo coste: desplegar un reranker en CPU dentro de un servicio pequeño (por ejemplo, una API interna de búsqueda) sin necesidad de GPU, gracias a su reducido tamaño.
- Filtrado en pipelines de anotación: priorizar pares consulta-documento para anotación humana en proyectos de construcción de datasets científicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (22,7 M de parámetros ≈ 91 MB de pesos); en fp16 aproximadamente 45 MB. El repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no requiere GPU dedicada. Una RTX 3060, RTX 4090, A100 o H100 lo ejecutan sobradamente, pero están infrautilizadas.
- Cabe en cualquier GPU consumer e incluso en CPU: es viable en portátiles sin GPU.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), `text-embeddings-inference` (compatible según tags), integración en pipelines propios con PyTorch/Transformers, y servicios de inferencia genéricos que acepten safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por par en CPU y throughput alto en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NYSgpt/44b-reranker-minilm-l6 | 22,7 M | no disponible | Reranking científico | cc-by-nc-4.0 | Gated, 5 descargas |
| cross-encoder/ms-marco-MiniLM-L6-v2 (base) | ~22,7 M | 512 tokens (típico) | Reranking general | Apache-2.0 (según modelo base) | Público, ampliamente usado |
| cross-encoder/ms-marco-MiniLM-L12-v2 | ~33 M | 512 tokens (típico) | Reranking general | Apache-2.0 | Público |
| BAAI/bge-reranker-base | ~278 M | 512 tokens | Reranking multilingüe | MIT | Público |

La comparativa se basa en el conocimiento general de los modelos citados; los datos del modelo NYSgpt provienen de la información proporcionada. El principal diferenciador del modelo evaluado es su especialización en documentos científicos, a cambio de una licencia no comercial y un acceso restringido que limitan su adopción frente a las alternativas públicas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; solo apto para investigación y experimentación académica.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que complica la automatización y la reproducibilidad.
- Modelo de nicho con muy poca tracción (5 descargas, 1 like): sin validación comunitaria ni benchmarks publicados.
- No es un modelo generativo: no puede usarse para responder preguntas ni generar texto, solo para puntuar relevancia.
- Riesgo de sesgo heredado del dataset MS MARCO y del corpus científico empleado en el fine-tuning; no documentado.
- Posible sobreajuste al dominio científico: su rendimiento en dominios generales puede ser inferior al de su modelo base.
- Longitud de contexto no confirmada; si hereda el límite de 512 tokens de MiniLM, los documentos largos deberán trocearse.
- Idiomas soportados no documentados; probablemente centrado en inglés, lo que limita su uso en castellano.
- Sin información sobre datos de entrenamiento, composición del dataset ni proceso de evaluación: difícil justificar su uso en producción frente a alternativas documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NYSgpt/44b-reranker-minilm-l6
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Documentación de sentence-transformers (CrossEncoder): https://www.sbert.net/docs/cross_encoder/usage/usage.html
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
