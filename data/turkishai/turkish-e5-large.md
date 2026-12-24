# turkishai/turkish-e5-large

## Resumen

Turkish-e5-large es un modelo de embeddings de frases (feature-extraction) especializado en recuperación de pasajes en turco, obtenido mediante fine-tuning de `intfloat/multilingual-e5-large-instruct` sobre diversos conjuntos de datos turcos. Lo desarrolla el grupo de investigación COSMOS AI del Departamento de Ingeniería Informática de la Universidad Técnica de Yıldız, y la ficha indexada en `turkishai/turkish-e5-large` es un espejo comunitario del repositorio original `ytu-ce-cosmos/turkish-e5-large`, sin modificación de pesos, con la atribución y la licencia añadidas.

El modelo cuenta con 559.890.432 parámetros (aproximadamente 560 millones) y una arquitectura derivada de XLM-RoBERTa, con un tamaño de repositorio de 2,3 GB en formato safetensors. Su propósito es convertir consultas y documentos en vectores normalizados que permitan búsqueda semántica y recuperación de pasajes en turco con mayor precisión que el modelo multilingüe base.

Resulta relevante porque la recuperación de información en turco, un idioma con menos recursos que el inglés y con morfología aglutinante, se beneficia de ajustes específicos. El trabajo se publicó en la conferencia SIU 2025 con el título "Turkish-e5: E5 Model Enhanced for Turkish with Multi-Positive Contrastive Learning", y se distribuye con licencia MIT, lo que facilita su uso comercial e integración en sistemas RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de XLM-RoBERTa (modelo base: intfloat/multilingual-e5-large-instruct) |
| Parametros totales | 559.890.432 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction (text embeddings) |
| Tamano del repositorio | 2,3 GB |
| Modelo base | intfloat/multilingual-e5-large-instruct |
| Descargas / likes en el Hub | 0 / 0 (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-large-instruct`, un encoder transformer multilingüe basado en XLM-RoBERTa con unos 560 millones de parámetros, y se ajusta con datos turcos mediante fine-tuning orientado a recuperación de pasajes. Según la citación del autor, la mejora se apoya en "multi-positive contrastive learning", una variante de aprendizaje contrastivo con múltiples positivos por consulta para reforzar la calidad de los embeddings en turco.

El modelo sigue la convención de la familia E5: se antepone una instrucción a la consulta con el formato `Instruct: <tarea>\nQuery: <consulta>`, y la instrucción recomendada es "Given a Turkish search query, retrieve relevant passages written in Turkish that best answer the query". Los embeddings se normalizan y se comparan por producto escalar. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO; en la model card se indica únicamente que se usaron "various Turkish datasets".

## Capacidades

- Generación de embeddings de frases y pasajes en turco para búsqueda semántica y recuperación de información.
- Recuperación de pasajes (passage retrieval) a partir de consultas en turco, con puntuación por similitud coseno o producto escalar.
- Soporte de instrucciones de tarea en la consulta al estilo E5-instruct, lo que permite adaptar el comportamiento de recuperación sin reentrenar.
- Representación vectorial normalizada, adecuada para índices de vectores (FAISS, Qdrant, Milvus, etc.).
- Capacidad monolingüe en turco: la model card declara únicamente `tr` como idioma.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso; su salida son vectores.

## Casos de uso

- Motor de búsqueda semántica en turco: indexar un corpus de documentos turcos y recuperar los pasajes más relevantes para consultas de usuarios, usando la instrucción recomendada y embeddings normalizados.
- Sistemas RAG sobre documentación en turco: generar los embeddings de la base de conocimiento y de las preguntas del usuario, y alimentar con los pasajes recuperados a un LLM generador.
- Atención al cliente y bases de conocimiento: localizar artículos de ayuda o FAQ en turco que respondan a la consulta del cliente antes de que un modelo generativo redacte la respuesta.
- Búsqueda interna empresarial: recuperar procedimientos, contratos o políticas escritas en turco a partir de consultas en lenguaje natural.
- Clasificación y deduplicación de documentos: comparar embeddings de documentos turcos para agrupar temas o detectar duplicados.
- Filtrado y recomendación de contenido: ordenar noticias o publicaciones en turco por afinidad semántica con el perfil o la consulta del usuario.
- Evaluación de calidad de recuperación: usar el modelo como retriever de referencia en experimentos con conjuntos de datos turcos de recuperación de pasajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporcionada incluye un ejemplo de uso con puntuaciones de similitud sobre tres documentos de muestra, pero no tablas de evaluación comparativa (por ejemplo, MIRACL, Mr. TyDi ni BEIR) ni métricas agregadas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,2 GB solo de pesos, más overhead de activaciones y del tokenizador.
- En fp16/bf16: aproximadamente 1,1 GB de pesos, más overhead.
- GPU recomendadas: se ejecuta con holgura en cualquier GPU con al menos 4 GB de VRAM, incluidas RTX 3060, RTX 4070 y RTX 4090; en entornos de servidor, A100, H100 o L40S ofrecen mayor throughput para indexación masiva.
- Cabe en GPU de consumo: sí, en modelos con 4 GB de VRAM o más en fp16.
- Opciones de despliegue: Sentence Transformers (uso recomendado en la model card), integración en pipelines de Hugging Face Transformers, y exportación a servidores de embeddings compatibles con ONNX; no se documenta soporte GGUF en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del tamaño de los pasajes, el batch y la GPU utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkish-e5-large (este modelo) | 559.890.432 | No disponible | Turco | MIT | Hugging Face (original y espejo) |
| intfloat/multilingual-e5-large-instruct (modelo base) | No disponible en la informacion | No disponible | Multilingüe | MIT | Hugging Face |
| ytu-ce-cosmos/turkish-e5-large (original) | Igual que este modelo | No disponible | Turco | MIT | Hugging Face |
| Otros retrieval models en turco | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa cuantitativa frente a alternativas (por ejemplo, modelos multilingües base o líneas E5 de tamaño `base`) no está disponible en la información proporcionada. La distinción principal de este modelo es su especialización en turco mediante fine-tuning con aprendizaje contrastivo multi-positivo, según el artículo de SIU 2025.

## Limitaciones y advertencias

- Modelo monolingüe en turco: aunque la arquitectura base es multilingüe, la model card declara únicamente `tr` como idioma, por lo que el rendimiento en otros idiomas no está garantizado.
- No es un modelo generativo: no puede redactar respuestas ni ejecutar razonamiento simbólico; debe combinarse con un LLM en arquitecturas RAG.
- La longitud máxima de contexto no está documentada en la información proporcionada, por lo que conviene validar el truncado de pasajes largos antes de producción.
- El repositorio `turkishai/turkish-e5-large` es un espejo comunitario con 0 descargas y 0 likes en el momento de la consulta; para problemas de soporte o atribución debe acudirse al repositorio original `ytu-ce-cosmos/turkish-e5-large`.
- Riesgo de alucinación no aplica del mismo modo que en modelos generativos, pero la calidad de la recuperación depende de la distribución del corpus y de la correcta aplicación del prefijo de instrucción; usarlo sin la instrucción recomendada puede degradar los resultados.
- Sesgos conocidos: no se documentan en la información proporcionada; los sesgos derivados de los datos turcos de entrenamiento y del modelo multilingüe base no están evaluados.
- Licencia MIT: permite uso comercial y modificación, pero exige mantener el aviso de copyright y la atribución a los autores originales (grupo COSMOS AI, Universidad Técnica de Yıldız).
- Al ser un espejo sin cambios en los pesos, cualquier avance o corrección publicada por los autores originales no se reflejará automáticamente en este repositorio.

## Enlaces

- Modelo en Hugging Face (espejo comunitario): https://huggingface.co/turkishai/turkish-e5-large
- Modelo original: https://huggingface.co/ytu-ce-cosmos/turkish-e5-large
- Revisión citada del original: https://huggingface.co/ytu-ce-cosmos/turkish-e5-large/tree/02e2362d503bbdeafcb17143b2165c0743f9fdb1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Licencia MIT: https://opensource.org/license/mit
- Grupo de investigación COSMOS AI (Universidad Técnica de Yıldız): https://cosmos.yildiz.edu.tr/
- Artículo de referencia (SIU 2025), DOI: 10.1109/SIU66497.2025.11112375
