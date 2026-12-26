# Papuguinho/aac-pictogram-retriever-ptbr-GGUF

## Resumen

aac-pictogram-retriever-ptbr-GGUF es la distribucion en formato GGUF del modelo de embeddings tardellirs/aac-pictogram-retriever-ptbr, un modelo de 155 millones de parametros especializado en recuperar pictogramas ARASAAC a partir de busquedas cortas en portugues de Brasil. Lo publica el usuario Papuguinho como builds listos para llama.cpp, pensados para ejecutarse en CPU sin GPU. El modelo resuelve un problema concreto de comunicacion aumentativa y alternativa (CAA/AAC): dado un termino o frase, devuelve el pictograma mas adecuado entre un catalogo de unos 13.800 pictogramas.

Se trata de un modelo de sentence-similarity (feature-extraction) con arquitectura encoder tipo transformer de 155,4 millones de parametros, cuantizado en cuatro variantes GGUF (Q4_K_M, Q6_K, Q8_0 y F16) que ocupan entre 109 MB y 312 MB. La relevancia actual radica en que permite desplegar recuperacion semantica de pictogramas en hardware muy modesto (175-327 MB de memoria del servidor) con latencias de 275-387 ms por tablero de 14 busquedas sobre 4 hilos de CPU AMD Zen 2, manteniendo una similitud coseno de 0,980-0,993 frente al modelo original en PyTorch.

La licencia es Gemma Terms of Use, heredada del modelo base, y el modelo esta orientado exclusivamente al portugues (pt / pt-BR). No incluye las imagenes de los pictogramas, que se distribuyen por separado bajo CC BY-NC-SA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings (task: feature-extraction / sentence-similarity); arquitectura exacta no disponible |
| Parametros totales | 155.407.104 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, F16 (GGUF) |
| Idiomas soportados | Portugues (pt, portugues de Brasil) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un encoder de 155 millones de parametros que produce embeddings de frases y se usa para recuperacion y reranking de pictogramas ARASAAC. El detalle de la arquitectura interna (numero de capas, dimensiones, atencion) no esta disponible en la informacion proporcionada. La recuperacion se realiza mediante busqueda por similitud coseno entre embeddings normalizados, aplicando prefijos especificos: `task: search result | query: <texto>` para la consulta y `title: none | text: <etiquetas, sinonimos y tags>` para el pictograma.

Los datos de entrenamiento concretos (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite a la pagina del modelo original para los detalles completos de entrenamiento. El repositorio enlaza ademas un corpus de benchmark de recuperacion y un dataset de entrenamiento de pares consulta-pictograma con reranking graduado. Las builds GGUF se generaron con llama.cpp y se validaron comparando sus embeddings contra los del modelo original en PyTorch, con similitud coseno de 0,980 a 0,987 para Q4_K_M, 0,985 a 0,991 para Q6_K, 0,985 a 0,993 para Q8_0 y 0,991 para F16.

## Capacidades

- Generacion de embeddings de frases y terminos en portugues de Brasil para busqueda semantica.
- Recuperacion (retrieval) de pictogramas ARASAAC a partir de consultas cortas.
- Reranking de resultados de recuperacion (la build Q8_0 alcanza 0,948 frente a 0,960 del modelo original).
- Soporte de similitud coseno y normalizacion de vectores; requiere aplicar prefijos especificos de tarea.
- Procesamiento por lotes de consultas (un tablero implica 14 busquedas por lote).
- Ejecucion en CPU mediante llama.cpp / llama-server, sin necesidad de GPU.
- Compatibilidad con endpoints tipo OpenAI (`/v1/embeddings`) en llama-server.
- No es un modelo generativo: no produce texto, solo vectores de embedding.

## Casos de uso

- Comunicacion aumentativa y alternativa (CAA/AAC) en aplicaciones que sugieren pictogramas durante la redaccion de mensajes: el modelo convierte una palabra o frase del usuario en un embedding y recupera los pictogramas mas cercanos por similitud coseno entre el catalogo ARASAAC.
- Construccion de tableros de comunicacion asistida: un generador de tableros puede consultar el retriever en lotes de busquedas (el benchmark usa tableros de 14 consultas) para proponer las etiquetas visuales mas apropiadas.
- Buscadores semanticos en aplicaciones educativas en portugues: recuperar pictogramas para terminos escolares, emociones o acciones sin depender de coincidencia exacta de palabras.
- Reranking de candidatos en un pipeline de busqueda: tras una primera recuperacion lexical, reordenar los pictogramas candidatos por relevancia semantica con el modelo, ya que soporta tareas de reranking.
- Despliegue en entornos con recursos muy limitados: al funcionar con llama.cpp y cuantizacion GGUF, puede ejecutarse en CPUs modestas (175-327 MB de memoria del servidor y centenares de milisegundos por tablero), adecuado para prototipos, dispositivos comunitarios o servidores sin GPU.
- Investigacion sobre recuperacion semantica en lenguas de baja representacion: sirve como baseline reproducible con corpus de evaluacion y juicios de relevancia publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos para las builds GGUF en la informacion disponible. Los datos concretos disponibles son:

| Metrica | Valor |
|---|---|
| R@5 del modelo original (sobre 13.800 pictogramas) | 0,786 |
| Precision de reranking Q8_0 / modelo original | 0,948 / 0,960 |
| Similitud coseno frente a PyTorch, Q4_K_M | 0,980-0,987 |
| Similitud coseno frente a PyTorch, Q6_K | 0,985-0,991 |
| Similitud coseno frente a PyTorch, Q8_0 | 0,985-0,993 |
| Similitud coseno frente a PyTorch, F16 | 0,991 |

| Build | Tamano | Memoria del servidor | Tiempo por tablero (14 busquedas) |
|---|---|---|---|
| aac-Q4_K_M.gguf | 109 MB | 175 MB | 275 ms |
| aac-Q6_K.gguf | 134 MB | 158 MB | 387 ms |
| aac-Q8_0.gguf (recomendada) | 167 MB | 189 MB | 315 ms |
| aac-f16.gguf | 312 MB | 327 MB | 380 ms |

Medido con llama-server en 4 hilos de una CPU AMD Zen 2. La recall no se midio por separado para cada build GGUF.

## Requisitos de hardware

- VRAM estimada: no se necesita GPU; el modelo se ejecuta en CPU. El tamaño en disco de las builds va de 109 MB (Q4_K_M) a 312 MB (F16) y la memoria del servidor entre 158 MB y 327 MB.
- GPU recomendadas: no aplica; el uso previsto es CPU. Cualquier GPU compatible con llama.cpp podria usarse, pero no hay datos de rendimiento en GPU.
- Cabe en GPU de consumo y en CPUs modestas: con menos de 350 MB de memoria, funciona en practicamente cualquier equipo; el autor lo midio en 4 hilos de AMD Zen 2.
- Opciones de despliegue: llama.cpp y llama-server (con flags `--embedding --pooling mean`), con API compatible con `/v1/embeddings`; tambien cabria cualquier runtime que consuma GGUF.
- Latencia y throughput: 275-387 ms por tablero de 14 busquedas segun la build, en 4 hilos de CPU AMD Zen 2; Q4_K_M es la mas rapida (275 ms) y Q8_0 la recomendada por precision (315 ms).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (retrievers de pictogramas o embeddings especializados en portugues) con datos medibles. Los recursos relacionados del mismo autor son componentes complementarios, no alternativas equivalentes: el modelo original en PyTorch (tardellirs/aac-pictogram-retriever-ptbr), generadores de tableros (Gemmuguinho 636M y board generator 770M) y los datasets de benchmark y entrenamiento.

## Limitaciones y advertencias

- Usuarios de CAA: muchos son ninos que no pueden informar facilmente de un resultado erroneo; se recomienda que un cuidador, docente o terapeuta del lenguaje revise la salida antes de usarla.
- Los modelos no han sido validados clinicamente.
- Solo soporta portugues (pt-BR); no hay evidencia de funcionamiento en otros idiomas.
- La recuperacion puede fallar o devolver pictogramas poco adecuados; R@5 del modelo original es 0,786, lo que implica una tasa de fallo relevante en el top 5.
- Es obligatorio aplicar los prefijos de tarea (`task: search result | query: ...` y `title: none | text: ...`), normalizar los vectores y usar similitud coseno; omitir esto degrada los resultados.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y de redistribucion; hay que revisar los terminos antes de desplegar en produccion.
- Los pictogramas ARASAAC son propiedad del Gobierno de Aragon (creados por Sergio Palao) y se distribuyen bajo CC BY-NC-SA; este repositorio no incluye las imagenes, y su uso no comercial debe respetarse.
- No se midio recall por separado para cada build GGUF; la precision de reranking de las builds es ligeramente inferior a la del modelo original (0,948 frente a 0,960 con Q8_0).
- Longitud de contexto no disponible: no se conocen los limites de longitud de entrada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Papuguinho/aac-pictogram-retriever-ptbr-GGUF
- Modelo original: https://huggingface.co/tardellirs/aac-pictogram-retriever-ptbr
- Benchmark de recuperacion: https://huggingface.co/datasets/tardellirs/aac-pictogram-retrieval-ptbr
- Datos de entrenamiento de recuperacion: https://huggingface.co/datasets/tardellirs/aac-pictogram-retrieval-ptbr-training
- Gemmuguinho 636M: https://huggingface.co/Papuguinho/gemmuguinho-636m
- Gemmuguinho 636M GGUF: https://huggingface.co/Papuguinho/gemmuguinho-636m-GGUF
- Board generator 770M: https://huggingface.co/tardellirs/aac-board-generator-770m-ptbr
- Board generator 770M GGUF: https://huggingface.co/tardellirs/aac-board-generator-770m-ptbr-GGUF
- ARASAAC: https://arasaac.org
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- DOI: https://doi.org/10.57967/hf/9658
