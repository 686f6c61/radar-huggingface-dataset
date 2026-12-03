# Xylolabs/OmniEVIE-4B-GGUF

## Resumen

OmniEVIE-4B-GGUF es una versión cuantizada en formato GGUF del modelo de embeddings multimodales OmniEVIE-4B, desarrollado por Tencent y convertido y cuantizado por Xylolabs. Se trata de un modelo de extracción de características orientado a la recuperación (retrieval) de texto, imágenes y documentos, basado en la arquitectura multi-vector con late interaction (MaxSim), lo que permite puntuar consultas contra documentos a nivel de token en lugar de comprimir todo en un único vector denso.

El problema que resuelve es la búsqueda semántica multimodal de alta precisión: encontrar la prueba (evidence) exacta dentro de tablas densas, páginas de documentos o contenido visual, manteniendo latencias bajas incluso a escala de millones de documentos. Según la model card original, el modelo ocupa el puesto número 1 en el leaderboard de MMEB (categoría non-audio) y es líder en MMEB-v3 y ViDoRe V3 según Papers with Code.

Esta versión GGUF permite ejecutar el modelo localmente vía llama.cpp (rama específica `omnievie`), con cuantizaciones desde Q4_K_S (2,57 GB) hasta BF16 (8,43 GB), de modo que cualquier archivo cabe en una GPU de consumo de 24 GB. La salida son embeddings multi-vector normalizados de 2048 dimensiones por token, con la torre de visión incluida como archivo `mmproj` BF16 independiente. La entrada de vídeo queda fuera de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding multimodal multi-vector con late interaction (MaxSim), con torre de visión (mmproj) |
| Parametros totales | 4.210.996.224 (4,21 B) |
| Parametros activos | no disponible (no se indica arquitectura MoE) |
| Longitud de contexto | no disponible (los ejemplos usan contexto de 8K tokens) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con NOTICE de Tencent) |
| Formato de pesos | GGUF (modelo base en safetensors) |

Datos adicionales:

| Parametro | Valor |
|---|---|
| Dimension del embedding | 2048 valores float32 por token (multi-vector) |
| Tamano del repositorio | 25,5 GB (todos los cuants) |
| Pipeline | feature-extraction |
| Modelo base | tencent/OmniEVIE-4B |

## Arquitectura y entrenamiento

OmniEVIE-4B es un modelo de embeddings multimodal de 4,21 B de parametros que sigue el paradigma multi-vector con late interaction: en lugar de producir un unico vector por documento, genera un embedding normalizado de 2048 dimensiones por cada token, y la similitud consulta-documento se calcula sumando, para cada token de la consulta, el maximo producto punto contra los tokens del documento (MaxSim). Este enfoque, heredado de la familia ColBERT/ColPali, preserva detalles finos como una celda concreta de una tabla o una clausula enterrada en un documento largo, algo que los embeddings de vector unico tienden a diluir.

La modalidad visual se gestiona mediante una torre de vision (vision tower) que se distribuye por separado como `mmproj-OmniEVIE-4B-BF16.gguf` (0,68 GB), permitiendo incrustar texto e imagenes en una sola pasada mediante la herramienta `llama-mtmd-embedding` de la rama `omnievie` de llama.cpp de Xylolabs. El prompt de imagen usa el token especial `<__media__>` dentro de la plantilla de chat del modelo. El modelo original soporta ademas entrada de video, aunque esta conversión GGUF la omite. El "query gate" de Tencent se mantiene sin cambios respecto al modelo base. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO; el paper de referencia es arXiv:2611.32203.

## Capacidades

- Extraccion de embeddings multi-vector (2048 dimensiones por token) para recuperacion de alta precision con puntuacion MaxSim.
- Retrieval de texto a texto y texto a imagen: la tabla de accuracy incluye tareas como MSCOCO text-to-image.
- Retrieval sobre documentos con contenido visual (paginas PDF, tablas, capturas), evaluado en ViDoRe V3.
- Embeddings de imagen mediante la torre de vision incluida como mmproj BF16.
- Un solo modelo para todas las modalidades evaluadas en MMEB (multimodal embedding benchmark), donde figura como numero 1 en la categoria non-audio.
- Ejecucion local y offline gracias al formato GGUF y a llama.cpp, sin dependencia de servicios en la nube.
- Incrustacion en una sola pasada de texto e imagenes (`llama-mtmd-embedding`), simplificando la construccion de indices mixtos texto+imagen.
- No soporta entrada de video en esta version GGUF (el modelo base si la soporta).
- No es un modelo generativo: su pipeline es feature-extraction, no chat ni text-generation.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar miles de paginas PDF con tablas y formulas, y recuperar la pagina exacta que responde a una consulta natural gracias al late interaction a nivel de token, que preserva detalles que un embedding denso de vector unico perderia.
- Recuperacion visual de productos o catalogos: emparejar consultas en lenguaje natural con imagenes (estilo MSCOCO t2i) en un sistema de busqueda de e-commerce que combine texto y fotografia de producto.
- RAG multimodal sobre documentos complejos: usar el modelo como retriever en un pipeline RAG donde los documentos fuente son PDFs escaneados, informes con graficos o facturas, alimentando despues un LLM generativo con las paginas recuperadas.
- Indexacion local y privada de conocimiento corporativo: al ejecutarse con llama.cpp en GPU de consumo, se puede desplegar un motor de busqueda totalmente offline sin enviar documentos a APIs externas, relevante para sectores regulados (legal, sanitario, defensa).
- Deduplicacion y agrupacion de contenido visual-textual: comparar similitudes entre paginas o pares texto-imagen para detectar duplicados, clusters tematicos o inconsistencias en grandes corpus.
- Busqueda en repositorios de codigo y papers cientificos: el propio README evalua en ViDoRe V3 computer science (1.360 paginas), un caso de uso directo para buscar dentro de literatura academica y documentacion tecnica.
- Construcción de indices de millones de documentos con latencia baja: la model card original enfatiza "milliseconds at million scale", indicando que el scoring MaxSim esta pensado para corpus grandes con latencias de milisegundos (por ejemplo con bibliotecas de late interaction optimizadas).
- Verificacion de integridad de cuantizacion: los investigadores pueden usar los valores de coseno respecto al modelo fp32 de Tencent para estudiar el impacto de la cuantizacion en embeddings multi-vector.

## Benchmarks y rendimiento

Resultados publicados en la model card de Xylolabs, medidos con MaxSim a 2048 dimensiones completas sobre ViDoRe V3 computer science (1.360 paginas, 1.290 consultas) y MMEB (MSCOCO_t2i y Wiki-SS-NQ, 1.000 consultas cada uno):

| File | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno query vs Tencent fp32 | Coseno pagina vs Tencent fp32 |
|---|---:|---:|---:|---:|---:|---:|
| Tencent BF16 (sentence-transformers) | 9,09 GB | 80,03 | 79,5 | 86,1 | 0,9976 | 0,9604 |
| BF16 (GGUF) | 8,43 GB | 80,11 | 79,7 | 85,8 | 0,9994 | 0,9727 |
| Q8_0 | 4,49 GB | 80,01 | 80,2 | 85,2 | 0,9960 | 0,9706 |
| Q6_K | 3,47 GB | 79,84 | 79,9 | 85,5 | 0,9840 | 0,9655 |
| Q5_K_M | 3,10 GB | 79,91 | 80,3 | 85,5 | 0,9822 | 0,9551 |
| Q4_K_M | 2,74 GB | 79,55 | 80,8 | 85,5 | 0,9657 | 0,9258 |
| Q4_K_S | 2,57 GB | 79,56 | 80,2 | 85,8 | 0,9715 | 0,9202 |

Conclusiones clave de estos datos: la degradacion de calidad entre BF16 y Q4_K_S es de menos de medio punto en nDCG@10 (80,11 frente a 79,56), y los cuants intermedios incluso superan marginalmente al original en algunas tareas. Ademas, segun la model card original, el modelo ocupa el puesto 1 en el leaderboard MMEB (non-audio) y lidera MMEB-v3 y ViDoRe V3 en Papers with Code.

## Requisitos de hardware

- Cualquier archivo del repositorio cabe en una GPU de 24 GB con contexto de 8K tokens; el mayor (BF16 + mmproj) ocupa 9,11 GB en total.
- VRAM estimada por archivo (solo pesos): BF16 8,43 GB; Q8_0 4,49 GB; Q6_K 3,47 GB; Q5_K_M 3,10 GB; Q4_K_M 2,74 GB; Q4_K_S 2,57 GB; el mmproj de vision anade 0,68 GB.
- Con Q8_0 o inferiores, el modelo cabe comodamente en GPUs de consumo como la RTX 3090 o RTX 4090 (24 GB), e incluso los cuants Q4 podrian ejecutarse parcialmente en GPUs de 8-12 GB para solo texto, aunque esto ultimo no esta verificado en la model card.
- Para NVIDIA GPUs, compilar llama.cpp con `-DGGML_CUDA=ON`; tambien es posible la ejecucion en CPU con cmake estandar, sin dato de velocidad publicado.
- Despliegue: requiere la rama `omnievie` del fork de llama.cpp de Xylolabs (commit 1f190c83), usando el binario `llama-mtmd-embedding`; no hay soporte declarado para vLLM, Ollama, TGI ni sentence-transformers en este repositorio GGUF.
- No se han publicado cifras de latencia o throughput concretas en la informacion disponible; la model card original menciona "milisegundos a escala de millon" como objetivo de diseno del scoring.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Formato / cuantizacion | Late interaction | Licencia |
|---|---|---|---|---|---|
| OmniEVIE-4B-GGUF (este) | 4,21 B | Texto, imagen, documentos (video en el base, no en GGUF) | GGUF BF16 a Q4_K_S | Si (MaxSim, 2048-dim/token) | Apache 2.0 |
| tencent/OmniEVIE-4B (base) | 4,21 B | Texto, imagen, documentos, video | Safetensors (fp32/BF16) | Si | Apache 2.0 |
| ColPali / ColQwen (referente de la categoria) | ~2-8 B segun variante | Texto, imagen de documento | Safetensors | Si (MaxSim, 128-dim/token) | Variable segun variante |
| Embedders densos de vector unico (p. ej. modelos BGE/E5 multimodales) | ~0,3-7 B | Texto, imagen | Safetensors, GGUF en algunos casos | No (vector unico) | Variable |

Notas: la comparacion con ColPali y embedders densos es categorica (mismo tipo de tarea), no basada en numeros publicados de este repositorio; los datos duros disponibles son los de la tabla de accuracy frente al modelo base de Tencent, donde el GGUF BF16 incluso mejora ligeramente al original en ViDoRe V3 CS (80,11 frente a 80,03 nDCG@10).

## Limitaciones y advertencias

- No es un modelo generativo: produce embeddings, no texto. No sirve para chat, resumen ni generacion de codigo; el tag `conversational` del repositorio no refleja su pipeline real (feature-extraction).
- La entrada de video del modelo base no esta soportada en esta version GGUF.
- Requiere un fork concreto de llama.cpp (rama `omnievie`, commit 1f190c83); la version estandar de llama.cpp no ejecutara estos GGUF, lo que anade friccion de mantenimiento y riesgo de desincronizacion con upstream.
- El scoring MaxSim exige almacenar un embedding por token (2048 floats por token), lo que multiplica por decenas o centenas el tamano del indice frente a un embedding denso de vector unico; el coste de almacenamiento y del matching debe dimensionarse para corpus grandes.
- La calidad de los cuants Q4 muestra una caida mayor en el coseno de tokens de pagina (0,92-0,93) que en las metricas de retrieval; en dominios muy distintos de los evaluados, esa degradacion podria notarse mas.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion (irrelevante al no ser generativo, aunque los errores de retrieval si propagan contexto incorrecto a sistemas RAG posteriores).
- La licencia es Apache 2.0 con NOTICE de Tencent, lo que permite uso comercial, pero conviene revisar el archivo NOTICE del modelo base para condiciones adicionales.
- Solo hay 2 likes y ~1.771 descargas en el momento de la ficha: es un repositorio muy reciente y poco probado por la comunidad; conviene validar en el dominio propio antes de pasar a produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- GitHub oficial de Tencent: https://github.com/Tencent/OmniEVIE
- Paper (arXiv): https://arxiv.org/abs/2611.32203
- Fork de llama.cpp con soporte: https://github.com/XylolabsInc/llama.cpp/tree/omnievie
- Leaderboard MMEB: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Licencia: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF/blob/main/LICENSE.txt
