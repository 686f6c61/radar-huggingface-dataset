# Tiendat88/paraphrase-multilingual-MiniLM-L12-v2-mlx-8bit

## Resumen

`Tiendat88/paraphrase-multilingual-MiniLM-L12-v2-mlx-8bit` es una cuantizacion en 8 bits en formato MLX del modelo de embeddings `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, convertida por un autor de la comunidad (Tiendat88), sin vinculacion con los autores originales. El modelo resuelve tareas de similitud semantica y recuperacion de informacion multilingue mediante embeddings de frases, y esta pensado para ejecutarse en Mac con chips Apple Silicon a traves de la libreria `mlx-embeddings`.

Se trata de un transformer BERT (MiniLM-L12) con 12 capas, orientado a generar representaciones vectoriales de oraciones en unos 50 idiomas. La cuantizacion 8-bit reduce el tamano del repositorio a unos 125 MB (frente a los 471 MB de la version original), con una similitud coseno de 0.9999 respecto a la original segun el autor, y sin perdida medible en los benchmarks de vietnamita que reporta. Es relevante porque permite busqueda semantica local en hardware de Apple sin GPU dedicada y con baja huella de memoria.

El uso recomendado por el propio autor es la comparacion de frases cortas y la busqueda semantica sobre textos breves; el modelo original está limitado a 128 tokens de contexto efectivo, lo que lo hace poco adecuado para documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (MiniLM-L12), encoder con mean pooling |
| Parametros totales | no disponible (el autor no verifica el recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en la tokenizacion de inferencia; el modelo original fija un limite efectivo de 128 tokens |
| Tipos de cuantizacion | 8 bits (MLX); el autor menciona una variante 6-bit no publicada |
| Idiomas soportados | ~50 idiomas: ar, bg, ca, cs, da, de, el, en, es, et, fa, fi, fr, gl, gu, he, hi, hr, hu, hy, id, it, ja, ka, ko, ku, lt, lv, mk, mn, mr, ms, my, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, th, tr, uk, ur, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es `paraphrase-multilingual-MiniLM-L12-v2`, un transformer tipo BERT con 12 capas y arquitectura MiniLM (destilacion de un modelo mayor), disenado para producir embeddings de frases. La inferencia indicada en la model card aplica mean pooling sobre los estados ocultos, normalizando con la mascara de atencion y aplicando normalizacion L2 para obtener vectores unitarios comparables por producto escalar o similitud coseno.

No se dispone de detalles sobre el dataset de entrenamiento, el numero de tokens, ni si se empleo RLHF/DPO en el modelo base, ya que la model card remite a la ficha original de `sentence-transformers` para esos datos. Esta version concreta es unicamente una cuantizacion post-entrenamiento en 8 bits en formato MLX; no se ha reentrenado ni ajustado.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion.
- Busqueda semantica multilingue en unos 50 idiomas.
- Comparacion de pares de frases para detectar parafrasis o equivalencia de significado.
- Representaciones vectoriales normalizadas aptas para bases vectoriales (indice por producto escalar o coseno).
- Inferencia local en Apple Silicon mediante `mlx-embeddings`.
- No es un modelo generativo: no produce texto, no hace razonamiento conversacional ni soporta tool calling, function calling ni agentes.
- No tiene capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio para macOS: el modelo de 125 MB puede cargarse en memoria y ejecutarse en CPU/GPU unificada de un chip Apple para indexar y consultar colecciones de documentos breves sin conexion.
- Deteccion de duplicados y parafrasis en catalogos de contenidos: comparar titulos o descripciones cortas en varios idiomas con similitud coseno por encima de un umbral.
- Clasificacion y agrupamiento de tickets o formularios: generar embeddings de textos cortos de entrada y usar k-NN o clustering para asignar categorias o detectar temas recurrentes.
- Enrutado de consultas en asistentes virtuales: mapear una pregunta del usuario a una intencion previamente embebida mediante vecino mas cercano.
- Sistemas de recomendacion basados en texto: representar descripciones de productos en varios idiomas y calcular afinidad entre articulos y consultas.
- Deduplicacion de registros multilingues: detectar entradas repetidas en bases de datos con nombres o descripciones en distintos idiomas.
- Prototipado rapido de RAG para fragmentos cortos: como primer filtro de recuperacion sobre chunks de hasta 128 tokens, descartando documentos largos.

## Benchmarks y rendimiento

El autor publica metricas solo para vietnamita, comparando la version original con la cuantizacion 8-bit:

| Modelo | Tamano | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con la original |
|---|---|---|---|---|
| Original | 471 MB | 83.9 | 28.9 | – |
| 8-bit (este modelo) | 125 MB | 84.0 | 28.9 | 0.9999 |
| 6-bit (no publicado) | 96 MB | 83.8 | 27.8 | 0.9982 |

Notas de metodologia segun el autor: XQuAD vi emplea 600 consultas sobre 240 pasajes; Zalo Legal usa 400 consultas sobre una muestra de 2.000 articulos de un corpus de 61.425, por lo que los valores no son comparables con rankings publicos. Los textos se truncan a 512 tokens. Solo se han medido resultados en vietnamita; no hay datos publicados para otros idiomas ni benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB).

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa unos 0.2 GB en disco y el autor indica 125 MB de tamano del modelo cuantizado; el pico de memoria en inferencia sera superior pero no se reporta.
- GPU recomendadas: chips Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max); el formato MLX esta disenado para Metal en macOS.
- GPU NVIDIA/AMD: no soportadas por MLX; seria necesario usar el modelo original con PyTorch o un formato GGUF/ONNX equivalente.
- Cabe en cualquier Mac con Apple Silicon, incluso con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-embeddings` (unica opcion documentada por el autor); no se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 8-bit) | no verificado | 128 tokens efectivos | XQuAD vi nDCG@10 84.0; Zalo Legal 28.9 | Apache 2.0 | Hugging Face, MLX |
| paraphrases-multilingual MiniLM-L12-v2 (original) | no disponible | 128 tokens efectivos | XQuAD vi 83.9; Zalo Legal 28.9 | Apache 2.0 | Hugging Face, sentence-transformers |
| Vietnamese_Embedding_v2-mlx-8bit (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face, recomendado por el autor para busqueda en vietnamita |

## Limitaciones y advertencias

- El modelo original establece un limite de 128 tokens, por lo que su rendimiento en busqueda sobre documentos largos es notablemente peor que en frases cortas.
- Solo se han publicado evaluaciones en vietnamita; el rendimiento en otros idiomas (incluido espanol) no esta medido en esta cuantizacion.
- Es una conversion de la comunidad, no oficial; no cuenta con el respaldo de los autores originales de sentence-transformers.
- Al ser un modelo de embeddings, no tiene capacidades generativas, de razonamiento ni de uso de herramientas.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede producir falsos positivos en similitud semantica al comparar frases con vocabulario parecido.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la ficha del modelo base para condiciones y citacion.
- No se ha evaluado robustez frente a sesgos; el modelo base puede reflejar sesgos presentes en sus datos de entrenamiento.
- La cuantizacion en 8 bits puede introducir pequenas diferencias numericas (coseno 0.9999 respecto a la original).

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/paraphrase-multilingual-MiniLM-L12-v2-mlx-8bit
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Alternativa recomendada por el autor para vietnamita: https://huggingface.co/Tiendat88/Vietnamese_Embedding_v2-mlx-8bit
