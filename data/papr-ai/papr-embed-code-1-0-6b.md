# papr-ai/papr-embed-code-1-0.6b

## Resumen

papr-embed-code-1-0.6b es un modelo de embeddings de texto (feature-extraction) especializado en recuperación de código, desarrollado por papr-ai. Se construye a partir de Qwen/Qwen3-Embedding-0.6B, sobre el que se ha realizado un entrenamiento adicional con datos de recuperación de código (code retrieval). El modelo transforma texto en un único vector denso de 1024 dimensiones, con una longitud máxima de secuencia de 8192 tokens y normalización L2 con pooling de último token.

Su relevancia radica en que ofrece una alternativa open-weights (licencia Apache 2.0) optimizada para tareas de búsqueda y recuperación sobre repositorios de código, con soporte de despliegue en múltiples formatos: PyTorch (safetensors), ONNX (fp32 e int8), FastEmbed, Qdrant y CoreML para Apple Neural Engine. El modelo está diseñado específicamente para consultas de lenguaje natural a código, código a código y SQL, y no como una mejora generalista del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de Qwen3-Embedding-0.6B |
| Parametros totales | 595.776.512 (aproximadamente 0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | fp32 (referencia), int8 (ONNX MatMulNBits, block size 32), CoreML |
| Idiomas soportados | no disponible (la model card no detalla lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8), CoreML |
| Dimension de embedding | 1024 |
| Pooling / normalizacion | last-token, L2 |
| Precisión de referencia | fp32 |
| Tamano del repo | 7.1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder basado en Qwen/Qwen3-Embedding-0.6B, afinado (further trained) sobre datos de recuperación de código. La arquitectura subyacente corresponde a la familia Qwen3, con pooling de último token y normalización L2 aplicada fuera del grafo (en el caso de la exportación ONNX, el grafo devuelve `last_hidden_state` y el pooling/normalización se realizan posteriormente). El modelo produce embeddings de 1024 dimensiones y admite secuencias de hasta 8192 tokens.

El entrenamiento adicional se centró en tareas de code retrieval. Las consultas se codifican con el prefijo `Instruct: {instruction}\nQuery:{query}`, mientras que los documentos se codifican sin prefijo. Los prompts de instrucción utilizados en la evaluación están disponibles en `task_prompts.json`. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para texto y código.
- Recuperación de código a partir de lenguaje natural (natural-language to code).
- Recuperación código a código (code to code).
- Recuperación de consultas SQL.
- Soporte de instrucciones específicas por consulta mediante el formato `Instruct: ...\nQuery:...`.
- Evaluación en el benchmark CoIR (Code Information Retrieval) con 10 tareas.
- Compatibilidad con FastEmbed, Qdrant, sentence-transformers y text-embeddings-inference.
- Exportación ONNX para ejecución sin PyTorch (onnxruntime >= 1.23).
- Exportación CoreML para ejecución en Neural Engine de Apple (aproximadamente 17 ms por consulta).
- Endpoint alojado: `POST https://memory.papr.ai/v1/embeddings` con `"model": "papr-embed-code-1-0.6b"`.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de embeddings, no generativo).
- No es un modelo multimodal: no procesa visión ni audio.

## Casos de uso

- Búsqueda semántica en repositorios de código: indexar el código fuente de un repositorio (sin prefijo) y consultar con preguntas en lenguaje natural usando el prefijo `Instruct: ...\nQuery:...`, gracias a la ventana de 8192 tokens que permite indexar funciones y ficheros completos.
- Asistentes de desarrollo integrados en el IDE: el modelo puede alimentar un hook local (Papr Code Context) o un servidor MCP de solo lectura para recuperar fragmentos de código relevantes a la consulta del desarrollador.
- Recuperación de consultas SQL: dada una pregunta en lenguaje natural, recuperar la consulta SQL existente en un catálogo que la responde, útil en herramientas de análisis de datos y BI.
- Duplicación y similitud de código: detectar funciones o fragmentos duplicados en una base de código comparando embeddings código a código.
- Construcción de índices vectoriales en Qdrant: integrar el modelo con FastEmbed y Qdrant (int8, aproximadamente 1.1 GB) para montar un sistema de búsqueda vectorial sobre documentación técnica y código.
- Despliegue en dispositivos Apple: usar la build CoreML para ejecutar búsquedas de código en local sobre el Neural Engine con latencia de aproximadamente 17 ms por consulta, sin depender de la nube.
- Clasificación y agrupación de fragmentos de código: usar los embeddings para agrupar ficheros o funciones por similitud semántica en pipelines de análisis estático.

## Benchmarks y rendimiento

Los datos disponibles corresponden al benchmark CoIR (10 tareas) y a la comparación entre formatos de exportación:

| Formato | Precision | Tamano | CoIR-10 mean | Coseno vs PyTorch (min) |
|---|---|---|---|---|
| `model.safetensors` (referencia) | fp32 | 2.38 GB | 77.19 | 1 |
| `onnx/model.onnx` + `onnx/model.onnx_data` | fp32 | 2.38 GB | 76.85 | 1.0000 |
| `onnx/model_quantized.onnx` | int8 weights, fp32 activations | 1.12 GB | 76.57 | 0.9997 |

En las ocho tareas de CoIR distintas de CosQA y SyntheticText2SQL, PyTorch, ONNX fp32 y ONNX int8 promedian 82.43. La diferencia en el mean de CoIR-10 se atribuye a dos tareas sensibles a empates (CosQA y SyntheticText2SQL), donde el orden de los lotes decide qué documento casi idéntico queda primero.

La model card indica que, en recuperación no relacionada con código, el modelo es igual o peor que Qwen/Qwen3-Embedding-0.6B, con una caída clara en TREC-COVID. No se han publicado en la información disponible resultados detallados por tarea de MMLU, HumanEval, GSM8K u otros benchmarks generativos (no aplican a un modelo de embeddings).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2.4 GB de pesos (2.38 GB), más overhead de activaciones.
- VRAM estimada en int8: aproximadamente 1.1 GB de pesos (1.12 GB).
- GPU recomendadas: H100 (utilizada en la medición de los números ONNX con onnxruntime-gpu 1.23.2 y TF32 desactivado); cualquier GPU con suficiente VRAM para 2.4 GB en fp32 o 1.1 GB en int8.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM en fp32 o 2 GB en int8 (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: sentence-transformers (PyTorch), onnxruntime (>= 1.23), FastEmbed (>= 0.10.0), Qdrant (>= 1.15), text-embeddings-inference, CoreML en Apple Neural Engine.
- Latencia: aproximadamente 17 ms por consulta en CoreML sobre Neural Engine en Mac. No se dispone de cifras de throughput para GPU en la información proporcionada.
- Nota de despliegue: usar pooling de último token y aplicar el prefijo `Instruct: ...\nQuery:` solo a las consultas; el pooling por defecto de FastEmbed para modelos personalizados es mean pooling, que produce vectores que recuperan mal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Notas |
|---|---|---|---|---|---|
| papr-embed-code-1-0.6b | 0.6B | 8192 | 1024 | Apache 2.0 | Especializado en code retrieval; CoIR-10 mean 77.19 (fp32) |
| Qwen/Qwen3-Embedding-0.6B | 0.6B | no disponible | no disponible | Apache 2.0 (modelo base) | Modelo base; mejor en recuperación de prosa, peor en código según la model card |
| papr-embed-schema-1 | no disponible | no disponible | no disponible | no disponible | Variante condicionada por esquema del mismo autor; no es un comparable directo |

La model card no proporciona una comparativa numérica frente a otros modelos de embeddings de código (por ejemplo, alternativas de la familia CodeBERT o modelos de recuperación de código de otros proveedores). Los datos comparativos disponibles se limitan al modelo base Qwen3-Embedding-0.6B.

## Limitaciones y advertencias

- No es una mejora generalista: en recuperación de texto no relacionado con código rinde igual o peor que Qwen/Qwen3-Embedding-0.6B, con una caída clara en TREC-COVID. Para cargas de trabajo mayoritariamente en prosa, se recomienda el modelo base.
- No acepta esquemas: para embeddings condicionados por esquema existe papr-embed-schema-1.
- En la build int8 de ONNX no se deben codificar cadenas vacías: un documento vacío fue el único caso donde int8 se desvió (coseno 0.948 respecto a la referencia).
- La build int8 requiere onnxruntime >= 1.23 (pesos MatMulNBits de 8 bits, block size 32).
- El pooling por defecto de FastEmbed para modelos personalizados es mean pooling, que devuelve vectores que parecen normales pero recuperan mal; hay que usar pooling de último token.
- Las consultas deben llevar el prefijo `Instruct: ...\nQuery:` y los documentos no; invertir esta convención degrada la recuperación.
- Se recomienda usar un índice separado por modelo y revisión.
- La diferencia de CoIR-10 mean entre PyTorch y ONNX fp32 (77.19 frente a 76.85) se debe a dos tareas sensibles a empates (CosQA y SyntheticText2SQL), no a una pérdida de precisión del export.
- La model card no detalla sesgos conocidos ni lista de idiomas soportados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- No se dispone de información sobre riesgo de alucinación en el sentido generativo, al ser un modelo de embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/papr-ai/papr-embed-code-1-0.6b
- Build CoreML: https://huggingface.co/papr-ai/papr-embed-code-1-0.6b-CoreML
- Demo (cinco búsquedas guardadas): https://huggingface.co/spaces/papr-ai/papr-code-context
- Repositorio Papr Code Context: https://github.com/Papr-ai/papr-code-context
- FastEmbed (Qdrant): https://github.com/qdrant/fastembed
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
