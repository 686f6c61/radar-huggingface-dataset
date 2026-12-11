# NGA-KR/ja-embed-sts

## Resumen

NGA-KR/ja-embed-sts es un modelo de embeddings de frases en japones derivado de cl-nagoya/ruri-large-v2, un encoder BERT de 337 millones de parametros. El modelo se ha ajustado mediante aprendizaje contrastivo sobre datos de similitud semantica en japones (JSTS y JSICK) para producir representaciones vectoriales normalizadas L2, adecuadas para tareas de recuperacion, similitud y clustering de texto. Lo publica el usuario NGA-KR bajo licencia Apache 2.0.

La relevancia del modelo reside en su evaluacion cruzada japones-coreano: aunque no se uso ningun dato de entrenamiento en coreano, se ha evaluado en MTEB(kor, v2) como prueba de transferencia zero-shot japones a coreano, declarada explicitamente en los metadatos de MTEB. Esto lo hace interesante para sistemas de busqueda bilingues o multilingues en el arco linguistico japones-coreano, un par poco cubierto por los modelos de embeddings habituales.

Se trata de un modelo exclusivamente de embeddings (no generativo), con longitud maxima de secuencia de 512 tokens, pesos en safetensors y compatibilidad con la libreria sentence-transformers y con endpoints de inferencia. Su tamano de 1,3 GB en el repositorio lo hace desplegable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base: cl-nagoya/ruri-large-v2) |
| Parametros totales | 337.441.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | japones (ja), coreano (ko, evaluacion zero-shot) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT de 337 millones de parametros heredado de cl-nagoya/ruri-large-v2, con pooling de media y normalizacion L2 de los embeddings de salida. Sobre esa base se aplico un ajuste fino con objetivo contrastivo mediante CachedMultipleNegativesRankingLoss, combinando negativos en lote con un negativo duro adicional. La configuracion de entrenamiento fue: batch de 2048, learning rate 2e-5, schedule coseno, una epoca y precision bf16.

Los datos de entrenamiento son exclusivamente japoneses: los conjuntos JSTS y JSICK, orientados a similitud semantica textual. No se emplearon particiones de entrenamiento de benchmarks coreanos, de modo que los resultados en MTEB(kor, v1) y MTEB(kor, v2) constituyen una prueba de transferencia zero-shot de japones a coreano, declarada como tal en el campo `training_datasets` de los metadatos del modelo en MTEB. El modelo incorpora prompts almacenados en la configuracion: `query: ` para consultas y `passage: ` para documentos, lo que permite el uso asimetrico tipico de recuperacion.

## Capacidades

- Generacion de embeddings de frases y parrafos de hasta 512 tokens, con pooling de media y normalizacion L2.
- Similitud semantica textual (STS) en japones, tarea para la que fue ajustado.
- Recuperacion asimetrica consulta-documento mediante los prompts `query: ` y `passage: `.
- Transferencia cross-lingual japones-coreano en tareas de similitud y recuperacion, en regimen zero-shot.
- Integracion con sentence-transformers, con la API `encode` y soporte de `prompt_name`.
- Compatibilidad con endpoints de inferencia de Hugging Face.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo puramente de representacion.

## Casos de uso

- Busqueda semantica en japones: indexar un corpus de documentos japoneses con el prompt `document` y codificar las consultas de los usuarios con el prompt `query`; la similitud coseno entre ambos vectores ordena los resultados por relevancia semantica mas alla de la coincidencia lexica.
- Deduplicacion y clustering de textos japoneses: codificar lotes de articulos, tickets o registros y agrupar por similitud coseno para detectar duplicados o construir taxonomias no supervisadas.
- Recuperacion aumentada (RAG) sobre documentacion en japones: usar el modelo como retriever en un pipeline que alimente un LLM generativo, aprovechando la ventana de 512 tokens por fragmento y la normalizacion L2 para indexacion en bases vectoriales.
- Busqueda cross-lingual japones-coreano: codificar consultas en coreano y documentos en japones (o al reves) y recuperar por similitud; el modelo fue evaluado en MTEB(kor, v2) como transferencia zero-shot, lo que respalda este escenario aunque con las cautelas propias de un modelo no entrenado en coreano.
- Moderacion y clasificacion de contenido por similitud: comparar mensajes entrantes con un conjunto de prototipos etiquetados y asignar la categoria del prototipo mas cercano, sin necesidad de entrenar un clasificador especifico.
- Sistemas de recomendacion basados en contenido: representar items textuales (descripciones de productos, resenas, articulos) y calcular vecinos mas cercanos para sugerir items relacionados.
- Evaluacion de calidad de traduccion o parafrasis: medir la similitud semantica entre una referencia y una hipotesis mediante el coseno de sus embeddings, como metrica auxiliar en pipelines de QA linguistico.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que el modelo fue evaluado con `mteb` en MTEB(kor, v2) sobre 20 tareas como comprobacion cross-lingual zero-shot, y remite a la entrada del leaderboard de MTEB para las puntuaciones por tarea, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB solo para pesos (337 M parametros x 4 bytes), mas activaciones y overhead del runtime; en la practica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,7 GB para pesos; entre 1,5 y 2 GB con overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, L4 o T4 para despliegues de alto throughput; RTX 3060, RTX 4060 o superiores para uso en consumer.
- Cabe holgadamente en GPU de consumo, incluso en modelos con 6-8 GB de VRAM, y puede ejecutarse en CPU para cargas modestas.
- Opciones de despliegue: sentence-transformers (referencia), Hugging Face Text Embeddings Inference (TEI) para servir embeddings a escala, y ONNX Runtime si se exporta el modelo; no se han publicado pesos GGUF para llama.cpp ni Ollama, que ademas no son el runtime natural para un encoder de embeddings.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware, del tamano de lote y de la longitud de las secuencias (hasta 512 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| NGA-KR/ja-embed-sts | 337 M | 512 | ja, ko (zero-shot) | Apache 2.0 | Ajustado en JSTS y JSICK; evaluado en MTEB(kor, v2) |
| cl-nagoya/ruri-large-v2 | no disponible en la informacion | no disponible en la informacion | ja | ver model card del autor | Modelo base del que deriva; encoder japones con mean pooling y L2 |
| Otros modelos de embeddings japoneses o multilingues | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible: la informacion proporcionada no incluye puntuaciones de benchmarks ni especificaciones de modelos competidores.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto ni mantiene conversaciones; no debe evaluarse como un LLM.
- Entrenado solo con datos japoneses (JSTS, JSICK); el rendimiento en coreano es transferencia zero-shot y no esta respaldado por entrenamiento especifico, por lo que puede degradarse en dominios o registros alejados del japones.
- Ventana limitada a 512 tokens: los documentos mas largos deben fragmentarse, lo que puede perder contexto entre fragmentos.
- Riesgo de sesgos inheridos del corpus de entrenamiento japones y del modelo base; no se documentan analisis de sesgo en la informacion disponible.
- Posible alucinacion en el sentido de falsos positivos de similitud: textos semanticamente distintos pueden obtener puntuaciones altas si comparten vocabulario o estructura superficial; conviene calibrar umbrales por dominio.
- Requiere usar los prompts `query: ` y `passage: ` de forma coherente con el entrenamiento; omitirlos o mezclarlos puede reducir la calidad de la recuperacion.
- Licencia Apache 2.0 para este modelo, pero la licencia del modelo base (cl-nagoya/ruri-large-v2) debe verificarse por separado antes de un uso comercial, tal como advierte la propia model card.
- Modelo con muy pocas descargas y ningun "like" en el momento de la consulta: madurez y soporte comunitario limitados; conviene validar en el dominio propio antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NGA-KR/ja-embed-sts
- Modelo base: https://huggingface.co/cl-nagoya/ruri-large-v2
- Leaderboard de MTEB (referenciado en la model card para las puntuaciones por tarea): no disponible como URL concreta en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
