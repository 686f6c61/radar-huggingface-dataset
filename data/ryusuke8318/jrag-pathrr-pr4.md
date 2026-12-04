# ryusuke8318/JRAG-PathRR-pr4

## Resumen

JRAG-PathRR-pr4 es un modelo de reranking (reordenación de candidatos) en japonés desarrollado por el usuario ryusuke8318, afinado a partir de cl-nagoya/ruri-v3-reranker-310m. Su propósito concreto es actuar como segunda etapa de puntuación en un pipeline de recuperación multietapa (multi-hop retrieval) sobre la Wikipedia en japonés, dentro de un sistema RAG. Resuelve el problema de seleccionar, entre los fragmentos candidatos devueltos por una primera etapa de búsqueda, aquel que contiene realmente la respuesta a una pregunta que requiere encadenar dos saltos de información.

El modelo se entrenó mediante ajuste fino completo (todos los parámetros) con pérdida BCE, tasa de aprendizaje 1e-5, una época, peso 4.0 para ejemplos positivos y longitud máxima de 512 tokens, guardándose en float16. Cuenta con 315.203.329 parámetros y un repositorio de 0,6 GB. Es relevante como ejemplo de adaptación de un reranker base a una tarea de recuperación multietapa con datos sintéticos generados por reglas, un enfoque poco frecuente frente al ajuste fino con datos anotados manualmente.

Su alcance es deliberadamente acotado: es un componente de un pipeline mayor, no un modelo generativo, y el propio autor indica que en la entrega final no se usó de forma aislada, sino promediado con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), según tag del repositorio; reranker sobre cl-nagoya/ruri-v3-reranker-310m |
| Parametros totales | 315.203.329 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos guardados en float16) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de cl-nagoya/ruri-v3-reranker-310m, un reranker de 310M parámetros basado en la familia ModernBERT, y se somete a un ajuste fino completo de todos sus parámetros. La función de pérdida es BCE (entropía cruzada binaria) aplicada a la puntuación de relevancia de cada par (consulta, candidato). Los hiperparámetros documentados son: tasa de aprendizaje 1e-5, una sola época, peso 4.0 para los ejemplos positivos, longitud máxima de 512 tokens y almacenamiento en float16.

Los datos de entrenamiento son 4.925 preguntas sintéticas de dos saltos construidas por reglas (concatenando nombres de artículos y plantillas, sin generación por LLM ni corrección manual). Estas preguntas se pasaron por el mismo pipeline de búsqueda multietapa del cuaderno de entrega hasta el paso 6.4, y los pares (pregunta con traza de fragmentos, candidato) se etiquetaron por reglas: se asigna 1 al fragmento correcto de la última etapa en la vía que sigue el artículo correcto de la primera etapa, y 0 al resto. Se descartaron fragmentos incorrectos que contuvieran la cadena de respuesta. Las fuentes de las preguntas son JSQuAD, JaQuAD, JEMHopQA, cl-nagoya/auto-wiki-qa y el conjunto de fragmentos distribuido en el curso, todas bajo licencias CC BY-SA. El conjunto de evaluación propio y el fichero de preguntas de la competición no se incluyeron en el entrenamiento.

## Capacidades

- Puntuación de relevancia de pares (consulta, fragmento) para reranking en japonés.
- Soporte de consultas multietapa o multi-hop, donde la consulta incorpora la traza de fragmentos recorridos en etapas previas.
- Discriminación de fragmentos candidatos en una segunda etapa de recuperación sobre Wikipedia en japonés.
- Manejo de entradas de hasta 512 tokens.
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Reranking en pipelines RAG sobre Wikipedia japonesa: se coloca como segunda etapa tras un retriever inicial para reordenar los fragmentos candidatos y quedarse con el más relevante antes de pasarlo al modelo generador.
- Preguntas de dos saltos (multi-hop): el modelo está entrenado específicamente para puntuar candidatos cuando la consulta incluye la traza de fragmentos de una primera etapa, lo que permite resolver preguntas cuya respuesta exige encadenar dos artículos.
- Sistemas de búsqueda documental en japonés: como componente de reordenación en un buscador corporativo o académico con corpus en japonés, siempre que las consultas no superen los 512 tokens.
- Evaluación de pipelines de recuperación: sirve como referencia para medir la mejora que aporta un reranker afinado frente al modelo base en tareas de recuperación multietapa.
- Filtrado de contexto para modelos generadores pequeños: al reducir el número de fragmentos que se pasan al LLM (en el caso documentado, Qwen3.5-0.8B), disminuye el consumo de contexto y el riesgo de distracción del generador.
- Investigación sobre generación de datos sintéticos para entrenamiento: el modelo documenta un método reproducible de construcción de ejemplos positivos y negativos por reglas a partir de un pipeline de búsqueda real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas numéricas de evaluación (nDCG, MRR, accuracy u otras) ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,6-0,7 GB solo para los pesos, más overhead de activaciones y del tokenizador; en la práctica, menos de 2 GB para lotes pequeños.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- GPU recomendadas para throughput alto: A100, H100 o L4 para servir muchos pares por segundo; para uso individual basta una GPU de gama media.
- Opciones de despliegue: transformers con un cabezal de clasificación (cross-encoder), Text Embeddings Inference (TEI) de Hugging Face o vLLM con soporte de clasificación; llama.cpp y Ollama no son la vía natural para un reranker de este tipo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JRAG-PathRR-pr4 | 315 M | 512 | Reranking multietapa en japonés | Apache 2.0 | Hugging Face |
| cl-nagoya/ruri-v3-reranker-310m | ~310 M | no disponible | Reranking general en japonés | Apache 2.0 | Hugging Face |
| JRAG-PathRR-pr4s2 | no disponible | no disponible | Reranking multietapa (promedio de pesos) | Apache 2.0 | Hugging Face |

El modelo base ruri-v3-reranker-310m es un reranker generalista en japonés; JRAG-PathRR-pr4 lo especializa en la segunda etapa de un pipeline multietapa concreto. JRAG-PathRR-pr4s2 es el promedio ponderado (0,8 del base + 0,2 de este modelo, en float32) que el autor usó realmente en la entrega. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo especializado y no autónomo: no genera respuestas, solo puntúa pares (consulta, fragmento).
- Entrenado exclusivamente en japonés; su rendimiento en otros idiomas no está documentado y previsiblemente será deficiente.
- Longitud máxima de 512 tokens: las consultas o fragmentos más largos se truncan, lo que puede degradar la puntuación.
- Entrenado con datos sintéticos generados por reglas a partir de un pipeline de búsqueda específico; puede no generalizar bien a otras configuraciones de recuperación o a dominios distintos de la Wikipedia japonesa.
- Riesgo de sobreajuste a la distribución de candidatos del pipeline de entrenamiento (paso 6.4 del cuaderno de referencia).
- El autor recomienda no usarlo de forma aislada, sino promediado con el modelo base (JRAG-PathRR-pr4s2); el uso en solitario puede dar resultados inferiores.
- Los datos de entrenamiento derivan de corpus con licencia CC BY-SA (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa), lo que puede imponer obligaciones de atribución y compartir igual sobre obras derivadas, aunque los pesos se distribuyan bajo Apache 2.0.
- No se han publicado evaluaciones independientes ni métricas de sesgo o alucinación; al no ser generativo, el riesgo de alucinación se traslada al modelo generador que consuma sus salidas.
- Solo 19 descargas y ningún "like" en el momento de la consulta: es un modelo de nicho sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr4
- Modelo promediado usado en la entrega: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr4s2
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
