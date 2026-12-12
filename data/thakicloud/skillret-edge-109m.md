# ThakiCloud/SKILLRET-Edge-109M

## Resumen

SKILLRET-Edge-109M es un modelo de embeddings bi-encoder de 109,5 millones de parámetros desarrollado por ThakiCloud, especializado en la recuperación de habilidades (skill retrieval) para agentes basados en LLM. Su función es seleccionar la habilidad adecuada de un catálogo de tipo SKILL.md a partir de una petición en lenguaje natural, un paso crítico en pipelines de agentes que orquestan múltiples herramientas o skills. Deriva por destilación de conocimiento del modelo profesor ThakiCloud/SKILLRET-Embedding-0.6B, que a su vez se basa en Snowflake/snowflake-arctic-embed-m.

El modelo está diseñado para ejecutarse en CPU junto al agente, con un tamaño de artefacto de 219 MB en fp16 y opciones cuantizadas que bajan hasta 68,4 MB en int3. Sobre la partición de test pública de ThakiCloud/SKILLRET (4.392 consultas y 6.006 skills) alcanza un NDCG@10 de 79,18, ligeramente por encima del profesor (78,48), aunque la model card aclara que no se ha establecido significación estadística para esa diferencia.

Es relevante ahora porque cubre un nicho concreto —la selección de skills en catálogos de agentes— con un coste computacional mínimo y licencia Apache-2.0, lo que permite despliegues en dispositivo y en entornos sin GPU. La model card advierte explícitamente de que en recuperación general de herramientas (por ejemplo, ToolRet) no supera a BM25 ni a embedders de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder (BERT), basado en Snowflake/snowflake-arctic-embed-m |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | max_length=256 en evaluación (no se documenta contexto máximo de entrenamiento) |
| Tipos de cuantizacion | fp16, int8/g16, int4/g16, int3/g16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Pooling | CLS |
| Normalización de embeddings | L2 |
| Tamaño en disco | 219,0 MB (fp16), 136,9 MB (int8), 82,0 MB (int4), 68,4 MB (int3) |
| Prefijo de consulta | ninguno (consultas codificadas sin prefijo, ver query_prefix.json) |

## Arquitectura y entrenamiento

Se trata de un bi-encoder transformer de tipo BERT, inicializado desde Snowflake/snowflake-arctic-embed-m y ajustado mediante destilación de conocimiento desde ThakiCloud/SKILLRET-Embedding-0.6B. El entrenamiento emplea una pérdida InfoNCE multi-positivo con 1 a 3 golds por consulta, un peso de destilación (kd_weight) de 0,7, 12 épocas y un schedule coseno. La selección de época se realizó sobre un holdout disjunto por skills, sin usar la partición de test para la selección.

La innovación principal no está en la arquitectura sino en el contrato de evaluación y en el proceso de destilación hacia un tamaño reducido. La model card documenta que mantener el mismo prefijo de consulta en entrenamiento y evaluación es crítico: un desajuste produjo una variación de +8,84 puntos porcentuales en un mismo checkpoint y generó un resultado espurio en el que la cuantización parecía superar a fp16. El modelo usa pooling CLS y embeddings normalizados L2, con max_length=256 en evaluación.

## Capacidades

- Generación de embeddings de texto para recuperación densa (feature-extraction).
- Recuperación de skills a partir de peticiones en lenguaje natural en catálogos de tipo SKILL.md.
- Ranking de candidatos mediante similitud coseno sobre embeddings normalizados.
- Ejecución en CPU y en dispositivo (on-device), sin necesidad de GPU.
- Compatible con sentence-transformers, ONNX y text-embeddings-inference.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Soporte de cuantización agresiva con pérdida mínima de calidad (int4 sin coste medido, int3 con 1,14 puntos de pérdida).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento; es un modelo puramente de embeddings.

## Casos de uso

- Selección de skills en agentes LLM: dado un catálogo de habilidades descritas en lenguaje natural, el modelo codifica la petición del usuario y recupera las skills más relevantes por similitud coseno, permitiendo al agente decidir qué herramienta invocar sin cargar todo el catálogo en el contexto.
- Despliegue en dispositivo o en el borde: con 68,4 MB en int3 y ejecución en CPU, puede integrarse en asistentes locales o aplicaciones de escritorio donde no hay GPU disponible.
- Enrutamiento de herramientas en pipelines de automatización: el modelo actúa como clasificador de primera etapa que reduce un catálogo amplio a un conjunto pequeño de candidatos antes de un reranker más costoso.
- Servidores MCP y CLI de descubrimiento de skills: la familia SKILLRET se distribuye con Thaki Skill Discovery (CLI y servidor MCP, Apache-2.0), donde este modelo puede servir como motor de recuperación local.
- Indexación y búsqueda semántica de documentación de habilidades: los embeddings permiten construir un índice vectorial de descripciones de skills y consultarlo con latencia baja en CPU.
- Prototipado y evaluación de sistemas de agentes: al ser ligero y de licencia permisiva, facilita experimentos reproducibles de recuperación de skills sin infraestructura GPU.
- Filtrado previo en sistemas RAG de herramientas: combinado con BM25 o un embedder mayor, puede usarse como etapa de recuperación rápida en arquitecturas híbridas.

## Benchmarks y rendimiento

Resultados sobre la partición de test de ThakiCloud/SKILLRET (revisión a050ad2, 4.392 consultas y 6.006 skills), métrica NDCG@10:

| Variante | Tamaño en disco | NDCG@10 | vs profesor |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (profesor) | 1191,6 MB | 78,48 | — |
| fp16 | 219,0 MB | 79,18 ± 0,42 | 100,9% |
| int8 / g16 | 136,9 MB | 79,18 ± 0,42 | 100,9% |
| int4 / g16 | 82,0 MB | 79,21 ± 0,42 | 100,9% |
| int3 / g16 | 68,4 MB | 78,04 ± 0,44 | 99,4% |

Notas de la model card: el ±0,42 es el error estándar de la media del propio modelo sobre consultas, no de la diferencia frente al profesor, y no se realizó un test pareado. La columna "vs profesor" es un cociente simple, no una afirmación de significación. El error estándar de la partición es de aproximadamente ±0,45, por lo que diferencias inferiores a ~1 punto porcentual no deben interpretarse como rankings. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el consumo de memoria es del orden del tamaño del artefacto (219 MB en fp16, 68,4 MB en int3), más overhead del runtime.
- GPU recomendadas: no son necesarias; cualquier GPU consumer (por ejemplo, RTX 4090) puede ejecutarlo con holgura, pero el diseño apunta a CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: sentence-transformers, ONNX Runtime, text-embeddings-inference, y el stack Thaki Skill Discovery (CLI + servidor MCP).
- Latencia y throughput: no se documentan cifras concretas de latencia o throughput en la información disponible; la model card menciona que el modelo de 22M de la familia se ejecuta localmente en el navegador en la demo de Spaces.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NDCG@10 (SkillRet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Edge-109M | 109,5M | 256 (eval) | 79,18 | Apache-2.0 | Hugging Face, ONNX, safetensors |
| SKILLRET-Embedding-0.6B (profesor) | ~0,6B | no disponible | 78,48 | no disponible en la información | Hugging Face |
| Snowflake/snowflake-arctic-embed-m (base) | no disponible | no disponible | no evaluado en SkillRet | no disponible en la información | Hugging Face |
| BM25 | no aplica | no aplica | no disponible (la model card indica que supera a este modelo en recuperación general de herramientas) | no aplica | software |

La model card señala que en recuperación general de herramientas (por ejemplo, ToolRet) este modelo no supera a BM25 ni a embedders de mayor tamaño; los números medidos están en el README del repositorio de Thaki Skill Discovery.

## Limitaciones y advertencias

- Ámbito restringido: diseñado para catálogos de skills de estilo SKILL.md; su ventaja no se traslada a recuperación general de herramientas.
- Solo inglés: la model card declara únicamente el idioma en, sin capacidades multilingües documentadas.
- Contrato de prefijo de consulta: las consultas deben codificarse sin prefijo (resolved: ""); un desajuste entre entrenamiento y evaluación puede alterar los resultados en hasta +8,84 puntos porcentuales.
- Significación estadística: la ventaja de 0,70 puntos sobre el profesor no se ha validado con un test pareado; diferencias inferiores a ~1 punto porcentual no son fiables.
- Divergencia de particiones: la model card de los modelos de referencia de SkillRet reporta una partición de 4.997 consultas y 6.660 skills que no está en el dataset publicado; no deben convertirse resultados entre ambas particiones.
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto, pero puede recuperar skills irrelevantes si la consulta está fuera de distribución.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero debe respetarse la atribución y las condiciones de la licencia.
- Longitud limitada: max_length=256 en evaluación, lo que restringe descripciones de skills o consultas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M
- Blog de ingeniería (inglés): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog de ingeniería (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Repositorio Thaki Skill Discovery: https://github.com/ThakiCloud/thaki-skill-discovery
- Demo en Spaces: https://huggingface.co/spaces/ThakiCloud/skill-discovery-demo
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Modelo profesor: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-m
- Paper SkillRet (arXiv 2605.05726): https://arxiv.org/abs/2605.05726
- Paper adicional (arXiv 2609.16391): https://arxiv.org/abs/2609.16391
