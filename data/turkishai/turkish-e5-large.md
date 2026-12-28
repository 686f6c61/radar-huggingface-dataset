# turkishai/turkish-e5-large

## Resumen

Turkish-e5-large es un modelo de recuperación de pasajes en turco obtenido mediante ajuste fino de intfloat/multilingual-e5-large-instruct sobre diversos conjuntos de datos turcos. Lo publica turkishai como réplica de pesos de ytu-ce-cosmos/turkish-e5-large, desarrollado por el grupo COSMOS AI de la Universidad Técnica de Yıldız (Estambul). El modelo resuelve la tarea de búsqueda semántica y recuperación de pasajes (retrieval) en turco, un idioma con menos recursos que el inglés en el ecosistema de embeddings.

Se trata de un modelo de embeddings de tipo encoder (arquitectura xlm-roberta) con 559.890.432 parámetros y formato safetensors, orientado a `feature-extraction`. Su relevancia actual radica en que permite construir pipelines RAG y motores de búsqueda semántica en turco con un modelo abierto, licencia MIT y el formato de instrucciones del linaje E5-instruct, que admite anteponer una descripción de tarea al query.

El repositorio tiene 38 descargas y 0 likes en el momento de la consulta, fue creado el 24 de diciembre de 2026 y actualizado el 27 de diciembre de 2026. Tamaño del repo: 2,3 GB. El autor recomienda el prefijo de instrucción: "Given a Turkish search query, retrieve relevant passages written in Turkish that best answer the query".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder tipo xlm-roberta (familia E5, base intfloat/multilingual-e5-large-instruct) |
| Parametros totales | 559.890.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-large-instruct, un encoder de tipo Transformer (etiquetado como xlm-roberta) de unos 560 millones de parámetros, ajustado con conjuntos de datos en turco según indica el autor. El paper asociado es "Turkish-e5: E5 Model Enhanced for Turkish with Multi-Positive Contrastive Learning" (Izdas et al., SIU 2025), que describe un ajuste con aprendizaje contrastivo multi-positivo; no se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

La innovación destacable del linaje es el formato de instrucción de E5-instruct: se antepone al query una cadena `Instruct: <descripción de tarea>\nQuery: <consulta>` que condiciona el embedding para la tarea de recuperación. El modelo genera embeddings normalizables (se recomienda `normalize_embeddings=True` y escalar por 100 la similitud coseno, como muestra el ejemplo del autor). No hay datos disponibles sobre RLHF/DPO, decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de embeddings de frases y pasajes en turco para búsqueda semántica y recuperación.
- Tarea principal: passage retrieval / information retrieval en turco, con scores de similitud coseno.
- Soporte de instrucción por tarea mediante el preformato `Instruct:` / `Query:` del linaje E5-instruct.
- Capacidad multilingüe heredada del modelo base (multilingual-e5-large-instruct), aunque el ajuste está orientado al turco; el autor declara solo `tr` como idioma.
- No es un modelo generativo: no produce texto libre, ni soporta tool calling, function calling, agentes ni multi-step reasoning.
- Sin capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think no aplicables).

## Casos de uso

- Búsqueda semántica en turco sobre corpus documentales: indexar pasajes en un vector store y recuperar por similitud coseno con queries en turco; adecuado por el ajuste específico en turco y el tamaño manejable de 560 M de parámetros.
- Sistemas RAG en turco: recuperar los pasajes relevantes de una base de conocimiento turca antes de pasarlos a un LLM generador, usando el prefijo de instrucción recomendado.
- Atención al cliente automatizada: localizar la sección de FAQs o documentación turca que responde a la consulta del usuario antes de generar la respuesta, por ejemplo en el ejemplo de la model card sobre cambios de billete.
- Duplicado y deduplicación de contenido: generar embeddings de pasajes turcos y agrupar documentos semánticamente similares en pipelines de limpieza de datos.
- Clasificación y clusterización semántica: usar los embeddings como features para agrupar noticias, tickets o reseñas en turco sin entrenar clasificadores supervisados.
- Evaluación de calidad de búsqueda (RAG eval): el autor propone evaluar el modelo sobre el dataset mteb/turkish-rag-eval, contando cuántas consultas colocan la respuesta correcta en el top-5.
- Búsqueda interna en base de conocimiento empresarial turca: sustituir búsqueda por palabras clave en un portal interno, con embeddings normalizados y similitud coseno como puntuación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor describe la evaluación cualitativa sobre el dataset mteb/turkish-rag-eval y muestra en la model card puntuaciones de ejemplo (por ejemplo, 67,36 frente a 31,68 y 7,06 para la consulta de receta de desayuno), pero no se presenta una tabla de métricas comparativas (MRR, nDCG, Recall@k) ni resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un encoder de 560 M en fp32 son aproximadamente 2,2 GB de pesos y algo más con activaciones; en fp16/bf16 alrededor de 1,1 GB.
- GPU recomendadas: no disponible en la información. Por tamaño, cabría en GPU consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090; y en GPU de datacenter como A100, H100 o L4 para procesado por lotes.
- Cabe en GPU consumer: sí, por tamaño de pesos; no hay requisitos publicados por el autor.
- Opciones de despliegue: al cargarse con SentenceTransformer, puede servirse mediante bibliotecas de embeddings soportadas por sentence-transformers/Transformers; no se publican configuraciones específicas para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| turkishai/turkish-e5-large | 559.890.432 | no disponible | MIT | Hugging Face (38 descargas) |
| ytu-ce-cosmos/turkish-e5-large | no disponible | no disponible | MIT | Hugging Face; versión original con los mismos pesos |
| intfloat/multilingual-e5-large-instruct | no disponible | no disponible | no disponible | Hugging Face; modelo base multilingüe |
| Embeddings turcos alternativos (p. ej. modelos de la familia turkish-e5) | no disponible | no disponible | no disponible | no disponible en la información |

Los datos de benchmarks comparativos no están disponibles; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles datos explícitos del autor; al ser un ajuste sobre un modelo multilingüe con datos turcos, los sesgos del corpus de turco pueden heredarse.
- Riesgo de alucinación: el modelo no genera texto, por lo que no alucina contenido; el riesgo está en recuperar pasajes irrelevantes si el embedding no separa bien las consultas.
- Limitaciones de contexto e idioma: el idioma declarado es sólo `tr`; la longitud máxima de contexto no está documentada, y el modelo está optimizado para recuperación de pasajes cortos, no necesariamente documentos largos.
- Restricciones de licencia: MIT permite uso comercial, pero la model card pide atribuir al trabajo original (ytu-ce-cosmos/turkish-e5-large) y cita el paper de Izdas et al.
- Caveats para producción: esta réplica de turkishai conserva los pesos de ytu-ce-cosmos pero no es el repositorio original; el `model.encode` del ejemplo de la model card apunta a `ytu-ce-cosmos/turkish-e5-large`, no a `turkishai/turkish-e5-large`, por lo que hay que verificar la ruta concreta al desplegar.
- El número de descargas y la ausencia de likes no permiten inferir calidad; conviene validar con mteb/turkish-rag-eval antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/turkish-e5-large
- Modelo original con los pesos: https://huggingface.co/ytu-ce-cosmos/turkish-e5-large
- Versión concreta de los pesos: https://huggingface.co/ytu-ce-cosmos/turkish-e5-large/tree/02e2362d503bbdeafcb17143b2165c0743f9fdb1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Dataset de evaluación: https://huggingface.co/datasets/mteb/turkish-rag-eval
- Tarjeta de prueba: https://turkishai-blog.static.hf.space/kartlar/turkish-e5-large.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-rag-arama.html
- Otros modelos del autor: https://turkishai-blog.static.hf.space/modeller.html
- Grupo COSMOS AI (Universidad Técnica de Yıldız): https://cosmos.yildiz.edu.tr/
- Licencia MIT: https://opensource.org/license/mit
- Paper: Izdas et al., "Turkish-e5: E5 Model Enhanced for Turkish with Multi-Positive Contrastive Learning", SIU 2025, DOI 10.1109/SIU66497.2025.11112375
