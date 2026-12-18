# UKPLab/RDR-8B

## Resumen

RDR-8B (Recursive Dense Retrieval) es un modelo de embeddings de 7.567.295.488 parámetros desarrollado por UKP Lab (TU Darmstadt) junto con hessian.AI, IIIT Delhi, Cohere y CAIDAS (JMU Würzburg), afinado a partir de Qwen/Qwen3-Embedding-8B. Resuelve un problema concreto de recuperación de información: la recuperación multi-salto (multi-hop), donde la evidencia necesaria para responder una pregunta está repartida en varios documentos que deben encadenarse. En lugar de invocar un LLM en el bucle para reformular la consulta en cada salto, RDR-8B es un único encoder denso que lee los documentos ya observados y genera el embedding de la siguiente consulta.

La innovación clave es un operador recursivo condicionado por instrucción que se comporta de dos maneras: con la instrucción de *recovery* refina consultas de un solo salto, y con la de *continuation* sigue cadenas de evidencia multi-salto. El índice documental es fijo (los documentos se codifican una sola vez, sin instrucción) y solo se mueve el lado de la consulta, lo que permite construir un árbol de recuperación con un *readout* global que puntúa todos los candidatos por sus puntuaciones en todos los estados del árbol. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (encoder de embeddings), afinado desde Qwen/Qwen3-Embedding-8B |
| Parametros totales | 7.567.295.488 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el quickstart usa bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 15,1 GB) |

## Arquitectura y entrenamiento

RDR-8B es un encoder denso derivado por fine-tuning de Qwen3-Embedding-8B. Su particularidad no es la arquitectura de la red en si, sino el protocolo de uso: el modelo mapea un objetivo de recuperación (instrucción + consulta) junto con los documentos observados hasta el momento al embedding denso de la consulta del siguiente paso. La codificación repetida y las búsquedas en un índice fijo construyen un árbol de recuperación; el *readout* global ordena cada candidato según sus puntuaciones a lo largo de todos los estados del árbol, no solo por la ruta seleccionada. La búsqueda por defecto, RDR(4, 3), tiene cuatro niveles y tres ramas por estado.

El modelo se entrena con instrucciones diferenciadas que inducen dos comportamientos con un mismo operador: *recovery* para refinar consultas de un solo salto y *continuation* para seguir cadenas de evidencia multi-salto. Sin la búsqueda recursiva, RDR-8B funciona como un sentence-transformers convencional (el estado raíz). No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de embeddings densos para similitud semántica y recuperación de documentos (pipeline `sentence-similarity` / `feature-extraction`).
- Recuperación multi-salto recursiva: encadena consultas usando la evidencia ya recuperada sin LLM en el bucle.
- Recuperación de un solo salto con instrucciones específicas de tarea (instrucciones de benchmark disponibles en `rdr.instructions`).
- Seguimiento de instrucciones (*instruction-following*) para condicionar el comportamiento del encoder.
- Búsqueda en árbol con *readout* global: puntúa todos los candidatos retenidos por todos los estados del árbol.
- Integración directa como embedder estándar de sentence-transformers (estado raíz).
- Idiomas: únicamente inglés.

## Casos de uso

- Recuperación multi-salto en asistentes de preguntas y respuestas: el modelo encadena la evidencia de varios documentos (por ejemplo, MuSiQue o FRAMES) con RDR(4, 3) y un *readout* global, superando a la recuperación de un solo salto sin necesidad de un LLM intermedio.
- Búsqueda agéntica de evidencia en corpus documentales: con la instrucción de *continuation*, el encoder sigue cadenas de evidencia en un índice fijo codificado una sola vez, lo que reduce el coste frente a pipelines que reformulan con un LLM en cada salto.
- Recuperación de un solo salto con instrucciones por tarea: usando `prompts="single-hop"` y la instrucción del benchmark (BRIGHT, NanoBEIR, ToolRet, CoIR, TopiOCQA), el modelo se comporta como un retriever denso de propósito general.
- Búsqueda en bases de conocimiento técnico o científico: el buen rendimiento en BRIGHT (razonamiento intensivo en recuperación) lo hace adecuado para consultas que requieren razonamiento sobre el documento recuperado.
- Integración en pipelines de RAG existentes: al ser un modelo sentence-transformers con pesos safetensors, puede sustituir al embedder base (Qwen3-Embedding-8B) sin cambiar la infraestructura de indexación.
- Despliegue como endpoint de embeddings: es compatible con text-embeddings-inference y con endpoints del Hub, lo que permite servirlo como servicio de similitud semántica.
- Recuperación sobre índices ya construidos: el índice documental es fijo (documentos codificados sin instrucción), por lo que se puede reutilizar el mismo índice para consultas de un salto y multi-salto.

## Benchmarks y rendimiento

Recuperación multi-salto, Recall@5 (tabla 1 del paper):

| Modelo | MuSiQue | BrowseComp-Plus | FanOutQA | FRAMES |
|---|---:|---:|---:|---:|
| Qwen3-Embedding-8B (inicialización) | 63,16 | 14,70 | 26,79 | 67,80 |
| GRITHopper-7B (su propia búsqueda recursiva) | 78,55 | 12,98 | 31,96 | 74,08 |
| RDR-8B, solo consulta raíz | 58,51 | 16,87 | 28,63 | 66,77 |
| RDR-8B, árbol RDR(4, 3) | 80,14 | 25,28 | 37,78 | 77,41 |

Recuperación de un solo salto, nDCG@10 (BRIGHT-Pro: α-nDCG@10; tabla 2 del paper):

| Modelo | BRIGHT | NanoBEIR | ToolRet | CoIR | TopiOCQA | Avg. | BRIGHT-Pro |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-Embedding-8B | 23,17 | 71,74 | 44,72 | 79,93 | 59,40 | 55,79 | 43,76 |
| BGE-Reasoner-8B | 36,97 | 60,90 | 42,26 | 65,32 | 41,85 | 49,46 | 61,82 |
| RDR-8B, solo consulta raíz | 29,02 | 66,55 | 46,45 | 78,77 | 63,37 | 56,83 | 55,92 |
| RDR-8B, árbol de recovery RDR(4, 3) | 30,84 | 68,13 | 48,04 | 78,88 | 70,79 | 59,34 | 61,13 |

Notas de evaluación: MuSiQue acredita párrafos de apoyo; FanOutQA y FRAMES, cualquier pasaje de un grupo de fuentes relevante; BrowseComp-Plus, sus documentos de evidencia (`qrel_evidence`, según su evaluador oficial), no el conjunto gold más pequeño. El ajuste de evidencia es el más exigente (apéndices A.1 y A.3 del paper).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo de 7,57 mil millones de parámetros ocupa aproximadamente 15 GB en bfloat16 (tamaño del repo: 15,1 GB); la cuantización reduciría ese requisito, pero no se documentan formatos cuantizados.
- GPU recomendadas: no disponible. Por tamaño de modelo, encaja en GPUs de 24 GB o más (por ejemplo, RTX 4090 o A100 40/80 GB) en bfloat16, aunque el autor no publica requisitos específicos.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño de pesos en bfloat16 (~15 GB) es compatible con GPUs de consumo de 24 GB.
- Opciones de despliegue: sentence-transformers (con `torch_dtype="bfloat16"`), librería `rdr` (`RecursiveRetriever` para búsqueda recursiva) y text-embeddings-inference; el Hub lo marca como compatible con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MuSiQue R@5 | BRIGHT nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RDR-8B (árbol RDR(4, 3)) | 7,57 B | No disponible | 80,14 | 30,84 | Apache 2.0 | Hugging Face (UKPLab/RDR-8B) |
| Qwen3-Embedding-8B | No disponible | No disponible | 63,16 | 23,17 | No disponible en la información | Hugging Face (base de RDR-8B) |
| GRITHopper-7B | 7 B (según nombre) | No disponible | 78,55 | No disponible | No disponible en la información | No disponible en la información |
| BGE-Reasoner-8B | 8 B (según nombre) | No disponible | No disponible | 36,97 | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al estar entrenado solo en inglés, su comportamiento en otros idiomas no está validado.
- Riesgo de alucinación: es un modelo de embeddings, no genera texto; el riesgo se traslada a los sistemas que consumen sus recuperaciones (evidencia irrelevante o incompleta).
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; no se indican restricciones adicionales.
- Caveats para producción: el rendimiento multi-salto depende de usar la búsqueda recursiva con el *readout* global (RDR(4, 3)); con solo la consulta raíz, RDR-8B rinde por debajo de su inicialización Qwen3-Embedding-8B en MuSiQue (58,51 frente a 63,16). El índice documental debe codificarse sin instrucción y mantenerse fijo. Las métricas de multi-salto dependen del criterio de acreditación de evidencia descrito en el paper.

## Enlaces

- Hugging Face: https://huggingface.co/UKPLab/RDR-8B
- Paper (arXiv): https://arxiv.org/abs/2612.18472
- Web del proyecto: https://ukplab.github.io/RecursiveDenseRetrieval/
- Comparativa de combinaciones búsqueda × readout: https://ukplab.github.io/RecursiveDenseRetrieval/combinations/
- Código (GitHub): https://github.com/UKPLab/RecursiveDenseRetrieval
- Documentación (API y guías): https://ukplab.github.io/RecursiveDenseRetrieval/docs/
- Vídeo (YouTube): https://youtu.be/URnn6EVX2gU
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
