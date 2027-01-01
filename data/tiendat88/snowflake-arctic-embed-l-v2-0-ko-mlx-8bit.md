# Tiendat88/snowflake-arctic-embed-l-v2.0-ko-mlx-8bit

## Resumen
`snowflake-arctic-embed-l-v2.0-ko-mlx-8bit` es una cuantizacion de 8 bits en formato MLX del modelo de embeddings `dragonkue/snowflake-arctic-embed-l-v2.0-ko`, una adaptacion al coreano de la familia Snowflake Arctic Embed L v2.0. El modelo lo publica el usuario comunitario Tiendat88 y no esta afiliado a los autores originales. Su proposito es la busqueda semantica y la similitud de frases en coreano e ingles sobre Apple Silicon (Mac con chip Apple), mediante la libreria `mlx-embeddings`.

Arquitectura XLM-RoBERTa, orientada a generar embeddings de frases (pipeline `sentence-similarity`), con vector de 512 tokens de contexto truncado en los ejemplos de la model card. El repo ocupa 604 MB, frente a los 2,27 GB de los pesos originales, lo que reduce aproximadamente un 73 % el espacio en disco a cambio de una perdida de similitud muy baja respecto al modelo base (coseno de 0,9995).

Es relevante para desarrolladores que despliegan busqueda semantica o RAG en local sobre hardware Apple y necesitan un encoder multilingue (ko/en) compacto y con licencia Apache 2.0, sin depender de GPUs CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (segun los ejemplos y la evaluacion de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe variante 6 bits del mismo autor |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura XLM-RoBERTa del base `dragonkue/snowflake-arctic-embed-l-v2.0-ko`, un encoder que produce representaciones densas de frases para tareas de similitud y recuperacion. La model card indica que el pooling correcto es el del token CLS (primer token), y advierte explicitamente de no usar `text_embeds` de `mlx-embeddings`, que aplica mean-pooling y no es adecuado para esta arquitectura. Los embeddings resultantes se normalizan con L2 antes de calcular similitud coseno.

Esta version concreta es una cuantizacion a 8 bits realizada por la comunidad con MLX, motivada por el despliegue en Apple Silicon. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni el proceso de adaptacion al coreano; la model card remite al repositorio original para esos detalles.

## Capacidades
- Generacion de embeddings densos de frases y documentos para similitud semantica y recuperacion (retrieval).
- Busqueda semantica en coreano e ingles, con prefijos de consulta tipo `query:` en los ejemplos de la model card.
- Soporte multilingue limitado a los dos idiomas declarados (ko, en).
- Inferencia local en Apple Silicon mediante la libreria `mlx-embeddings`.
- Integracion con tokenizer de Hugging Face (`AutoTokenizer`) con truncado a 512 tokens.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso
- Busqueda semantica local en Mac: indexar articulos o notas en coreano e ingles y recuperar por significado usando los vectores CLS normalizados; la cuantizacion de 8 bits cabe en 604 MB y permite mantener el indice y el modelo en memoria de un portatil Apple.
- RAG sobre documentacion interna: usar el modelo como retriever para un pipeline de preguntas y respuestas, con una ventana de 512 tokens que obliga a trocear los documentos en fragmentos.
- Recomendacion de contenido por similitud: calcular la matriz de coseno entre un corpus de textos y las preferencias del usuario para ordenar resultados.
- Deduplicacion y agrupacion de textos: detectar documentos o mensajes casi identicos comparando embeddings con un umbral de coseno, sin necesidad de GPU.
- Clasificacion zero-shot por prototipos: construir un embedding por etiqueta y asignar la clase mas cercana a cada documento, util para etiquetado rapido en coreano.
- Evaluacion de calidad de traducciones o parafrasis: medir similitud entre la frase original y su parafrasis o traduccion como metrica auxiliar en pipelines de control de calidad.
- Filtrado de resultados en buscadores: reordenar candidatos (reranking ligero) recuperados por un indice lexico, aprovechando la baja latencia en hardware Apple.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son los de la model card, medidos solo en coreano, con textos truncados a 512 tokens y corpus muestreados (por lo que no son comparables con leaderboards):

| Modelo | Tamano | Ko-StrategyQA nDCG@10 | XPQA ko nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 2,27 GB | 86,8 | 44,6 | – |
| MLX 8-bit (este modelo) | 604 MB | 86,8 | 44,7 | 0,9995 |
| MLX 6-bit | 462 MB | 86,9 | 44,6 | 0,9920 |

Notas de la evaluacion: Ko-StrategyQA usa 400 consultas sobre 2.000 documentos muestreados de un corpus de 9.251; XPQA ko usa 400 consultas sobre 889 documentos. No se han publicado resultados de benchmarks en ingles ni de otros estandares (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/tamano: 604 MB en disco para los pesos cuantizados a 8 bits; el consumo en memoria durante la inferencia no se detalla en la informacion disponible, pero al ser un encoder es del orden del tamano del modelo mas las activaciones.
- Hardware objetivo: Apple Silicon (Mac con chip Apple) mediante MLX. No es un formato pensado para GPUs NVIDIA; para CUDA/CPU convendria usar el modelo original en safetensors con PyTorch.
- GPU consumer: no aplica directamente al formato MLX; en el repositorio original (2,27 GB) cabria en cualquier GPU consumer moderna (por ejemplo, RTX 4090).
- Opciones de despliegue: `mlx-embeddings` (libreria indicada en la model card); el modelo base puede desplegarse con `sentence-transformers`, TGI o similar, aunque esas opciones no estan documentadas para esta variante cuantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Ko-StrategyQA nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 8-bit) | 604 MB | 512 tokens | 86,8 | apache-2.0 | Hugging Face, formato MLX |
| dragonkue/snowflake-arctic-embed-l-v2.0-ko (original) | 2,27 GB | 512 tokens (corte de evaluacion) | 86,8 | apache-2.0 | Hugging Face, safetensors |
| Variante MLX 6-bit del mismo autor | 462 MB | 512 tokens | 86,9 | apache-2.0 | Hugging Face, formato MLX |

El modelo base de Snowflake Arctic Embed L v2.0 en ingles no aparece evaluado en la informacion disponible; no hay datos comparativos con otros encoders multilingues (por ejemplo, e5 o mE5) en la informacion proporcionada.

## Limitaciones y advertencias
- Solo se ha evaluado en coreano; no hay mediciones en ingles ni en otros idiomas en la informacion disponible.
- Los resultados de benchmark proceden de corpus muestreados y truncados a 512 tokens, por lo que no son comparables con leaderboards publicos.
- El uso de `text_embeds` de `mlx-embeddings` daria resultados incorrectos: hay que tomar el token CLS y normalizar L2 manualmente.
- La cuantizacion introduce una deriva minima (coseno 0,9995 con el original), pero puede afectar a casos limite de recuperacion; el autor publica tambien una variante 6 bits con mayor deriva (0,9920).
- Es una conversion comunitaria no afiliada a los autores originales; no hay garantias de mantenimiento ni soporte.
- Licencia Apache 2.0, que permite uso comercial segun los terminos del modelo original; deben revisarse las condiciones y la citacion en el repositorio base.
- Como modelo de embeddings, no genera texto y no debe usarse para tareas generativas; existe riesgo de recuperacion incorrecta si los documentos superan los 512 tokens sin fragmentar.
- No se dispone de informacion sobre sesgos especificos del modelo en la documentacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Tiendat88/snowflake-arctic-embed-l-v2.0-ko-mlx-8bit
- Modelo base: https://huggingface.co/dragonkue/snowflake-arctic-embed-l-v2.0-ko
- Variante 6 bits: https://huggingface.co/Tiendat88/snowflake-arctic-embed-l-v2.0-ko-mlx-6bit
- Libreria de inferencia: https://github.com/Blaizzy/mlx-embeddings
