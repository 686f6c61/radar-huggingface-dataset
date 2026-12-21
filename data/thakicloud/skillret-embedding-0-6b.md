# ThakiCloud/SKILLRET-Embedding-0.6B

## Resumen

SkillRet-Embedding-0.6B es un modelo de embeddings de frases desarrollado por ThakiCloud, afinado a partir de Qwen/Qwen3-Embedding-0.6B para una tarea muy concreta: la recuperación de habilidades (skills) de agentes de IA a partir de peticiones en lenguaje natural. Dado un texto de usuario, el modelo devuelve los vectores que permiten seleccionar la habilidad o herramienta adecuada dentro de una biblioteca de miles de candidatas, un problema de enrutamiento tipo RAG que aparece en arquitecturas de agentes con catálogos grandes de herramientas.

El modelo tiene 595.776.512 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0, con integración nativa en sentence-transformers. Se entrenó mediante aprendizaje contrastivo (MultipleNegativesRankingLoss) sobre el split de entrenamiento del benchmark SkillRet, con una longitud máxima de secuencia de 8.192 tokens. Su relevancia actual radica en que cubre una carencia habitual de los embedders generalistas: la distinción fina entre habilidades de agente con descripciones y nombres muy parecidos.

La ficha se basa en los datos publicados por el autor en la model card y en el model-index; los resultados de rendimiento corresponden al benchmark SkillRet y no a MTEB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-Embedding-0.6B) |
| Parametros totales | 595.776.512 (aproximadamente 0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del embedder Qwen/Qwen3-Embedding-0.6B, de arquitectura transformer con 0,6B de parámetros. Se entrenó con aprendizaje contrastivo usando MultipleNegativesRankingLoss (InfoNCE) con compartición de negativos entre GPUs. Los datos de entrenamiento provienen del split de entrenamiento del benchmark SkillRet: 127.190 pares consulta-habilidad extraídos de 63.259 consultas y 10.123 habilidades.

El entrenamiento se realizó en 4 GPUs NVIDIA B200 con DDP, con un tamaño de lote efectivo de 384 (96 por dispositivo), tasa de aprendizaje 2e-5, una época, precisión BF16 y una duración aproximada de 6 horas. La longitud máxima de secuencia fue de 8.192 tokens. El modelo emplea un prompt de consulta específico para la tarea de búsqueda de habilidades ("Instruct: Given a skill search query, retrieve relevant skills that match the query\nQuery: "), que debe aplicarse una sola vez y no combinarse con encode_query() ni con prompt_name="query", ya que el prompt guardado en el modelo apunta a búsqueda web.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (pipeline sentence-similarity).
- Recuperación de habilidades de agente a partir de peticiones en lenguaje natural sobre bibliotecas de miles de skills.
- Codificación de consultas y de documentos (habilidades) con normalización de embeddings para búsqueda por producto escalar.
- Soporte de instrucciones mediante prompt de consulta específico para la tarea.
- Capacidad multilingüe: no disponible; el modelo está optimizado para inglés.
- No ejecuta habilidades: solo las recupera.
- Tool calling, agentes multi-paso, visión, audio o modo de razonamiento: no disponibles (es un modelo de embeddings, no generativo).

## Casos de uso

- Enrutamiento de herramientas en agentes LLM: ante una petición del usuario, el modelo codifica la consulta y recupera las k habilidades más similares de un catálogo de miles, permitiendo que el agente seleccione la herramienta correcta antes de invocar al LLM planificador. Es adecuado porque se entrenó específicamente sobre pares consulta-habilidad del benchmark SkillRet.
- Sistemas RAG de documentación de skills: indexar descripciones de habilidades o herramientas internas y recuperar las relevantes para cada consulta, con embeddings normalizados y búsqueda por similitud coseno.
- Selección de plugins o funciones en plataformas de automatización: dado un catálogo de acciones (CI/CD, depuración, despliegue, etc.), recuperar la acción más apropiada para una instrucción del usuario.
- Prefiltrado para reranking: usar el embedder para recuperar un top-k amplio de habilidades y pasar los candidatos a un reranker (por ejemplo, SKILLRET-Reranker-0.6B) para refinar el orden.
- Asistentes de desarrollo con catálogos de tareas: mapear peticiones como "configura un pipeline de CI/CD para mi proyecto Python" a habilidades concretas de un catálogo interno.
- Evaluación y benchmarking de sistemas de recuperación de habilidades: servir como línea base reproducible sobre el split de test de SkillRet (4.392 consultas, 6.006 habilidades).
- Búsqueda semántica en bases de conocimiento de procedimientos: indexar procedimientos operativos o playbooks y recuperar el más adecuado para una consulta.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de SkillRet (4.392 consultas, 6.006 habilidades). No son resultados de MTEB y no están verificados de forma independiente (`verified: false` en el model-index).

| Metrica | @5 | @10 | @15 |
|---|---|---|---|
| NDCG | 0,7902 | 0,8112 | 0,8187 |
| Recall | 0,8238 | 0,8774 | 0,9016 |
| Completeness | 0,7083 | 0,7894 | 0,8265 |
| MAP | 0,7409 | 0,7538 | 0,7570 |
| Precision | 0,2591 | 0,1401 | 0,0962 |

Métricas destacadas en el model-index: ndcg_at_10 = 0,8112, recall_at_10 = 0,8774, map_at_10 = 0,7538.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en FP16/BF16 para los pesos (0,6B parámetros); el repositorio ocupa 1,2 GB. Con cuantización no disponible en la información proporcionada, la estimación se limita a precisión completa/media.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en BF16; el autor indica "single GPU" como escenario por defecto. El entrenamiento se realizó en 4× NVIDIA B200.
- Cabe en GPU de consumo: sí, en GPUs consumer con 4 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4090) en BF16/FP16.
- Opciones de despliegue: sentence-transformers (librería nativa), text-embeddings-inference (tag text-embeddings-inference), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información proporcionada.
- Latencia y throughput estimados: no disponible.
- Versiones de framework de referencia: Python 3.10.12, Sentence Transformers 5.4.1, Transformers 5.5.4, PyTorch 2.7.1+cu128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Embedding-0.6B (este) | 0,6B | 8.192 tokens | Recuperación de skills de agente | apache-2.0 | Hugging Face (ThakiCloud) |
| SKILLRET-Embedding-8B | 7,6B | no disponible | Recuperación de skills de agente | no disponible | Hugging Face (ThakiCloud) |
| SKILLRET-Edge-109M | 109M | no disponible | Recuperación de skills (CPU/on-device) | no disponible | Hugging Face (ThakiCloud) |
| SKILLRET-Edge-22M | 22M | no disponible | Recuperación de skills (huella mínima) | no disponible | Hugging Face (ThakiCloud) |
| SKILLRET-Reranker-0.6B | 0,6B | no disponible | Reranking de top-k | no disponible | Hugging Face (ThakiCloud) |
| Qwen/Qwen3-Embedding-0.6B (base) | 0,6B | no disponible | Embeddings generales | no disponible | Hugging Face (Qwen) |

La familia SkillRet del mismo autor ofrece variantes por tamaño (8B para máxima calidad, 0,6B como opción por defecto en una sola GPU, 109M y 22M para CPU/dispositivo) y un reranker complementario. No se dispone de resultados comparativos de benchmarks entre variantes en la información proporcionada.

## Limitaciones y advertencias

- Optimizado para consultas y habilidades de agente en inglés; el rendimiento en otros idiomas no está garantizado.
- El rendimiento puede degradarse en dominios fuera de la distribución del benchmark SkillRet.
- El modelo recupera habilidades pero no las ejecuta; no es un modelo generativo ni un agente.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`); no son resultados de MTEB.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la recuperación puede devolver habilidades poco relevantes si la consulta está fuera de distribución o si el catálogo contiene descripciones muy similares.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; conviene revisar las obligaciones de la licencia base de Qwen3-Embedding-0.6B.
- Caveat de prompt: el prompt de consulta guardado apunta a búsqueda web; para la tarea de búsqueda de skills debe usarse el prompt explícito indicado en la model card una sola vez y no combinarlo con encode_query() ni con prompt_name="query". Los dos prompts no se han comparado.
- Las métricas de precisión @10 y @15 son bajas (0,1401 y 0,0962), lo que sugiere que el top-k amplio incluye muchos candidatos irrelevantes; conviene combinar con reranking.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Variante 8B: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-8B
- Variante Edge 109M: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M
- Variante Edge 22M: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M
- Reranker 0.6B: https://huggingface.co/ThakiCloud/SKILLRET-Reranker-0.6B
- Colección SkillRet: https://huggingface.co/collections/ThakiCloud/skillret-agent-skill-retrieval-6a9e6ef5b1f1e4eb3954848a
- Paper SkillRet (arXiv:2605.05726): https://arxiv.org/abs/2605.05726
- Paper de cuantización (arXiv:2609.16391): https://arxiv.org/abs/2609.16391
- Dataset: ThakiCloud/SKILLRET
