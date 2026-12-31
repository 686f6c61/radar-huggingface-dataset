# ridloabelian/gte-multilingual-reranker-base-ONNX

## Resumen

`ridloabelian/gte-multilingual-reranker-base-ONNX` es una exportación verificada a ONNX Runtime del cross-encoder `Alibaba-NLP/gte-multilingual-reranker-base`, un modelo de reordenamiento (reranker) multilingüe de 306 millones de parámetros desarrollado originalmente por Alibaba NLP. El modelo resuelve el problema de reordenar pasajes candidatos recuperados por un sistema de búsqueda o RAG, puntuando pares (consulta, pasaje) con un cross-encoder en lugar de una simple similitud vectorial.

La aportación principal de esta ficha es la cuantización selectiva a INT8: en lugar de cuantizar los 110 nodos MatMul/Gemm de forma ingenua, se excluyen 38 proyecciones sensibles (36 capas MLP GeGLU, `pooler.dense` y la cabeza `classifier`). Esto reduce el tamaño de 1.167,4 MB a 535,5 MB (factor 2,18x) y disminuye el error máximo de logit de 0,5533 a 0,0712 (factor 7,77x), manteniendo una paridad de Pearson 0,999824 y Spearman 0,986014 frente a la referencia FP32.

El modelo base soporta más de 70 idiomas, ventana de contexto de 8192 tokens con RoPE escalado linealmente y licencia Apache-2.0. Es relevante ahora porque permite desplegar un reranker multilingüe de calidad en CPU sin GPU, algo crítico para pipelines RAG en producción con requisitos de latencia y coste ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (base, con RoPE escalado linealmente) |
| Parametros totales | 306 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | FP32 (onnx/model.onnx) y Selective Dynamic INT8 (onnx/model_quantized.onnx) |
| Idiomas soportados | más de 70 idiomas (inglés, indonesio, árabe, CJK, entre otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); el modelo base original en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en transformer con 306 millones de parámetros, derivado de la familia GTE (General Text Embeddings) de Alibaba NLP. Utiliza RoPE (Rotary Position Embeddings) con escalado lineal para extender el contexto hasta 8192 tokens. La cabeza de clasificación produce un logit de relevancia por par (consulta, pasaje), que se usa para ordenar los candidatos recuperados por un retriever.

La información disponible no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card original del modelo base no se incluye en la información proporcionada. La innovación técnica destacable de esta exportación concreta es la cuantización selectiva: se identificaron 38 proyecciones sensibles (36 capas GeGLU MLP, `pooler.dense`, `classifier`) que se mantienen en FP32, mientras el resto de MatMul/Gemm se cuantizan dinámicamente a INT8. Los grafos ONNX se exportaron en opset 17 y se verificaron frente a la referencia PyTorch FP32 en CPU.

## Capacidades

- Reordenamiento de pasajes (text-ranking) para sistemas de recuperación y RAG.
- Puntuación de relevancia de pares (consulta, pasaje) mediante cross-encoder.
- Soporte multilingüe en más de 70 idiomas, incluyendo inglés, indonesio, árabe y lenguas CJK.
- Manejo de contexto largo de hasta 8192 tokens, útil para pasajes extensos o consultas con contexto.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Dos variantes de precisión: FP32 para máxima fidelidad y Selective INT8 para despliegue con menor huella de memoria.
- No dispone de generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de ranking.

## Casos de uso

- Reordenamiento en pipelines RAG: tras recuperar los top-k pasajes con un retriever vectorial, el reranker puntúa cada par (consulta, pasaje) y reordena para que el LLM reciba los fragmentos más relevantes. Su contexto de 8192 tokens permite pasajes largos sin truncar.
- Búsqueda empresarial multilingüe: en organizaciones con documentación en varios idiomas, el modelo puntúa resultados en más de 70 idiomas con un único modelo, evitando mantener rerankers por idioma.
- Atención al cliente con base de conocimiento: se usa para seleccionar la respuesta más pertinente entre candidatos recuperados antes de pasarla a un modelo generativo, reduciendo alucinaciones por contexto irrelevante.
- Despliegue en CPU sin GPU: la variante Selective INT8 (535,5 MB) permite ejecutar el reranker en servidores CPU o entornos edge con latencia mediana de ~93 ms por lote de 12 pares en Apple M4 Pro, adecuado para servicios con presupuesto de infraestructura limitado.
- Filtrado de resultados en motores de búsqueda internos: se integra como etapa final de ranking para mejorar la precisión de los primeros resultados mostrados al usuario.
- Evaluación de calidad de recuperación: se usa para medir la relevancia de un conjunto de pasajes frente a consultas de prueba en procesos de evaluación offline de sistemas de búsqueda.
- Sistemas de preguntas y respuestas sobre documentación técnica: reordena fragmentos de manuales, código o documentación para seleccionar el contexto más útil antes de la generación.

## Benchmarks y rendimiento

La model card proporciona datos de paridad y latencia medidos en CPU Apple M4 Pro con 12 pares multilingües (consulta, pasaje):

| Artefacto | Tamano (MB) | Latencia mediana | Pearson | Spearman | Logit MAE | Error maximo | Precision pairwise |
|---|---|---|---|---|---|---|---|
| PyTorch FP32 (referencia CPU) | 1.167,4 | 76,47 ms | 1,000000 | 1,000000 | 0,000000 | 0,000000 | 6/6 |
| onnx/model.onnx (FP32, opset 17) | 1.167,4 | 82,20 ms | 1,000000 | 1,000000 | 0,000001 | 0,000003 | 6/6 |
| Dynamic INT8 ingenuo (110 MatMuls) | 292,5 | 85,39 ms | 0,997805 | 0,951049 | 0,090442 | 0,553308 | 6/6 |
| onnx/model_quantized.onnx (Selective INT8) | 535,5 | 93,01 ms | 0,999824 | 0,986014 | 0,029387 | 0,071215 | 6/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores miden paridad numérica frente al modelo original y latencia en CPU, no calidad de ranking en conjuntos de evaluación públicos.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, la variante FP32 ocupa ~1,17 GB y la Selective INT8 ~535,5 MB de memoria de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para la variante INT8; para FP32, al menos 3 GB. Modelos como RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 20/30/40, incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, etc.), con el tokenizador de `transformers`. El modelo base también puede ejecutarse con PyTorch/Transformers.
- Latencia y throughput estimados: latencia mediana de 82,20 ms (FP32) y 93,01 ms (Selective INT8) por lote de 12 pares en Apple M4 Pro CPU. No se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ridloabelian/gte-multilingual-reranker-base-ONNX | 306M | 8192 | Apache-2.0 | ONNX (FP32 + Selective INT8) | Exportación verificada, cuantización selectiva, inferencia CPU |
| Alibaba-NLP/gte-multilingual-reranker-base | 306M | 8192 | Apache-2.0 | PyTorch/safetensors | Modelo base original, 2,25M descargas mensuales |
| ridloabelian/gte-multilingual-reranker-base-mlx-4bit | 306M | 8192 | Apache-2.0 | MLX 4-bit (182,5 MB) | Port para Apple Silicon, 2,37x más rápido |
| ridloabelian/gte-multilingual-base-ONNX | no disponible | no disponible | Apache-2.0 | ONNX | Modelo de embeddings (no reranker) del mismo autor |

No se dispone de datos de benchmarks comparativos frente a otros rerankers (por ejemplo, BGE-reranker o Cohere Rerank) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de ranking, no generativo: no produce texto ni respuestas, solo puntuaciones de relevancia.
- La cuantización Selective INT8 introduce un error máximo de logit de 0,0712 frente a FP32; para aplicaciones con umbrales de decisión muy ajustados puede ser preferible usar la variante FP32.
- La model card no detalla sesgos conocidos del modelo base; al tratarse de un modelo multilingüe entrenado por Alibaba NLP, pueden existir sesgos heredados del corpus de entrenamiento no documentados aquí.
- Riesgo de alucinación no aplica directamente (no genera texto), pero un ranking erróneo puede degradar la calidad de un pipeline RAG aguas abajo.
- La información sobre idiomas exactos, composición del dataset y proceso de entrenamiento del modelo base no está disponible en esta ficha.
- Licencia Apache-2.0 permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar la licencia del modelo base original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una exportación reciente y poco validada por la comunidad.
- La latencia medida corresponde a CPU Apple M4 Pro; el rendimiento en otras plataformas puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/gte-multilingual-reranker-base-ONNX
- Modelo base original: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Port MLX 4-bit del reranker: https://huggingface.co/ridloabelian/gte-multilingual-reranker-base-mlx-4bit
- Modelo de embeddings ONNX: https://huggingface.co/ridloabelian/gte-multilingual-base-ONNX
- Modelo de embeddings MLX 4-bit: https://huggingface.co/ridloabelian/gte-multilingual-base-mlx-4bit
- Perfil del autor: https://huggingface.co/ridloabelian
