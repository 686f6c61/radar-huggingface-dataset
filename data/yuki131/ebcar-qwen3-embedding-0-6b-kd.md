# Yuki131/EBCAR-Qwen3-Embedding-0.6B-KD

## Resumen

EBCAR-Qwen3-Embedding-0.6B-KD es un checkpoint de reranking desarrollado por Yuki131, construido sobre el encoder Qwen3-Embedding-0.6B de Alibaba. Implementa la arquitectura EBCAR (Embedding-Based Context-Aware Reranker), propuesta por investigadores de RBC Borealis y presentada en ICLR 2026, que aborda el reordenamiento de pasajes recuperados en pipelines de búsqueda y RAG puntuando conjuntamente la consulta y el conjunto de candidatos en lugar de evaluar cada par de forma aislada.

Este checkpoint concreto corresponde a la etapa 2 del entrenamiento (destilación de conocimiento con señales suaves afinadas), partiendo del checkpoint final de la etapa 1 (ajuste fino supervisado). Durante esta fase el encoder Qwen3-Embedding-0.6B permanece congelado y solo se entrena la cabeza de reranking, usando los datos de KaLM-Embedding con etiquetas duras y puntuaciones de relevancia del profesor. El resultado es un modelo de 206,8 millones de parámetros y 0,8 GB en safetensors.

Su relevancia radica en que ofrece una implementación práctica y abierta de un reranker context-aware con licencia no comercial, útil para experimentación académica en recuperación de información y para evaluar el paradigma EBCAR frente a rerankers cross-encoder convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EBCAR (Embedding-Based Context-Aware Reranker) sobre encoder Qwen3-Embedding-0.6B con atención híbrida |
| Parametros totales | 206.794.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (acepta hasta 100 pasajes por consulta según la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura EBCAR, que combina un encoder de embeddings con un mecanismo de atención híbrida (código procedente de RBC Borealis) para puntuar conjuntamente una consulta y hasta 100 pasajes candidatos. A diferencia de un cross-encoder clásico que evalúa pares (consulta, pasaje) de forma independiente, EBCAR procesa el conjunto completo de pasajes en una sola pasada, lo que permite capturar interacciones entre candidatos y mejorar la calibración de las puntuaciones. El encoder subyacente es Qwen3-Embedding-0.6B, que permanece congelado durante todo el entrenamiento.

El entrenamiento se realizó en dos etapas. La etapa 1 consistió en ajuste fino supervisado sobre conjuntos de datos de alta calidad. La etapa 2, que corresponde a este checkpoint, aplicó destilación de conocimiento con señales suaves afinadas, usando los datos de entrenamiento de reranking de KaLM-Embedding con etiquetas duras y puntuaciones de relevancia del profesor. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de la fuente KaLM.

## Capacidades

- Reranking de pasajes: reordena hasta 100 pasajes por consulta, devolviendo índices originales y puntuaciones en orden descendente.
- Puntuación conjunta context-aware: evalúa todos los candidatos de una consulta simultáneamente, capturando interacciones entre pasajes.
- Instrucciones de tarea: acepta un parámetro `instruction` para guiar el tipo de relevancia (por ejemplo, recuperación de documentos que respondan a la consulta).
- Integración en pipelines de recuperación: pensado para la segunda fase de un sistema retrieve-then-rerank.
- Soporte de instrucciones en inglés en el ejemplo de uso; capacidades multilingües no confirmadas en la información disponible.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo exclusivamente de ranking.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un modelo bi-encoder, EBCAR reordena los 50-100 candidatos recuperados usando su puntuación conjunta, mejorando la precisión del contexto entregado al LLM generador.
- Búsqueda documental empresarial: dado que puntúa conjuntamente los pasajes, puede desambiguar consultas donde varios documentos son individualmente relevantes pero solo uno responde realmente a la pregunta.
- Evaluación académica de arquitecturas de reranking: sirve como referencia reproducible del paradigma EBCAR para comparar con cross-encoders tradicionales en experimentos de recuperación de información.
- Filtrado de candidatos en sistemas de pregunta-respuesta: el parámetro `instruction` permite adaptar el criterio de relevancia a tareas de QA extractiva sobre un corpus previamente recuperado.
- Prototipado de motores de búsqueda semántica: su tamaño contenido (0,8 GB) permite desplegarlo en entornos de desarrollo con recursos limitados para validar la mejora del reranking antes de invertir en modelos mayores.
- Investigación en destilación de conocimiento: al ser un checkpoint de la etapa 2 con señales suaves, es útil para estudiar el efecto de la destilación con puntuaciones de profesor en tareas de ranking.
- Deduplicación y ordenación de resultados en recomendadores de contenido: el ranking conjunto permite priorizar elementos diversos y relevantes dentro de un lote de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,8 GB en safetensors; en FP16 requiere aproximadamente 0,5 GB solo para pesos, más overhead de activaciones y del encoder congelado Qwen3-Embedding-0.6B (que debe cargarse aparte). Estimación práctica: 2-4 GB en FP16, 1-2 GB en cuantización de 8 bits (no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. El modelo es pequeño y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas con 4 GB o más.
- Opciones de despliegue: el repositorio incluye un script `reranker.py` con la clase `EBCARReranker` y un `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de ranking y no de generación.
- Latencia y throughput: no disponibles en la información proporcionada. La puntuación conjunta de hasta 100 pasajes por consulta implica un coste mayor que un cross-encoder por pares, pero se desconoce la magnitud exacta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBCAR-Qwen3-Embedding-0.6B-KD | 206,8 M | no disponible (100 pasajes/consulta) | Reranking context-aware | cc-by-nc-sa-3.0 | Hugging Face |
| Qwen3-Embedding-0.6B (encoder base) | ~600 M | no disponible en la información | Embeddings / recuperación | no disponible en la información | Hugging Face |
| Rerankers cross-encoder convencionales (p. ej. BGE-reranker) | variable | par consulta-pasaje | Reranking por pares | variable | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible. La diferencia conceptual clave frente a cross-encoders convencionales es la puntuación conjunta del conjunto de candidatos, que EBCAR introduce y que los rerankers por pares no capturan.

## Limitaciones y advertencias

- Licencia cc-by-nc-sa-3.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; además, el código de atención híbrida procedente de RBC Borealis está bajo CC BY-NC-SA 4.0, lo que refuerza la restricción no comercial.
- El encoder Qwen3-Embedding-0.6B debe descargarse por separado y no está incluido en el repositorio; su licencia es independiente y debe verificarse.
- Solo se documenta uso en inglés en el ejemplo; el soporte multilingüe no está confirmado.
- Es un modelo de ranking, no de generación: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de calibración deficiente en las puntuaciones de relevancia fuera de la distribución de entrenamiento.
- Sin datos publicados de benchmarks, no es posible verificar su calidad frente a alternativas; se recomienda evaluar en el dominio objetivo antes de producción.
- El límite de 100 pasajes por consulta restringe su uso en escenarios con pools de candidatos mayores.
- Sesgos conocidos: no documentados en la información disponible; al derivar de datos de KaLM-Embedding, podría heredar sesgos de ese corpus.

## Enlaces

- Hugging Face: https://huggingface.co/Yuki131/EBCAR-Qwen3-Embedding-0.6B-KD
- Encoder base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/KaLM-Embedding/KaLM-reranker-training-data
- Paper Lychee-Reranker (arXiv): https://arxiv.org/pdf/2606.22807
- Paper EBCAR (OpenReview, ICLR 2026): https://openreview.net/forum?id=OBMcxeSK5U
- Código fuente EBCAR (BorealisAI): https://github.com/BorealisAI/EBCAR/tree/0beec711900f42dee1b72d2a9367ac640ff3fa8c
