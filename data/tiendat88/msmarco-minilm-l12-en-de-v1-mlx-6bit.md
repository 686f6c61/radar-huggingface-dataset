# Tiendat88/msmarco-MiniLM-L12-en-de-v1-mlx-6bit

## Resumen

`Tiendat88/msmarco-MiniLM-L12-en-de-v1-mlx-6bit` es una cuantizacion a 6 bits en formato MLX del cross-encoder `cross-encoder/msmarco-MiniLM-L12-en-de-v1`, un modelo de reranking de pasajes para busqueda documental. Lo publica el usuario Tiendat88 como conversion comunitaria (no afiliada a los autores originales) y esta pensado para ejecutarse en Mac con chip Apple mediante la libreria `mlx-embeddings`.

El modelo resuelve la segunda fase de un pipeline de recuperacion: dada una consulta y un conjunto de candidatos recuperados por un buscador vectorial, asigna una puntuacion de relevancia a cada par consulta-documento y reordena los resultados. La cuantizacion reduce el peso del repositorio a unos 96 MB (frente a 471 MB del original), lo que permite ejecutar el reranker en portatiles Apple sin GPU dedicada.

Su relevancia radica en que conserva practicamente el rendimiento del original en las mediciones del autor de la conversion (correlacion de puntuaciones de 0,9992 con el modelo sin cuantizar) a cambio de una fraccion del espacio en disco y, presumiblemente, menor huella de memoria. Es un modelo bilingue ingles-aleman; no se ha evaluado ni declarado soporte para castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MiniLM-L12, cross-encoder de 12 capas) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado aplicado en la evaluacion del autor) |
| Tipos de cuantizacion | 6 bits (formato MLX); existe tambien una variante de 8 bits del mismo autor |
| Idiomas soportados | ingles (en) y aleman (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con la cabeza de clasificacion en `classifier.safetensors` |

## Arquitectura y entrenamiento

Es un cross-encoder basado en BERT MiniLM-L12: el par (consulta, documento) se concatena y se procesa conjuntamente por el transformer, y la representacion del token `[CLS]` (pooler output) se pasa por una cabeza lineal de una sola salida que produce un logit de relevancia. Al ser un cross-encoder, la atencion se calcula sobre consulta y documento a la vez, lo que permite capturar interacciones termino a termino a costa de no poder precalcular embeddings de documentos.

El modelo original fue entrenado por el proyecto `cross-encoder` sobre datos de MS MARCO en version bilingue ingles-aleman. Esta ficha corresponde a una conversion comunitaria: los pesos del transformer se cuantizan a 6 bits en MLX, mientras que la cabeza de clasificacion se mantiene en un archivo separado (`classifier.safetensors`) porque `mlx-embeddings` no incluye una clase de scoring para esta arquitectura. Los detalles de entrenamiento, datos y procedimiento de destilacion figuran en la model card del modelo base, no en este repositorio. La cuantizacion no incluye reentrenamiento (no hay QAT ni ajuste posterior documentado).

## Capacidades

- Reranking de pares consulta-documento: devuelve un logit crudo por par; puntuaciones mas altas indican mayor relevancia.
- Busqueda bilingue ingles-aleman: el modelo base esta entrenado para consultas y pasajes en ambos idiomas.
- Integracion en pipelines de recuperacion en dos fases (retriever vectorial + reranker cross-encoder).
- Ejecucion nativa en Apple silicon mediante MLX, sin dependencia de CUDA.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso.
- No tiene modo de vision, audio ni etiquetas think.
- Truncado a 512 tokens en la practica; los documentos mas largos deben trocearse.

## Casos de uso

- Reranking en un buscador interno de documentacion tecnica corporativa: se recuperan los 50-100 candidatos mas cercanos con un modelo de embeddings y este cross-encoder reordena los 20 mejores; al ser bilingue en-en/de, sirve para bases de conocimiento con contenido en ambos idiomas.
- Busqueda semantica en portatiles Mac de desarrollo: al ocupar 96 MB y ejecutarse con MLX, permite probar y depurar pipelines de reranking localmente sin servidor GPU.
- Sistemas de preguntas y respuestas extractivas (RAG): se puntuan los fragmentos recuperados antes de pasarlos a un LLM generador, reduciendo el ruido en el contexto y el coste de tokens.
- Filtrado de resultados en un motor de busqueda de comercio electronico: reordenar titulos y descripciones de producto frente a una consulta del usuario; la latencia baja del MiniLM permite reordenar decenas de candidatos por peticion.
- Evaluacion offline de un retriever: usar el reranker como juez de relevancia para comparar configuraciones de chunking o de modelos de embeddings midiendo el desplazamiento de ranking que produce.
- Prototipado en investigacion sobre recuperacion multilingue: sirve como linea base rapida en experimentos en ingles y aleman antes de escalar a modelos cross-encoder mayores.
- Deduplicacion y ordenacion de respuestas candidatas en un asistente interno: dado que solo puntua, no alucina texto y su salida es determinista.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversion. Las mediciones se hicieron con 200 consultas por conjunto, reordenando 20 pasajes recuperados por `Vietnamese_Embedding_v2` con el pasaje correcto siempre presente, textos truncados a 512 tokens. Solo se midio aleman. Las puntuaciones son nDCG@10 sobre logits crudos y no son comparables con tablas de leaderboard.

| Modelo | Tamano | XQuAD de nDCG@10 | GermanQuAD nDCG@10 | Correlacion de puntuaciones con el original |
|---|---|---|---|---|
| Original (sin cuantizar) | 471 MB | 95,3 | 93,3 | – |
| MLX 8-bit | 125 MB | 95,3 | 93,4 | 0,9999 |
| MLX 6-bit (este modelo) | 96 MB | 95,3 | 93,4 | 0,9992 |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K, que no aplican a un modelo de ranking.

## Requisitos de hardware

- Inferencia en Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no hay soporte CUDA documentado en este repositorio.
- Huella en disco: 96 MB de pesos. La VRAM o memoria unificada necesaria para inferencia no esta indicada; con pesos de 6 bits y contexto de 512 tokens el modelo cabe holgadamente en cualquier Mac moderno, pero no se publica una cifra medida.
- No cabe en el ecosistema de despliegue habitual basado en CUDA (vLLM, TGI) sin reconvertir los pesos; llama.cpp y Ollama no cargan formato MLX.
- Librerias necesarias: `mlx-embeddings`, `mlx.core`, `transformers` (solo para el tokenizador) y `huggingface_hub`.
- El codigo de ejemplo requiere cargar `classifier.safetensors` por separado y aplicar manualmente la capa lineal, porque `mlx-embeddings` no trae clase de scoring para esta arquitectura.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cross-encoder/msmarco-MiniLM-L12-en-de-v1` (original) | 471 MB | 512 tokens | Referencia (nDCG@10 95,3 en XQuAD de; 93,3 en GermanQuAD) | Apache-2.0 | Hugging Face, formato PyTorch/safetensors |
| Este modelo (MLX 6-bit) | 96 MB | 512 tokens | nDCG@10 95,3 / 93,4; correlacion 0,9992 con el original | Apache-2.0 | Hugging Face, formato MLX |
| `Tiendat88/msmarco-MiniLM-L12-en-de-v1-mlx-8bit` | 125 MB | 512 tokens | nDCG@10 95,3 / 93,4; correlacion 0,9999 con el original | Apache-2.0 | Hugging Face, formato MLX |

No se dispone de datos comparativos con otros cross-encoders (por ejemplo, variantes de mayor tamano del mismo proyecto) en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 512 tokens: los documentos mas largos deben dividirse y puntuarse por fragmentos, lo que puede alterar el ranking.
- Solo ingles y aleman; no hay evaluacion ni declaracion de soporte para castellano.
- Las metricas publicadas se midieron sobre 200 consultas en aleman con el pasaje correcto siempre presente, lo que sobreestima el rendimiento frente a un escenario real con distractores dificiles y no es comparable con leaderboards.
- Las puntuaciones de salida son logits crudos, no probabilidades calibradas en 0-1; si se necesitan umbrales hay que aplicar una transformacion propia.
- Conversion comunitaria: no esta validada por los autores originales del modelo base ni por el equipo de MLX.
- Requiere codigo adicional para el scoring: la cabeza de clasificacion esta fuera del modulo `mlx_embeddings`, por lo que hay riesgo de errores de integracion si se actualiza la libreria.
- Muy pocas descargas y likes en el momento de la ficha; sin evidencia de uso en produccion.
- Riesgo de sesgo heredado del modelo base (MS MARCO, dominios web y enciclopedicos en ingles y aleman), no documentado en esta ficha.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar la model card del modelo base para condiciones de atribucion y citacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/msmarco-MiniLM-L12-en-de-v1-mlx-6bit
- Modelo base: https://huggingface.co/cross-encoder/msmarco-MiniLM-L12-en-de-v1
- Variante 8-bit del mismo autor: https://huggingface.co/Tiendat88/msmarco-MiniLM-L12-en-de-v1-mlx-8bit
- Libreria de inferencia: https://github.com/Blaizzy/mlx-embeddings
