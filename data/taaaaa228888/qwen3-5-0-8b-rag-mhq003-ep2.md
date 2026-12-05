# Taaaaa228888/qwen3.5-0.8b-rag-mhq003-ep2

## Resumen

qwen3.5-0.8b-rag-mhq003-ep2 es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario Taaaaa228888. No se trata de un modelo de propósito general, sino de un componente especializado en una única tarea dentro de un pipeline de generación aumentada por recuperación (RAG): escribir la siguiente consulta de búsqueda, es decir, el título del artículo que hay que recuperar a continuación en preguntas de dos saltos (two-hop). El modelo se ha fusionado con los pesos base, por lo que su arquitectura y configuración son idénticas a las del modelo original.

El problema que resuelve es concreto: dado un conjunto de pasajes recuperados de la Wikipedia japonesa, el modelo debe identificar la entidad puente (bridge entity) y emitirla como consulta de búsqueda para la segunda etapa de recuperación. Se usa exclusivamente en la fase de retrieval y se descarga antes de la generación de la respuesta final. El ajuste se realizó sobre 2444 ejemplos con LoRA de rango 16 y alpha 32, durante 2 de 3 épocas con schedule coseno, y está pensado como entrega final del curso LLM講座2 2026.

Con 873 millones de parámetros y un repositorio de 1,8 GB, es un modelo pequeño y ligero, adecuado para ejecutarse en hardware modesto dentro de un sistema RAG multi-etapa. Su relevancia es acotada: no compite con modelos generalistas, sino que demuestra cómo un modelo de menos de mil millones de parámetros puede especializarse en una subtarea de recuperación multilingüe (japonés) con datos derivados de JEMHopQA, auto-wiki-qa, JSQuAD/JGLUE y NIILC QA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (idéntica a Qwen3.5-0.8B, familia qwen3_5) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre datos en japonés) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base Qwen3.5-0.8B, un transformer de aproximadamente 873 millones de parámetros. El ajuste se realizó con LoRA (r=16, alpha=32, learning rate 0,0001) sobre 2444 ejemplos, con schedule coseno y checkpoint tras la época 2 de 3. Los pesos LoRA se fusionaron en los pesos base, de modo que la configuración resultante es idéntica a la del modelo original.

Los datos de entrenamiento provienen de varias fuentes, todas bajo licencia CC BY-SA 4.0: JEMHopQA (donde la entidad puente se usa como consulta objetivo, sustituyendo mecánicamente fragmentos cuando los pasajes recuperados no la contenían y descartando ejemplos sin fragmento válido), preguntas de dos saltos compuestas mecánicamente a partir de pares de cl-nagoya/auto-wiki-qa y JSQuAD/JGLUE, y NIILC QA como ejemplos de no-búsqueda. Los contextos recuperados proceden de los chunks de Wikipedia japonesa bumbuboon/llm-course-final-2026, rankeados con un reranker ajustado (ruri-v3-reranker-310m-rag-rr003). Las preguntas del conjunto de evaluación local se excluyeron del entrenamiento. No se menciona RLHF ni DPO.

## Capacidades

- Generación de consultas de búsqueda: emite el título del artículo (entidad puente) que debe recuperarse en el siguiente paso de un pipeline RAG de dos saltos.
- Comprensión de pasajes en japonés: procesa los pasajes recuperados de la Wikipedia japonesa para localizar la entidad puente.
- Clasificación implícita de no-búsqueda: puede emitir respuestas de no-búsqueda para preguntas de comparación, según el diseño de los datos de entrenamiento.
- Especialización en preguntas de dos saltos: entrenado específicamente para preguntas multi-hop con entidad puente.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Capacidades multilingües: no disponibles; el entrenamiento se centra en japonés.

## Casos de uso

- Recuperación multi-hop en japonés: el modelo se integra como primer paso de un pipeline RAG para transformar una pregunta de dos saltos en la consulta de la entidad puente, permitiendo recuperar el artículo intermedio antes de la respuesta final.
- Sistemas de question answering sobre Wikipedia japonesa: se usaría entre el reranker y el generador final para decidir qué artículo recuperar a continuación, liberando el modelo antes de la generación.
- Evaluación de pipelines RAG: sirve como componente reproducible para medir la calidad de la etapa de retrieval en experimentos académicos, dado que se publica como entrega de un curso.
- Filtrado de consultas innecesarias: gracias a los ejemplos de no-búsqueda, puede evitar recuperaciones adicionales en preguntas de comparación que no requieren un segundo salto.
- Prototipado de bajo coste: con 873 millones de parámetros y 1,8 GB de pesos, es viable en entornos con recursos limitados para experimentar con recuperación iterativa.
- Investigación sobre ajuste fino con LoRA: el repositorio documenta hiperparámetros y composición de datos, lo que lo hace útil como referencia para reproducir ajustes de modelos pequeños en tareas de retrieval.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 873 millones de parámetros, en fp16 rondaría 1,7-2 GB de pesos, y en cuantizaciones de 8 o 4 bits sería inferior, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en fp16, aunque no se confirma en la información disponible.
- Opciones de despliegue: no disponible; al ser safetensors con arquitectura qwen3_5, sería desplegable con frameworks compatibles con dicha arquitectura (vLLM, TGI, transformers), pero no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-mhq003-ep2 | 873 M | no disponible | Generación de consultas de búsqueda (japonés) | cc-by-sa-4.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Propósito general | Apache-2.0 | Hugging Face |
| Taaaaa228888/ruri-v3-reranker-310m-rag-rr003 | 310 M | no disponible | Reranking de pasajes | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría (modelos especializados en generación de consultas para RAG en japonés) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: solo está diseñado para escribir la siguiente consulta de búsqueda; no debe usarse como modelo de propósito general ni para generar respuestas finales.
- Idioma: el entrenamiento se centra en japonés; no se documenta soporte para otros idiomas.
- Sesgos: no documentados, pero los datos derivan de Wikipedia japonesa y de conjuntos académicos, con los sesgos propios de esas fuentes.
- Riesgo de alucinación: puede emitir títulos de artículo inexistentes o incorrectos como consulta de búsqueda, lo que degradaría la recuperación.
- Restricciones de licencia: cc-by-sa-4.0 exige atribución y compartir igual; además, los datos de entrenamiento son CC BY-SA 4.0, lo que condiciona el uso comercial y la distribución de obras derivadas.
- Dependencia del pipeline: su rendimiento depende del reranker y de los chunks de Wikipedia japonesa utilizados en el entrenamiento; fuera de ese contexto puede degradarse.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en la información disponible.
- Fecha de creación futura (2026-11-22) en los metadatos, lo que conviene verificar antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Taaaaa228888/qwen3.5-0.8b-rag-mhq003-ep2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- Chunks de Wikipedia japonesa: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Reranker utilizado: https://huggingface.co/Taaaaa228888/ruri-v3-reranker-310m-rag-rr003
