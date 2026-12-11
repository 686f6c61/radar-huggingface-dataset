# UKPLab/RDR-8B

## Resumen

RDR-8B (Recursive Dense Retrieval) es un modelo de embeddings de 7.567 millones de parámetros desarrollado por UKP Lab (TU Darmstadt) en colaboración con hessian.AI, IIIT Delhi, Cohere y CAIDAS (JMU Würzburg). Se construye mediante fine-tuning sobre Qwen/Qwen3-Embedding-8B y resuelve un problema concreto: la recuperación multi-salto (multi-hop retrieval) sin necesidad de un LLM en el bucle. El encoder lee los documentos ya observados y genera el embedding de la siguiente consulta, de modo que la recuperación se convierte en un proceso recursivo sobre un índice fijo.

La innovación central es que un único operador condicionado por instrucción cubre dos comportamientos: con la instrucción de recuperación (recovery) refina consultas de un solo salto, y con la instrucción de continuación (continuation) sigue cadenas de evidencia multi-salto. Los documentos se codifican una sola vez, como texto plano sin instrucción, y solo el lado de la consulta se mueve. La búsqueda por defecto, RDR(4, 3), construye un árbol de cuatro niveles con tres ramas por estado y aplica una lectura global que puntúa cada candidato con todos los estados del árbol.

El modelo es relevante porque demuestra que la recuperación iterativa de calidad puede lograrse con un encoder denso de 8B sin invocar un LLM generador en cada paso, lo que reduce coste y latencia en pipelines RAG multi-salto. Sin la búsqueda recursiva, RDR-8B funciona como un sentence-transformers convencional (estado raíz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso (base Qwen3-Embedding-8B) |
| Parametros totales | 7.567.295.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | estados de hasta 4.096 tokens (configuración de evaluación) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; repo de 15,1 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

RDR-8B es un encoder transformer denso derivado por fine-tuning de Qwen3-Embedding-8B. El modelo mapea un objetivo de recuperación (instrucción más consulta) junto con los documentos observados hasta el momento al embedding denso de la siguiente consulta. La codificación repetida y las búsquedas sobre un índice fijo construyen un árbol de recuperación, y la lectura global puntúa cada candidato por sus scores en todos los estados del árbol, no solo en la ruta seleccionada.

El entrenamiento se orienta a instrucciones: el mismo operador se comporta de forma distinta según la instrucción recibida (recovery para un salto, continuation para multi-salto). Los documentos se indexan una sola vez como texto plano sin instrucción, lo que mantiene el índice estático mientras solo se mueve el lado de la consulta. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esos datos figuran como no disponibles. La evaluación se realizó con sentence-transformers 5, cargando el modelo con las frecuencias rotatorias en float32 (la carga estándar queda dentro de un coseno de 0,9998 de los embeddings exactos).

## Capacidades

- Recuperación densa de un solo salto (single-hop) con instrucción específica de la tarea.
- Recuperación multi-salto mediante cadenas de evidencia (continuation).
- Refinamiento recursivo de consultas (recovery) sobre un índice fijo.
- Búsqueda en árbol con lectura global (RDR(4, 3) por defecto: cuatro niveles, tres ramas por estado).
- Funcionamiento como embedder sentence-transformers estándar sin búsqueda recursiva (estado raíz).
- Seguimiento de instrucciones de recuperación (instruction-following) con instrucciones por tarea.
- Similitud semántica entre consultas y documentos.
- Capacidades de agente: la model card menciona skills para agentes en Claude Code (contenido truncado en la información disponible).
- Idiomas: únicamente inglés.

## Casos de uso

- RAG multi-salto en producción: el modelo encadena recuperaciones sobre un índice fijo sin invocar un LLM generador en cada paso, lo que reduce coste y latencia frente a pipelines con LLM en el bucle.
- Preguntas que requieren composición de evidencia: preguntas tipo MuSiQue o FanOutQA donde la respuesta exige reunir documentos de varias fuentes; RDR(4, 3) alcanza Recall@5 de 80,14 en MuSiQue.
- Búsqueda agéntica: integración como skill de agente (Claude Code) para que el agente planifique recuperaciones sucesivas con instrucciones de recovery y continuation.
- Recuperación sobre corpus estático de gran tamaño: al codificar los documentos una sola vez como texto plano, el índice no se recalcula entre consultas, lo que abarata el mantenimiento.
- Búsqueda en dominios técnicos y de herramientas: con instrucción de tarea alcanza 48,04 nDCG@10 en ToolRet y 78,88 en CoIR, útil para documentación de APIs y código.
- Recuperación conversacional: 70,79 nDCG@10 en TopiOCQA, adecuado para asistentes que resuelven consultas dependientes del historial.
- Sustitución directa de embedders en pipelines existentes: como sentence-transformers estándar (estado raíz) puede reemplazar a Qwen3-Embedding-8B en sistemas ya montados sin cambios de infraestructura.

## Benchmarks y rendimiento

Recuperación multi-salto, Recall@5 (tabla 1 del paper):

| Modelo | MuSiQue | BrowseComp-Plus | FanOutQA | FRAMES |
|---|---:|---:|---:|---:|
| Qwen3-Embedding-8B (inicialización) | 63,16 | 14,70 | 26,79 | 67,80 |
| GRITHopper-7B (su propia búsqueda recursiva) | 78,55 | 12,98 | 31,96 | 74,08 |
| RDR-8B, solo consulta raíz | 58,51 | 16,87 | 28,63 | 66,77 |
| RDR-8B, árbol RDR(4, 3) | 80,14 | 25,28 | 37,78 | 77,41 |

Recuperación de un solo salto, nDCG@10 (BRIGHT-Pro: α-nDCG@10; tabla 2 del paper):

| Modelo | BRIGHT | NanoBEIR | ToolRet | CoIR | TopiOCQA | Media | BRIGHT-Pro |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-Embedding-8B | 23,17 | 71,74 | 44,72 | 79,93 | 59,40 | 55,79 | 43,76 |
| BGE-Reasoner-8B | 36,97 | 60,90 | 42,26 | 65,32 | 41,85 | 49,46 | 61,82 |
| RDR-8B, solo consulta raíz | 29,02 | 66,55 | 46,45 | 78,77 | 63,37 | 56,83 | 55,92 |
| RDR-8B, árbol de recovery RDR(4, 3) | 30,84 | 68,13 | 48,04 | 78,88 | 70,79 | 59,34 | 61,13 |

## Requisitos de hardware

- Los pesos ocupan aproximadamente 16 GB en bfloat16 (repo de 15,1 GB).
- Estados de hasta 4.096 tokens requieren una GPU con 40 GB o más de VRAM.
- La configuración de batch del paper empleó GPUs de 80 GB (por ejemplo, A100 80 GB o H100 80 GB).
- No cabe en GPUs de consumo típicas (RTX 4090 de 24 GB) para estados de 4.096 tokens; la model card no documenta configuraciones con cuantización.
- Despliegue compatible con sentence-transformers 5 y con text-embeddings-inference (tag endpoints_compatible); también con el paquete `rdr` para la búsqueda recursiva.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MuSiQue R@5 | Media single-hop nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RDR-8B | 7,57B | 4.096 tokens (estados) | 80,14 | 59,34 | Apache 2.0 | Hugging Face (UKPLab) |
| Qwen3-Embedding-8B | 8B | no disponible | 63,16 | 55,79 | no disponible en la información | Hugging Face (Qwen) |
| GRITHopper-7B | 7B | no disponible | 78,55 | no disponible | no disponible en la información | no disponible en la información |
| BGE-Reasoner-8B | 8B | no disponible | no disponible | 49,46 | no disponible en la información | no disponible en la información |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de rendimiento multilingüe.
- En recuperación de un solo salto sin búsqueda recursiva, rinde por debajo de Qwen3-Embedding-8B en NanoBEIR y CoIR; la ganancia depende de activar el árbol.
- En BRIGHT-Pro (α-nDCG@10) queda por debajo de BGE-Reasoner-8B (61,13 frente a 61,82) y muy por debajo en BRIGHT (30,84 frente a 36,97).
- El rendimiento óptimo exige la búsqueda en árbol RDR(4, 3) y la lectura global, lo que multiplica el coste computacional frente a una codificación única.
- Requiere cargar las frecuencias rotatorias en float32 para reproducir la evaluación exacta; la carga estándar introduce una desviación de hasta 0,0002 en coseno.
- Los requisitos de VRAM (40-80 GB) limitan su despliegue en hardware de consumo.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un encoder de recuperación, el riesgo se traslada al generador que consuma los documentos recuperados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Embedding-8B.
- Modelo recién publicado (creado el 11 de diciembre de 2026) con 0 descargas y 0 likes; ecosistema y validación comunitaria aún incipientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UKPLab/RDR-8B
- Sitio web del proyecto: https://ukplab.github.io/RecursiveDenseRetrieval/
- Documentación (API y guías): https://ukplab.github.io/RecursiveDenseRetrieval/docs/
- Repositorio de código: https://github.com/UKPLab/RecursiveDenseRetrieval
- Vídeo en YouTube: https://youtu.be/URnn6EVX2gU
- Comparativa de combinaciones búsqueda × lectura: https://ukplab.github.io/RecursiveDenseRetrieval/combinations/
- Documentación de estados y prompts: https://ukplab.github.io/RecursiveDenseRetrieval/docs/concepts/states/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
