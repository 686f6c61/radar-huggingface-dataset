# Tiendat88/bge-large-en-v1.5-mlx-6bit

## Resumen

`Tiendat88/bge-large-en-v1.5-mlx-6bit` es una cuantizacion comunitaria a 6 bits en formato MLX del modelo de embeddings `BAAI/bge-large-en-v1.5`, orientada a busqueda semantica y recuperacion de pasajes en chips Apple Silicon. Lo publica el usuario Tiendat88 como conversion derivada del modelo original de BAAI (Beijing Academy of Artificial Intelligence), sin afiliacion con los autores originales, y se distribuye bajo licencia MIT igual que el modelo base. El repositorio ocupa 273 MB (0,3 GB), frente a aproximadamente 1,34 GB de la version original en precision completa.

El modelo resuelve el problema de generar representaciones vectoriales densas para similitud de frases y recuperacion de informacion (pipeline `sentence-similarity`). Su relevancia practica radica en que reduce el espacio en disco y memoria en torno a un 80 % respecto al original manteniendo una calidad casi identica en las pruebas que el autor reporta (XQuAD en y SciFact nDCG@10), lo que lo hace util para ejecutar indices vectoriales locales en Mac con Apple Silicon sin depender de GPU dedicada.

Arquitectura BERT (segun los tags del repositorio), 512 tokens de longitud de procesamiento en los ejemplos de la model card, solo idioma ingles y libreria `mlx`. No hay informacion sobre parametros verificados: el recuento de parametros no esta confirmado y no se debe inferir tamano de pesos ni VRAM a partir de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, segun tags del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de truncado usada en los ejemplos y evaluaciones de la model card; el maximo nativo del modelo base no se detalla en la informacion proporcionada) |
| Tipos de cuantizacion | 6-bit (MLX); existe tambien una variante 8-bit del mismo autor |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El repositorio es una conversion cuantizada a 6 bits del modelo `BAAI/bge-large-en-v1.5`, un encoder tipo BERT entrenado para tareas de similitud de frases y recuperacion de pasajes. La cuantizacion se realiza con la libreria MLX y se consume mediante `mlx-embeddings`. No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO en la informacion disponible; la model card remite al repositorio del modelo original para los detalles de entrenamiento, limitaciones y citacion.

Un detalle tecnico relevante documentado por el autor: este modelo debe usar el vector del token CLS (primera posicion) como embedding, y no la salida `text_embeds` de la libreria `mlx-embeddings`, porque esa salida aplica mean-pooling, metodo que no corresponde a esta arquitectura. El ejemplo de uso normaliza los vectores con norma L2 tras extraer la componente CLS en `float32`. La guia de uso indica preponer a la consulta la instruccion `"Represent this sentence for searching relevant passages: "`, coherente con el patron habitual de la familia BGE.

El autor reporta una comparativa de la cuantizacion frente al original: el 6-bit obtiene XQuAD en nDCG@10 de 97,0 y SciFact nDCG@10 de 82,2, frente a 96,9 y 82,1 del original, con una similitud coseno media de 0,9989 respecto a los embeddings del modelo original. La variante 8-bit obtiene 97,0 y 82,0 con coseno 0,9999. Las condiciones de evaluacion (XQuAD en: 600 consultas sobre 240 pasajes; SciFact: 300 consultas sobre una muestra de 2.000 resumenes de un corpus de 5.183, textos truncados a 512 tokens, solo ingles) las declara el propio autor.

## Capacidades

- Generacion de embeddings de texto densos para similitud de frases y recuperacion semantica de pasajes.
- Busqueda semantica y reranking de documentos en ingles mediante producto escalar de embeddings normalizados.
- Extraccion de representaciones con el token CLS como vector de frase.
- Procesamiento de entradas de hasta 512 tokens con truncado.
- Ejecucion en Apple Silicon mediante MLX, sin GPU dedicada.
- No soporta generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni uso como agente: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica local en Mac: construir un indice de embeddings de una base documental en ingles y recuperar los pasajes mas relevantes para una consulta; el modelo es adecuado porque cabe en memoria de un Mac con Apple Silicon (273 MB) y ofrece una calidad de recuperacion casi identica al original de 1,34 GB.
- RAG en aplicaciones de escritorio: como etapa de recuperacion previa a un LLM generativo en herramientas que corren en local sobre macOS, aprovechando la integracion con MLX y la instruccion de consulta de la familia BGE.
- Deduplicacion y agrupacion de textos: calcular similitud coseno entre titulos, articulos o tickets para detectar duplicados y agrupar por tematica en ingles.
- Filtrado de candidatos en pipelines de moderacion o clasificacion: comparar un texto entrante con un conjunto de ejemplos de referencia y usar la similitud como senal previa a un clasificador mas costoso.
- Busqueda dentro de documentacion tecnica en ingles: indexar manuales o documentacion de producto y ofrecer recuperacion por significado en lugar de coincidencia exacta de palabras.
- Evaluacion de calidad de recuperacion en prototipos de investigacion: el autor proporciona resultados reproducibles en XQuAD en y SciFact, de modo que el modelo sirve como linea base rapida para experimentos de IR en ingles antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son los que reporta el autor de la conversion (no son resultados oficiales de BAAI ni comparables con leaderboards, segun sus propias notas):

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| BAAI/bge-large-en-v1.5 (original) | 1,34 GB | 96,9 | 82,1 | – |
| Tiendat88/bge-large-en-v1.5-mlx-8bit | 356 MB | 97,0 | 82,0 | 0,9999 |
| Tiendat88/bge-large-en-v1.5-mlx-6bit | 273 MB | 97,0 | 82,2 | 0,9989 |

Condiciones declaradas: XQuAD en con 600 consultas sobre 240 pasajes; SciFact con 300 consultas sobre una muestra de 2.000 resumenes de un corpus de 5.183, por lo que las puntuaciones son mas altas que sobre el corpus completo y no son comparables con las tablas publicas; textos truncados a 512 tokens; solo se midio ingles.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un modelo de embeddings y no de generacion.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 273 MB, por lo que la inferencia cabe comodamente en cualquier Mac con Apple Silicon; no se especifica el pico de memoria en ejecucion.
- GPU recomendadas: chips Apple Silicon (serie M) mediante MLX; no esta pensado para GPU NVIDIA en su formato actual, al ser pesos MLX.
- GPU de consumo: si cabe en equipos Apple Silicon basicos; no se indica compatibilidad con GPU consumer de NVIDIA o AMD en la informacion disponible.
- Opciones de despliegue: `mlx-embeddings` (libreria documentada por el autor) con `mlx.core`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles; no se publican mediciones de latencia ni de rendimiento por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/bge-large-en-v1.5-mlx-6bit | no disponible (BERT large del base, no verificado) | 512 tokens en los ejemplos | MIT | safetensors MLX 6-bit | Hugging Face, 0 descargas, 0 likes |
| BAAI/bge-large-en-v1.5 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | MIT | safetensors (original, 1,34 GB) | Hugging Face, ampliamente difundido |
| Tiendat88/bge-large-en-v1.5-mlx-8bit | no disponible | 512 tokens en los ejemplos | MIT | safetensors MLX 8-bit (356 MB) | Hugging Face, mismo autor |

Frente al original, la version 6-bit reduce el tamano un 80 % aproximadamente (273 MB frente a 1,34 GB) con diferencias de 0,1 puntos en nDCG@10 en los dos conjuntos medidos. Frente a la variante 8-bit, el 6-bit ocupa 83 MB menos con la misma puntuacion reportada, a costa de un coseno medio ligeramente inferior con el original (0,9989 frente a 0,9999). No se conocen otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de embeddings en ingles hereda las caracteristicas y posibles sesgos de `BAAI/bge-large-en-v1.5`, cuya documentacion se referencia en la model card.
- Alucinacion: al no generar texto, no hay riesgo de alucinacion en sentido generativo; el riesgo equivalente es recuperar pasajes irrelevantes y tratarlos como correctos, por lo que conviene umbralizar las puntuaciones de similitud.
- Contexto e idioma: solo ingles; entradas truncadas a 512 tokens en los ejemplos, lo que puede perder informacion en documentos largos.
- Uso correcto del pooling: usar `text_embeds` de la libreria (mean-pooling) en lugar del token CLS degrada los embeddings; es una fuente comun de errores de integracion.
- Metodologia de evaluacion: los numeros de XQuAD/SciFact provienen del autor de la conversion y de un subconjunto del corpus SciFact, por lo que no equivalen a resultados de leaderboard.
- Licencia: MIT, permite uso comercial, pero conviene revisar las condiciones del modelo base y citar segun `BAAI/bge-large-en-v1.5`.
- Mantenimiento y confianza: conversion comunitaria sin afiliacion con los autores originales, con 0 descargas y 0 likes en el momento del registro; no consta soporte ni validacion independiente.
- Compatibilidad: requiere MLX y `mlx-embeddings`; no es directamente usable en entornos con GPU NVIDIA ni en los motores de inferencia habituales sin reconversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/bge-large-en-v1.5-mlx-6bit
- Modelo base: https://huggingface.co/BAAI/bge-large-en-v1.5
- Variante 8-bit del mismo autor: https://huggingface.co/Tiendat88/bge-large-en-v1.5-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
