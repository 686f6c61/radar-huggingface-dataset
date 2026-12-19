# strangelab/gte-reranker-modernbert-base-fp16-storage

## Resumen

`strangelab/gte-reranker-modernbert-base-fp16-storage` es una version cuantizada a FP16 de almacenamiento del cross-encoder de reordenamiento `Alibaba-NLP/gte-reranker-modernbert-base`, publicado por el usuario strangelab. Su proposito es reducir el peso en disco del checkpoint (de 598,44 MB a 300,48 MB) manteniendo el comportamiento de reordenamiento del modelo original en CPU, con un limite de entrada de 2048 tokens. Esta pensado para motores de busqueda local y pipelines RAG donde el coste de almacenamiento y la inferencia en CPU son factores criticos.

El modelo se basa en la arquitectura ModernBERT, un transformer encoder con atencion de contexto largo y eficiente en CPU, adaptado como cross-encoder para puntuar pares consulta-pasaje. La cuantizacion afecta a la mayoria de matrices de pesos, que pasan a FP16, mientras que la cabeza de clasificacion y los tensores unidimensionales conservan su dtype original. El autor reporta paridad funcional con el modelo base en sus pruebas: 24/24 coincidencias en la primera tabla recuperada (con tablas completas y con ventanas de filas con cabecera) y 16/16 en la primera pasaje recuperada en consultas de prosa de SQuAD.

Es relevante ahora porque permite ejecutar reranking de calidad en hardware modesto (incluso Apple M4 en CPU) con la mitad de descarga que el checkpoint original, integrándose directamente en Open WebUI v0.14.2 mediante el motor local de SentenceTransformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) como cross-encoder |
| Parametros totales | 149.605.633 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (limite probado en CPU) |
| Tipos de cuantizacion | FP16 en la mayoria de matrices de pesos; cabeza de clasificacion y tensores 1D en dtype original; carga en float32 via Torch CPU loader |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,3 GB |
| Descarga de pesos | 300,48 MB (frente a 598,44 MB del modelo base) |
| Pipeline | text-ranking |
| Libreria | sentence-transformers (v6.3.0 en el ejemplo) |

## Arquitectura y entrenamiento

El checkpoint deriva de `Alibaba-NLP/gte-reranker-modernbert-base`, un cross-encoder basado en ModernBERT que puntua pares (consulta, pasaje) para reordenar resultados de busqueda. ModernBERT combina atencion con soporte de contexto largo y optimizaciones para inferencia en CPU, lo que lo hace adecuado para reranking local. La variante de strangelab no reentrena el modelo: aplica cuantizacion de almacenamiento a FP16 sobre la mayoria de matrices de pesos, dejando la cabeza de clasificacion y los tensores unidimensionales en su dtype original. El checkpoint resultante puede cargarse con el loader estandar de Torch en CPU en float32.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo etapas de RLHF o DPO en el modelo base. La unica innovacion tecnica documentada en esta variante es la reduccion del tamano de pesos a la mitad con paridad funcional reportada por el autor en sus pruebas de ranking.

## Capacidades

- Reordenamiento de pasajes y documentos: puntua pares consulta-pasaje con una funcion de activacion sigmoide para producir scores de relevancia.
- Cross-encoder nativo: evalua conjuntamente consulta y pasaje, capturando interacciones termino a termino.
- Procesamiento de entradas largas: soporta hasta 2048 tokens, adecuado para tablas extensas y documentos con cabeceras.
- Ejecucion en CPU: disenado y probado para inferencia local sin GPU.
- Integracion con SentenceTransformers: API `CrossEncoder` con `predict` sobre listas de pares.
- Compatibilidad con Open WebUI: se configura como modelo de reranking en el motor local (build completo v0.14.2).
- Compatibilidad con Text Embeddings Inference y endpoints compatibles (segun tags del Hub).
- No dispone de generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de ranking.

## Casos de uso

- Busqueda hibrida en RAG local: reordenar los candidatos recuperados por un retriever lexico o denso antes de pasarlos al LLM generador, reduciendo ruido en el contexto y mejorando la precision de las respuestas.
- Asistente documental en Open WebUI: configurar el modelo como `Reranking Model` en el motor `Default (SentenceTransformers)` con Hybrid Search activado, para ordenar fragmentos de documentos propios sin salir del entorno local.
- Recuperacion sobre tablas largas: puntuar tablas completas o ventanas de filas con cabecera hasta 2048 tokens, util en corpus financieros, tecnicos o administrativos donde el contexto tabular es dominante.
- Despliegue en hardware sin GPU: servir el reranker en servidores CPU o portatiles (probado en Apple M4) donde no hay VRAM disponible, con 300 MB de pesos en disco.
- Filtrado previo a generacion en pipelines de atencion al cliente: ordenar FAQ y articulos de ayuda antes de que el LLM componga la respuesta, con umbral de relevancia calibrado sobre documentos propios.
- Evaluacion offline de sistemas de recuperacion: usar el cross-encoder como juez de relevancia para comparar configuraciones de retriever o ajustar umbrales de relevancia.
- Busqueda en documentacion tecnica con consultas en prosa: el autor reporta 16/16 coincidencias en la primera pasaje recuperada sobre consultas SQuAD, lo que respalda su uso en preguntas factuales sobre texto narrativo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el model-index:

| Metrica | Valor | Referencia |
|---|---|---|
| Descarga de pesos (MB) | 300,48 | 598,44 (modelo base) |
| Coincidencias en primera tabla, tablas completas | 24/24 | modelo base |
| Coincidencias en primera tabla, ventanas con cabecera | 24/24 | modelo base |
| Coincidencias en primera pasaje, SQuAD | 16/16 | modelo base |

Las pruebas se ejecutaron con el CrossEncoder nativo en CPU, con entradas de 2048 tokens, y comparan la primera posicion devuelta frente al checkpoint original sobre la misma lista corta lexica de candidatos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el checkpoint pesa 300,48 MB en disco y puede cargarse en float32 en CPU (aproximadamente 600 MB de RAM en float32).
- GPU recomendadas: no aplica para el caso de uso principal (CPU). En GPU puede ejecutarse en cualquier tarjeta con al menos 1-2 GB de memoria, pero no es el escenario objetivo.
- Cabe en consumer GPU: si, en cualquier GPU moderna con 2 GB o mas de VRAM, aunque el diseno apunta a CPU.
- Opciones de despliegue: SentenceTransformers (CrossEncoder), Text Embeddings Inference, Open WebUI v0.14.2 (build completo) con motor `Default (SentenceTransformers)`, y ONNX mediante los archivos upstream del modelo base.
- Latencia y throughput: no disponibles. El autor solo reporta que las pruebas se ejecutaron en un Apple M4 en CPU sin cache de modelo, con scores de ejemplo 0,965 (pasaje correcto) y 0,840 (pasaje incorrecto) para la consulta de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `strangelab/gte-reranker-modernbert-base-fp16-storage` | 149,6 M | 2048 | Apache 2.0 | safetensors (FP16) | 300,48 MB de pesos, pensado para CPU |
| `Alibaba-NLP/gte-reranker-modernbert-base` | 149,6 M | no disponible | Apache 2.0 | safetensors, ONNX | Modelo base, 598,44 MB de pesos |
| Otros rerankers de la familia GTE | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base es la alternativa directa; la variante de strangelab reduce el tamano a la mitad con paridad reportada en las pruebas del autor. No se dispone de datos de comparativas con otros rerankers (por ejemplo, bge-reranker o similares) en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de paridad (24/24 y 16/16) son declarados por el autor y no estan verificados; se basan en un conjunto de pruebas propio y no en benchmarks publicos estandar.
- La cuantizacion a FP16 puede introducir diferencias numericas menores en los scores frente al modelo en float32; el autor no reporta metricas de degradacion mas alla de las coincidencias en primera posicion.
- Un score alto no indica por si solo que el pasaje responda a la pregunta: el autor recomienda calibrar el umbral de relevancia con ejemplos propios, incluidas preguntas sin respuesta en el corpus.
- El limite de contexto probado es de 2048 tokens; entradas mas largas requieren truncado o segmentacion.
- No hay informacion sobre idiomas soportados ni sobre sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos derivados deben cumplir las condiciones del proyecto upstream.
- Es un modelo de ranking: no genera texto ni mantiene conversaciones, por lo que debe combinarse con un retriever y un LLM en pipelines RAG.
- La integracion con Open WebUI requiere la build completa v0.14.2; la build slim desactiva el motor local.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/gte-reranker-modernbert-base-fp16-storage
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Pesos fuente (revision f7481e6): https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base/tree/f7481e6055501a30fb19d090657df9ec1f79ab2c
- Archivos ONNX upstream: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base/tree/f7481e6055501a30fb19d090657df9ec1f79ab2c/onnx
- Benchmark NQTablesRetrieval: https://huggingface.co/datasets/ibm-research/NQTablesRetrieval
- Open WebUI v0.14.2: https://github.com/open-webui/open-webui/releases/tag/v0.14.2
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/gte-reranker-modernbert-base-fp16-storage/blob/24922e34a17cf8324f19300e049435ff5ef662f8/README.md
