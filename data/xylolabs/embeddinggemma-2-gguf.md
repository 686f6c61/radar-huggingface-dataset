# Xylolabs/embeddinggemma-2-GGUF

## Resumen

EmbeddingGemma 2 GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales google/embeddinggemma-2, desarrollado originalmente por Google DeepMind y convertido por Xylolabs. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) que proyecta texto (incluido codigo), imagenes, video y audio en un unico espacio vectorial compartido de 768 dimensiones. El modelo base cuenta con 740M de parametros totales: un backbone de texto de 270M (130M de transformer mas 140M de embedder), un codificador de vision de 170M y un codificador de audio de 300M, ambos cargables de forma selectiva.

La relevancia de esta version radica en su empaquetado en GGUF con cuantizacion imatrix, lo que permite ejecutar el modelo en hardware de consumo (CPU, portatiles, dispositivos moviles) mediante llama.cpp. El repositorio incluye tambien un proyector multimodal cuantizado (mmproj-embeddinggemma-2-Q8_0.gguf, 551,8 MB) para procesar las modalidades no textuales. La licencia es Apache-2.0.

El modelo esta disenado para aplicaciones de recuperacion semantica en dispositivo: busqueda, RAG, clasificacion y clustering, con una ventana de contexto de 8K tokens y soporte de Matryoshka Representation Learning (MRL) para truncar embeddings a 128d, 256d, 512d o 768d.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone de texto (24 capas, GQA/MQA, ventana deslizante de 1024 tokens, relacion local:global 5:1) mas codificadores modulares de vision y audio |
| Parametros totales | 740M en el modelo base (271.002.648 en los pesos GGUF del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M (imatrix) |
| Idiomas soportados | 100+ idiomas (segun la model card del modelo base); no se detalla lista concreta |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 740M de parametros con 24 capas, dimension de modelo de 512, dimension oculta de 2048, vocabulario de 262.144 tokens, 4 cabezas de atencion y 2/1 cabezas KV (local/global) con atencion GQA/MQA. Emplea activacion Gated FFN con GELU, pooling por media y una capa de proyeccion de 512 a 768 dimensiones. La ventana deslizante es de 1024 tokens con una relacion local:global de 5:1. El backbone de texto se compone de 130M de parametros de transformer mas 140M de embedder, a los que se suman un codificador de vision de 170M y uno de audio de 300M, cargables de forma independiente.

El modelo unifica cuatro modalidades (texto, imagenes, video y audio) en un espacio vectorial compartido de 768 dimensiones. Soporta Matryoshka Representation Learning (MRL) para truncar embeddings a 128d, 256d, 512d y 768d, y utiliza prefijos de instruccion de texto ligeros para orientar los embeddings segun la tarea (busqueda, clasificacion, clustering, similitud semantica). La model card menciona una mejora del 14% en tareas de codigo respecto a su predecesor. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La cuantizacion GGUF se realizo con imatrix y se evaluo contra BF16 en 230 pasajes de WikiText-2 y conjuntos reservados.

## Capacidades

- Generacion de embeddings multimodales: texto (incluido codigo), imagenes, video y audio en un espacio vectorial unico de 768 dimensiones.
- Matryoshka Representation Learning: truncado nativo a 128d, 256d, 512d y 768d con impacto minimo en calidad.
- Representaciones guiadas por tarea mediante prefijos de instruccion de texto (busqueda, clasificacion, clustering, similitud semantica).
- Multilingue: soporta 100+ idiomas segun la model card del modelo base.
- Procesamiento de audio y video de varios minutos gracias a la ventana de contexto de 8.192 tokens.
- Carga selectiva de modalidades: los codificadores de vision y audio son modulares e independientes.
- No es un modelo generativo: no soporta tool calling, function calling ni razonamiento multi-paso como tal; su funcion es la extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica en dispositivo: el modelo genera embeddings de 768d (o truncados a 128d/256d) para indexar y recuperar documentos en portatiles o moviles sin conexion, gracias a su tamano reducido y su ejecucion via llama.cpp.
- RAG local: integrado en pipelines de recuperacion aumentada, permite indexar corpus textuales y multimodales en el mismo espacio vectorial, reduciendo la necesidad de infraestructura en la nube.
- Clasificacion de contenido multimodal: usando prefijos de instruccion para tareas de clasificacion, se pueden categorizar imagenes, audio y texto con un unico modelo.
- Clustering de documentos y medios: los embeddings truncados a 128d o 256d reducen hasta 6 veces el coste de almacenamiento vectorial para agrupaciones a gran escala.
- Busqueda de codigo: con la mejora del 14% en tareas de codigo respecto al predecesor, es adecuado para indexar y recuperar fragmentos de codigo en repositorios.
- Procesamiento de audio y video para recuperacion: la ventana de 8.192 tokens permite generar embeddings de minutos de audio o video para busqueda dentro de archivos multimedia.
- Deduplicacion y similitud semantica: comparacion de pasajes mediante similitud coseno, con un 100% de self-retrieval en todas las cuantizaciones evaluadas.

## Benchmarks y rendimiento

La model card del repositorio GGUF incluye una tabla de fidelidad frente a BF16 medida en CPU con llama.cpp (b13270, `--embedding --pooling mean`) sobre 230 pasajes de WikiText-2 y conjuntos reservados:

| Cuantizacion | Tamano | Similitud coseno media | Distancia coseno | NN Top-1 | Self-Retrieval |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 309,9 MB | 0,999814 | 0,000186 | 96,96% | 100,00% |
| Q6_K | 247,3 MB | 0,999426 | 0,000574 | 95,22% | 100,00% |
| Q5_K_M | 232,1 MB | 0,998504 | 0,001496 | 96,52% | 100,00% |
| Q4_K_M | 194,8 MB | 0,995452 | 0,004548 | 90,43% | 100,00% |
| Q4_K_S | 187,8 MB | 0,994493 | 0,005507 | 88,26% | 100,00% |
| Q3_K_M | 152,9 MB | 0,978704 | 0,021296 | 76,09% | 100,00% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB, etc.) del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 153 MB (Q3_K_M) y 310 MB (Q8_0) para el modelo de texto; el proyector multimodal Q8_0 anade 551,8 MB si se cargan modalidades no textuales.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque su diseno esta orientado a CPU y hardware de consumo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU y dispositivos moviles.
- Opciones de despliegue: llama.cpp (llama-server con `--embedding --pooling mean` y `--mmproj` para multimodal), Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; las mediciones de precision se realizaron en CPU con llama.cpp b13270.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento o licencia) para establecer una comparativa cuantitativa. El modelo base google/embeddinggemma-2 se presenta como sucesor de EmbeddingGemma, con una mejora del 14% en tareas de codigo respecto a su predecesor, pero no se detallan cifras de este ultimo.

| Modelo | Parametros | Contexto | Multimodal | Licencia |
|---|---|---|---|---|
| embeddinggemma-2 (GGUF, este repo) | 740M (base) / 271M (pesos GGUF) | 8.192 tokens | Si (texto, imagen, video, audio) | Apache-2.0 |
| EmbeddingGemma (predecesor) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de extraccion de caracteristicas, no generativo: no produce texto ni responde preguntas; su salida son vectores.
- La cuantizacion Q3_K_M degrada notablemente la calidad (NN Top-1 del 76,09% frente al 96,96% de Q8_0); para produccion se recomienda Q5_K_M o superior.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion comunitaria.
- Los idiomas soportados se anuncian como 100+, pero no se proporciona lista concreta ni evaluacion por idioma.
- No se detallan sesgos conocidos, datos de entrenamiento ni evaluaciones de alucinacion (no aplica en sentido generativo, pero si posibles sesgos en los embeddings).
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE y la licencia del modelo base google/embeddinggemma-2.
- El proyector multimodal es un archivo separado (551,8 MB) que debe cargarse explicitamente con `--mmproj`; sin el, solo se procesa texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/embeddinggemma-2-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentacion: https://ai.google.dev/gemma/docs/embeddinggemma
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.37364
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
