# OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2

## Resumen

EmbeddingGemma2-BiomedicalEvidence-270M-v2 es un modelo de embeddings densos orientado a la recuperacion de respuestas a preguntas medicas en ingles. Lo desarrolla OpenMed, un proyecto que publica modelos y herramientas abiertas para texto clinico y biomedico, y se obtiene mediante ajuste fino del modelo base google/embeddinggemma-2. Su funcion es convertir preguntas y pasajes en vectores de 768 dimensiones normalizados, de modo que cada pregunta quede mas proxima a los fragmentos que la responden.

Con 271,0 millones de parametros y una ventana maxima de 512 tokens, el modelo esta pensado para busqueda semantica sobre bases de FAQ medicas e informacion para pacientes, no para generacion de texto. Se distribuye con licencia Apache-2.0 y con la libreria sentence-transformers, lo que facilita su despliegue en CPU o GPU. Su relevancia actual radica en que ofrece una alternativa abierta y ligera para sistemas de recuperacion en el ambito sanitario, con prefijos de tarea especificos para consultas y documentos y un conjunto de metricas declaradas sobre MedQuAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de texto tipo EmbeddingGemma 2 (solo codificador de texto, sin pesos de imagen, audio o video) |
| Parametros totales | 271.002.648 (271,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens maximos de entrada |
| Tipos de cuantizacion | float32 o bfloat16; nunca float16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,1 GB) |
| Dimension del embedding | 768, vector de longitud unitaria (producto escalar = similitud coseno) |
| Prefijos de tarea | Preguntas: `task: search result \| query: `; respuestas: `title: none \| text: ` |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |
| Modelo base | google/embeddinggemma-2 (finetune) |

## Arquitectura y entrenamiento

El modelo es un encoder de texto de arquitectura EmbeddingGemma 2 que produce representaciones densas de 768 dimensiones. Se obtiene por ajuste fino (finetune) del modelo google/embeddinggemma-2, del que hereda el procesador y la logica de prefijos de tarea. No existe en este repositorio ninguna rama multimodal: la model card indica explicitamente que solo se incluyen pesos del codificador de texto y que no hay pesos de imagen, audio ni video. La libreria `sentence-transformers` requiere instalar el extra `[image]` porque el procesador de EmbeddingGemma 2 importa sus clases de imagen al cargarse, aunque la carga sea solo de texto.

El entrenamiento y la evaluacion corren a cargo de OpenMed y se orientan a una tarea concreta: recuperacion de respuestas medicas pregunta-fragmento. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos figuran como no disponibles. El detalle operativo mas relevante es el esquema de prefijos diferenciado para consulta y documento, obligatorio para reproducir el comportamiento esperado, y la restriccion de precision (float32 o bfloat16, nunca float16).

## Capacidades

- Generacion de embeddings densos de 768 dimensiones normalizados a longitud unitaria, aptos para busqueda por similitud coseno.
- Recuperacion semantica pregunta-respuesta en dominios medicos y biomedicos.
- Codificacion de consultas y de pasajes mediante prefijos de tarea especificos (`task: search result | query: ` y `title: none | text: `).
- Similitud semantica de frases y textos cortos (pipeline sentence-similarity).
- Extraccion de caracteristicas (feature-extraction) para sistemas de ranking o clasificacion aguas abajo.
- Funcionamiento en CPU, segun indica la model card.
- Soporte de entrada solo textual, en ingles.
- No dispone de tool calling, function calling, capacidad de agentes, razonamiento multi-paso, modo de pensamiento ni vision, al no ser un modelo generativo.

## Casos de uso

- Busqueda de respuestas en FAQ medicas: se codifica cada pregunta con el prefijo de consulta y cada respuesta con el prefijo de documento; el recuperador devuelve las respuestas con mayor similitud coseno. El modelo esta optimizado para este escenario (MedQuAD, 15.139 respuestas).
- Asistentes de informacion para pacientes: al indexar una base de informacion sanitaria en ingles, un chatbot puede recuperar primero los fragmentos relevantes y pasarlos despues a un LLM generador, reduciendo el riesgo de respuestas sin respaldo documental.
- Deduplicacion y agrupacion de preguntas frecuentes: al proyectar preguntas en el espacio de 768 dimensiones, se detectan consultas duplicadas o equivalentes para consolidar un banco de preguntas.
- Enrutado de consultas a especialidades: se construyen embeddings de referencia por especialidad y se asigna cada consulta nueva a la mas proxima, como paso previo a un sistema de triaje de texto no diagnostico.
- Clasificacion y etiquetado de corpus clinicos: los embeddings sirven como entrada para clasificadores ligeros (regresion logistica, SVM) sobre textos breves de salud.
- Recuperacion dentro de pipelines RAG sobre documentacion en ingles: el modelo cabe holgadamente en memoria y puede ejecutarse en CPU o en GPU de gama baja, por lo que es viable indexar y consultar en entornos con recursos limitados.
- Sistemas de busqueda interna para equipos que trabajan con material formativo sanitario en ingles: 512 tokens de contexto son suficientes para pasajes y respuestas de FAQ.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (`verified: false`), en la tarea de recuperacion de respuestas de FAQ medicas sobre el split de desarrollo reservado de MedQuAD (1.966 preguntas, 15.139 respuestas):

| Modelo | Dataset | NDCG@10 | MRR@10 | Recall@10 | Recall@1 |
|---|---|---|---|---|---|
| EmbeddingGemma2-BiomedicalEvidence-270M-v2 | MedQuAD (held-out development) | 91,76 | 91,12 | 95,79 | 82,95 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaciones oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 271 M de parametros, aproximadamente 1,1 GB en float32 y unos 0,55 GB en bfloat16, mas el overhead de activaciones y del tokenizador; cantidades modestas que permiten ejecucion en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no se requiere hardware de datacenter. Modelos como RTX 4090, A100 o H100 son sobredimensionados para esta carga.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien se ejecuta en CPU, como afirma la model card.
- Opciones de despliegue: sentence-transformers (libreria principal); al ser un encoder de texto en safetensors, puede exponerse mediante marcos de embeddings y servidores de inferencia compatibles con sentence-transformers. No se documentan en la informacion disponible adaptaciones especificas a llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible; no se proporcionan mediciones.
- Restriccion de precision: usar float32 o bfloat16, nunca float16.

## Comparativa con modelos similares

No se dispone de datos comparativos oficiales en la informacion proporcionada. Como referencia estructural, el modelo base google/embeddinggemma-2 comparte arquitectura y tamano (271 M), pero no se han publicado en esta ficha sus metricas en MedQuAD ni resultados comparables con otras variantes biomedicas de OpenMed.

| Modelo | Parametros | Contexto | Licencia | Datos comparativos |
|---|---|---|---|---|
| EmbeddingGemma2-BiomedicalEvidence-270M-v2 | 271 M | 512 tokens | Apache-2.0 | NDCG@10 91,76 en MedQuAD (declarado) |
| google/embeddinggemma-2 (base) | 271 M | no disponible | no disponible en la informacion | no disponible |
| Otras variantes de OpenMed | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo ingles: la model card declara el idioma `en`; no se garantiza rendimiento en castellano ni en otros idiomas.
- Ventana de entrada limitada a 512 tokens: los documentos largos deben fragmentarse antes de la codificacion.
- El modelo no genera texto ni razona: es un codificador de embeddings; cualquier respuesta final debe producirla otro componente.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; al entrenarse sobre datos medicos en ingles (MedQuAD), puede reflejar sesgos del corpus sanitario de origen.
- Riesgo de alucinacion: no aplica directamente a un modelo de embeddings, pero los resultados de recuperacion pueden ser erroneos si los prefijos no se aplican correctamente o si el corpus de destino difiere del dominio de entrenamiento.
- Precision: no usar float16; la model card solo valida float32 y bfloat16.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion correspondientes; no se describen restricciones adicionales en la informacion disponible.
- Metrica de evaluacion no verificada: los resultados de MedQuAD figuran con `verified: false`, por lo que conviene reproducirlos antes de tomar decisiones de produccion.
- Advertencia de uso clinico: aunque el dominio sea sanitario, no se documentan validaciones clinicas; el uso en entornos asistenciales reales requiere evaluacion propia y supervision profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/EmbeddingGemma2-BiomedicalEvidence-270M-v2
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- OpenMed SDK (GitHub): https://github.com/maziyarpanahi/openmed
- OpenMed SDK (PyPI): https://pypi.org/project/openmed/
- OpenMed en X: https://x.com/OpenMed_AI
- Modelo base: google/embeddinggemma-2 (referenciado en los metadatos como `base_model`)
- Articulos referenciados en los tags del repo: arXiv:2508.01630 y arXiv:2610.37364
