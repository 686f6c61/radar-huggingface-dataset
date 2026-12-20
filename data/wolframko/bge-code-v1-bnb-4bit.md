# wolframko/bge-code-v1-bnb-4bit

## Resumen

`wolframko/bge-code-v1-bnb-4bit` es una version cuantizada a 4 bits del modelo de embeddings de codigo `BAAI/bge-code-v1`, desarrollado por el Beijing Academy of Artificial Intelligence (BAAI) dentro del proyecto FlagEmbedding. La cuantizacion la ha realizado el usuario wolframko mediante la libreria BitsAndBytes, con el objetivo de reducir el peso del repositorio a 1,6 GB y facilitar su despliegue en entornos con memoria limitada.

El modelo original es un embedding de codigo basado en un LLM (arquitectura Qwen2, segun los tags del Hub) que soporta recuperacion de codigo, recuperacion de texto y recuperacion multilingue. Acepta consultas en lenguaje natural en ingles y chino y las mapea contra un corpus de 20 lenguajes de programacion, ademas de mantener capacidades de recuperacion de texto comparables a modelos de embeddings de escala similar.

Su relevancia actual radica en que permite ejecutar un modelo de embeddings de codigo de aproximadamente 888 millones de parametros en formato int4, lo que lo hace viable en GPUs de consumo para tareas de RAG sobre repositorios de codigo, busqueda semantica de fragmentos y sistemas de recuperacion aumentada en pipelines de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder, segun tags del Hub); modelo de embeddings tipo LLM |
| Parametros totales | 888.203.264 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (max_length usado en el ejemplo de la model card) |
| Tipos de cuantizacion | int4 con BitsAndBytes: `bnb_4bit_quant_type=fp4`, `bnb_4bit_use_double_quant=True`, `bnb_4bit_compute_dtype=bfloat16`, `bnb_4bit_quant_storage=int8` |
| Idiomas soportados | Ingles y chino (tags y model card); recuperacion multilingue adicional segun la model card del modelo base (japones, frances, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion bnb 4-bit) |

## Arquitectura y entrenamiento

El modelo base `BAAI/bge-code-v1` es un modelo de embeddings basado en LLM, con arquitectura Qwen2 segun los tags del Hub, disenado para tareas de recuperacion de codigo y texto. Utiliza el pooling del ultimo token (`last_token_pool`) sobre los estados ocultos para generar el embedding, y normaliza los vectores con norma L2. El formato de prompt para consultas sigue la plantilla `<instruct>{instruccion}\n<query>{consulta}`.

La version cuantizada aplica cuantizacion de 4 bits con BitsAndBytes (tipo fp4, doble cuantizacion activada, almacenamiento int8 y computo en bfloat16). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO para el modelo base. La model card del modelo original indica que alcanza rendimiento estado del arte en los benchmarks CoIR y CodeRAG, pero no detalla la metodologia de entrenamiento.

## Capacidades

- Generacion de embeddings de codigo para recuperacion semantica: soporta consultas en lenguaje natural en ingles y chino contra un corpus de 20 lenguajes de programacion.
- Recuperacion de texto: mantiene capacidades comparables a modelos de embeddings de texto de escala similar.
- Recuperacion multilingue: segun la model card del modelo base, cubre idiomas como ingles, chino, japones y frances.
- Soporte de instrucciones para consultas: permite prefijar la consulta con una instruccion de tarea (`<instruct>...\n<query>...`) para adaptar la recuperacion al dominio.
- Integracion con `sentence-transformers`, `FlagEmbedding` y `transformers`.
- Compatible con `text-embeddings-inference` y endpoints del Hub (tags `text-embeddings-inference` y `endpoints_compatible`).
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni agentes: es exclusivamente un modelo de extraccion de caracteristicas (feature-extraction / sentence-similarity).

## Casos de uso

- Busqueda semantica de codigo en repositorios: indexar funciones y fragmentos de codigo en una base vectorial y recuperar los mas relevantes para una consulta en lenguaje natural, aprovechando el soporte de 20 lenguajes de programacion y una ventana de 4096 tokens.
- RAG sobre documentacion tecnica y bases de codigo: construir un pipeline de recuperacion aumentada donde el modelo genera embeddings de consultas y documentos para alimentar a un LLM generador.
- Asistencia a desarrolladores en IDE: dado un comentario o descripcion en lenguaje natural, recuperar implementaciones existentes en el proyecto o en una libreria interna para reutilizarlas.
- Traduccion entre lenguajes de programacion asistida: recuperar fragmentos equivalentes en otro lenguaje mediante similitud semantica entre consultas y codigo.
- Recuperacion de consultas SQL a partir de descripciones en texto: el ejemplo de la model card muestra la recuperacion de sentencias SQL (`DELETE FROM Staff WHERE StaffID = 4;`) a partir de preguntas en lenguaje natural con una instruccion especifica.
- Deduplicacion y agrupacion de codigo: calcular similitudes entre fragmentos para detectar codigo duplicado o casi duplicado en grandes bases de codigo.
- Sistemas de atencion al desarrollador o soporte interno: recuperar respuestas y ejemplos de codigo relevantes en chats tecnicos multi-turno mediante busqueda semantica sobre la base de conocimiento.
- Despliegue en entornos con recursos limitados: al estar cuantizado a 4 bits (repositorio de 1,6 GB), puede ejecutarse en GPUs de consumo para tareas de indexacion y recuperacion en local.

## Benchmarks y rendimiento

La model card del modelo base indica que `BAAI/bge-code-v1` alcanza rendimiento estado del arte en los benchmarks CoIR y CodeRAG, pero la informacion proporcionada no incluye la tabla de resultados numericos (la seccion de evaluacion aparece truncada). No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB de pesos en int4; con overhead de activaciones y contexto de 4096 tokens, se estima un uso de entre 2 y 4 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; para mayor throughput, A100, H100 o L40S en entornos de servidor.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070, RTX 4090, entre otras con 4 GB o mas.
- Opciones de despliegue: `sentence-transformers`, `FlagEmbedding` (`FlagLLMModel`), `transformers` con `AutoModel`, `text-embeddings-inference` y endpoints compatibles del Hub. No se menciona soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `wolframko/bge-code-v1-bnb-4bit` | 888 M (pesos completos) | 4096 tokens | Apache 2.0 | safetensors int4 (bnb) | Version cuantizada del modelo base, repo de 1,6 GB |
| `BAAI/bge-code-v1` | 888 M (pesos completos) | 4096 tokens | Apache 2.0 | safetensors (fp16/bf16) | Modelo base sin cuantizar, mayor precision |
| Otros modelos de embeddings de codigo de escala similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion de precision respecto al modelo base; la model card no cuantifica la perdida de rendimiento en CoIR o CodeRAG.
- La cuantizacion se realizo con la herramienta comunitaria `bnb-my-repo` y el autor es un usuario individual (wolframko), no BAAI; no hay garantias de soporte ni mantenimiento.
- El modelo esta orientado a recuperacion de codigo y texto; no debe usarse para generacion, razonamiento ni tareas conversacionales.
- Los idiomas declarados en los tags son chino e ingles; aunque la model card del modelo base menciona soporte multilingue adicional, la cobertura real en otros idiomas no esta cuantificada en esta ficha.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la recuperacion puede devolver fragmentos irrelevantes si la instruccion de consulta no esta bien disenada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la herramienta de cuantizacion.
- El modelo requiere `trust_remote_code=True` en algunas rutas de carga (FlagEmbedding y sentence-transformers segun los ejemplos), lo que implica ejecutar codigo remoto.
- El repositorio tiene solo 13 descargas y 1 like en el momento de la consulta, lo que indica poca validacion comunitaria.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/wolframko/bge-code-v1-bnb-4bit
- Modelo base: https://huggingface.co/BAAI/bge-code-v1
- Repositorio FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
- Espacio de cuantizacion bnb-my-repo: https://huggingface.co/spaces/bnb-community/bnb-my-repo
- Papers referenciados en los tags: arxiv:2409.15700, arxiv:2402.03216, arxiv:2309.07597 (disponibles en https://arxiv.org/abs/2409.15700, https://arxiv.org/abs/2402.03216 y https://arxiv.org/abs/2309.07597)
