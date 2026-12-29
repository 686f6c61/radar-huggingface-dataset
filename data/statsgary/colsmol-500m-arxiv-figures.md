# StatsGary/colsmol-500m-arxiv-figures

## Resumen

colsmol-500m-arxiv-figures es un modelo de recuperación visual de documentos (visual document retrieval) con arquitectura de interacción tardía (late interaction) al estilo ColPali. Lo publica StatsGary como continuación de vidore/colSmol-500M, afinado sobre 3.300 pares pregunta-figura extraídos de artículos de arXiv. El modelo indexa imágenes de página y consultas de texto como múltiples vectores pequeños y puntúa con MaxSim, sin necesidad de OCR.

Tiene 460.296.512 parámetros (unos 500 M) y se distribuye en formato safetensors con la librería colpali_engine. Es relevante como ejemplo reproducible de ajuste fino de un recuperador de documentos visuales de tamaño pequeño, ya que permite ejecutar el pipeline completo (indexado y consulta) en una GPU de gama media con latencia baja, a costa de un rendimiento inferior al de recuperadores más grandes como ColQwen2 (2 B).

Su licencia es CC BY-SA 4.0 y el propósito declarado es tutorial: forma parte de la serie hug-and-tune (notebook 21). Los resultados son modestos frente al modelo base y solo superan claramente a un baseline OCR + BM25.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Idefics3 con cabecera de interacción tardía ColPali (ColIdefics3); visión-lenguaje para embedding de página y consulta |
| Parámetros totales | 460.296.512 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés únicamente (según la model card) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Librería / pipeline | colpali_engine, colpali; pipeline_tag: visual-document-retrieval |
| Tamaño del repositorio | 0,9 GB |
| Modelo base | vidore/colSmol-500M |

## Arquitectura y entrenamiento

El modelo sigue el esquema ColPali sobre un backbone Idefics3 de tamaño pequeño (500 M): cada imagen de página se procesa como una rejilla de patches y se embebe como un conjunto de vectores, las consultas se embeben también como multi-vector, y la relevancia se calcula con MaxSim entre los vectores de la consulta y los de la página. También puede puntuarse como suma de similitudes dividida por la longitud de la consulta, que es la función de pérdida empleada en el entrenamiento.

El ajuste consiste en un adaptador LoRA continuado (no re-inicializado) sobre vidore/colSmol-500M, entrenado con negativos in-batch (batch 8), entropía cruzada softmax sobre las puntuaciones MaxSim normalizadas por la longitud de la consulta y temperatura 0,02. Se usó AdamW con lr 5e-05, schedule coseno, fp16 y gradient checkpointing; las figuras de entrenamiento se redimensionaron a un máximo de 1024 px en el lado largo, mientras que la evaluación se hizo a resolución completa. Se entrenaron 2 épocas y el mejor epoch se seleccionó con 300 pares de validación de artículos distintos (historial de la métrica: [0,79, 0,783]). El entrenamiento completo llevó 38 minutos en una NVIDIA L4. Las figuras de cualquier artículo presente en el conjunto de test in-domain se excluyeron del entrenamiento.

## Capacidades

- Recuperación visual de documentos (visual document retrieval) sin OCR: indexa imágenes de página y devuelve la página relevante para una consulta textual.
- Búsqueda basada en figuras de artículos científicos, que es el dominio principal del ajuste (figuras, curvas de pérdida, tablas, diagramas).
- Representación multi-vector con interacción tardía (late interaction), lo que permite puntuar con MaxSim mediante embeddings precalculados.
- Procesamiento conjunto de texto e imagen mediante el procesador ColIdefics3 (process_images y process_queries).
- No dispone de generation de texto: no es un modelo de chat ni de razonamiento; solo produce embeddings.
- No se documentan capacidades de tool calling, agentes, audio ni multimodal generativo.
- Multilingüe: no; el autor indica explícitamente que es solo inglés.

## Casos de uso

- Búsqueda de figuras en repositorios científicos: indexar PDFs de arXiv página a página y recuperar las páginas que contienen una figura específica («la curva de pérdida del experimento X») sin OCR ni extracción de estructura. Apropiado porque el ajuste se hizo precisamente sobre preguntas-figura de arXiv.
- Motor de búsqueda documental interno con verificación visual: indexar informes con tablas y gráficos y devolver la página donde aparece un dato, útil cuando los documentos están escaneados o tienen tipografía que un parser de texto pierde.
- Recuperación dentro de un RAG documental: usar las páginas recuperadas como contexto visual para un modelo VLM generativo distal, aprovechando el bajo coste de 500 M parámetros para la fase de retrieval.
- Demos y tutoriales reproducibles: el modelo y su notebook (hug-and-tune, notebook 21) sirven de plantilla para enseñar ajuste fino LoRA de un retriever visual con 3.300 pares y 38 minutos de entrenamiento en una L4.
- Evaluación de sistemas de recuperación: al reportar NDCG@5 con intervalos de confianza bootstrap y comparar con OCR + BM25 y ColQwen2, puede usarse como referencia de benchmark en pipelines propios, aunque con test de solo 500 consultas.
- Prototipado en entornos con GPU limitada: al caber en una GPU de 24 GB o menos con pesos fp16, permite construir una búsqueda visual de documentos antes de invertir en un ColQwen2 de 2 B.

## Benchmarks y rendimiento

NDCG@5 con una página relevante por consulta, intervalos de confianza al 95 % obtenidos por bootstrap sobre las consultas. Todos los sistemas ordenaron exactamente las mismas páginas para las mismas consultas.

| Sistema | arXivQA (in-domain) | IC 95 % | DocVQA (out-of-domain) | IC 95 % |
|---|---|---|---|---|
| OCR + BM25 | 0,180 | 0,149 a 0,211 | 0,315 | 0,277 a 0,355 |
| ColSmol-256M | 0,723 | 0,686 a 0,758 | 0,505 | 0,465 a 0,545 |
| ColSmol-500M (punto de partida) | 0,747 | 0,714 a 0,779 | 0,527 | 0,484 a 0,569 |
| colsmol-500m-arxiv-figures (este modelo) | 0,758 | 0,723 a 0,789 | 0,532 | 0,490 a 0,573 |
| ColQwen2 (2 B) | 0,869 | 0,841 a 0,894 | 0,551 | 0,511 a 0,592 |

Resumen de diferencias reportado por el autor: frente a ColQwen2 (2 B) el rendimiento in-domain es inferior (-0,111; IC 95 % -0,137 a -0,085); frente a ColSmol-500M original no hay diferencia clara ni in-domain (+0,011; IC 95 % -0,001 a +0,024) ni out-of-domain (+0,006; IC 95 % -0,002 a +0,014); frente a OCR + BM25 la mejora es clara in-domain (+0,578; IC 95 % +0,540 a +0,618) y out-of-domain (+0,217; IC 95 % +0,184 a +0,250).

## Requisitos de hardware

- VRAM estimada: pesos en fp16 de unos 0,9 GB; con activaciones y procesamiento de páginas a resolución completa el consumo realista se sitúa en un rango de pocos GB, aunque el autor no publica el pico medido (no disponible).
- GPU recomendadas: NVIDIA L4 (entrenamiento reportado en 38 minutos, 2 épocas, 3.300 pares); cualquier GPU desde A10G/T4 hacia arriba es suficiente para inferencia; A100 y H100 no son necesarios pero funcionan.
- Cabe en GPU de consumo: sí, por tamaño (0,9 GB en fp16) cabe en GPUs de 8 GB o menos como RTX 3060, RTX 4060, RTX 4070 o RTX 4090; hay que tener en cuenta el coste de almacenar los embeddings multi-vector del índice.
- Opciones de despliegue: colpali_engine con ColIdefics3 y ColIdefics3Processor (uso documentado en la model card, con dtype=torch.float16). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, ni versión GGUF (no disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NDCG@5 arXivQA | NDCG@5 DocVQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| colsmol-500m-arxiv-figures | 460 M | no disponible | 0,758 | 0,532 | CC BY-SA 4.0 | Hugging Face, safetensors, colpali_engine |
| ColSmol-500M (base) | 460 M | no disponible | 0,747 | 0,527 | MIT (base model) | Hugging Face, vidore/colSmol-500M |
| ColSmol-256M | no disponible | no disponible | 0,723 | 0,505 | MIT (base model) | Hugging Face, vidore |
| ColQwen2 (2 B) | 2 B | no disponible | 0,869 | 0,551 | no disponible en la información disponible | Hugging Face, vidore |

El fine-tune solo aventaja con claridad a OCR + BM25 y queda por debajo de ColQwen2 (2 B) tanto in-domain como out-of-domain.

## Limitaciones y advertencias

- Datos de entrenamiento estrechos: 3.300 figuras de la primera parte del archivo ArxivQA (conjunto limitado de artículos y campos) con preguntas de estilo elección múltiple.
- Tests pequeños (500 consultas cada uno): las diferencias que caen dentro de los intervalos de confianza no son significativas, incluida la mejora frente al ColSmol-500M original.
- Solo inglés.
- Las páginas se redimensionan en el procesador, de modo que el texto muy pequeño puede perderse.
- No es un modelo generativo; no produce respuestas, solo puntuaciones de relevancia, por lo que no se puede usar como sustituto de un VLM de chat.
- Licencia CC BY-SA 4.0: obliga a compartir bajo la misma licencia las obras derivadas y exige atribución; hay que revisar la compatibilidad con uso comercial y con licenciamiento propietario antes de producción.
- Los datos fuente tienen licencias mixtas: ArxivQA y arXivQA test subset bajo CC BY-SA 4.0, DocVQA test subset bajo MIT, modelo base ColSmol bajo MIT; comprobar el cumplimiento de cada componente.
- Repositorio recién creado (0 descargas, 0 likes en los metadatos consultados) y sin revisión de terceros de los resultados reportados.
- Riesgo de alucinación: no aplica directamente al ser un recuperador, pero sí el riesgo de recuperar páginas visualmente parecidas y semánticamente erróneas; conviene usar umbrales de puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/colsmol-500m-arxiv-figures
- Modelo base: https://huggingface.co/vidore/colSmol-500M
- Serie de tutoriales hug-and-tune (notebook 21): https://github.com/StatsGary/hug-and-tune
- Dataset ArxivQA: https://huggingface.co/datasets/MMInstruction/ArxivQA
- Subconjunto de test ViDoRe arXivQA: https://huggingface.co/datasets/vidore/arxivqa_test_subsampled
- Subconjunto de test ViDoRe DocVQA: https://huggingface.co/datasets/vidore/docvqa_test_subsampled
- Paper de referencia ColPali (Faysse et al., 2024) y ColSmol: no disponible como URL directa en la información proporcionada
- Paper de referencia Multimodal ArXiv / ArxivQA (Li et al., 2024): no disponible como URL directa en la información proporcionada
