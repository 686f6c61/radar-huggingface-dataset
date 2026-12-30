# turkishai/Qwen3-Embedding-0.6B

## Resumen

`turkishai/Qwen3-Embedding-0.6B` es un espejo del modelo Qwen/Qwen3-Embedding-0.6B publicado por el usuario turkishai, que acompana los pesos originales con una model card en turco y una pequena prueba de recuperacion documental. No es un modelo entrenado por turkishai: segun la propia ficha, los pesos son identicos al lanzamiento original de Qwen y el autor solo anade la documentacion en turco, una imagen de portada y los artefactos de la prueba. El pipeline declarado es `feature-extraction` y la longitud del repositorio es de 1,2 GB con 595.776.512 parametros.

Se trata de un modelo de embeddings de 0,6B orientado a busqueda semantica y RAG, empaquetado en formato safetensors para `transformers`. El interes de este repositorio no esta en la arquitectura, que no cambia respecto al original, sino en que ofrece un ejemplo reproducible y documentado en turco sobre un fallo concreto de recuperacion semantica: consultas de direccion ("que hora sale el ferry" frente a "que hora llega") en las que la similitud coseno puede favorecer el fragmento equivocado.

La relevancia practica es doble: por un lado, sirve como caso de estudio de evaluacion cualitativa de embeddings en un idioma distinto del ingles; por otro, advierte de que un modelo de embeddings no debe desplegarse sin una evaluacion de recuperacion sobre el dominio objetivo. La licencia Apache 2.0 se hereda del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia Qwen3); detalles de capas y dimensiones no disponibles en la informacion proporcionada |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | turco (`tr`) declarado en los metadatos; capacidades multilingues del modelo base no confirmadas aqui |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La informacion proporcionada no documenta la arquitectura interna del modelo: no se indican numero de capas, dimension de embedding, mecanismo de atencion ni longitud de contexto. Lo unico verificable es que hereda la arquitectura y los pesos de Qwen/Qwen3-Embedding-0.6B, con 595.776.512 parametros y pesos en safetensors, y que el pipeline es `feature-extraction`, es decir, produce representaciones vectoriales de texto en lugar de texto generativo (aunque los tags del Hub incluyen `text-generation`, el uso declarado es de embeddings).

Tampoco se describen el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO; todos esos datos figuran como no disponibles. turkishai declara explicitamente que no ha entrenado el modelo ni modificado los ficheros de pesos: la aportacion es documental. La prueba incluida codifica cada texto por separado sin prefijo, normaliza a longitud unidad el vector de la ultima posicion ocupada y mide la similitud coseno entre la consulta y dos candidatos.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion de documentos (pipeline `feature-extraction`).
- Comparacion de similitud entre consulta y pasajes mediante producto escalar o similitud coseno sobre vectores normalizados.
- Uso como codificador en pipelines de RAG y motores de busqueda neuronal.
- Integracion con `transformers` y compatibilidad declarada con `text-embeddings-inference` y `endpoints_compatible`.
- Idioma declarado en los metadatos: turco. El resto de capacidades multilingues del modelo base no se confirma en la informacion disponible.
- No se documentan tool calling, modo de razonamiento, vision ni audio.
- Incluye una prueba reproducible con entradas, salidas en bruto y versiones de software (`deneme.json`) para evaluar discriminacion entre "kalkis" (salida) y "varis" (llegada).

## Casos de uso

- Busqueda semantica en turco: indexar documentos y consultar en lenguaje natural usando los vectores generados por el modelo, comparando por similitud coseno.
- Base de un pipeline RAG en turco: el modelo actua como recuperador denso sobre una base documental y alimenta a un modelo generador que redacta la respuesta.
- Evaluacion de calidad de recuperacion: replicar el experimento de la ficha con preguntas de direccion (salida frente a llegada) para detectar si la similitud coseno prioriza el pasaje equivocado antes de llevar el modelo a produccion.
- Deduplicacion y agrupacion de textos: generar embeddings de un corpus y agrupar por proximidad para detectar documentos duplicados o casi duplicados.
- Sistemas de preguntas frecuentes: emparejar la pregunta del usuario con la entrada mas cercana de una FAQ mediante el vector normalizado.
- Filtrado y clasificacion ligera: usar la representacion vectorial como entrada para un clasificador simple de textos cortos en turco.
- Validacion de modelos de embeddings en produccion: el tamaño de 0,6B permite servirlo con infraestructura modesta y usarlo como linea base frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medida cuantitativa aportada es la prueba incluida en la model card: con la consulta "Vapur ne zaman kalkiyor?" (cuando sale el ferry) y dos candidatos, "Vapur 10.15'te iskeleden ayriliyor" (sale a las 10.15) frente a "Vapur 10.45'te variyor" (llega a las 10.45), las similitudes coseno obtenidas fueron 0,55439 para el candidato A (correcto) y 0,66795 para el B (incorrecto). El autor senala que la prueba es pequena y no representa una tasa de exito general.

| Prueba | Consulta | Candidato A (salida) | Candidato B (llegada) | Resultado |
|---|---|---|---|---|
| Similitud coseno | "Vapur ne zaman kalkiyor?" | 0,55439 | 0,66795 | Gana el candidato incorrecto |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia aritmetica, 595,78 M de parametros en fp16 equivalen a aproximadamente 1,2 GB solo de pesos, a lo que hay que sumar la memoria de activaciones y el contexto; esa cifra es un calculo propio, no un dato publicado.
- GPU recomendadas: no indicadas por el autor. Con 0,6B de parametros el modelo es apto para GPU de consumo y para CPU, sin cifras de rendimiento publicadas.
- Cabe en GPU de consumo: si, por tamano de pesos; no hay confirmacion oficial de latencia ni de VRAM pico.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (etiqueta `text-embeddings-inference` en el repositorio) y endpoints compatibles. No se confirma soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles. En la prueba documentada no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| turkishai/Qwen3-Embedding-0.6B | 595.776.512 | no disponible | Apache 2.0 | Espejo documentado en turco; pesos identicos al original |
| Qwen/Qwen3-Embedding-0.6B | 595.776.512 | no disponible | Apache 2.0 | Modelo original de Qwen; es la referencia directa |
| Otros modelos de embeddings de tamano comparable | no disponible | no disponible | no disponible | No se dispone de datos en la informacion suministrada |

La comparativa se limita al propio modelo base porque no se han proporcionado datos de alternativas.

## Limitaciones y advertencias

- No es un modelo entrenado por turkishai: los pesos son una copia de Qwen/Qwen3-Embedding-0.6B; las mejoras documentadas no implican cambios en el modelo.
- La prueba incluida muestra un caso de fallo: la consulta sobre la salida del ferry obtuvo mayor similitud con el pasaje de llegada (0,66795 frente a 0,55439). La coincidencia lexica puede ocultar informacion direccional.
- El autor advierte explicitamente de que la prueba es pequena y no indica un porcentaje de acierto general.
- No hay benchmarks publicados en la informacion disponible, por lo que el rendimiento en recuperacion no esta avalado por datos.
- El idioma declarado en los metadatos es unicamente turco; el comportamiento en otros idiomas no esta confirmado en esta ficha.
- No se documentan sesgos conocidos, riesgo de alucinacion (el modelo no genera texto libre en su uso declarado) ni restricciones de contexto.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; deben respetarse las condiciones de la licencia original.
- El modelo no modifica los ficheros de pesos, pero los ejemplos de uso pueden referirse al repositorio original; conviene revisar la ficha de Qwen para conocer sus limitaciones completas.
- Antes de usarlo en produccion debe evaluarse la recuperacion sobre el corpus objetivo (por ejemplo, con el conjunto sugerido mteb/turkish-rag-eval y midiendo si el fragmento correcto aparece en el top 5).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turkishai/Qwen3-Embedding-0.6B
- Modelo original: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Model card original (referencia): https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/blob/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3/README.md
- Licencia: https://huggingface.co/turkishai/Qwen3-Embedding-0.6B/blob/main/LICENSE
- Datos de la prueba: https://huggingface.co/turkishai/Qwen3-Embedding-0.6B/blob/main/deneme.json
- Tarjeta en navegador: https://turkishai-blog.static.hf.space/kartlar/qwen3-embedding-0-6b.html
- Articulo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-arama-deneyi.html
- Catalogo de tarjetas: https://turkishai-blog.static.hf.space/modeller.html
- Conjunto de evaluacion sugerido: https://huggingface.co/datasets/mteb/turkish-rag-eval
