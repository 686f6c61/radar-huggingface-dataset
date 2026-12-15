# UKPLab/RDR-8B

## Resumen

RDR-8B (Recursive Dense Retrieval) es un modelo de embeddings de 8B parámetros desarrollado por UKP Lab (TU Darmstadt) junto con hessian.AI, IIIT Delhi, Cohere y CAIDAS (JMU Würzburg), construido como un fine-tuning de Qwen/Qwen3-Embedding-8B. Su propósito es unificar la recuperación single-hop y multi-hop en un único codificador denso: en lugar de encadenar un LLM en el bucle para reformular consultas, el propio encoder lee los documentos ya recuperados y genera el embedding de la siguiente consulta, condicionado por una instrucción de recuperación.

La innovación clave es el bucle recursivo: con la instrucción de *recovery* refina consultas single-hop, y con la de *continuation* sigue cadenas de evidencia multi-hop. El índice permanece fijo (los documentos se codifican una sola vez, sin instrucción) y solo se mueve el lado de la consulta. La búsqueda por defecto, RDR(4, 3), construye un árbol de cuatro niveles y tres ramas por estado, con un readout global que puntúa cada candidato con todos los estados del árbol, no solo con la ruta seleccionada.

Es relevante ahora porque elimina la necesidad de un LLM en el bucle de recuperación, reduciendo coste y latencia en pipelines RAG multi-hop, y porque sin la búsqueda recursiva el modelo se comporta como un sentence-transformer convencional (estado raíz), lo que facilita su integración directa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (encoder de Qwen3-Embedding-8B) con bucle recursivo de búsqueda |
| Parámetros totales | 7.567.295.488 (~7,57B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el ejemplo de la model card usa bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

RDR-8B parte de Qwen/Qwen3-Embedding-8B y lo ajusta como un operador recursivo: dado un objetivo de recuperación (instrucción + consulta) y los documentos observados hasta el momento, produce el embedding denso de la siguiente consulta. El índice documental es fijo y los documentos se codifican como texto bruto sin instrucción; solo el lado de la consulta se actualiza en cada paso. La búsqueda por defecto RDR(4, 3) explora un árbol de cuatro niveles con tres ramas por estado y aplica un readout global que puntúa cada candidato retenido con las puntuaciones de todos los estados del árbol.

El modelo soporta dos comportamientos con un mismo operador: la instrucción de *recovery* refina consultas single-hop y la instrucción de *continuation* sigue cadenas de evidencia multi-hop. El estado raíz RDR(1, 0) equivale a un uso estándar de sentence-transformers sin búsqueda recursiva. No se han proporcionado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de embeddings densos para recuperación de documentos (dense retrieval).
- Recuperación single-hop con instrucciones específicas de tarea (instrucción de *recovery*).
- Recuperación multi-hop mediante búsqueda recursiva en árbol (instrucción de *continuation*).
- Seguimiento de cadenas de evidencia multi-hop sin LLM en el bucle.
- Condicionamiento por instrucción (*instruction-following*) en el lado de la consulta.
- Búsqueda con readout global sobre todos los estados del árbol.
- Uso directo como sentence-transformer convencional (estado raíz) sin búsqueda recursiva.
- Compatibilidad con sentence-transformers y text-embeddings-inference (endpoints_compatible).
- Solo inglés.

## Casos de uso

- Recuperación multi-hop en RAG: el modelo encadena consultas sucesivas leyendo los documentos ya recuperados, de modo que responde a preguntas que requieren combinar evidencia de varios documentos sin invocar un LLM en cada paso, lo que reduce latencia y coste.
- Búsqueda de evidencia para QA complejo: con la instrucción de *continuation* y RDR(4, 3), el árbol de búsqueda explora varias ramas por estado y el readout global puntúa todos los candidatos, útil para preguntas tipo MuSiQue o FRAMES.
- Recuperación single-hop con instrucciones por tarea: usando `prompts="single-hop"` y la instrucción del benchmark, el modelo actúa como un embedder de recuperación ajustado por instrucción para tareas como BRIGHT, NanoBEIR, ToolRet o CoIR.
- Búsqueda de herramientas (tool retrieval): con instrucciones específicas, el modelo obtiene nDCG@10 de 48,04 en ToolRet, por encima de Qwen3-Embedding-8B (44,72) y BGE-Reasoner-8B (42,26), adecuado para seleccionar herramientas en agentes.
- Indexación de corpus fija con consultas dinámicas: como los documentos se codifican una sola vez sin instrucción, el índice se construye una vez y solo se recalcula el lado de la consulta en cada paso recursivo, lo que simplifica el mantenimiento en producción.
- Integración como embedder estándar: sin la búsqueda recursiva, el estado raíz funciona como un sentence-transformer normal, por lo que puede sustituir a Qwen3-Embedding-8B en pipelines existentes de similitud semántica.
- Recuperación conversacional: en TopiOCQA obtiene nDCG@10 de 70,79 frente a 59,40 de Qwen3-Embedding-8B, lo que lo hace adecuado para búsqueda en conversaciones con contexto acumulado.

## Benchmarks y rendimiento

Recuperación multi-hop, Recall@5 (paper, Tabla 1):

| Modelo | MuSiQue | BrowseComp-Plus | FanOutQA | FRAMES |
|---|---:|---:|---:|---:|
| Qwen3-Embedding-8B (inicialización) | 63,16 | 14,70 | 26,79 | 67,80 |
| GRITHopper-7B (su propia búsqueda recursiva) | 78,55 | 12,98 | 31,96 | 74,08 |
| RDR-8B, solo consulta raíz | 58,51 | 16,87 | 28,63 | 66,77 |
| RDR-8B, árbol RDR(4, 3) | 80,14 | 25,28 | 37,78 | 77,41 |

Recuperación single-hop, nDCG@10 (BRIGHT-Pro: α-nDCG@10; paper, Tabla 2):

| Modelo | BRIGHT | NanoBEIR | ToolRet | CoIR | TopiOCQA | Avg. | BRIGHT-Pro |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-Embedding-8B | 23,17 | 71,74 | 44,72 | 79,93 | 59,40 | 55,79 | 43,76 |
| BGE-Reasoner-8B | 36,97 | 60,90 | 42,26 | 65,32 | 41,85 | 49,46 | 61,82 |
| RDR-8B, solo consulta raíz | 29,02 | 66,55 | 46,45 | 78,77 | 63,37 | 56,83 | 55,92 |
| RDR-8B, árbol de recovery RDR(4, 3) | 30,84 | 68,13 | 48,04 | 78,88 | 70,79 | 59,34 | 61,13 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~7,57B parámetros, en bfloat16 los pesos ocupan aproximadamente 15 GB, por lo que se requiere al menos ~16 GB de VRAM para una inferencia cómoda sin cuantizar.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, GPUs de 24 GB o más (por ejemplo RTX 4090, A100, H100) son las candidatas razonables para bfloat16.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB requeriría cuantización, cuyos formatos no están documentados.
- Opciones de despliegue: sentence-transformers, el paquete `rdr` (`RecursiveRetriever`), text-embeddings-inference (compatible con endpoints).
- Latencia y throughput: no disponibles. El coste de la búsqueda recursiva RDR(4, 3) escala con el número de estados del árbol (cuatro niveles, tres ramas por estado), pero no se proporcionan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | MuSiQue (R@5) | Avg. single-hop (nDCG@10) | Licencia |
|---|---|---|---|---|---|
| Qwen3-Embedding-8B | ~8B | Embedder denso base | 63,16 | 55,79 | No disponible en la información |
| GRITHopper-7B | ~7B | Búsqueda recursiva propia | 78,55 | No disponible | No disponible en la información |
| BGE-Reasoner-8B | ~8B | Embedder con razonamiento | No disponible | 49,46 | No disponible en la información |
| RDR-8B | 7,57B | Búsqueda recursiva en árbol | 80,14 | 59,34 | Apache 2.0 |

RDR-8B supera a su inicialización Qwen3-Embedding-8B en multi-hop (80,14 frente a 63,16 en MuSiQue) y en la media single-hop (59,34 frente a 55,79), manteniéndose por encima de GRITHopper-7B en las cuatro tareas multi-hop evaluadas y de BGE-Reasoner-8B en la media single-hop, aunque BGE-Reasoner-8B obtiene mejor nDCG@10 en BRIGHT (36,97 frente a 30,84) y en BRIGHT-Pro (61,82 frente a 61,13).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al estar entrenado solo en inglés, hereda los sesgos de su corpus de entrenamiento, que no se detalla.
- Riesgo de alucinación: no aplica de forma directa porque el modelo no genera texto, pero el readout global y la búsqueda en árbol pueden recuperar documentos incorrectos si las instrucciones no están bien alineadas con la tarea.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Embedding-8B, cuya licencia no se detalla en la información proporcionada.
- Caveats para producción: el rendimiento depende de usar la instrucción adecuada (recovery frente a continuation) y de la configuración del árbol RDR(4, 3); el coste computacional de la búsqueda recursiva crece con el número de estados y no se han publicado medidas de latencia o throughput.
- El modelo tiene pocas descargas y likes en el Hub (53 descargas, 3 likes), lo que indica un uso todavía limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/UKPLab/RDR-8B
- Paper (arXiv): https://arxiv.org/abs/2612.18472
- Web del proyecto: https://ukplab.github.io/RecursiveDenseRetrieval/
- Combinaciones de búsqueda y readout: https://ukplab.github.io/RecursiveDenseRetrieval/combinations/
- Código (GitHub): https://github.com/UKPLab/RecursiveDenseRetrieval
- Documentación: https://ukplab.github.io/RecursiveDenseRetrieval/docs/
- Vídeo (YouTube): https://youtu.be/URnn6EVX2gU
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
