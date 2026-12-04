# strangelab/gte-reranker-modernbert-base-fp16-storage

## Resumen

GTE-reranker-modernbert-base-fp16-storage es una versión optimizada en almacenamiento del cross-encoder de reranking Alibaba-NLP/gte-reranker-modernbert-base, publicada por el usuario strangelab. El modelo original lo desarrolla el equipo GTE de Alibaba, y esta variante se limita a recuantizar la mayoría de las matrices de pesos a FP16 para reducir el peso del checkpoint de 598,44 MB a 300,48 MB, manteniendo la cabeza de clasificación y los tensores unidimensionales en su tipo original.

Se trata de un reranker nativo (cross-encoder) construido sobre la arquitectura ModernBERT, con 149.605.633 parámetros totales y una longitud máxima de entrada de 2.048 tokens. Su función es puntuar pares consulta-pasaje para reordenar resultados de recuperación, una pieza habitual en pipelines RAG y motores de búsqueda semántica.

La relevancia de esta variante es práctica: el checkpoint reducido se puede cargar con el loader estándar de Torch en CPU en float32, lo que abarata el despliegue en entornos sin GPU y facilita su uso con Sentence Transformers 6.3.0 o como reranker local en Open WebUI. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder / reranker) |
| Parametros totales | 149.605.633 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (max_length usado en la model card) |
| Tipos de cuantizacion | FP16 para la mayoria de matrices de pesos; cabeza de clasificacion y tensores 1D en dtype original; ejecucion en float32 en CPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB); el repositorio original ofrece exportaciones ONNX |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT que recibe un par (consulta, pasaje) y produce una puntuacion de relevancia mediante una cabeza de clasificacion con activacion sigmoide. ModernBERT es una arquitectura transformer encoder de ultima generacion que incorpora attention linear (alternando capas de atencion local y global), RoPE y un contexto nativo ampliado; esta variante hereda esas caracteristicas del modelo base de Alibaba.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO en la model card proporcionada. La unica innovacion documentada en esta variante es la recuantizacion selectiva: las matrices de pesos se almacenan en FP16 mientras que la cabeza de clasificacion y los tensores unidimensionales conservan el dtype del modelo fuente, de modo que el checkpoint se puede cargar con el loader estandar de Torch en float32 sin perdida funcional aparente.

## Capacidades

- Reranking de pares consulta-pasaje mediante puntuacion de relevancia (cross-encoder).
- Reordenacion de listas de candidatos recuperados por un retriever previo (lexico o denso).
- Manejo de entradas largas de hasta 2.048 tokens, util para pasajes extensos y tablas.
- Ejecucion en CPU con Sentence Transformers 6.3.0 y Torch, sin necesidad de GPU.
- Integracion con Open WebUI mediante su backend Torch para reranking local.
- Compatibilidad con text-embeddings-inference y endpoints compatibles (segun tags del repositorio).
- Soporte de exportaciones ONNX en el repositorio original para backends basados en ONNX.
- No dispone de tool calling, generacion de texto, vision ni modo de razonamiento: es exclusivamente un modelo de ranking.

## Casos de uso

- RAG sobre documentacion corporativa: recuperar los N pasajes mas relevantes con un retriever y reordenarlos con el cross-encoder para mejorar la precision del contexto entregado al LLM generador, aprovechando la ventana de 2.048 tokens.
- Busqueda sobre tablas y hojas de calculo: la model card reporta coincidencia del top-1 en 24 de 24 consultas sobre entrada de tabla larga, lo que lo hace adecuado para reranking de filas tabulares en asistentes de datos.
- Atencion al cliente con base de conocimiento: reordenar articulos de ayuda antes de pasarlos al modelo generativo, reduciendo respuestas irrelevantes en conversaciones multi-turno.
- Despliegue en CPU en entornos sin GPU: el checkpoint de 300,48 MB cargado en float32 permite servir reranking en servidores modestos o en el borde, con latencia contenida para volumenes moderados.
- Reranking local en Open WebUI: usar el ID del modelo directamente en la configuracion de reranking local con backend Torch, sin depender de APIs externas.
- Filtrado de candidatos en pipelines de busqueda semantica: combinar un retriever denso con este cross-encoder para reducir falsos positivos antes de la etapa de generacion.
- Evaluacion de calidad de recuperacion: puntuar pares consulta-pasaje para construir conjuntos de validacion y medir la precision de un sistema de busqueda.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, etc.), pero si una comparacion funcional frente al modelo original:

| Prueba | Resultado |
|---|---|
| Coincidencia del top-1 en entrada de tabla larga | 24 de 24 consultas |
| Coincidencia del top-1 con ventanas de filas preservando cabecera | 24 de 24 consultas |
| Coincidencia del top-1 en consultas de prosa SQuAD | 16 de 16 consultas |
| Longitud de puntuacion | 2.048 tokens, ruta nativa CrossEncoder en CPU |

Los candidatos comparados procedian de la misma lista corta lexica para cada consulta. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el checkpoint en float32 ocupa aproximadamente 600 MB en memoria, y el almacenamiento en disco es de 300,48 MB.
- GPU recomendadas: cualquiera con al menos 1-2 GB de memoria libre si se desea acelerar; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer puede alojarlo, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: Sentence Transformers 6.3.0 (CrossEncoder), Torch CPU, Open WebUI (backend Torch), text-embeddings-inference y backends compatibles con endpoints; el repositorio original ofrece exportaciones ONNX.
- Latencia y throughput: no disponibles. La model card solo indica que la puntuacion se ejecuto a 2.048 tokens por la ruta nativa CrossEncoder en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| strangelab/gte-reranker-modernbert-base-fp16-storage | 149,6 M | 2.048 tokens | Apache 2.0 | Variante FP16 del reranker GTE ModernBERT, orientada a CPU |
| Alibaba-NLP/gte-reranker-modernbert-base | 149,6 M | no disponible | Apache 2.0 | Modelo fuente; checkpoint de 598,44 MB, exportaciones ONNX |
| BAAI/bge-reranker-base | no disponible | no disponible | no disponible | Reranker cross-encoder de referencia de la familia BGE |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | no disponible | no disponible | no disponible | Reranker ligero muy extendido en pipelines RAG |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada; la unica comparacion documentada es la equivalencia funcional de esta variante con su modelo fuente en las pruebas descritas.

## Limitaciones y advertencias

- Es un modelo exclusivamente de ranking: no genera texto ni admite tool calling, por lo que debe combinarse con un retriever y, si procede, con un LLM generador.
- La recuantizacion a FP16 puede introducir diferencias numericas minimas frente al modelo original; la model card solo verifica coincidencia del top-1 en las pruebas realizadas, no equivalencia exacta de puntuaciones.
- No se especifican los idiomas soportados; se desconoce su rendimiento fuera del ingles.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero si puede producir rankings erroneos ante consultas ambiguas o pasajes fuera de dominio.
- La ventana de 2.048 tokens limita el reranking de documentos muy largos, que habria que trocear.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y atribucion del modelo fuente.
- El repositorio tiene un volumen de descargas muy bajo (20) y no cuenta con likes, por lo que su adopcion en produccion es limitada y conviene validarlo con datos propios antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/gte-reranker-modernbert-base-fp16-storage
- Pesos fuente: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base/tree/f7481e6055501a30fb19d090657df9ec1f79ab2c
- Benchmark NQTablesRetrieval: https://huggingface.co/datasets/ibm-research/NQTablesRetrieval
