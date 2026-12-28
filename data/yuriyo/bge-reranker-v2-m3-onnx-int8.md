# YuriyO/bge-reranker-v2-m3-onnx-int8

## Resumen
`YuriyO/bge-reranker-v2-m3-onnx-int8` es una conversión comunitaria a formato ONNX con cuantización INT8 del modelo de reranking `bge-reranker-v2-m3`, originalmente desarrollado por el equipo de BGE de BAAI (Beijing Academy of Artificial Intelligence). Un reranker es un modelo de clasificación de pares (consulta, documento) que devuelve una puntuación de relevancia y se emplea habitualmente en la segunda fase de un pipeline de recuperación de información: primero un retriever (por ejemplo, BM25 o un modelo bi-encoder) recupera un conjunto de candidatos y después el reranker los reordena con precisión cruzada.

El aporte de este repositorio no es el entrenamiento del modelo, sino el empaquetado para inferencia en CPU con el runtime de ONNX y pesos cuantizados a 8 bits. La model card no incluye documentación técnica propia más allá de la licencia Apache 2.0, por lo que las especificaciones del modelo base son las que figuran en este repositorio de forma pública.

Es relevante ahora porque los rerankers cross-encoder son la pieza que más latencia y memoria consumen en arquitecturas RAG de producción, y las variantes ONNX INT8 permiten desplegarlos en servidores sin GPU manteniendo una calidad cercana al modelo en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (modelo base XLM-RoBERTa, según la familia bge-reranker-v2-m3) |
| Parametros totales | No disponible en la información del repositorio (el modelo base bge-reranker-v2-m3 declara ~568 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del repositorio (el modelo base admite hasta 8192 tokens) |
| Tipos de cuantizacion | INT8 (indicado en el nombre del repositorio) |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8) |
| Pipeline en Hugging Face | No disponible |
| Autor de la conversión | YuriyO |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-28 |

## Arquitectura y entrenamiento
Se trata de un cross-encoder: el par (consulta, documento) se concatena en una única secuencia, se pasa por el transformer codificador y la representación de la etiqueta se proyecta a la puntuación de relevancia. Al procesar ambos textos de forma conjunta, el modelo captura interacciones token a token entre consulta y documento, lo que da mayor precisión que un bi-encoder a costa de no poder precomputar embeddings.

El repositorio no documenta el proceso de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo etapas de ajuste fino supervisado o preferencia. Tampoco describe el procedimiento de cuantización aplicado (calibración estática o dinámica, granularidad por canal o por tensor). Toda esa información correspondería al modelo original de BAAI, no a esta conversión, y no está disponible aquí.

## Capacidades
- Reranking de pares consulta-documento con puntuación de relevancia para ordenar resultados de búsqueda.
- Integración en arquitecturas RAG como segunda fase tras un recuperador disperso o denso.
- Procesado multilingüe: no declarado en este repositorio; el modelo base de la familia está orientado a uso multilingüe, pero debe verificarse antes de asumirlo en producción.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni modo thinking: es un modelo de scoring, no un modelo generativo.
- No se declaran capacidades de visión ni audio.

## Casos de uso
- Búsqueda empresarial sobre documentación interna: recuperar 50-100 candidatos con un retriever y reordenarlos con el reranker ONNX en CPU para los 10 primeros resultados mostrados al usuario, reduciendo falsos positivos en consultas ambiguas.
- RAG sobre base documental en entornos sin GPU: el formato ONNX INT8 permite servir el reranking en contenedores de CPU estándar, lo que simplifica el despliegue cuando la infraestructura de inferencia no dispone de aceleradores.
- Soporte al cliente basado en base de conocimiento: reordenar artículos candidatos antes de construir el contexto que se pasa al modelo generativo, mejorando la precisión de la respuesta citada.
- Búsqueda semántica sobre catálogos grandes (productos, tickets, expedientes): reordenar los resultados de un bi-encoder cuando la relevancia de los primeros puestos es crítica para el negocio.
- Evaluación y ajuste de pipelines de recuperación: usar el reranker como referencia de calidad para medir el impacto de cambios en el retriever o en la estrategia de fragmentación de documentos (métricas tipo nDCG o Recall@k).
- Filtrado de candidatos en sistemas de moderación o de deduplicación de contenidos: puntuar pares (consulta, elemento) para priorizar revisión humana cuando el volumen es alto y la latencia debe mantenerse baja.
- Servicio de reordenación de bajo coste en un microservicio compartido: al ejecutarse en CPU con pesos de 8 bits, varios procesos pueden compartir la misma máquina sin competir por VRAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card del repositorio no incluye ninguna tabla de evaluación, ni comparación entre la versión ONNX INT8 y el modelo original en precisión completa, ni mediciones de latencia o throughput. Tampoco se documentan métricas de degradación por cuantización.

## Requisitos de hardware
- VRAM: no aplica en la ruta prevista. El repositorio se publica en ONNX INT8, orientado a ejecución en CPU; el equivalente en GPU requeriría el runtime de ONNX Runtime con proveedor CUDA o TensorRT y memoria en torno a 1 GB o menos con pesos de 8 bits para un modelo base de ~568 M de parámetros (estimación, no dato del repositorio).
- GPU recomendadas: no documentadas. Cualquier GPU con soporte ONNX Runtime CUDA (por ejemplo, T4, L4, A10, RTX 4090) sería suficiente si se opta por ejecución acelerada, pero no hay datos publicados que lo confirmen para esta conversión concreta.
- Cabida en GPU de consumo: sí en principio, dado el tamaño reducido del modelo base, aunque el repositorio está pensado para CPU y no lo declara.
- Opciones de despliegue: ONNX Runtime (Python, C++, servidores de inferencia compatibles con ONNX). No se publican pesos en GGUF, safetensors ni adaptadores para vLLM, llama.cpp, Ollama o TGI, que además no son la vía habitual para un cross-encoder.
- Latencia y throughput: no disponibles. La cuantización INT8 suele reducir el coste de inferencia en CPU, pero no hay cifras medidas en el repositorio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Datos de rendimiento |
|---|---|---|---|---|---|---|
| YuriyO/bge-reranker-v2-m3-onnx-int8 | Cross-encoder, ONNX INT8 | No declarado (base ~568 M) | No declarado (base 8192) | Apache 2.0 | Repositorio HF, 0 descargas | No disponible |
| BAAI/bge-reranker-v2-m3 | Cross-encoder original | ~568 M (según modelo base) | 8192 | Apache 2.0 | Repositorio oficial en HF | Publica en su model card (no reproducido aquí) |
| bge-reranker-base | Cross-encoder más pequeño | ~278 M (modelo base) | 512 | MIT/Apache según versión | Repositorio oficial en HF | Publica en su model card |
| Cohere Rerank | Servicio gestionado de reranking | No disponible | No disponible | Comercial | API de pago | No disponible |

La comparativa se limita a rasgos de familia; no hay datos de benchmarks de esta conversión que permitan afirmar equivalencia de calidad con el modelo original en precisión completa.

## Limitaciones y advertencias
- Riesgo de alucinación: un cross-encoder no genera texto, por lo que no alucina contenido; el riesgo es de ordenación incorrecta, especialmente en consultas adversarias o con vocabulario muy específico.
- Sesgos: no declarados. El modelo base puede heredar sesgos de sus datos de entrenamiento, no documentados en esta conversión.
- Idiomas: la model card no declara idiomas soportados, así que no hay base para asumir cobertura multilingüe en esta versión concreta.
- Cuantización: no se especifica el método ni la pérdida de precisión frente al modelo en FP32. Conviene validar la calidad de reordenación en el conjunto de desarrollo propio antes de producción.
- Licencia: Apache 2.0 permite uso comercial, pero es necesario verificar que la licencia del modelo base y de los archivos de tokenizer que acompañen a la conversión sea compatible; el repositorio solo declara la licencia y no lista los artefactos incluidos.
- Repositorio sin señales de uso: 0 descargas y 0 likes, sin documentación técnica propia, creado y actualizado el mismo día. No hay evidencia de mantenimiento ni de validación por terceros.
- Sin pipeline declarado en Hugging Face: no se debe esperar que `pipeline()` de Transformers lo cargue automáticamente; la integración requiere ONNX Runtime directamente.
- Contexto: no consta la longitud máxima soportada en esta conversión. Si se necesitan ventanas largas, debe comprobarse antes de desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/YuriyO/bge-reranker-v2-m3-onnx-int8
- Modelo base de referencia (familia BAAI bge-reranker-v2-m3): no disponible en esta búsqueda
- Repositorio del autor: no disponible
- Papers, blogs o demos: no disponibles en la información proporcionada
