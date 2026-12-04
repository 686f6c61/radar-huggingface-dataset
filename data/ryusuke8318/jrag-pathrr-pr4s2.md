# ryusuke8318/JRAG-PathRR-pr4s2

## Resumen

JRAG-PathRR-pr4s2 es un modelo de reranking (reordenación de resultados de búsqueda) especializado en japonés, desarrollado por el usuario ryusuke8318. Se trata de un fine-tuning de cl-nagoya/ruri-v3-reranker-310m, un encoder ModernBERT de 310 millones de parámetros, obtenido mediante un promedio lineal de pesos en float32: 0,8 partes del modelo base original y 0,2 partes de una variante propia denominada JRAG-PathRR-pr4. El resultado es un modelo de 315.203.329 parámetros alojado en safetensors.

El modelo se creó en el contexto de la asignatura "LLM講座2 2026", cuyo proyecto final consistía en construir un sistema RAG que recuperase artículos de Wikipedia en japonés y los usase para que Qwen3.5-0.8B generase respuestas. La función del modelo es la segunda etapa de un pipeline de recuperación en dos fases: dado un par consulta-documento, asigna una puntuación de relevancia que permite reordenar los candidatos recuperados por un retriever previo, incluyendo consultas de segundo nivel construidas concatenando el nombre del artículo.

Su relevancia radica en que es un ejemplo de reranker ligero (315 M de parámetros, 1,3 GB en el repositorio) para japonés, con licencia Apache-2.0, pensado para integrarse en pipelines RAG de bajo coste. La información publicada es escasa: no hay resultados de benchmarks ni detalles sobre longitud de contexto o cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, base cl-nagoya/ruri-v3-reranker-310m) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del reranker base ruri-v3-reranker-310m: un encoder transformer con atención bidireccional y 310 M de parámetros, orientado a la puntuación de pares consulta-documento. La variante publicada se construye por promedio lineal de pesos en float32 (0,8 × base + 0,2 × JRAG-PathRR-pr4), una técnica de model merging que combina el conocimiento del reranker original con el ajuste específico del dominio de la competición.

Los datos de entrenamiento de la variante JRAG-PathRR-pr4 proceden de JSQuAD (JGLUE), JaQuAD, JEMHopQA, cl-nagoya/auto-wiki-qa y el conjunto de chunks distribuido en el curso (Wikipedia en japonés), todos con licencias CC BY-SA. Las preguntas se transformaron a formato de entrenamiento y se combinaron con los documentos recuperados; para la segunda etapa se sintetizaron consultas de dos niveles concatenando el nombre del artículo mediante reglas y plantillas, sin generación por LLM ni corrección humana, y los candidatos se etiquetaron como positivos o negativos según el resultado real de la recuperación. El archivo de preguntas de la competición no se usó en el entrenamiento. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Puntuación de relevancia consulta-documento para reranking en japonés.
- Reordenación de candidatos recuperados por un retriever de primera fase en pipelines RAG.
- Manejo de consultas de segundo nivel (concatenación del nombre de artículo con la pregunta original) gracias al entrenamiento específico con ese formato.
- Especialización en dominio Wikipedia en japonés (artículos, chunks y pares pregunta-respuesta derivados de JSQuAD, JaQuAD y JEMHopQA).
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia.
- No se documenta soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- Reranking en un pipeline RAG sobre Wikipedia en japonés: tras recuperar con un retriever denso o BM25 un conjunto de chunks, el modelo puntúa cada par consulta-chunk y reordena los resultados antes de pasarlos al LLM generador, mejorando la precisión del contexto entregado.
- Búsqueda en dos fases con consultas compuestas: para preguntas que requieren localizar primero el artículo y luego el pasaje, el modelo puede puntuar consultas de segundo nivel construidas con el nombre del artículo, un formato para el que fue entrenado explícitamente.
- Sistemas de pregunta-respuesta extractiva en japonés: como filtro previo a un modelo de QA, descartando pasajes poco relevantes y reduciendo el coste de inferencia del generador.
- Asistencia documental interna en japonés: reordenación de fragmentos de manuales o bases de conocimiento para alimentar asistentes conversacionales con contexto más preciso.
- Evaluación y depuración de retrievers: uso del reranker como juez de relevancia para medir la calidad de la primera fase de recuperación en experimentos de investigación.
- Prototipado académico de bajo coste: con 315 M de parámetros y 1,3 GB de pesos, es viable en entornos con recursos limitados para experimentos de recuperación de información en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en float32, aproximadamente 1,3 GB de pesos más overhead de activaciones; en float16, alrededor de 0,7 GB. Cifras orientativas calculadas a partir del número de parámetros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en precisión reducida; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU consumer: sí, con amplio margen, dado su tamaño de 315 M de parámetros.
- Opciones de despliegue: al ser un encoder ModernBERT, es compatible con librerías de sentence-transformers/transformers para reranking; el soporte en vLLM, llama.cpp u Ollama no está documentado para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| JRAG-PathRR-pr4s2 | 315 M | no disponible | Apache-2.0 | Reranker japonés, fine-tuning por model merging |
| cl-nagoya/ruri-v3-reranker-310m | 310 M | no disponible | Apache-2.0 | Modelo base original; reranker japonés de referencia |
| cl-nagoya/ruri-v3-310m | 310 M | no disponible | Apache-2.0 | Variante de embedding (retriever), no reranker |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japonés; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- No es un modelo generativo: no puede responder preguntas directamente, solo puntuar relevancia.
- Entrenado sobre datos de Wikipedia en japonés y datasets de QA (JSQuAD, JaQuAD, JEMHopQA); puede generalizar mal a dominios fuera de ese corpus.
- El entrenamiento se realizó con datos CC BY-SA, lo que puede imponer obligaciones de atribución y compartir-igual sobre obras derivadas de esos datasets, aunque los pesos se distribuyan como Apache-2.0.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al modelo base.
- Riesgo de sesgos heredados de los datasets de origen (Wikipedia y QA académicos).
- El proceso de merging con pesos 0,8/0,2 no está acompañado de un análisis de ablación publicado.
- Uso comercial permitido por la licencia Apache-2.0, pero conviene revisar las licencias de los datos de entrenamiento si se redistribuye el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr4s2
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
