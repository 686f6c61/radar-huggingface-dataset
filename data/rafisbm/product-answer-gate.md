# rafisbm/product-answer-gate

## Resumen

Product answer gate es un modelo de clasificación de texto desarrollado por el usuario rafisbm y publicado en Hugging Face. Su función es evaluar si un fragmento de texto extraído de la página de un producto (una reseña, una línea de la descripción o una respuesta previa) responde de forma completa, parcial o irrelevante a una pregunta formulada por un comprador. Está pensado para asistentes de compra que necesitan decidir si responden con evidencia sólida o permanecen en silencio.

El modelo se construye mediante fine-tuning de cross-encoder/mmarco-mMiniLMv2-L12-H384-v1, un cross-encoder multilingüe de la familia MiniLM, y cuenta con 40.841.091 parámetros totales. Soporta 13 idiomas sin necesidad de traducir la pregunta, incluyendo español, inglés, alemán, francés, italiano, portugués, polaco, árabe, hindi, tamil, chino, japonés y coreano. Su tamaño reducido (un archivo de 42 MB para CPU en cuantización de 8 bits) permite procesar diez fragmentos en aproximadamente 46 ms en un portátil, lo que lo hace adecuado para entornos de producción con recursos limitados.

La relevancia del modelo radica en su enfoque específico: no es un generador de texto, sino una "puerta" de selección de respuestas que combina clasificación de tres clases (irrelevant, partly_answers, fully_answers) con un umbral configurable. Incluye una versión ONNX optimizada para CPU que no requiere PyTorch, y una función auxiliar (`predict.py`) que convierte registros estructurados de producto en texto plano, reflejando el formato de entrenamiento. Su licencia Apache 2.0 facilita la integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (MiniLM-L12-H384, fine-tune de mmarco-mMiniLMv2-L12-H384-v1) |
| Parametros totales | 40.841.091 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 192 tokens (max_length recomendado en tokenización) |
| Tipos de cuantizacion | 8 bits (archivo ONNX); pesos completos en safetensors y ONNX |
| Idiomas soportados | Inglés, alemán, italiano, francés, español, portugués, polaco, árabe, hindi, tamil, chino, japonés, coreano (13 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la arquitectura MiniLM, concretamente un fine-tune de `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`. Esta arquitectura procesa conjuntamente la pregunta y el fragmento en una única secuencia, permitiendo que la atención capture interacciones complejas entre ambos. La salida es una clasificación en tres clases: `irrelevant`, `partly_answers` y `fully_answers`, con una función softmax para obtener probabilidades.

Los detalles del conjunto de entrenamiento no están completamente disponibles en la información proporcionada. Se sabe que el modelo fue entrenado con pares pregunta-fragmento extraídos de páginas de producto, que el conjunto de validación se utilizó para fijar un umbral de corte (`answer_cutoff`) que garantiza un 80% de respuestas correctas, y que el conjunto de test contiene 11.911 preguntas en doce idiomas (excluyendo inglés) con aproximadamente diez fragmentos por pregunta. Ningún producto del test aparece en entrenamiento ni validación. El modelo base es multilingüe y el fine-tuning preserva esa capacidad sin necesidad de traducir las preguntas.

## Capacidades

- Clasificación de fragmentos de producto en tres categorías: irrelevante, respuesta parcial y respuesta completa.
- Selección de la mejor respuesta entre múltiples fragmentos, con umbral configurable (`answer_cutoff`).
- Procesamiento multilingüe de preguntas sin traducir (13 idiomas, incluyendo español, árabe, hindi y tamil).
- Manejo de texto estructurado de producto: `predict.py` convierte registros como `"material": [{"value": "leather"}]` en texto plano según el formato de entrenamiento.
- Insensible a mayúsculas y minúsculas.
- Ejecución en CPU mediante ONNX (8 bits) sin dependencia de PyTorch.
- Integración con `transformers` (AutoModelForSequenceClassification) y con `text-embeddings-inference` (tags `text-embeddings-inference` y `endpoints_compatible`).
- No es un generador de texto: no produce respuestas, solo evalúa la idoneidad de fragmentos existentes.

## Casos de uso

- **Asistente de compra en tienda online**: el modelo evalúa los fragmentos recuperados por un buscador (reseñas, descripción, preguntas anteriores) y decide si hay evidencia suficiente para responder al usuario o si es mejor no responder. Su umbral configurable permite controlar el equilibrio entre cobertura y precisión.
- **Atención al cliente automatizada**: en un chat de soporte, tras recuperar posibles respuestas de la base de conocimiento o de reseñas de productos, el modelo filtra las que no responden completamente a la consulta, evitando respuestas incorrectas o incompletas.
- **Reranking en pipelines de búsqueda**: puede utilizarse como re-ranker sobre los resultados de un sistema de recuperación, priorizando fragmentos que realmente contestan la pregunta del usuario frente a los meramente relacionados.
- **Validación de contenido en fichas de producto**: antes de publicar una respuesta automática generada a partir de fragmentos, el modelo verifica que el fragmento seleccionado responde de forma completa a la pregunta planteada, reduciendo el riesgo de respuestas sin fundamento.
- **Procesamiento de preguntas frecuentes multilingües**: en una tienda con presencia en varios países, el modelo puede gestionar preguntas en cualquiera de los 13 idiomas soportados sin traducirlas, ahorrando latencia y coste de traducción.
- **Sistemas de control de calidad en catálogos**: el modelo puede auditar automáticamente si las respuestas predefinidas de una tienda cubren adecuadamente las preguntas frecuentes de los usuarios, señalando preguntas sin respuesta completa.
- **Integración en entornos con recursos limitados**: gracias a su tamaño (42 MB en ONNX de 8 bits) y su ejecución en CPU (10 fragmentos en ~46 ms), es adecuado para despliegues en dispositivos periféricos o servidores sin GPU.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a un test de 11.911 preguntas en doce idiomas (excluyendo inglés), con aproximadamente diez fragmentos por pregunta. El umbral de corte se fijó para obtener al menos un 80% de respuestas correctas en validación. La siguiente tabla compara el modelo con alternativas:

| Sistema | Preguntas respondidas | De estas, correctas | Podría responder al 80% correcto | AUC | Average precision |
|---|---:|---:|---:|---:|---:|
| **Este modelo** | 29.6% | 72.6% | 17.7% | 0.902 | 0.622 |
| **Este modelo, archivo 8-bit** | 30.3% | 72.0% | 17.2% | 0.902 | 0.621 |
| Árboles boosted sobre pregunta traducida | 9.8% | 76.4% | 6.7% | 0.844 | 0.504 |
| Regresión logística sobre pregunta traducida | 11.2% | 70.4% | 3.7% | 0.824 | 0.470 |
| bge-reranker-v2-m3 | 12.5% | 67.0% | 0.4% | 0.838 | 0.474 |
| bge-reranker-v2-m3 sobre pregunta traducida | 8.6% | 73.8% | 0.9% | 0.854 | 0.505 |
| gte-multilingual-reranker-base | 3.7% | 73.6% | 1.1% | 0.796 | 0.413 |
| Horizon multilingual-reranker-base | 7.0% | 65.1% | 0.0% | 0.805 | 0.422 |
| Horizon multilingual-reranker-small | ninguno | - | 0.0% | 0.783 | 0.389 |
| mMiniLMv2 (modelo base) | ninguno | - | 0.6% | 0.761 | 0.405 |
| Similitud multilingual-e5-small | 2.3% | 53.9% | 0.0% | 0.695 | 0.284 |
| Solapamiento de palabras con pregunta traducida | 3.2% | 61.6% | 0.3% | 0.726 | 0.337 |
| Aleatorio | ninguno | - | 0.0% | 0.502 | 0.148 |

En inglés, el modelo alcanza un 87.6% de respuestas correctas. El 59% de las preguntas del test tienen un fragmento que responde completamente.

## Requisitos de hardware

- **VRAM estimada**: el modelo tiene 40.8 millones de parámetros. En precisión completa (fp32) ocupa aproximadamente 163 MB de pesos; en 8 bits (ONNX) el archivo es de 42 MB. La inferencia en CPU es viable sin GPU.
- **GPU recomendadas**: no se requieren GPU para uso en producción; el modelo está optimizado para CPU. Si se usa GPU, cualquier tarjeta con al menos 2 GB de VRAM es suficiente (por ejemplo, GTX 1050, RTX 3050, etc.). No se especifican GPU de gama alta como A100 o H100 porque el modelo no las necesita.
- **Cabe en GPU de consumo**: sí, en cualquier GPU consumer con más de 2 GB de VRAM, e incluso en CPU.
- **Opciones de despliegue**: `transformers` (PyTorch), ONNX Runtime (CPU, sin PyTorch), `text-embeddings-inference` (según tags), y despliegue como endpoint compatible (`endpoints_compatible`).
- **Latencia y throughput**: en CPU, el modelo procesa diez fragmentos en aproximadamente 46 ms en un portátil (según la model card). No se proporcionan datos de throughput para GPU.

## Comparativa con modelos similares

La siguiente tabla compara el modelo con alternativas de la misma categoría (reranking/clasificación de respuestas multilingües):

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (AUC / AP en test) | Disponibilidad |
|---|---|---|---|---|---|
| **Product answer gate** | 40.8M | 192 tokens | Apache 2.0 | 0.902 / 0.622 | Hugging Face (rafisbm/product-answer-gate) |
| bge-reranker-v2-m3 | No disponible en la información | No disponible | No disponible | 0.838 / 0.474 | Hugging Face (BAAI/bge-reranker-v2-m3) |
| gte-multilingual-reranker-base | No disponible en la información | No disponible | No disponible | 0.796 / 0.413 | Hugging Face (Alibaba-NLP/gte-multilingual-reranker-base) |
| Horizon multilingual-reranker-base | No disponible en la información | No disponible | No disponible | 0.805 / 0.422 | Hugging Face (Horizon-Labs/multilingual-reranker-base) |
| mMiniLMv2 (modelo base) | No disponible en la información | No disponible | No disponible | 0.761 / 0.405 | Hugging Face (cross-encoder/mmarco-mMiniLMv2-L12-H384-v1) |

Los datos de parámetros, contexto y licencia de los modelos comparados no están disponibles en la información proporcionada. El rendimiento se ha extraído de la tabla de benchmarks de la model card de Product answer gate.

## Limitaciones y advertencias

- **Umbral de corte no es una garantía**: el umbral fijado para obtener un 80% de acierto en validación se tradujo en un 72.6% de acierto en test (intervalo de confianza del 95%: 71.1% a 74.0%) en los doce idiomas distintos del inglés, y un 87.6% en inglés. Se recomienda fijar un umbral propio con preguntas del negocio concreto.
- **No verifica la veracidad**: el modelo evalúa si un fragmento responde a la pregunta, pero no si el contenido del fragmento es cierto. Una reseña incorrecta puede responder completamente a una pregunta.
- **Sesgos**: no se han documentado sesgos específicos en la información disponible. Al estar entrenado con datos de productos, puede reflejar sesgos presentes en reseñas y descripciones de productos.
- **Riesgo de alucinación**: el modelo no genera texto, por lo que no alucina respuestas. Sin embargo, puede seleccionar un fragmento incorrecto como "respuesta completa" si el texto parece relevante pero es erróneo.
- **Limitaciones de contexto**: la longitud máxima de secuencia es de 192 tokens. Fragmentos más largos se truncan, lo que puede perder información relevante.
- **Idiomas**: aunque soporta 13 idiomas, el rendimiento en inglés es notablemente superior (87.6% frente a 72.6% en el resto). Los idiomas con menos datos de entrenamiento pueden tener peor rendimiento.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y distribución, con atribución y sin garantías. No hay restricciones adicionales conocidas.
- **Uso en producción**: el modelo está diseñado para clasificación de fragmentos, no para generación. No debe utilizarse como generador de respuestas. La integración con `predict.py` requiere descargar archivos específicos (`*.py`, `*.json`, `onnx/*`).

## Enlaces

- Hugging Face: https://huggingface.co/rafisbm/product-answer-gate
- Modelo base: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Paper de referencia (arXiv:2305.09249): no se proporciona URL directa, pero el identificador arXiv es 2305.09249.
- Repositorio de `predict.py`: incluido en el repositorio de Hugging Face del modelo.
- No se han proporcionado otros enlaces (blogs, demos, repositorios adicionales) en la información disponible.
