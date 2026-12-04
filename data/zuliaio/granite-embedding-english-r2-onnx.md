# zuliaio/granite-embedding-english-r2-onnx

## Resumen

Granite Embedding English R2 en formato ONNX es una exportación del modelo de embeddings `ibm-granite/granite-embedding-english-r2` de IBM, realizada por el usuario zuliaio para su uso con ONNX Runtime. El modelo original es un encoder ModernBERT de 149 millones de parámetros que genera embeddings de 768 dimensiones a partir de secuencias de hasta 8.192 tokens, aplicando pooling por el token CLS. IBM no publica un grafo ONNX de este modelo, por lo que esta exportación cubre ese hueco para clientes que trabajan con ONNX Runtime, especialmente desde Java a través del proyecto Zulia.

La exportación mantiene los pesos de IBM sin cambios más allá del tipo numérico: los pesos originales en bfloat16 se convierten a float32 para el grafo. Se ofrecen dos variantes: `model.onnx` en float32 para CPU o GPU, y `model_fp16.onnx` con la ruta oculta en float16 para GPU CUDA, aproximadamente el doble de rápida. El grafo devuelve únicamente el primer token con forma `(batch, 1, 768)`, de modo que el pooling y la normalización L2 deben aplicarse en el cliente.

Es relevante para desarrolladores que necesitan un modelo de embeddings inglés de contexto largo (8.192 tokens) desplegable sin PyTorch, con paridad numérica verificada frente a sentence-transformers y con licencia Apache 2.0. El repo ocupa 0,9 GB e incluye los scripts de exportación y conversión reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | float32 (`model.onnx`), float16 en ruta oculta (`model_fp16.onnx`) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model_fp16.onnx`) + tokenizer.json |
| Dimension de embedding | 768 |
| Pooling | CLS (primer token), L2 normalizado en cliente |
| Prefijos query/passage | ninguno |
| Opset | 17, atencion eager |
| Entradas | `input_ids` int64, `attention_mask` int64 |
| Salida | `last_hidden_state` float32, forma `(batch, 1, 768)` |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT de 149 millones de parámetros que produce embeddings de 768 dimensiones. ModernBERT incorpora mejoras sobre el transformer clásico como atención con ventana deslizante y mayor eficiencia en secuencias largas, lo que permite procesar hasta 8.192 tokens. El pooling se realiza por el token CLS, sin prefijos de consulta o pasaje, lo que simplifica su integración en pipelines de recuperación simétrica.

Esta ficha corresponde a la exportación ONNX, no al entrenamiento. Los detalles de datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o ajuste contrastivo deben consultarse en la model card original de IBM. La exportación se realizó con PyTorch 2.6.0, Transformers 4.49.0 y onnx 1.23.2, con atención eager en opset 17. La variante float16 no es una conversión directa: se convirtió el grafo sin fusionar y solo la ruta oculta por debajo del embedding de tokens, manteniendo en float32 la aritmética de posición, máscara y formas, y fijando las constantes de máscara a -6e4 para evitar NaN en float16.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información en inglés.
- Codificación de secuencias largas de hasta 8.192 tokens, útil para documentos completos o fragmentos extensos.
- Embeddings de 768 dimensiones normalizables por L2 para similitud coseno.
- Compatible con ONNX Runtime en CPU y GPU (CUDA).
- Integración con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Uso desde Java mediante el módulo `zulia-ai` de Zulia (`KnownEmbeddingModel.GRANITE_EMBEDDING_ENGLISH_R2`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de extracción de características, no generativo.
- Solo inglés; no hay capacidades multilingües.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y artículos en inglés y recuperar fragmentos por similitud coseno de embeddings de 768 dimensiones, aprovechando el contexto de 8.192 tokens para indexar secciones enteras sin trocear en exceso.
- Motor de búsqueda embebido en aplicaciones Java: el proyecto Zulia carga este repo directamente con ONNX Runtime desde Java, lo que permite añadir búsqueda vectorial a aplicaciones JVM sin dependencias de PyTorch.
- Recuperación aumentada (RAG) sobre corpus biomédicos o científicos: la model card cita pruebas con 2.000 abstracts biomédicos; el contexto largo captura métodos y resultados en un solo embedding.
- Deduplicación y clustering de documentos: calcular embeddings de artículos o tickets y agrupar por similitud para detectar duplicados o temas recurrentes en pipelines batch.
- Clasificación de textos por similitud a prototipos: usar los embeddings como características para clasificadores ligeros (kNN, regresión logística) en tareas de moderación o etiquetado.
- Servicio de embeddings de baja latencia en GPU: desplegar `model_fp16.onnx` en CUDA alcanza unas 208 documentos por segundo en una RTX A6000 según la model card, adecuado para indexación masiva.
- Filtrado de candidatos en sistemas de recomendación basados en contenido: comparar la similitud entre descripciones de productos y perfiles de usuario en inglés.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, MTEB, etc.) para el modelo original; deben consultarse en la model card de IBM. Sí se documentan métricas de paridad y velocidad de la exportación:

| Prueba | Diferencia absoluta maxima | Coseno minimo |
|---|---|---|
| `model.onnx`, CPU, batch 1 y 16 | 1,4e-6 | 0,9999998 |
| `model.onnx`, CUDA sin TF32 (50 textos) | 6,3e-7 | 0,9999998 |
| `model.onnx`, CUDA con TF32 por defecto | 3,7e-4 | 0,9999998 |
| `model_fp16.onnx`, CUDA | 2,2e-3 (media 5,6e-4) | 0,9999963 |

| Configuracion (RTX A6000, 2.000 abstracts, batch 64) | Documentos por segundo |
|---|---|
| `model.onnx`, TF32 desactivado | 88 |
| `model.onnx`, TF32 por defecto | ~120 |
| `model_fp16.onnx` | 208 |

La paridad se verificó sobre 2.932 textos en inglés, de 3 tokens hasta truncado a 8.192 (794 superaban los 512 tokens), frente a sentence-transformers con el modelo original en float32 en CPU.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 149M parámetros; en float32 ocupa aproximadamente 0,6 GB de pesos, más activaciones; en float16, unos 0,3 GB. Con contexto completo de 8.192 tokens las activaciones elevan el consumo, pero sigue siendo ligero.
- GPU recomendadas: cualquier GPU CUDA con al menos 2-4 GB libres; la model card usa una RTX A6000 para las pruebas de velocidad. A100 y H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, especialmente con `model_fp16.onnx`.
- Despliegue: ONNX Runtime (CPU o CUDA), Text Embeddings Inference, DJL desde Java, o cualquier cliente ONNX Runtime. No se proporciona GGUF ni soporte nativo para llama.cpp u Ollama.
- Latencia y throughput: ~88 docs/s en CPU-GPU con TF32 desactivado, ~120 con TF32 y 208 con float16 en RTX A6000, con batches de 64 ordenados por longitud. En CPU pura el rendimiento será notablemente menor; usar `model.onnx`.
- Advertencia: `model_fp16.onnx` solo debe usarse en CUDA; en CPU usar `model.onnx`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato |
|---|---|---|---|---|---|
| Granite Embedding English R2 (esta exportacion) | 149M | 8.192 | 768 | Apache 2.0 | ONNX |
| ibm-granite/granite-embedding-english-r2 (original) | 149M | 8.192 | 768 | Apache 2.0 | safetensors (PyTorch) |
| BGE-base-en-v1.5 | 109M | 512 | 768 | MIT | safetensors, GGUF, ONNX |
| E5-base-v2 | 109M | 512 | 768 | MIT | safetensors, ONNX |

La ventaja principal frente a BGE-base y E5-base es el contexto de 8.192 tokens frente a 512, lo que evita trocear documentos largos. La desventaja es que solo cubre inglés y que esta exportación concreta no ofrece variantes GGUF ni cuantizaciones de 8 o 4 bits. No se dispone de resultados MTEB comparativos en la información proporcionada para establecer diferencias de calidad.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, a diferencia de variantes multilingües.
- Es un modelo de embeddings, no generativo: no responde preguntas ni genera texto; solo produce vectores.
- El pooling y la normalización L2 no están en el grafo: el cliente debe tomar `output[:, 0, :]` y dividir por su norma L2; olvidarlo altera la similitud coseno.
- `model_fp16.onnx` solo es válido en CUDA; en CPU produce resultados incorrectos o fallos.
- Con TF32 activado por defecto en CUDA, la diferencia frente a float32 sube a 3,7e-4; para paridad exacta, desactivar TF32 con `use_tf32=0` o `NVIDIA_TF32_OVERRIDE=0`.
- Riesgo de alucinación no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios muy alejados del entrenamiento; validar con datos propios.
- Sesgos: no documentados en esta exportación; dependen del corpus de entrenamiento de IBM y deben evaluarse en la model card original.
- Licencia Apache 2.0 permite uso comercial, pero se debe atribuir a IBM como creador de los pesos y al exportador por la conversión.
- Repo pequeño (24 descargas, 0 likes) y reciente: menor validación comunitaria que el modelo original; conviene verificar paridad en el propio dominio.
- No hay cuantizaciones de 4 u 8 bits publicadas; para reducir memoria habría que generarlas.

## Enlaces

- Repositorio ONNX: https://huggingface.co/zuliaio/granite-embedding-english-r2-onnx
- Modelo original de IBM: https://huggingface.co/ibm-granite/granite-embedding-english-r2
- Proyecto Zulia: https://github.com/zuliaio/zuliasearch
- Paper citado (arXiv:2508.21085): https://arxiv.org/abs/2508.21085
