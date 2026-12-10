# ThakiCloud/SKILLRET-Reranker-0.6B

## Resumen

SkillRet-Reranker-0.6B es un modelo de reranking (cross-encoder) especializado en la recuperación de skills para agentes LLM. Lo desarrolla ThakiCloud y se obtiene por fine-tuning de Qwen/Qwen3-Reranker-0.6B sobre el split de entrenamiento del benchmark SkillRet. Su función es puntuar pares (petición del usuario, documento de skill) y ordenar los candidatos que devuelve un recuperador de primera etapa, como SkillRet-Embedding-0.6B o SkillRet-Embedding-8B.

El modelo resuelve un problema concreto en pipelines de agentes: cuando un agente debe seleccionar entre miles de skills disponibles (herramientas, procedimientos o documentos SKILL.md), un embedding de primera etapa recupera un conjunto amplio de candidatos y este reranker decide cuáles son realmente relevantes. Con 595.776.512 parámetros y una interfaz de scoring heredada de Qwen3-Reranker (probabilidad del token `yes` frente a `no`), se posiciona como una segunda etapa ligera y desplegable en CPU.

Es relevante ahora porque la familia SkillRet apuesta por modelos pequeños que funcionan sin GPU: la recuperación de skills en agentes es una tarea de alto volumen y baja latencia que no justifica modelos de 8B en cada consulta. El modelo se publica bajo licencia Apache 2.0 y está documentado en el informe técnico SkillRet (arXiv:2605.05726).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) configurado como cross-encoder de scoring |
| Parámetros totales | 595.776.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el ejemplo de uso (max_length) |
| Tipos de cuantización | no disponible (pesos en safetensors, bfloat16 en el ejemplo) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 1,2 GB |
| Pipeline | text-ranking |
| Modelo base | Qwen/Qwen3-Reranker-0.6B |
| Dataset de entrenamiento | ThakiCloud/SKILLRET |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Reranker-0.6B, un transformer decoder-only que se emplea como cross-encoder: se concatenan instrucción, consulta y documento en una plantilla de chat de Qwen, y la puntuación de relevancia se obtiene de la probabilidad relativa de los tokens `yes` y `no` en la última posición. La plantilla incluye etiquetas think vacías antes de la respuesta, tal como espera el modelo base.

El fine-tuning se realizó sobre el split de entrenamiento del benchmark SkillRet, con 63.259 consultas y 10.123 skills, usando entropía cruzada binaria sobre P(`yes`) para cada par consulta-skill. Los negativos duros se minaron a partir de cuatro recuperadores (SkillRet-Embedding-0.6B, SkillRet-Embedding-8B, Qwen3-Embedding-8B y harrier-oss-v1-0.6b): se fusionaron los rangos 21-60 de cada uno en un pool de candidatos no relevantes y se muestrearon 15 negativos por positivo. Cada skill se representa como `name | description | SKILL.md body`, la misma representación que usan los modelos de embedding de la familia.

## Capacidades

- Reranking de pares consulta-skill: devuelve una puntuación de relevancia en [0, 1] por cada par, lista para ordenar candidatos.
- Segunda etapa en pipelines de recuperación: diseñado para reordenar el top-20 devuelto por un retriever de primera etapa.
- Comprensión de peticiones de usuario en lenguaje natural y de documentos de skill estructurados (nombre, descripción y cuerpo SKILL.md).
- Scoring por lotes: la función de ejemplo procesa una lista de documentos por consulta en una sola pasada.
- Integración con Transformers mediante AutoModelForCausalLM y AutoTokenizer.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido: es un modelo de ranking, no un generador de propósito general.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Selección de herramientas en agentes LLM: tras recuperar 20-60 skills candidatas con un embedding, el reranker las reordena para que el agente invoque la más adecuada; su tamaño de 0,6B permite ejecutarlo en cada turno sin penalizar la latencia.
- Enrutado de peticiones en plataformas de skills: en un catálogo de miles de skills (el benchmark evalúa sobre 6.006), el modelo decide qué skill responde mejor a cada consulta entrante antes de derivarla al ejecutor correspondiente.
- Despliegue en CPU para servicios de alto volumen: al ser un modelo pequeño, puede servirse en infraestructura sin GPU, lo que abarata la etapa de reranking en sistemas con muchas consultas por segundo.
- Filtrado de ruido en recuperación híbrida: combinado con Qwen3-Embedding-8B o SkillRet-Embedding-8B como primera etapa, corrige falsos positivos que el embedding coloca en posiciones altas.
- Construcción de asistentes de documentación interna: dado un repositorio de procedimientos (SKILL.md), el modelo puntúa qué documento responde a la pregunta del empleado y permite mostrar los tres primeros con confianza calibrada.
- Evaluación y depuración de pipelines de agentes: sus puntuaciones permiten medir si la primera etapa recupera los candidatos correctos y aislar si un fallo viene del retriever o del selector final.
- Prototipado rápido de sistemas RAG de skills: la interfaz de scoring es idéntica a la de Qwen3-Reranker, por lo que se puede sustituir el modelo base por este fine-tuning sin cambiar el código de integración.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de evaluación de SkillRet (4.392 consultas, 6.006 skills), rerankeando el top-20 de SkillRet-Embedding-8B. No son resultados de MTEB y no están verificados de forma independiente.

| Métrica | Valor |
|---|---|
| nDCG@5 | 0,8610 |
| nDCG@10 | 0,8774 |
| nDCG@15 | 0,8821 |
| Recall@5 | 0,8928 |
| Recall@10 | 0,9357 |
| Recall@15 | 0,9510 |
| Completeness@5 | 0,8206 |
| Completeness@10 | 0,8896 |
| Completeness@15 | 0,9128 |

Latencia declarada: aproximadamente 0,8 s por consulta al repuntuar 20 candidatos en una GPU B200.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 1,2 GB de pesos más overhead de activaciones y KV cache; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna; el autor reporta 0,8 s por consulta con 20 candidatos en una B200. En RTX 4090, A100 o H100 el rendimiento será sobradamente suficiente para uso interactivo.
- CPU: el modelo está pensado para ejecutarse en CPU según el blog de ingeniería de ThakiCloud; el throughput exacto en CPU no está disponible.
- Despliegue: Transformers (probado en la model card), con posibilidad de exportar a otros runtimes; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, por lo que deben validarse.
- Cuantización: no se publican variantes GGUF ni cuantizadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| SkillRet-Reranker-0.6B | 0,6B | 8.192 tokens (ejemplo) | Reranking de skills | Apache 2.0 | Fine-tune de Qwen3-Reranker-0.6B sobre SkillRet |
| Qwen3-Reranker-0.6B | 0,6B | no disponible | Reranking general | Apache 2.0 | Modelo base; interfaz de scoring idéntica |
| SkillRet-Embedding-0.6B | 0,6B | no disponible | Recuperación de primera etapa | no disponible | Bi-encoder; complementario, no sustituto |
| SkillRet-Embedding-8B | 7,6B | no disponible | Recuperación de primera etapa | no disponible | Mayor coste; el reranker evalúa su top-20 |

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente este idioma, por lo que el rendimiento en castellano u otros idiomas no está validado.
- Dominio restringido: está entrenado para recuperación de skills de agentes; su comportamiento en reranking genérico (búsqueda web, RAG de documentos) no se ha evaluado.
- Métricas no verificadas: los resultados del model-index están marcados como no verificados y provienen del propio autor; no hay comparación independiente con otros rerankers.
- Riesgo de alucinación bajo: al ser un cross-encoder de scoring no genera texto libre, pero puede asignar puntuaciones altas a skills superficialmente similares si el solapamiento léxico es alto.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre un benchmark sintético o curado de skills, puede heredar los sesgos de su composición.
- Dependencia de la primera etapa: su calidad está acotada por el top-20 que recibe; si el retriever no incluye la skill correcta, el reranker no puede recuperarla.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset SkillRet si se redistribuye el modelo entrenado.
- Sin soporte documentado para cuantización ni para servidores de inferencia de alto rendimiento; en producción habría que validar el pipeline de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Reranker-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Recuperador de primera etapa 0.6B: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Recuperador de primera etapa 8B: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-8B
- Colección de la familia SkillRet: https://huggingface.co/collections/ThakiCloud/skillret-agent-skill-retrieval-6a9e6ef5b1f1e4eb3954848a
- Dataset SkillRet: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Informe técnico (arXiv): https://arxiv.org/abs/2605.05726
- Blog de ingeniería (inglés): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog de ingeniería (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
