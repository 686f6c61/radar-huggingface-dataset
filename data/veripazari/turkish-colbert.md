# veripazari/turkish-colbert

## Resumen

Turkish-ColBERT es un modelo de recuperación de pasajes (passage retrieval) en turco basado en la arquitectura ColBERT, desarrollado originalmente por el equipo ytu-ce-cosmos y archivado por VeriPazarı. No es un modelo generativo, sino un codificador multi-vector que produce representaciones por token (estilo late interaction) para puntuar la relevancia entre consultas y documentos mediante la operación MaxSim. Se construye sobre el checkpoint Cosmos Turkish Base BERT uncased, un transformer BERT de tipo base.

El modelo resuelve el problema del retrieval semántico en turco, un idioma con relativamente pocos recursos en el ecosistema de embeddings de alta calidad. Frente a los bi-encoders clásicos que colapsan cada texto en un único vector, ColBERT conserva un embedding por token y aplica interacción tardía, lo que mejora la precisión en consultas con términos específicos a costa de mayor huella de almacenamiento.

Con 110,8 millones de parámetros y un repositorio de solo 0,4 GB, es un modelo ligero que cabe en cualquier GPU consumer y se integra en pipelines RAG mediante Sentence Transformers (MultiVectorEncoder) o RAGatouille. Su licencia MIT y su compatibilidad con text-embeddings-inference lo hacen directamente desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) con cabecera ColBERT de interaccion tardia multi-vector |
| Parametros totales | 110.813.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del BERT base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding por token | 256 |
| Modelo base | ytu-ce-cosmos/turkish-base-bert-uncased |
| Tamano del repositorio | 0,4 GB |
| Pipeline | sentence-similarity / passage-retrieval |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ColBERT: un encoder BERT base que genera un vector de 256 dimensiones por cada token de la consulta y del documento, y una puntuacion de relevancia calculada mediante MaxSim (suma, para cada token de la consulta, del maximo producto escalar contra los tokens del documento). Esta interaccion tardia combina la eficiencia de los bi-encoders en la fase de indexacion con parte de la precision de los cross-encoders.

El entrenamiento se realizo mediante fine-tuning del checkpoint Cosmos Turkish Base BERT uncased sobre 500.000 tripletas (consulta, pasaje positivo, pasaje negativo) derivadas de una traduccion al turco del dataset MS MARCO. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de retrieval). El entrenamiento conto con soporte de Cloud TPUs de TensorFlow Research Cloud.

Una particularidad tecnica importante es el tratamiento uncased: el tokenizer presenta un problema conocido con la letra I turca, por lo que es necesario aplicar manualmente `text.replace("I", "ı").lower()` antes de codificar tanto consultas como documentos.

## Capacidades

- Recuperacion de pasajes y documentos en turco mediante similitud multi-vector (late interaction).
- Generacion de embeddings a nivel de token para consultas (`encode_query`) y documentos (`encode_document`).
- Puntuacion de relevancia MaxSim entre consultas y documentos.
- Integracion con Sentence Transformers mediante `MultiVectorEncoder` (requiere sentence-transformers >= 6.0.0).
- Integracion con RAGatouille para indexacion y busqueda en pipelines RAG.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Busqueda semantica en corpus turcos: indexar una coleccion de documentos turcos y recuperar los pasajes mas relevantes para una consulta, aprovechando la interaccion tardia para consultas con terminos poco frecuentes.
- Pipeline RAG sobre documentacion en turco: usar RAGatouille para indexar la base documental y alimentar un LLM generativo con los pasajes recuperados, mejorando la fundamentacion de las respuestas.
- Atencion al cliente automatizada: recuperar articulos de ayuda o FAQ en turco ante la consulta de un usuario y pasarlos como contexto a un modelo generativo.
- Busqueda en bases de conocimiento internas: indexar manuales, politicas o procedimientos en turco y ofrecer recuperacion precisa a empleados.
- Filtrado y deduplicacion de contenido: comparar pasajes turcos por similitud multi-vector para detectar duplicados o contenido muy similar en grandes colecciones.
- Investigacion en recuperacion de informacion multilingue: servir como baseline turco en experimentos de IR, dado su caracter ligero y su licencia permisiva.
- Sistemas de recomendacion de contenido textual: puntuar la afinidad entre el interes del usuario y articulos o noticias en turco.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Dataset | R@1 | R@5 | R@10 | MRR@10 |
|---|---|---|---|---|
| Scifact-tr | 48,38 | 67,85 | 75,52 | 56,88 |
| WikiRAG-TR | 31,21 | 75,63 | 79,63 | 49,08 |

No se han publicado comparaciones con otros modelos de retrieval turcos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (110,8 M de parametros, ~0,44 GB en fp32); en fp16 aproximadamente 0,22 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 o T4 son mas que suficientes.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650 o incluso CPU para cargas moderadas.
- Opciones de despliegue: Sentence Transformers (MultiVectorEncoder), RAGatouille, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Consideracion de almacenamiento: al ser multi-vector, el indice ocupa mas que un bi-encoder equivalente (un vector de 256 dimensiones por token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/turkish-colbert | 110,8 M | no disponible | ColBERT multi-vector | MIT | Hugging Face |
| ytu-ce-cosmos/turkish-colbert | 110,8 M | no disponible | ColBERT multi-vector | MIT | Hugging Face (original) |
| ytu-ce-cosmos/turkish-base-bert-uncased | ~110 M | no disponible | BERT base (encoder) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no es posible comparar rendimiento numerico.

## Limitaciones y advertencias

- Solo soporta turco; no esta entrenado para otros idiomas.
- Requiere conversion manual a minusculas con tratamiento de la I turca (`replace("I", "ı").lower()`) por un problema conocido del tokenizer; omitirlo degrada la calidad de la recuperacion.
- El indice multi-vector consume mas almacenamiento que un bi-encoder de una sola vector por documento.
- Riesgo de alucinacion no aplicable (no genera texto), pero puede devolver pasajes poco relevantes si la consulta cae fuera del dominio de MS MARCO.
- Entrenado sobre una traduccion automatica de MS MARCO; posibles sesgos o artefactos de traduccion en el dataset.
- La longitud de contexto no esta documentada; se asume la del BERT base (512 tokens), lo que limita pasajes largos.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset de entrenamiento.
- Este repositorio es un archivo de documentacion traducida por VeriPazarı; el modelo original es de ytu-ce-cosmos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/veripazari/turkish-colbert
- Modelo original: https://huggingface.co/ytu-ce-cosmos/turkish-colbert
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-uncased
- Paper ColBERT: https://doi.org/10.48550/arXiv.2112.01488
- Dataset MS MARCO turco: https://huggingface.co/datasets/parsak/msmarco-tr
- Dataset Scifact-tr: https://huggingface.co/datasets/AbdulkaderSaoud/scifact-tr
- Dataset WikiRAG-TR: https://huggingface.co/datasets/Metin/WikiRAG-TR
- Paper de los modelos BERT turcos: https://arxiv.org/abs/2307.14134
- Issue del tokenizer: https://github.com/huggingface/transformers/issues/6680
- Sentence Transformers: https://www.sbert.net/
- RAGatouille: https://github.com/bclavie/RAGatouille
- TensorFlow Research Cloud: https://sites.research.google/trc/about/
- Plataforma VeriPazarı: https://veripazari.com.tr
