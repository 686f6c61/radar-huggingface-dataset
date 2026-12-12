# ThakiCloud/SKILLRET-Edge-22M

## Resumen

SKILLRET-Edge-22M es un modelo de embeddings bi-encoder de 22,7 millones de parámetros desarrollado por ThakiCloud, especializado en la recuperación de habilidades (skill retrieval) para agentes. Dado un catálogo de habilidades descritas en lenguaje natural y una petición del usuario, el modelo selecciona la habilidad más adecuada. Se trata de un destilado del modelo profesor `ThakiCloud/SKILLRET-Embedding-0.6B`, diseñado para ejecutarse en CPU junto al propio agente, sin necesidad de GPU.

El modelo parte de la arquitectura BERT de `Snowflake/snowflake-arctic-embed-xs` y se ha afinado mediante destilación de conocimiento con una pérdida InfoNCE multi-positivo. Su tamaño reducido (45,4 MB en fp16, 17,0 MB en int4) lo hace apto para despliegues en dispositivo y en entornos con recursos limitados, manteniendo un NDCG@10 de 75,26 frente al 78,48 del profesor, es decir, un 95,9 % del rendimiento del mismo con una fracción del coste computacional.

Es relevante ahora porque la selección de herramientas y habilidades es un cuello de botella creciente en sistemas de agentes: los catálogos de habilidades crecen y los modelos grandes de embeddings resultan caros de servir. Este modelo demuestra que un bi-encoder de 22M puede resolver la tarea con latencias de milisegundos en CPU, con licencia Apache 2.0 y soporte de cuantización agresiva sin pérdida estadísticamente significativa de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT bi-encoder (base: Snowflake/snowflake-arctic-embed-xs) |
| Parametros totales | 22.713.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el profesor se evaluó con longitud de secuencia 512) |
| Tipos de cuantizacion | fp16, int8/g16, int4/g16, int3/g16; exportación ONNX con pesos INT8 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Dimension de embedding | no disponible |
| Tamano en disco | 45,4 MB (fp16), 28,4 MB (int8), 17,0 MB (int4), 14,2 MB (int3) |
| Repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en BERT, inicializado desde `Snowflake/snowflake-arctic-embed-xs` y afinado mediante destilación de conocimiento desde el profesor `ThakiCloud/SKILLRET-Embedding-0.6B`. El entrenamiento emplea una pérdida InfoNCE multi-positivo con entre uno y tres ejemplos positivos por consulta, un peso de destilación `kd_weight=0.7`, 12 épocas y un schedule de learning rate coseno. La selección de época se realizó sobre un holdout disjunto por habilidad, sin usar nunca el split de test para la selección.

Un aspecto técnico destacable es el contrato de prefijo de consulta: el repositorio incluye `query_prefix.json` con `resolved: ""`, lo que indica que las consultas deben codificarse sin prefijo de instrucción. El autor documenta que mantener la coherencia entre el prefijo usado en entrenamiento y en evaluación es crítico: midió una variación de +8,84 puntos porcentuales en un mismo checkpoint por un desajuste de prefijo, desajuste que además generó un falso resultado en el que la cuantización parecía superar al fp16. El dataset de entrenamiento es `ThakiCloud/SKILLRET`, orientado a catálogos de habilidades con formato SKILL.md.

## Capacidades

- Generación de embeddings de texto para recuperación semántica (feature-extraction).
- Recuperación de habilidades de un catálogo a partir de una petición en lenguaje natural.
- Codificación de consultas y documentos en el mismo espacio vectorial para similitud coseno.
- Ejecución en CPU y en dispositivo (on-device), incluida inferencia local en navegador.
- Cuantización a int8, int4 e int3 con pérdida mínima de calidad (0,12 pp de int4 frente a fp16).
- Exportación a ONNX para despliegue con ONNX Runtime.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints.
- Soporte de sentence-transformers.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento: es exclusivamente un encoder de recuperación.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Selección de habilidades en agentes: dado un catálogo de habilidades SKILL.md y la petición del usuario, el modelo recupera las candidatas más relevantes en milisegundos para que el agente decida cuál invocar; su latencia de 3,1 ms por consulta en EPYC permite hacerlo en cada turno de conversación.
- Enrutamiento de herramientas en asistentes de código: integrar el modelo en un pipeline que mapee la intención del desarrollador a la herramienta o skill adecuada del entorno, con coste despreciable al ejecutarse en la misma CPU del servidor de agentes.
- Búsqueda semántica en documentación de habilidades: indexar descripciones de skills y recuperar las relevantes para una consulta, usando la versión int8 de 28,4 MB para mantener el índice compacto.
- Despliegue en dispositivo y edge: aplicaciones de escritorio o móviles que necesitan recuperación semántica sin conexión, gracias a los 17,0 MB en int4 y a la inferencia en CPU.
- Demo interactiva en navegador: el modelo de 22M se ejecuta localmente en la página del Space sin subir datos, útil para prototipos y validación de catálogos.
- Filtrado previo en pipelines RAG de agentes: actuar como primera etapa de recuperación barata que reduce el conjunto de candidatos antes de un re-ranking con un modelo mayor.
- Servicio de descubrimiento de skills vía MCP: el proyecto Thaki Skill Discovery (CLI + servidor MCP, Apache 2.0) lo usa para exponer búsqueda de habilidades a agentes cliente.

## Benchmarks y rendimiento

Evaluación sobre el split de test público `ThakiCloud/SKILLRET` (4.392 consultas / 6.006 habilidades), métrica NDCG@10:

| Variante | Tamano en disco | NDCG@10 | vs profesor |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (profesor) | 1191,6 MB | 78,48 | — |
| fp16 | 45,4 MB | 75,26 ± 0,45 | 95,9 % |
| int8 / g16 | 28,4 MB | 75,27 ± 0,45 | 95,9 % |
| int4 / g16 | 17,0 MB | 75,14 ± 0,45 | 95,7 % |
| int3 / g16 | 14,2 MB | 73,82 ± 0,46 | 94,1 % |
| base sin entrenar | 90,9 MB | 50,07 ± 0,58 | 63,8 % |

La diferencia entre int4 y fp16 es de 0,12 pp (t pareada de 1,15), no estadísticamente significativa, con una reducción de tamano de 2,7x.

Latencia en CPU (PyTorch, aritmética fp32, 4 hilos):

| Maquina | consulta individual p50 | lote de 32 por elemento |
|---|---|---|
| Apple M4 Pro, 4 hilos | 6,5 ms | 5,11 ms |
| AMD EPYC 9355, 4 hilos | 3,1 ms | 1,25 ms |

Medición separada y no comparable: el profesor de 0,6B exportado a ONNX con pesos INT8, en Apple M4 Pro con ONNX Runtime y longitud de secuencia 512, obtiene p50 de 517,6 ms, p95 de 598,8 ms y p99 de 649,6 ms.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. En GPU cabría en cualquier tarjeta con más de 1 GB de memoria.
- GPU recomendadas: no aplica; cualquier GPU consumer (RTX 3060 o superior) lo ejecutaría con holgura, pero el diseño objetivo es CPU.
- Cabe en GPU consumer: sí, en todas, dado su tamano de 45,4 MB en fp16.
- Despliegue: sentence-transformers, ONNX Runtime, Text Embeddings Inference (TEI), llama.cpp no aplica (no es un modelo generativo), servidor MCP de Thaki Skill Discovery.
- Latencia: 3,1 ms por consulta en AMD EPYC 9355 y 6,5 ms en Apple M4 Pro (p50, 4 hilos); 1,25 ms por elemento en lote de 32 en EPYC.
- Memoria: el checkpoint distribuido en BF16 ocupa 1191,6 MB para el profesor; el estudiante en fp16 ocupa 45,4 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 (SKILLRET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Edge-22M | 22,7M | no disponible | 75,26 | Apache 2.0 | Hugging Face, ONNX |
| SKILLRET-Embedding-0.6B (profesor) | ~600M | no disponible | 78,48 | no disponible | Hugging Face |
| Snowflake/snowflake-arctic-embed-xs (base) | 22,7M | no disponible | 50,07 (sin entrenar) | Apache 2.0 | Hugging Face |
| BM25 | no aplica | no aplica | no disponible (el autor indica que en ToolRet el modelo no supera a BM25) | no aplica | ubicuo |

## Limitaciones y advertencias

- Ámbito restringido: el modelo está diseñado para catálogos de habilidades estilo SKILL.md; en recuperación general de herramientas (por ejemplo, ToolRet) no supera a BM25 ni a embedders mayores, según el propio autor.
- Solo inglés: el modelo declara únicamente el idioma inglés.
- Contrato de prefijo de consulta: las consultas deben codificarse sin prefijo de instrucción; un desajuste entre entrenamiento y evaluación puede provocar variaciones de hasta 8,84 pp y resultados engañosos.
- Riesgo de recuperación errónea: al ser un modelo de recuperación, puede devolver habilidades semánticamente próximas pero incorrectas; conviene combinar con re-ranking o umbrales de similitud.
- Sin capacidades generativas: no puede razonar, llamar herramientas ni generar texto; es exclusivamente un encoder.
- Longitud de contexto no documentada: no se especifica la ventana máxima; el profesor se evaluó con secuencia 512, pero no se confirma para el estudiante.
- Cambios en la model card: el autor corrigió en septiembre y noviembre de 2026 cifras previas (el profesor pasó de 80,82 a 78,48 NDCG@10 y el tamano de 605 MB a 1191,6 MB), por lo que resultados citados de versiones anteriores de la ficha deben interpretarse con cautela.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- Madurez: solo 158 descargas y 0 likes en el momento de la consulta; ecosistema y validación externa limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M
- Blog de ingeniería (inglés): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog de ingeniería (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Repositorio Thaki Skill Discovery: https://github.com/ThakiCloud/thaki-skill-discovery
- Demo en navegador (Space): https://huggingface.co/spaces/ThakiCloud/skill-discovery-demo
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Modelo profesor: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-xs
- Papers citados en los tags: arXiv 2605.05726 y arXiv 2609.16391 (no se dispone de título ni contenido en la información proporcionada)
