# zeekay/zen-embedding-8B

## Resumen

zen-embedding-8B es un modelo de embeddings de texto densos de aproximadamente 8B parametros (7.567.295.488 pesos segun los metadatos del Hub), orientado a busqueda semantica, recuperacion aumentada por generacion (RAG) e indexacion vectorial. Lo publica el proyecto Zen LM, desarrollado conjuntamente por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (501(c)(3)), bajo licencia Apache-2.0. Esta ficha concreta corresponde a `zeekay/zen-embedding-8B`, un fork de investigacion personal de Zach Kelling (zeekay), CTO fundador del proyecto, derivado por fine-tuning del modelo canonico `zenlm/zen-embedding-8B`.

La arquitectura declarada en las etiquetas del Hub es Qwen3, con pesos en safetensors y una libreria de inferencia basada en sentence-transformers, pipeline `feature-extraction`. El modelo soporta ingles y chino, y es compatible con Text Embeddings Inference (TEI) y con endpoints compatibles del Hub. Su relevancia practica radica en ofrecer embeddings densos de escala 8B bajo una licencia permisiva (Apache-2.0), lo que facilita el despliegue en pipelines de recuperacion de documentos largos y en sistemas RAG propios sin restricciones de uso comercial.

Al tratarse de un fork personal con cero descargas y cero likes en el momento de la consulta, conviene tratar esta variante como experimental: el modelo canonico es `zenlm/zen-embedding-8B`, y esta edicion de investigacion puede diferir en comportamiento por el fine-tuning aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (etiqueta `qwen3` en el Hub), modelo denso de embeddings |
| Parametros totales | 7.567.295.488 (aproximadamente 8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 15,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen3, segun la etiqueta de arquitectura del repositorio, y se distribuye como un modelo de embeddings densos para la pipeline de `feature-extraction` con soporte nativo en `sentence-transformers`. La dimension del vector de salida, la funcion de pooling y la posible normalizacion no estan documentadas en la model card proporcionada. Los pesos ocupan aproximadamente 15,1 GB en safetensors, coherente con un modelo de unos 8B parametros en precision de 16 bits.

Este repositorio es una edicion de investigacion de Zach Kelling obtenida mediante fine-tuning del modelo base `zenlm/zen-embedding-8B`, segun los campos `base_model` y `base_model_relation: finetune`. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas especificas (decodificacion especulativa, attention lineal, etc.).

## Capacidades

- Generacion de embeddings densos de texto para recuperacion e indexacion vectorial.
- Busqueda semantica sobre corpus en ingles y chino.
- Recuperacion aumentada por generacion (RAG): codificacion de documentos y consultas para pipelines de recuperacion.
- Clasificacion de texto, agrupamiento y similitud semantica por analogia funcional de los modelos de embedding (no documentado de forma explicita en la model card).
- Compatibilidad con `sentence-transformers`, con Text Embeddings Inference (TEI) y con endpoints compatibles del Hub, segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio, y no son esperables en un modelo de solo embeddings.
- No se documentan modos especiales (thinking mode) ni etiquetas think.

## Casos de uso

- Motor de busqueda semantica interna: codificar el corpus documental de una organizacion y las consultas de los usuarios para recuperar los fragmentos mas relevantes por similitud vectorial, aprovechando el soporte de ingles y chino.
- Pipelines RAG en produccion: generar embeddings de fragmentos de documentos y de las preguntas para alimentar una base vectorial (FAISS, Qdrant, pgvector) y recuperar contexto antes de la generacion.
- Deduplicacion y agrupamiento de documentos: calcular embeddings de articulos, tickets o registros para detectar duplicados o clusters tematicos por distancia coseno.
- Clasificacion y enrutado de tickets de soporte: representar el texto de cada incidencia y clasificarla por vecinos mas proximos frente a ejemplos etiquetados, sin necesidad de entrenar un clasificador especifico.
- Busqueda multilingue en entornos bilingues ingles-chino: un mismo espacio de embeddings permite consultar en un idioma y recuperar documentos en el otro, dentro de los dos idiomas soportados.
- Recomendacion de contenido: generar embeddings de noticias, productos o notas y recomendar elementos con alta similitud semantica al historial del usuario.
- Indexacion de documentacion tecnica para asistentes internos: desplegar el modelo con TEI o `sentence-transformers` para servir embeddings de forma asincrona en el pipeline de ingesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision de 16 bits: aproximadamente 16 GB de pesos, mas margen para el batch (del orden de 18-22 GB en funcion de la longitud de secuencia y el tamano de batch). En cuantizacion de 8 bits se situaria en torno a 8-10 GB, y en 4 bits en torno a 4-6 GB, aunque las cuantizaciones disponibles no estan documentadas.
- GPU recomendadas para uso sin cuantizar: A100 40/80 GB, H100, L40S o A10G de 24 GB con batch moderado.
- Consumidor: con cuantizacion en 4/8 bits podria caber en una RTX 4090 (24 GB) o incluso en GPU de 8-12 GB con batch pequeno; sin cuantizar, una RTX 4090 de 24 GB queda muy justa.
- Opciones de despliegue: Text Embeddings Inference (TEI) y `sentence-transformers` estan indicados en las etiquetas del Hub; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen-embedding-8B (esta ficha) | 7,57B | No disponible | en, zh | Apache-2.0 | Hugging Face, 0 descargas |
| zenlm/zen-embedding-8B (base canonico) | No disponible en la informacion | No disponible | No disponible en la informacion | Apache-2.0 (segun repositorio derivado) | Hugging Face |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se proporcionan datos de rendimiento que permitan comparar calidad de recuperacion con modelos de la misma categoria; la comparativa se limita a lo registrado en el repositorio.

## Limitaciones y advertencias

- Modelo de investigacion personal: es un fork de `zeekay` derivado de `zenlm/zen-embedding-8B`, con 0 descargas y 0 likes en el momento de la consulta; no debe asumirse que reproduce el comportamiento del modelo canonico.
- Sesgos conocidos: no documentados; cualquier sesgo heredado del modelo base Qwen3 y de los datos de entrenamiento no se detalla.
- Riesgo de alucinacion: no aplica de forma directa (es un modelo de embeddings), pero la calidad de la recuperacion en RAG depende del modelo y de los datos indexados, y no hay metricas publicadas.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano y otros idiomas no esta garantizado ni documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones con atribucion y conservacion de avisos; han de revisarse los archivos `LICENSE` y `NOTICE` del repositorio.
- Antes de usar en produccion conviene validar el modelo con un conjunto de evaluacion propio (recall@k, MRR) frente al canonico y frente a modelos de menor tamano, dado que la ventaja de un embedding de 8B sobre alternativas mas pequenas no esta demostrada en la informacion disponible.
- No se documentan dimension de embedding, pooling ni contexto maximo, datos necesarios para configurar una base vectorial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeekay/zen-embedding-8B
- Modelo base canonico: https://huggingface.co/zenlm/zen-embedding-8B
- Coleccion Zen Embedding: https://huggingface.co/collections/zenlm/zen-embedding-semantic-search
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Web personal de Zach Kelling: https://zeekay.io
- Blog de Zach Kelling: https://blog.zeekay.io
