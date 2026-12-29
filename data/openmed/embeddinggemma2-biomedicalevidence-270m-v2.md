# OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2

## Resumen

EmbeddingGemma2-BiomedicalEvidence-270M-v2 es un modelo de embeddings de frases especializado en recuperación de evidencia biomédica, desarrollado por OpenMed como ajuste fino de google/embeddinggemma-2. Convierte preguntas de salud en inglés y pasajes de respuesta en vectores de 768 dimensiones normalizados, de modo que cada pregunta queda más cerca de los pasajes que la responden. Está entrenado y evaluado para buscar respuestas en FAQ médicas e información para pacientes.

El modelo tiene 271.002.648 parámetros (solo el codificador de texto), una ventana máxima de entrada de 512 tokens y un tamaño de repositorio de 1,1 GB en formato safetensors. Se publica con licencia Apache-2.0 y puede ejecutarse en CPU, lo que lo hace apto para despliegues locales con requisitos de privacidad propios del ámbito clínico. Su relevancia actual reside en la combinación de un tamaño reducido, licencia permisiva y prefijos de tarea definidos explícitamente para consultas y documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer derivado de EmbeddingGemma 2 (modelo de embeddings de oraciones) |
| Parametros totales | 271.002.648 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens de entrada máxima |
| Tipos de cuantizacion | Precisión nativa en float32 o bfloat16 (el autor indica explícitamente no usar float16); no se declaran cuantizaciones GGUF ni formatos comprimidos |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Dimension de salida | 768 (vector de norma unitaria) |
| Prefijos de tarea | Consultas: `task: search result | query: `; documentos: `title: none | text: ` |
| Modelo base | google/embeddinggemma-2 |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

La arquitectura corresponde al codificador de texto de EmbeddingGemma 2, un transformer de 271 millones de parámetros que produce embeddings de 768 dimensiones. El autor aclara que el repositorio contiene únicamente el codificador de texto: no hay pesos de imagen, audio ni vídeo, aunque el procesador de EmbeddingGemma 2 importa clases de imagen al cargarse y por ello se recomienda la instalación con el extra de imagen. Los vectores de salida tienen norma unitaria, de modo que el producto escalar entre dos vectores equivale a su similitud coseno.

El ajuste fino está orientado a una tarea concreta: recuperación densa de pregunta médica a pasaje de respuesta. El modelo utiliza prefijos de tarea diferenciados para consultas y documentos, lo que condiciona tanto el entrenamiento como la evaluación. No se dispone en la información proporcionada de datos sobre volumen de tokens de entrenamiento, composición del corpus, ni sobre el uso de técnicas de alineación como RLHF o DPO. El autor recomienda ejecutar el modelo en float32 o bfloat16 y advierte de que no debe usarse float16.

## Capacidades

- Generación de embeddings de texto con `sentence-transformers` para tareas de similitud de oraciones y extracción de características.
- Recuperación densa de evidencia (dense retrieval): mapea preguntas médicas y pasajes de respuesta al mismo espacio vectorial de 768 dimensiones.
- Búsqueda semántica sobre corpus biomédicos y de salud para consumidores.
- Respuesta a preguntas extractiva mediante recuperación: selecciona los pasajes más probables de contener la respuesta a una pregunta formulada.
- Uso de prefijos de tarea predefinidos para separar el rol de consulta y el de documento, lo que mejora la coherencia de las puntuaciones.
- Ejecución local en CPU, sin necesidad de GPU, y compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de capacidades de generación de texto, razonamiento conversacional, tool calling, agentes, visión, audio ni modo de pensamiento; es un codificador de embeddings, no un modelo generativo.

## Casos de uso

- Buscador de respuestas en FAQ médicas: indexar un conjunto de respuestas (por ejemplo, las 15.139 respuestas de MedQuAD) y recuperar las más relevantes para cada pregunta del paciente mediante similitud coseno sobre los embeddings. El modelo está entrenado y evaluado precisamente para esta tarea.
- Asistente de información para pacientes en local: desplegar en CPU un motor de recuperación que devuelva pasajes sobre síntomas, tratamientos y vacunas sin enviar datos de salud a servicios externos, gracias a la licencia Apache-2.0 y a su tamaño de 271M.
- Triage de consultas sanitarias: clasificar o enrutar preguntas entrantes hacia secciones de un manual clínico comparando el embedding de la consulta con los de cada sección mediante un pipeline de RAG sobre corpus internos.
- Búsqueda semántica en portales de salud pública: permitir consultas en lenguaje natural sobre documentación de salud usando los prefijos `task: search result | query: ` y `title: none | text: ` para indexar y consultar de forma consistente.
- Construcción de índices vectoriales para sistemas de RAG en aplicaciones de investigación biomédica: el modelo actúa como codificador de recuperación y se combina con un generador posterior que redacte la respuesta a partir de los pasajes recuperados.
- Evaluación y verificación de respuestas de modelos generativos: recuperar la evidencia que sustenta una afirmación médica comparando el embedding de la afirmación con los de un corpus de referencia, útil como paso de comprobación de alucinaciones.
- Deduplicación y agrupación de pasajes clínicos: calcular embeddings de fragmentos de documentación médica para detectar contenidos redundantes o agrupar temas relacionados mediante similitud.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, no verificados, sobre MedQuAD (1.966 preguntas de desarrollo reservadas y 15.139 respuestas):

| Metrica | Valor |
|---|---|
| NDCG@10 | 91,76 |
| Recall@10 | 95,79 |
| MRR@10 | 91,12 |
| Recall@1 | 82,95 |

No se han publicado en la información disponible comparaciones con otros modelos en estos benchmarks, ni resultados sobre tareas distintas de la recuperación de respuestas de FAQ médicas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en float32 (271M parámetros); en bfloat16, alrededor de 0,55 GB.
- El autor indica que el modelo funciona en CPU, por lo que no requiere GPU y puede ejecutarse en máquinas sin acelerador.
- GPU recomendadas: no disponibles como requisito; cualquier GPU con al menos 2 GB de memoria puede alojarlo en float32. No procede cuantización a float16 según el autor.
- Cabe en GPUs de consumo (por ejemplo, RTX 3060 o superiores) y en entornos sin GPU. El tamaño reducido lo hace adaptable a contenedores y servicios con memoria limitada.
- Opciones de despliegue: carga directa con `sentence-transformers` (`pip install -U "sentence-transformers[image]"`); los tags del Hub incluyen `endpoints_compatible`, por lo que es compatible con los endpoints de Hugging Face. No se declaran formatos GGUF ni integración explícita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2 | 271M | 512 tokens | Recuperación densa biomédica (inglés) | Apache-2.0 | Hugging Face / sentence-transformers |
| google/embeddinggemma-2 | No disponible | No disponible | Embeddings de texto generalistas | No disponible en la información proporcionada | Base del modelo de esta ficha en Hugging Face |
| Alternativas biomédicas de misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

En la información proporcionada solo se identifica el modelo base google/embeddinggemma-2 como referencia directa; no se dispone de datos comparativos de parámetros, contexto, rendimiento ni licencias de otros encoders biomédicos de recuperación de tamaño comparable.

## Limitaciones y advertencias

- Solo soporta inglés; las consultas o pasajes en otros idiomas no han sido entrenados ni evaluados.
- La ventana máxima de entrada es de 512 tokens, por lo que pasajes más largos deben trocearse antes de codificarse.
- El autor advierte explícitamente de que no se debe usar float16; debe usarse float32 o bfloat16.
- Es un codificador de texto: no hay peso de imagen, audio o vídeo, y no genera texto ni responde preguntas por sí solo.
- La evaluación se limita a una tarea de recuperación sobre MedQuAD; no se declaran resultados en otros dominios clínicos ni para otros idiomas.
- Riesgo de alucinación: derivado del uso posterior en pipelines RAG; el modelo solo recupera pasajes, pero un generador que consuma estos resultados puede producir respuestas no sustentadas, especialmente si el recall@1 es del 82,95 % y la evidencia correcta queda fuera del primer resultado.
- No se documentan sesgos demográficos o clínicos específicos en la información disponible, pero un modelo entrenado para recuperación sobre FAQ médicas puede reproducir los sesgos del corpus fuente.
- La licencia Apache-2.0 permite uso comercial sin restricciones de redistribución, siempre que se conserven las condiciones de la licencia.
- El ejemplo de la model card requiere prefijos específicos; omitirlos degrada la calidad de las puntuaciones de similitud.
- No se documentan garantías clínicas ni validación regulatoria; el modelo no debe utilizarse como herramienta de diagnóstico sin supervisión profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2
- Organización OpenMed: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete OpenMed en PyPI: https://pypi.org/project/openmed/
- OpenMed en X: https://x.com/OpenMed_AI
- Artículo arXiv 2508.01630: https://arxiv.org/abs/2508.01630
- Artículo arXiv 2610.37364: https://arxiv.org/abs/2610.37364
