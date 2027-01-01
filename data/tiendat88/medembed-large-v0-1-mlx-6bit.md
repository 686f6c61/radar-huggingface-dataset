# Tiendat88/MedEmbed-large-v0.1-mlx-6bit

## Resumen

MedEmbed-large-v0.1-mlx-6bit es una cuantizacion de 6 bits en formato MLX del modelo de embeddings abhinand/MedEmbed-large-v0.1, orientado a busqueda semantica en el dominio biomedico. La conversion la ha realizado el usuario Tiendat88, no los autores originales, y esta pensada para ejecutar inferencia sobre chips de Apple Silicon mediante la libreria mlx-embeddings. El repositorio ocupa 0,3 GB y la model card indica un tamano de 273 MB.

El modelo resuelve el problema de recuperar documentos relevantes por similitud semantica, generando vectores normalizados a partir de la representacion del token CLS. Al ser una cuantizacion del modelo base BERT large original (1,34 GB), mantiene practicamente intactas las metricas de recuperacion del original: nDCG@10 de 95,3 en XQuAD en y de 80,9 en SciFact, con una similitud coseno media de 0,9990 respecto al modelo sin cuantizar.

Su relevancia radica en que permite desplegar un encoder de embeddings en equipos con memoria unificada de Apple sin depender de GPU dedicadas, con una reduccion de tamano de pesos de aproximadamente un factor de cinco respecto al checkpoint original. La ventana de contexto en la inferencia de praticas se corta a 512 tokens, segun los experimentos del autor. El modelo solo se ha medido en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), segun los tags del repo |
| Parametros totales | No disponible (el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens en los experimentos del autor; la longitud maxima nativa no se especifica |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base model abhinand/MedEmbed-large-v0.1, etiquetado como bert en el repositorio. Se utiliza como encoder de frases y los embeddings se extraen del token inicial (CLS) del ultimo hidden state, seguido de normalizacion L2. La model card advierte expresamente de que no debe usarse la funcion text_embeds de la libreria mlx-embeddings, porque esta hace mean-pooling y no corresponde a la arquitectura del checkpoint.

Al tratarse de una conversacion comunitaria a 6 bits, no se emite informacion nueva sobre los datos de entrenamiento, el dataset ni el procedimiento de alineacion (RLHF, DPO u otro). La model card remite al repositorio del modelo original abhinand/MedEmbed-large-v0.1 para conocer los detalles de entrenamiento, las limitaciones y la cita asociada. El checkpoint cuantizado no ha sido sometido a un recuento de parametros verificado, y el unico dato de tamano facilitado por el autor es el peso del repositorio: 273 MB.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion (sentence-similarity).
- Busqueda semantica en ingles sobre corpus biomedicos, con la representacion CLS del encoder.
- Normalizacion L2 incluida en el ejemplo de inferencia de la model card, de modo que los productos escalares equivalen a similitudes coseno.
- Compatibilidad con la libreria mlx-embeddings para ejecucion en Apple Silicon.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, vision, audio ni modo thinking.

## Casos de uso

- Recuperacion de literatura biomedica en local: el modelo puede indexar resumenes y articulos en un Mac con Apple Silicon y responder consultas en lenguaje natural por similitud coseno, evitando el envio de datos a servicios en la nube. Las mediciones del autor sobre SciFact (nDCG@10 de 80,9 en una muestra de 2.000 resumenes) respaldan esta aplicacion.
- Busqueda semantica dentro de aplicaciones de escritorio en macOS: al ejecutarse con MLX y ocupar 273 MB, el encoder cabe en la memoria unificada y puede integrarse en utilidades locales de indexacion de notas, correos o historiales clinicos anonimizados sin GPU dedicada.
- Re-ranking de resultados en pipelines de question answering: los vectores normalizados a partir del token CLS sirven para puntuar y reordenar fragmentos candidatos devueltos por un recuperador disperso (BM25) en un sistema RAG biomedico.
- Deduplicacion y agrupacion de documentos: el embedding permite calcular la matriz de similitud coseno entre registros y agrupar abstracts, notas clinicas o preguntas frecuentes que describen el mismo concepto con distinta redaccion.
- Clasificacion por similitud con prototipos: comparar el embedding de un fragmento con un conjunto de etiquetas vectorizadas (por ejemplo, categorias de especialidad medica) para asignar categoria sin reentrenar el modelo.
- Deteccion de duplicados en formularios de preguntas frecuentes: al estar entrenado sobre texto biomedico, reduce falsos positivos frente a encoders genericos cuando dos preguntas usan terminologia clinica equivalente.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor de la cuantizacion:

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (MedEmbed-large-v0.1) | 1,34 GB | 95,3 | 80,7 | — |
| MLX 8-bit | 356 MB | 95,3 | 80,5 | 0,9999 |
| MLX 6-bit | 273 MB | 95,3 | 80,9 | 0,9990 |

Notas del autor sobre las evaluaciones: XQuAD en comprende 600 preguntas sobre 240 pasajes; SciFact comprende 300 consultas sobre una muestra de 2.000 resumenes de un corpus de 5.183, por lo que las puntuaciones no son comparables con los leaderboards. Los textos se truncan a 512 tokens y solo se ha medido en ingles. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 0,3 GB y la model card indica 273 MB de pesos; con activaciones y tokenizer el consumo sera ligeramente superior, pero no hay cifras publicadas por el autor.
- GPU recomendadas: el modelo esta disenado para Apple Silicon con MLX; no se proporcionan pruebas sobre GPU NVIDIA, AMD o TPU.
- Compatibilidad con consumer GPU: no aplica, ya que el formato es MLX y no se distribuye una version GGUF o safetensors estandar equivalente en este repositorio.
- Opciones de despliegue: mlx-embeddings para Python (instalable con pip); los formatos GGUF, vLLM, TGI, Ollama y llama.cpp no estan soportados en este repositorio.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de tiempo.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedEmbed-large-v0.1 (original) | 1,34 GB | 512 tokens en evaluacion | XQuAD en 95,3; SciFact 80,7 | Apache-2.0 | Hugging Face (abhinand/MedEmbed-large-v0.1) |
| MedEmbed-large-v0.1 MLX 8-bit | 356 MB | 512 tokens en evaluacion | XQuAD en 95,3; SciFact 80,5 | Apache-2.0 | Hugging Face (Tiendat88/MedEmbed-large-v0.1-mlx-8bit) |
| MedEmbed-large-v0.1 MLX 6-bit (este modelo) | 273 MB | 512 tokens en evaluacion | XQuAD en 95,3; SciFact 80,9 | Apache-2.0 | Hugging Face (Tiendat88/MedEmbed-large-v0.1-mlx-6bit) |

No se dispone de informacion sobre otros modelos comparables en el mismo nicho (embeddings biomedicos cuantizados para MLX) en los materiales proporcionados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar del modelo original conviene consultar las limitaciones descritas en abhinand/MedEmbed-large-v0.1.
- Riesgo de alucinacion: el modelo no genera texto, pero la calidad de los embeddings puede degradar la recuperacion en dominios distintos del biomedico o en textos fuera de ingles.
- Limitaciones de contexto e idioma: la ventana usada en las evaluaciones es de 512 tokens (truncando los textos); la model card solo reporta mediciones en ingles, pese a que el ejemplo de uso incluye oraciones sobre Hanoi y Vietnam.
- Licencia: Apache-2.0, heredada del modelo original; el autor indica que es la misma que la del modelo base y que la conversion es comunitaria y no esta afiliada a los autores originales.
- Caveats de produccion: el recuento de parametros del repositorio no esta verificado y no depende del tamano del repo para estimar consumo; debe usarse el vector del token CLS en lugar de text_embeds de la libreria, cuyo mean-pooling no corresponde a este checkpoint.
- La model card esta redactada en vietnamita e ingles, con datos de evaluacion limitados a dos tareas; conviene validar el rendimiento en el dominio concreto de destino antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/MedEmbed-large-v0.1-mlx-6bit
- Modelo base: https://huggingface.co/abhinand/MedEmbed-large-v0.1
- Conversion MLX 8-bit del mismo autor: https://huggingface.co/Tiendat88/MedEmbed-large-v0.1-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
