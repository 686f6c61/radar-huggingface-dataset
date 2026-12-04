# Tohirju/Saidzoda-Uzbek-EmbeddingGemma-300M

## Resumen

Saidzoda-Uzbek-EmbeddingGemma-300M es un modelo de embeddings de frases (sentence-similarity) obtenido por ajuste fino (finetune) del modelo google/embeddinggemma-300m, desarrollado por el usuario Tohirju. Su proposito es generar representaciones vectoriales densas de texto orientadas a tareas de recuperacion de informacion (retrieval) y similitud semantica, con enfasis en el idioma uzbeko y cobertura secundaria de ruso e ingles. Se distribuye a traves de la libreria sentence-transformers y es compatible con Text Embeddings Inference (TEI) y con endpoints de Hugging Face.

El modelo conserva la arquitectura gemma3_text del modelo base, con 302.863.104 parametros totales (aproximadamente 300 millones) y un tamano de repositorio de 1,3 GB en formato safetensors. Al derivar de EmbeddingGemma, hereda el diseno de encoder transformer bidireccional orientado a embeddings, aunque la informacion disponible no detalla la longitud de contexto efectiva ni los hiperparametros del ajuste fino.

Es relevante por cubrir un idioma de bajos recursos como el uzbeko dentro del ecosistema de embeddings de codigo abierto, donde la mayoria de los modelos multilingues estan dominados por lenguas de alta representacion. La ficha se elabora con la informacion publicada en Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder para embeddings) |
| Parametros totales | 302.863.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | uz (uzbeko), ru (ruso), en (ingles) |
| Licencia | saidzoda-model-licence (etiquetada como "other") |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Modelo base | google/embeddinggemma-300m |
| Dimension de embedding | no disponible |
| Acceso | restringido (gated, requiere aceptar condiciones) |
| Compatibilidad de despliegue | text-embeddings-inference, endpoints de Hugging Face |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del encoder gemma3_text de Google, la variante de texto de la familia Gemma 3 adaptada para generar embeddings. La arquitectura es un transformer encoder que produce representaciones vectoriales de frases o pasajes, disenado para tareas de similitud semantica y recuperacion. El pipeline declarado es sentence-similarity y la libreria de referencia es sentence-transformers.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino, el uso de tecnicas de contraste (por ejemplo, pares positivo-negativo, hard negatives) ni sobre procesos de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del ajuste. La informacion disponible solo confirma el modelo base, los idiomas objetivo (uz, ru, en) y la tarea de retrieval.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y busqueda por similitud (sentence-similarity).
- Recuperacion de informacion (retrieval) en uzbeko como idioma principal, con soporte de ruso e ingles.
- Aplicable a busqueda semantica, clustering de documentos y deduplicacion por similitud vectorial.
- Compatible con pipelines de sentence-transformers y con Text Embeddings Inference.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo de embeddings, no generativo).
- Capacidades multilingues limitadas a los idiomas declarados (uz, ru, en).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Busqueda semantica en uzbeko: indexar un corpus de documentos en uzbeko y recuperar pasajes relevantes mediante similitud de embeddings, aprovechando el ajuste especifico del modelo para ese idioma.
- Sistemas de preguntas y respuestas sobre documentacion: usar el modelo como retriever en una arquitectura RAG, codificando fragmentos y consultas en uzbeko para alimentar un generador posterior.
- Deduplicacion y clustering de noticias: agrupar articulos en uzbeko por similitud vectorial para detectar duplicados o temas recurrentes en agregadores de contenido.
- Moderacion y clasificacion por similitud: comparar mensajes de usuario contra un conjunto de referencias etiquetadas para tareas de clasificacion basada en vecinos mas cercanos.
- Busqueda transfronteriza uz/ru/en: construir un indice unico multilingue donde las consultas en ruso o ingles recuperen documentos en uzbeko, apoyandose en la cobertura declarada de los tres idiomas.
- Recomendacion de contenido: calcular similitud entre perfiles o articulos para sugerir contenido relacionado en plataformas orientadas al publico uzbeko.
- Evaluacion de similitud textual: puntuar pares de frases en tareas de parafrasis o control de calidad de traducciones entre uzbeko y ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 300 millones de parametros, la inferencia en precision completa (fp32) requiere en torno a 1,2 GB de pesos, y en fp16/bf16 alrededor de 0,6 GB; el consumo total depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre puede ejecutar el modelo; GPU de datacenter como A100 o H100 no son necesarias para inferencia individual y solo se justifican para indexacion masiva por lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con suficiente VRAM.
- Opciones de despliegue: Text Embeddings Inference (TEI), sentence-transformers en Python, y endpoints de Hugging Face; el soporte de llama.cpp u Ollama no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Saidzoda-Uzbek-EmbeddingGemma-300M | 302,9 M | no disponible | uz, ru, en | saidzoda-model-licence | restringido (gated) |
| google/embeddinggemma-300m (base) | ~300 M | no disponible | multilingue (segun model card de Google) | Gemma terms | no disponible en esta informacion |
| Otros modelos de embeddings multilingues de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas concretas no puede completarse con los datos proporcionados; se recomienda contrastar con el modelo base de Google y con embeddings multilingues de tamano comparable antes de adoptarlo en produccion.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia propietaria ("saidzoda-model-licence", etiquetada como "other"): es imprescindible revisar los terminos antes de cualquier uso comercial, ya que las condiciones no son las de una licencia estandar de codigo abierto.
- Al derivar de google/embeddinggemma-300m, pueden aplicarse tambien las condiciones de la licencia del modelo base; conviene verificar la compatibilidad de ambas.
- Cobertura limitada a uz, ru y en: el rendimiento en otros idiomas no esta garantizado.
- Riesgo de sesgos: no hay informacion sobre la composicion del dataset de ajuste fino, por lo que no puede evaluarse el sesgo linguistico o cultural del modelo.
- Riesgo de alucinacion: no procede como modelo generativo, pero si puede producir similitudes erroneas en dominios alejados de los datos de entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas de retrieval para el uzbeko.
- Sin datos de contexto maximo ni de dimension de embedding: es necesario verificar experimentalmente el comportamiento con textos largos.
- Popularidad nula en el momento de la consulta (0 descargas, 0 likes): no hay validacion de la comunidad ni casos de uso documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tohirju/Saidzoda-Uzbek-EmbeddingGemma-300M
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Libreria sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
