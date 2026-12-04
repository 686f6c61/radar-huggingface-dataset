# ryusuke8318/JRAG-PathRR-pr4s25

## Resumen

JRAG-PathRR-pr4s25 es un modelo de reranking (reordenación de candidatos) en japonés, desarrollado por el usuario ryusuke8318, especializado en la segunda etapa de recuperación en pipelines RAG (Retrieval-Augmented Generation) sobre la Wikipedia en japonés. El modelo parte de la arquitectura ModernBERT y se construye como una media lineal de pesos entre el reranker `cl-nagoya/ruri-v3-reranker-310m` (peso 0,75) y un modelo auxiliar denominado "pr4" (peso 0,25), entrenado con BCE sobre candidatos generados por un sistema de búsqueda en dos etapas.

El modelo resuelve un problema concreto: puntuar y reordenar los candidatos recuperados en la segunda fase de una búsqueda multi-etapa, donde las consultas se construyen concatenando el nombre de un artículo con una pregunta, replicando el esquema del concurso "LLM講座2 2026" en el que un LLM (Qwen3.5-0.8B) debe responder preguntas consultando la Wikipedia japonesa. Su relevancia radica en que es un componente de infraestructura RAG altamente especializado, con licencia Apache-2.0 y un tamaño contenido (315 millones de parámetros) que lo hacen desplegable en hardware modesto.

Con 315.203.329 parámetros reales (según safetensors) y un repositorio de 1,3 GB, el modelo está orientado exclusivamente al idioma japonés y a la tarea de reranking. No es un modelo generativo: no produce texto libre, sino puntuaciones de relevancia entre consulta y documento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, base: ruri-v3-reranker-310m) |
| Parámetros totales | 315.203.329 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura ModernBERT, heredada del reranker `cl-nagoya/ruri-v3-reranker-310m`, que actúa como columna vertebral del sistema. Los pesos finales se obtienen mediante una media lineal: 0,75 del modelo base ruri-v3-reranker-310m más 0,25 de un modelo auxiliar ("pr4") entrenado específicamente para la segunda etapa de recuperación. Este "pr4" se entrenó con pérdida BCE (Binary Cross-Entropy) sobre candidatos generados al ejecutar consultas sintéticas de dos etapas a través de la misma configuración de búsqueda usada en producción.

Los datos de entrenamiento provienen de JSQuAD (JGLUE), JaQuAD, JEMHopQA, `cl-nagoya/auto-wiki-qa` y el conjunto de chunks de Wikipedia japonesa distribuido en el concurso, todos con licencias CC BY-SA (3.0 y 4.0). Las consultas de dos etapas se sintetizaron mediante reglas y plantillas que concatenan el nombre del artículo con la pregunta, sin generación por LLM ni corrección manual. Los ejemplos positivos y negativos se etiquetaron por reglas a partir de los candidatos realmente puntuados por el sistema de búsqueda. El autor declara explícitamente que el conjunto de evaluación propio y el fichero de preguntas del concurso no se incluyeron en el entrenamiento.

## Capacidades

- Reranking de pares consulta-documento en japonés: asigna una puntuación de relevancia a cada candidato recuperado.
- Segunda etapa de recuperación en pipelines RAG multi-etapa sobre Wikipedia japonesa.
- Manejo de consultas compuestas (nombre de artículo concatenado con pregunta) mediante el esquema de dos etapas.
- Discriminación entre candidatos positivos y negativos en contextos de búsqueda realistas.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.
- Especialización monolingüe: únicamente japonés.

## Casos de uso

- Reranking en pipelines RAG sobre Wikipedia japonesa: tras una primera fase de recuperación por similitud vectorial, el modelo reordena los candidatos para que el LLM generador reciba los fragmentos más relevantes, mejorando la calidad de las respuestas.
- Sistemas de pregunta-respuesta documental en japonés: se integra como componente de puntuación entre el retriever y el generador en arquitecturas tipo "retrieve-then-rerank-then-generate".
- Búsqueda empresarial interna en corpus japoneses: reordena resultados de motores de búsqueda léxicos o vectoriales para priorizar los documentos que responden a la consulta del usuario.
- Evaluación y filtrado de candidatos en concursos o benchmarks de RAG: el modelo fue diseñado para la fase de puntuación del concurso LLM講座2 2026, por lo que encaja en pipelines de evaluación automática.
- Asistencia a la documentación técnica en japonés: dado un corpus de manuales o wikis internas, el reranker selecciona los pasajes pertinentes antes de que un LLM pequeño (por ejemplo, Qwen3.5-0.8B) redacte la respuesta.
- Componente de bajo coste en despliegues con recursos limitados: con 315 millones de parámetros y licencia Apache-2.0, puede ejecutarse en CPU o GPU de consumo como etapa intermedia de un sistema RAG sin requerir infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 315 millones de parámetros en fp32 el modelo ocupa aproximadamente 1,3 GB, y en fp16 alrededor de 0,65 GB (estimación a partir del recuento de parámetros, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM en fp16.
- Opciones de despliegue: no disponible en la model card; al ser un encoder ModernBERT en safetensors, es compatible con frameworks de inferencia de Hugging Face Transformers y potencialmente con Text Embeddings Inference (TEI) u ONNX Runtime, aunque no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JRAG-PathRR-pr4s25 | 315 M | no disponible | ja | Apache-2.0 | Hugging Face |
| cl-nagoya/ruri-v3-reranker-310m | ~310 M | no disponible | ja | Apache-2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | ~568 M | no disponible | multilingüe | Apache-2.0 | Hugging Face |

La comparativa se limita a modelos de reranking de tamaño similar; no se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada. El modelo aquí descrito es una variante afinada del propio ruri-v3-reranker-310m, por lo que su comportamiento es próximo al de este último, con el ajuste específico para la segunda etapa de recuperación del pipeline del concurso.

## Limitaciones y advertencias

- Modelo monolingüe: solo procesa japonés; su uso con otros idiomas no está soportado.
- No es un modelo generativo: no puede responder preguntas ni producir texto, solo puntuar pares consulta-documento.
- Riesgo de sobreajuste al dominio: entrenado con datos y esquema de búsqueda específicos del concurso LLM講座2 2026, su rendimiento fuera de ese pipeline puede degradarse.
- Sesgos potenciales heredados de los corpus de entrenamiento (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa y Wikipedia japonesa), no documentados por el autor.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí puede asignar puntuaciones erróneas a candidatos ambiguos.
- Longitud de contexto no especificada: se desconoce el límite máximo de tokens de entrada, lo que dificulta planificar su uso con documentos largos.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias CC BY-SA 3.0/4.0, lo que puede imponer obligaciones de atribución o compartición derivadas del corpus.
- Modelo con muy baja adopción (22 descargas, 0 likes) y sin documentación de benchmarks: no hay evidencia pública de su calidad fuera del contexto del concurso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr4s25
- Modelo base ruri-v3-reranker-310m: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
