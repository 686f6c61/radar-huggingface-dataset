# ThakiCloud/SKILLRET-Embedding-0.6B

## Resumen

SkillRet-Embedding-0.6B es un modelo de embeddings de frases desarrollado por ThakiCloud, afinado a partir de Qwen/Qwen3-Embedding-0.6B para una tarea muy concreta: la recuperación de habilidades (skills) de agentes a partir de peticiones en lenguaje natural. El problema que resuelve es el enrutamiento de herramientas en agentes LLM: dado un catálogo de miles de skills descritas textualmente, el modelo devuelve las más relevantes para una consulta dada, en un esquema RAG de recuperación semántica. Es relevante porque el enrutamiento de herramientas a escala es un cuello de botella habitual en arquitecturas de agentes, y este modelo ofrece una alternativa compacta y desplegable en una sola GPU frente a soluciones propietarias.

El modelo tiene 595.776.512 parámetros (aproximadamente 0,6B) y una longitud máxima de secuencia de 8.192 tokens durante el entrenamiento. Se distribuye bajo licencia Apache 2.0, en formato safetensors, con la librería sentence-transformers, y está pensado para uso en inglés. Forma parte de una familia de variantes que cubre desde 22M hasta 7,6B de parámetros, además de un reranker de 0,6B.

La model card es explícita sobre el alcance de sus métricas: los resultados publicados corresponden al split de test del benchmark SkillRet y no son resultados MTEB. El modelo recupera skills, pero no las ejecuta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso (derivado de Qwen3-Embedding-0.6B) |
| Parametros totales | 595.776.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existen variantes cuantizadas de la familia, ver arXiv:2609.16391) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

Se trata de un fine-tuning de un encoder transformer denso, Qwen3-Embedding-0.6B, orientado a similitud semántica mediante aprendizaje contrastivo. La pérdida empleada es MultipleNegativesRankingLoss (InfoNCE) con compartición de negativos entre GPUs. El entrenamiento se realizó sobre el split de entrenamiento del benchmark SkillRet: 127.190 pares consulta-skill, derivados de 63.259 consultas y 10.123 skills. Se usaron 4 GPUs NVIDIA B200 con DDP, batch efectivo de 384 (96 por dispositivo), learning rate de 2e-5, una sola época, precisión BF16 y aproximadamente 6 horas de cómputo. La longitud máxima de secuencia fue de 8.192 tokens.

El modelo utiliza un prefijo de instrucción para las consultas ("Instruct: Given a skill search query, retrieve relevant skills that match the query\nQuery: "), un patrón heredado de la familia Qwen3-Embedding que conviene respetar para reproducir el comportamiento esperado. No se documentan innovaciones arquitectónicas adicionales como decodificación especulativa o atención lineal; la contribución es el dataset y el procedimiento de ajuste, no la arquitectura.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación (pipeline sentence-similarity).
- Recuperación de skills de agente a partir de consultas en lenguaje natural, en esquema RAG.
- Codificación de consultas y de documentos (skills) en el mismo espacio vectorial, con normalización de embeddings para usar producto escalar como similitud coseno.
- Manejo de entradas largas de hasta 8.192 tokens, útil para descripciones de skills extensas.
- Soporte de instrucciones mediante prefijo textual en las consultas.
- No soporta tool calling, generación de texto, razonamiento multi-paso, visión ni audio: es exclusivamente un modelo de embeddings.
- Capacidad multilingüe limitada: entrenado y optimizado para inglés.

## Casos de uso

- Enrutamiento de herramientas en agentes LLM: dado un catálogo de miles de skills descritas en texto, el agente codifica la petición del usuario y recupera el top-k de skills candidatas antes de decidir qué invocar. El modelo está entrenado exactamente para esta tarea.
- Construcción de índices vectoriales de skills: precomputar los embeddings de las 10.123 (o más) skills del catálogo con `normalize_embeddings=True` y servirlos desde una base vectorial para búsqueda por producto escalar en milisegundos.
- Filtrado previo a un reranker: usar este embedder para reducir de miles de skills a decenas y aplicar después SKILLRET-Reranker-0.6B sobre el top-k, combinando recall alto (0,8774 a @10) con precisión de reordenación.
- Asistentes de descubrimiento de capacidades: interfaces donde el usuario describe lo que quiere hacer y el sistema le muestra las skills o herramientas disponibles más adecuadas, sin ejecutar nada.
- Evaluación y benchmarking de sistemas de agentes: servir como línea base reproducible sobre el split de test de SkillRet (4.392 consultas, 6.006 skills) para comparar pipelines de enrutamiento.
- Despliegue en una sola GPU para prototipos y entornos de desarrollo: con 0,6B de parámetros y pesos en BF16, el modelo cabe holgadamente en GPUs de consumo y permite iterar sobre el catálogo de skills sin infraestructura dedicada.
- Deduplicación y agrupación semántica de descripciones de skills: usar los embeddings para detectar skills solapadas o mal descritas en un catálogo interno antes de publicarlo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del benchmark SkillRet (4.392 consultas, 6.006 skills). No son resultados MTEB y no están verificados de forma independiente según el model-index (`verified: false`).

| Métrica | @5 | @10 | @15 |
|---|---|---|---|
| NDCG | 0,7902 | 0,8112 | 0,8187 |
| Recall | 0,8238 | 0,8774 | 0,9016 |
| Completeness | 0,7083 | 0,7894 | 0,8265 |
| MAP | 0,7409 | 0,7538 | 0,7570 |
| Precision | 0,2591 | 0,1401 | 0,0962 |

Los valores principales reportados en el model-index son NDCG@10 = 0,8112, Recall@10 = 0,8774 y MAP@10 = 0,7538. La precisión baja en @10 y @15 es coherente con un catálogo de 6.006 skills: el número de relevantes por consulta es pequeño en relación con el tamaño del corpus.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2 GB solo para pesos; con activaciones y overhead de runtime, entre 2 y 3 GB en la práctica.
- En FP32: alrededor de 2,4 GB para pesos, con un total estimado de 3 a 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y B200; el entrenamiento original usó 4× B200.
- Cabe en GPU de consumo: sí, en todas las RTX modernas con 6 GB o más, y también en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (referencia), Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference`), endpoints compatibles (tag `endpoints_compatible`), y exportación a ONNX u otros formatos compatibles con sentence-transformers.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia estructural, un encoder de 0,6B con secuencias cortas es apto para servir lotes en una sola GPU, pero no se han publicado cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Embedding-0.6B | 0,6B | 8.192 | Recuperación de skills de agente | Apache 2.0 | Hugging Face |
| SKILLRET-Embedding-8B | 7,6B | no disponible | Recuperación de skills, máxima calidad | no disponible | Hugging Face |
| SKILLRET-Edge-109M | 109M | no disponible | Recuperación de skills en CPU/on-device | no disponible | Hugging Face |
| SKILLRET-Reranker-0.6B | 0,6B | no disponible | Reordenación del top-k de cualquier embedder | no disponible | Hugging Face |

No se dispone de resultados de benchmarks de las variantes 8B, 109M ni del reranker en la información proporcionada, por lo que no es posible comparar rendimiento numérico entre ellas. Tampoco se han proporcionado datos de embedders generalistas comparables (por ejemplo, el propio Qwen3-Embedding-0.6B base) sobre el benchmark SkillRet.

## Limitaciones y advertencias

- Entrenado y optimizado para inglés: el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será inferior.
- El rendimiento puede degradarse en dominios fuera de la distribución del benchmark SkillRet; la evaluación se limita a ese corpus.
- El modelo recupera skills pero no las ejecuta: no sustituye al planificador del agente ni valida que una skill sea segura o adecuada.
- Riesgo de recuperación incorrecta: con precisión @10 de 0,1401 sobre 6.006 skills, el top-k contiene muchos falsos positivos; conviene usar un reranker o umbral de similitud en producción.
- Métricas no verificadas de forma independiente (`verified: false` en el model-index) y limitadas a un único benchmark propiedad de los mismos autores.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3-Embedding-0.6B y citar los artículos correspondientes.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a consultas adversariales.
- El uso de `trust_remote_code=True` en sentence-transformers implica ejecutar código del repositorio; conviene auditar la revisión concreta antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Variante 8B: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-8B
- Variante edge 109M: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M
- Variante edge 22M: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M
- Reranker 0.6B: https://huggingface.co/ThakiCloud/SKILLRET-Reranker-0.6B
- Colección de la familia SkillRet: https://huggingface.co/collections/ThakiCloud/skillret-agent-skill-retrieval-6a9e6ef5b1f1e4eb3954848a
- Paper del benchmark SkillRet: https://arxiv.org/abs/2605.05726
- Paper sobre cuantización de embedders: https://arxiv.org/abs/2609.16391
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
