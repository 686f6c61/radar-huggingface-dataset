# PegahAryadoost/esci-search-ranking

## Resumen

`esci-search-ranking` es un conjunto de artefactos de despliegue (encoder, reranker, índices y textos de producto) publicado por PegahAryadoost para un sistema de búsqueda y ranking de productos sobre el dataset Amazon ESCI. No es un modelo generativo: combina un bi-encoder de recuperación densa afinado a partir de `BAAI/bge-base-en-v1.5` con un cross-encoder de reranking destilado de un profesor basado en `cross-encoder/ms-marco-electra-base`, más índices FAISS y BM25 sobre 1.215.854 productos del mercado estadounidense de Amazon.

El repositorio pesa 3,2 GB e incluye los pesos en formato ONNX (fp32 para el encoder, INT8 para el reranker), los índices `dense.faiss` y `bm25/`, y los ficheros `texts/` y `titles.npy` con el texto de los productos. El código, la evaluación y las limitaciones viven en un repositorio de GitHub enlazado desde la model card.

Es relevante porque documenta un pipeline completo de búsqueda en dos fases (recuperación + reranking) entrenado específicamente sobre consultas de compra en inglés de EE. UU., con los artefactos listos para servir en producción mediante ONNX Runtime, en lugar de limitarse a publicar pesos sin índices ni corpus. La licencia declarada es Apache 2.0 y el modelo base del encoder es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder (encoder de consultas) + cross-encoder de reranking; recuperación híbrida densa (FAISS) y léxica (BM25) |
| Parametros totales | No disponible (el encoder deriva de BGE-base, ~110 M; el reranker deriva de ELECTRA-base, ~110 M; cifras no confirmadas en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX fp32 (encoder) y ONNX INT8 (reranker) |
| Idiomas soportados | Inglés (consultas de compra en inglés de EE. UU.) |
| Licencia | Apache 2.0 (encoder base BGE-base-en-v1.5 bajo MIT; reranker base ms-marco-electra-base bajo Apache 2.0) |
| Formato de pesos | ONNX (fp32 e INT8), índices FAISS, BM25, NumPy (`titles.npy`) |

## Arquitectura y entrenamiento

El sistema se organiza en dos etapas. En la primera, un encoder de consultas afinado desde `BAAI/bge-base-en-v1.5` genera representaciones vectoriales que se buscan contra un índice FAISS construido sobre 1.215.854 productos de Amazon ESCI; en paralelo se dispone de un índice BM25 para recuperación léxica. En la segunda etapa, un cross-encoder estudiante destilado de un profesor basado en `cross-encoder/ms-marco-electra-base` reordena los candidatos recuperados.

El entrenamiento se realizó sobre el dataset Amazon ESCI (Apache 2.0), en su partición de Estados Unidos, con consultas y productos en inglés. Los ficheros publicados corresponden a la semilla 0 (`seed 0`). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO; al tratarse de un sistema de recuperación y ranking, lo habitual es entrenamiento supervisado con pares y listas de relevancia, pero ese detalle no está confirmado en la información disponible. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de arquitectura.

## Capacidades

- Recuperación densa de productos a partir de consultas en inglés mediante embeddings y búsqueda FAISS.
- Recuperación léxica complementaria mediante índice BM25.
- Reranking de candidatos con un cross-encoder destilado y cuantizado a INT8.
- Búsqueda híbrida (densa + léxica) sobre un catálogo de 1.215.854 productos de Amazon ESCI (EE. UU.).
- Inferencia con ONNX Runtime, orientada a despliegue en producción.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni function calling, no tiene modo de razonamiento multi-paso y no dispone de capacidades de visión, audio o agentes.
- Soporte multilingüe: no disponible; el sistema está entrenado y validado únicamente para consultas en inglés de EE. UU.

## Casos de uso

- Búsqueda de catálogo en comercio electrónico: el pipeline recupera candidatos con FAISS y BM25 sobre el índice de 1,2 millones de productos y los reordena con el cross-encoder, lo que permite sustituir un motor de búsqueda basado solo en coincidencia léxica por uno semántico.
- Reranking de resultados de un motor existente: si ya se dispone de un recuperador propio, el cross-encoder INT8 puede usarse como segunda fase para reordenar los top-k candidatos con bajo coste de inferencia.
- Evaluación de sistemas de recuperación: los índices y textos publicados permiten reproducir experimentos de ranking sobre Amazon ESCI y comparar configuraciones (densa, léxica, híbrida) con una base común.
- Prototipado de asistentes de compra: el encoder de consultas puede integrarse en un flujo que traduzca preguntas de usuario en inglés a búsquedas de producto, combinado con un LLM que redacte la respuesta final.
- Búsqueda por similitud semántica en catálogos propios: el encoder afinado sobre consultas de compra puede evaluarse como punto de partida para dominios de retail similares, siempre que el idioma sea inglés.
- Despliegue en entornos con recursos limitados: al publicarse en ONNX (fp32 e INT8), el pipeline puede servirse sin GPU y con requisitos de memoria moderados en comparación con modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio de GitHub del proyecto para consultar la evaluación y sus límites, pero las métricas concretas no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un encoder tipo BGE-base (~110 M de parámetros) en fp32 ocupa del orden de 0,4-0,5 GB de pesos, y el reranker tipo ELECTRA-base en INT8 del orden de 0,1-0,2 GB; estas cifras son estimaciones a partir del tamaño de los modelos base y no están confirmadas en la información proporcionada.
- GPU recomendadas: no disponible. Al servirse en ONNX, el sistema puede ejecutarse en CPU; para cargas altas se beneficiaría de GPU, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los modelos base, aunque no hay confirmación en la documentación.
- Opciones de despliegue: ONNX Runtime (formato nativo de los artefactos publicados), FAISS para el índice denso y un motor BM25 para el índice léxico. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `PegahAryadoost/esci-search-ranking` | Bi-encoder + cross-encoder + índices | No disponible (bases ~110 M) | No disponible | Apache 2.0 | Hugging Face (repo de 3,2 GB) |
| `BAAI/bge-base-en-v1.5` | Bi-encoder de recuperación | ~110 M | No disponible | MIT | Hugging Face |
| `cross-encoder/ms-marco-electra-base` | Cross-encoder de reranking | ~110 M | No disponible | Apache 2.0 | Hugging Face |

El valor diferencial de `esci-search-ranking` frente a sus modelos base no está en la arquitectura, sino en el afinado sobre Amazon ESCI y en la publicación conjunta de índices FAISS/BM25 y textos de producto, que permiten reproducir el pipeline completo. Los modelos base son genéricos de recuperación y reranking en inglés, sin índices ni corpus asociados. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con consultas de compra en inglés de EE. UU.; el rendimiento en otros idiomas o mercados no está validado.
- Los artefactos publicados corresponden únicamente a la semilla 0, por lo que no hay evidencia de variabilidad entre ejecuciones.
- No es un modelo generativo: no puede responder preguntas ni redactar texto, solo recuperar y ordenar productos.
- La evaluación y las limitaciones detalladas están fuera de la model card (en el repositorio de GitHub), por lo que no se pueden verificar métricas de calidad desde Hugging Face.
- El repositorio pesa 3,2 GB, lo que implica requisitos de almacenamiento y de carga considerables para el despliegue.
- Riesgo de sesgo derivado del corpus Amazon ESCI: el catálogo y las consultas reflejan la distribución de productos y usuarios de Amazon en EE. UU.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el sistema puede devolver productos poco relevantes si la consulta queda fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 para el conjunto publicado, con la salvedad de que el encoder base es MIT y el reranker base Apache 2.0; conviene revisar las condiciones de cada componente antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/PegahAryadoost/esci-search-ranking
- Repositorio de código y evaluación: https://github.com/PegahAdt/esci-search-ranking
- Modelo base del encoder: https://huggingface.co/BAAI/bge-base-en-v1.5
- Modelo base del reranker: https://huggingface.co/cross-encoder/ms-marco-electra-base
