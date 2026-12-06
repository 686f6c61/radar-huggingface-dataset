# University-of-Helsinki/filter-verse-embeddings

## Resumen

filter-verse-embeddings es un modelo de representacion de versos (sentence embeddings) desarrollado por la University of Helsinki para el analisis computacional de poesia oral finesa y estonia. Acompana al articulo "Leveraging LLM-Generated Translations to Guide Verse Representation Learning in Finnic Oral Poetry" (Pivovarova, Rainio y Makela), aceptado en Findings of EACL 2027. El modelo convierte versos individuales o secuencias de versos de un poema en vectores densos de 768 dimensiones, disenados para tareas de similitud y recuperacion semantica dentro del corpus FILTER.

Tecnicamente es un transformer de 12 capas con 111,5 millones de parametros y un tokenizador SentencePiece de 32k con balanceo por versos. Admite ventanas de hasta 128 tokens y ofrece dos modos de codificacion: aislado (cada verso por separado) y contextual (versos consecutivos empaquetados, con pooling por verso). Su relevancia radica en que aplica aprendizaje guiado por traducciones generadas con LLM para alinear representaciones de una lengua de bajos recursos con el espacio semantico del ingles.

El modelo esta orientado exclusivamente a investigacion sobre poesia oral, no a proposito general. Su licencia CC BY 4.0 permite uso comercial con atribucion, y el codigo asociado se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas (encoder) con proyeccion aprendida y normalizacion L2 |
| Parametros totales | 111.535.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens por ventana |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fines (fi) y estonio (et) como lenguas fuente; ingles como lengua objetivo de las traducciones de entrenamiento |
| Licencia | CC BY 4.0 (pesos, tokenizador, traducciones, analisis y embeddings); codigo Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch, codigo personalizado) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas que produce embeddings de 768 dimensiones. Utiliza un tokenizador SentencePiece de 32k vocabulario balanceado por versos y procesa ventanas de hasta 128 tokens. La codificacion aislada agrupa cada verso con sus tokens de frontera; la contextual empaqueta versos consecutivos de un poema y agrega los tokens de contenido de cada verso. En ambos casos se aplica una proyeccion aprendida y normalizacion L2. Un verso demasiado largo se trunca y un verso contextual vacio devuelve un vector de ceros.

El entrenamiento combina tres objetivos con pesos: 0,45 de alineamiento de versos, 0,45 de alineamiento de palabras y 0,10 de modelado de lenguaje enmascarado (MLM). El checkpoint publicado corresponde a la epoca 200. La innovacion principal es el uso de traducciones al ingles generadas con `unsloth/DeepSeek-R1-BF16` a partir del corpus FILTER como senal de supervision, junto con analisis de palabras, para guiar el aprendizaje de representaciones. Como profesores en el espacio ingles se emplean `all-mpnet-base-v2` y `ModernBERT-base`. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla del corpus FILTER.

## Capacidades

- Generacion de embeddings de versos en fines y estonio, en modo aislado y contextual.
- Similitud semantica entre versos y recuperacion (retrieval) dentro de corpus de poesia oral.
- Alineamiento cross-lingue fines/estonio con el espacio semantico del ingles mediante traducciones generadas por LLM.
- Analisis de palabras a nivel sub-verso (word alignment) segun los objetivos de entrenamiento.
- Modelado de lenguaje enmascarado como tarea auxiliar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de embeddings, no un modelo generativo.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Busqueda semantica en archivos de poesia oral: indexar los embeddings de cada verso del corpus FILTER y recuperar versos similares a una consulta mediante similitud coseno, aprovechando el modo aislado.
- Analisis de variacion y formulaicidad: comparar versos contextuales de distintos poemas para detectar formulas y variantes, usando el modo contextual que captura el entorno del verso.
- Estudios cross-lingue fines-estonio: alinear versos de ambas tradiciones en un espacio comun para estudiar correspondencias tematicas y estilisticas.
- Clustering y exploracion de corpus: agrupar versos por similitud para descubrir temas recurrentes en colecciones de poesia oral de gran tamano.
- Anotacion asistida por recuperacion: dado un verso anotado manualmente, recuperar candidatos similares para acelerar el etiquetado en proyectos de humanidades digitales.
- Evaluacion de traducciones generadas por LLM: medir la cercania semantica entre versos originales y sus traducciones al ingles en el espacio de embeddings.
- Reproduccion de investigacion: servir como base para replicar los experimentos del articulo con el codigo y los datos publicados en Zenodo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark de recuperacion del articulo:

| Metrica | Valor |
|---|---|
| P@1 (precision at 1) | 0,4092 |
| UAP | 0,5553 |
| Perdida MLM | 1,7873 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 111,5 millones de parametros (unos 0,45 GB en float32), cabe holgadamente en cualquier GPU consumer; en CPU la inferencia es viable para lotes moderados.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU con al menos 1-2 GB de VRAM (GTX 1650, RTX 3060, etc.) es suficiente. En A100/H100 el cuello de botella sera el procesamiento por lotes, no la memoria.
- Cabe en GPU consumer: si, en practicamente todas.
- Opciones de despliegue: el modelo usa codigo personalizado (`FilterVerseEncoder`), por lo que se instala via `pip install ./filter-verse-embeddings-paper` desde el repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; al ser un encoder, la integracion tipica es mediante la clase propia o un wrapper de sentence-transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Enfoque |
|---|---|---|---|---|---|
| filter-verse-embeddings | 111,5 M | 128 tokens | 768 | CC BY 4.0 | Versos fines/estonio, poesia oral |
| all-mpnet-base-v2 | ~109 M | 384 tokens | 768 | Apache 2.0 | Embeddings generales en ingles |
| ModernBERT-base | ~149 M | 8192 tokens | 768 | Apache 2.0 | Embeddings y clasificacion en ingles |

La comparacion con estos modelos es solo orientativa: ambos son profesores en el entrenamiento de filter-verse-embeddings y no estan especializados en fines, estonio ni poesia oral. No se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito especifico: disenado para investigacion sobre poesia oral finesa y estonia; su rendimiento fuera de ese dominio no esta validado.
- Las traducciones y representaciones del profesor en ingles se generaron con un LLM y pueden introducir errores que se propagan al espacio de embeddings.
- La evaluacion cubre unicamente el corpus y las tareas del articulo; no hay garantias de generalizacion.
- Ventana de contexto limitada a 128 tokens: los versos mas largos se truncan.
- Un verso contextual vacio devuelve un vector de ceros, lo que puede distorsionar calculos de similitud si no se filtra.
- Riesgo de sesgos derivados del corpus FILTER y de las traducciones generadas; no se documentan evaluaciones de sesgo.
- Licencia CC BY 4.0 para pesos y artefactos: permite uso comercial con atribucion, pero el texto y metadatos del corpus original conservan los terminos de FILTER data.
- Requiere codigo personalizado para la carga del modelo; no es compatible directamente con pipelines estandar sin adaptacion.
- No es un modelo generativo: no debe emplearse para generacion de texto, razonamiento ni tareas de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/University-of-Helsinki/filter-verse-embeddings
- Codigo e instrucciones (GitHub): https://github.com/hsci-r/filter-verse-embeddings-paper
- Archivo permanente de codigo (Zenodo): https://zenodo.org/records/24536150
- Archivo permanente del modelo (Zenodo): https://zenodo.org/records/24536152
- Traducciones, analisis de palabras y datos del articulo (Zenodo): https://zenodo.org/records/24536154
- Embeddings aislados y contextuales (Zenodo): https://zenodo.org/records/24536159
- Corpus original FILTER: https://github.com/hsci-r/filter-data
- Modelo profesor all-mpnet-base-v2: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Modelo profesor ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Instrucciones de reproduccion: https://github.com/hsci-r/filter-verse-embeddings-paper/blob/main/docs/reproduce.md
