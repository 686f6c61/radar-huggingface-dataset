# simplysm26/KURE-Reranker-nano-onnx-q8

## Resumen

KURE-Reranker-nano-onnx-q8 es una exportación a ONNX con cuantización dinámica de 8 bits del modelo nlpai-lab/KURE-Reranker-nano, un cross-encoder para reordenamiento (reranking) de documentos desarrollado por el NLP&AI Lab de la Universidad de Corea (Korea University). El modelo original se construye sobre skt/A.X-Encoder-base, un encoder de arquitectura ModernBERT de SK Telecom, y está especializado en puntuar pares consulta-documento para tareas de recuperación de información.

Este artefacto concreto no introduce cambios en los pesos: únicamente convierte el modelo original a formato ONNX (opset 17) y aplica cuantización dinámica de pesos uint8 por canal mediante onnxruntime. El resultado es un fichero de aproximadamente 0,2 GB que puede ejecutarse sin PyTorch, lo que simplifica el despliegue en entornos de producción ligeros y en runtimes de inferencia nativos.

Es relevante para equipos que necesitan integrar un reranker bilingüe coreano-inglés en pipelines de búsqueda sin dependencias de frameworks de deep learning pesados, manteniendo una correlación de rangos alta (Spearman mediano 0,980) respecto al modelo original en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (skt/A.X-Encoder-base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | uint8 dinamica por canal (pesos) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), fichero kure-reranker-nano-q8.onnx |

## Arquitectura y entrenamiento

El modelo subyacente es un cross-encoder de tipo ModernBERT, la arquitectura de encoder transformer modernizada que incorpora attention con RoPE, activaciones GeGLU y normalización previa. Recibe como entrada un par consulta-documento concatenado con el formato `<s> consulta </s> documento </s>` y produce un único logit por par, que tras aplicar sigmoid se interpreta como puntuación de relevancia en el rango 0-1.

Este repositorio no aporta información sobre el proceso de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO). La model card solo documenta el proceso de exportación: exportación a ONNX fp32 con optimum 1.27.0 y posterior cuantización dinámica con onnxruntime 1.22.1. No se detallan innovaciones técnicas adicionales más allá de la propia cuantización.

## Capacidades

- Puntuación de relevancia consulta-documento mediante cross-encoder (salida logit con sigmoid en 0-1).
- Reordenamiento de resultados de búsqueda en pipelines de recuperación (retrieval + rerank).
- Procesamiento bilingüe coreano-inglés.
- Ejecución sin PyTorch mediante ONNX Runtime.
- Entrada con truncado del documento cuando se excede la longitud máxima.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo de clasificación de pares, no generativo.
- No dispone de modo thinking ni capacidades multimodales.

## Casos de uso

- Reordenamiento en motores de búsqueda documental: tras una primera fase de recuperación por embeddings o BM25, el cross-encoder puntúa cada par consulta-documento y permite reordenar los candidatos por relevancia antes de presentarlos al usuario.
- Búsqueda en bases de conocimiento coreanas: adecuado para organizaciones con corpus en coreano que necesitan reranking de calidad sin depender de modelos multilingües genéricos.
- Sistemas RAG (generación aumentada por recuperación): el modelo actúa como etapa de rerank entre el retriever y el LLM generador, mejorando la precisión del contexto inyectado.
- Despliegue en entornos sin GPU o con recursos limitados: al ser ONNX cuantizado a 8 bits, puede ejecutarse en CPU con onnxruntime, lo que facilita su integración en servicios serverless o contenedores ligeros.
- Filtrado de resultados en atención al cliente: puntuación de artículos de ayuda o FAQ frente a la consulta del usuario para seleccionar la respuesta más relevante antes de derivar a un agente o a un modelo generativo.
- Evaluación offline de sistemas de recuperación: uso del reranker como juez de relevancia para medir la calidad de un índice de búsqueda sobre pares consulta-documento anotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. La model card únicamente reporta una comparación de fidelidad frente al modelo original en fp32: sobre 26 consultas × 30 documentos, la correlación de Spearman por consulta tiene mediana 0,980, mínimo 0,909 y una diferencia máxima de puntuación de 0,135.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el fichero ONNX ocupa aproximadamente 0,2 GB, por lo que la inferencia en CPU es viable.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria libre; el modelo es lo bastante pequeño para ejecutarse en GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con suficiente memoria para el tamaño del fichero y los buffers de activación.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS), integrable en servicios propios; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un cross-encoder).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| KURE-Reranker-nano-onnx-q8 | Cross-encoder ModernBERT (ONNX q8) | ko, en | no disponible | Apache-2.0 | ONNX |
| nlpai-lab/KURE-Reranker-nano (original) | Cross-encoder ModernBERT (fp32) | ko, en | no disponible | Apache-2.0 | safetensors |
| skt/A.X-Encoder-base | Encoder ModernBERT | ko, en | no disponible | Apache-2.0 | safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano e inglés; el rendimiento en otros idiomas no está garantizado.
- Al ser un cross-encoder, no genera texto ni razona: únicamente puntúa pares consulta-documento.
- La cuantización a 8 bits introduce una degradación mínima pero no nula respecto al fp32 (Spearman mínimo 0,909 en la evaluación reportada).
- Incompatibilidad conocida en `@huggingface/tokenizers` (JS) 0.2.0: el post-procesador referencia `</s>` (id 1) pero el vocabulario lo mapea a `<\s>`, por lo que en JS es necesario tokenizar consulta y documento por separado y concatenar manualmente `[0] consulta [1] documento [1]`.
- El repositorio original no incluía fichero LICENSE; el autor ha añadido el texto de Apache-2.0 y el de la licencia del modelo base, pero conviene verificar la procedencia antes de uso comercial.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de puntuaciones poco fiables en dominios muy alejados de los datos de entrenamiento del modelo original.
- No se documenta la longitud máxima de contexto, lo que dificulta dimensionar el truncado en producción.

## Enlaces

- [Hugging Face: simplysm26/KURE-Reranker-nano-onnx-q8](https://huggingface.co/simplysm26/KURE-Reranker-nano-onnx-q8)
- [Modelo original: nlpai-lab/KURE-Reranker-nano](https://huggingface.co/nlpai-lab/KURE-Reranker-nano)
- [Modelo base: skt/A.X-Encoder-base](https://huggingface.co/skt/A.X-Encoder-base)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt)
- [skt/A.X-3.1 (referencia de licencia del modelo base)](https://huggingface.co/skt/A.X-3.1)
