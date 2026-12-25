# Xylolabs/WeMM-Embedding-4B-GGUF

## Resumen

WeMM-Embedding-4B-GGUF es la conversion a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-4B, publicada por Xylolabs para su uso con llama.cpp. El modelo genera representaciones vectoriales densas a partir de texto e imagenes dentro de un mismo espacio semantico, lo que permite tareas de recuperacion cruzada (texto a imagen, imagen a texto, imagen a imagen) y busqueda semantica sobre documentos scientificos y colecciones multimodales.

El modelo base tiene 4.205.131.776 parametros (aproximadamente 4,2 mil millones) y soporta representaciones Matryoshka (MRL), es decir, embeddings truncables a dimensiones menores sin reentrenamiento, desde 64 hasta 4096 dimensiones. La publicacion incluye ademas un proyector visual en F16 (`WeMM-Embedding-4B-mmproj-F16.gguf`, 0,67 GB) necesario para procesar imagenes, y un script `wemm_embed.py` que implementa el pooling por prefijo BF16 sobre el estado oculto del token final de embedding.

La relevancia de esta ficha radica en que permite ejecutar un modelo de embeddings multimodal de 4B en hardware de consumo mediante cuantizacion GGUF, con perdidas de similitud coseno frente al BF16 original inferiores al 0,5 % en las cuantizaciones Q4_K_M y superiores. El repositorio ocupa 24,5 GB e incluye varias cuantizaciones con matriz de importancia (imatrix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de embeddings con proyector visual); detalles internos del base no disponibles en la informacion proporcionada |
| Parametros totales | 4.205.131.776 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server; el maximo del modelo base no se especifica) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M, Q2_K; proyector visual en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (incluye mmproj GGUF F16 para imagenes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base tencent/WeMM-Embedding-4B: no se especifica el numero de capas, la dimension del estado oculto, el tipo de atencion ni la composicion del dataset de entrenamiento. Si se conocen los siguientes datos de la conversion GGUF: el modelo emplea un token especial `` (ID 248077) cuyo estado oculto final se extrae como embedding, se recorta a la dimension solicitada (de 64 a 4096) para explotar las propiedades Matryoshka, se convierte a BF16 y se normaliza L2 en BF16. El pooling es de tipo "last" sobre ese token final.

La parte visual se gestiona mediante un proyector multimodal separado (`WeMM-Embedding-4B-mmproj-F16.gguf`) que se mantiene deliberadamente en F16, ya que la cuantizacion Q8_0 del proyector introduce deriva en las activaciones visuales por token y degrada la recuperacion cruzada. Las cuantizaciones de los pesos de texto se generaron con imatrix. El modelo base proviene de Tencent y se distribuye bajo Apache-2.0, licencia que la conversion mantiene.

## Capacidades

- Generacion de embeddings densos a partir de texto, con dimensiones configurables de 64 a 4096 gracias a Matryoshka Representation Learning.
- Generacion de embeddings de imagen y recuperacion multimodal cruzada: texto a imagen, imagen a texto e imagen a imagen.
- Busqueda semantica y recuperacion de documentos scientificos (evaluado sobre SciFact).
- Inferencia en CPU y GPU mediante llama.cpp y llama-server, con soporte de `--embeddings` y pooling "last".
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- No es un modelo generativo: no produce texto, ni tool calling, ni razonamiento multi-paso, ni modo thinking. Su tarea es exclusivamente feature-extraction.

## Casos de uso

- Busqueda semantica documental: indexar un corpus de articulos scientificos usando SciFact como referencia de evaluacion, generando embeddings de 256 o 64 dimensiones para reducir el coste de almacenamiento del indice vectorial sin perder calidad significativa (coseno frente a BF16 de 0,9997 en Q8_0 a 256 dimensiones).
- Recuperacion multimodal texto-imagen: construir un buscador donde el usuario escribe una consulta ("que grabacion contiene gente hablando") y el sistema recupera imagenes o fotogramas indexados con el proyector visual F16; el modelo base esta evaluado sobre 300 imagenes de Flickr30k con I2C R@1 y C2I R@1 del 95,0 % en Q8_0.
- Deduplicacion y clasificacion de imagenes: extraer embeddings de un catalogo de imagenes y agruparlas por similitud coseno para detectar duplicados o construir etiquetas automaticamente en pipelines ETL.
- Sistemas RAG ligeros en local: desplegar el modelo Q4_K_M (2,97 GB) en una estacion de trabajo sin GPU de datacenter para un asistente interno de recuperacion sobre documentacion tecnica, usando embeddings de 256 o 64 dimensiones.
- Moderacion y filtrado de contenido visual: comparar la representacion de una imagen entrante con un conjunto de referencias etiquetadas para decidir si se le asigna una categoria o se rechaza, aprovechando la capacidad de embedding cruzado.
- Recomendacion de contenidos: indexar un catalogo mixto de texto e imagenes (articulos con portada, fichas de producto) y generar recomendaciones por vecinos mas cercanos dentro del espacio semantico compartido.

## Benchmarks y rendimiento

Metricas publicadas por el autor de la conversion. Similitud coseno media frente a BF16 sobre 2.170 textos en dimensiones 4096 (columna 2560 en la tabla original), 256 y 64, y resultados en SciFact con 300 consultas:

| Cuantizacion | Tamano (bytes) | Coseno 2560 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XL | 5.704.395.264 | 0,99981 | 0,99984 | 0,99986 | 0,5978 | 0,7700 |
| Xylolabs Q8_0 | 4.481.739.264 | 0,99961 | 0,99971 | 0,99977 | 0,5957 | 0,7717 |
| Xylolabs Q6_K | 3.463.541.984 | 0,99891 | 0,99923 | 0,99943 | 0,5837 | 0,7599 |
| Xylolabs Q5_K_M | 3.074.473.184 | 0,99741 | 0,99821 | 0,99874 | 0,5921 | 0,7606 |
| Xylolabs Q4_K_M | 2.976.937.184 | 0,99494 | 0,99637 | 0,99736 | 0,5973 | 0,7621 |
| Xylolabs IQ3_M | 2.162.672.864 | 0,96942 | 0,97826 | 0,98404 | 0,5886 | 0,7482 |
| Xylolabs Q2_K | 1.914.957.024 | 0,91058 | 0,93528 | 0,95317 | 0,6816 | 0,8521 |

En 300 imagenes de Flickr30k con Q8_0 + mmproj-F16, la similitud coseno media frente a BF16 es de 0,99744, con I2C R@1 del 95,0 % y C2I R@1 del 95,0 %. Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_M y Q2_K) estan indicadas para entornos con memoria limitada. El anomalo aumento de SciFact en Q2_K se explica por la degradacion general de la representacion: valores mas altos en esa metrica no implican mejor calidad global, como refleja su coseno de 0,91-0,95.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,9 GB (Q2_K) y 5,7 GB (Q8_0-XL) de pesos, mas los buffers de contexto y activaciones. Para contexto de 8192 tokens conviene anadir entre 0,5 y 1,5 GB adicionales segun lote y backend. El proyector visual ocupa 0,67 GB adicionales si se procesan imagenes.
- GPU recomendadas: cualquier GPU con al menos 8 GB (por ejemplo RTX 3060, RTX 4060) para Q4_K_M o Q5_K_M; RTX 4070, RTX 4080 o RTX 4090 con 12-24 GB para Q8_0 y Q8_0-XL sin offloading. No se han publicado datos especificos para A100 o H100 en la informacion disponible.
- Cabe en GPU de consumo: si. Q4_K_M (2,97 GB) y Q5_K_M (3,07 GB) funcionan en tarjetas de 6-8 GB; Q8_0 (4,48 GB) en tarjetas de 8-12 GB con margen.
- Opciones de despliegue: llama.cpp y llama-server (flujo documentado), Ollama y otros backends compatibles con GGUF. El ejemplo del autor usa `llama-server -m <gguf> --mmproj <mmproj-F16> --embeddings --pooling last -ngl 99 -c 8192`, con la variable `LLAMA_MEDIA_MARKER='<__media__>'` para pasar imagenes.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste de la normalizacion y recorte se ejecuta en Python con `wemm_embed.py` sobre el estado oculto, por lo que pequenos lotes requieren extraer el vector por token `` (ID 248077).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato | Notas |
|---|---:|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-4B-GGUF | 4,2B | 8192 (usado) | texto e imagen | Apache-2.0 | GGUF + mmproj | Matryoshka 64-4096; imatrix |
| tencent/WeMM-Embedding-4B (base) | 4,2B | no disponible | texto e imagen | Apache-2.0 | safetensors (BF16) | Original de Tencent |
| Otros modelos de embeddings 4B | no disponible | no disponible | no disponible | no disponible | no disponible | No aportados en la informacion |

La unica alternativa verificable en esta ficha es el repositorio base tencent/WeMM-Embedding-4B, que produce los pesos de referencia BF16 frente a los que se mide la perdida de la cuantizacion; conceptualmente misma arquitectura, mayor huella de memoria y sin empaquetado para llama.cpp.

## Limitaciones y advertencias

- Ausencia de informacion sobre idiomas: la ficha del Hub y la model card no listan idiomas concretos, por lo que el rendimiento multilingue debe validarse internamente antes de usarlo en produccion.
- Degradacion en cuantizaciones bajas: IQ3_M y especialmente Q2_K pierden entre el 3 % y el 9 % de similitud coseno frente a BF16; solo son aconsejables en escenarios con muy poca memoria.
- El proyector visual debe permanecer en F16: cuantizarlo en Q8_0 perjudica la recuperacion cruzada multimodal segun el propio autor.
- El proceso de embeddings requiere un script externo (`wemm_embed.py`) que accede al estado oculto del token `` (ID 248077); no es un flujo de "generacion de texto" y puede necesitar ajustes si cambia la plantilla o la version de llama.cpp.
- No es un modelo generativo: no hace chat, razonamiento ni tool calling; las expectativas deben limitarse a feature extraction.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si hay riesgo de falsos vecinos proximos en espacios semanticos comprimidos a 64 dimensiones; conviene validar umbrales de similitud por dominio.
- Sesgos: no se documenta en la model card informacion sobre sesgos demograficos, culturales o de contenido visual del conjunto de entrenamiento.
- Licencia Apache-2.0 con los ficheros LICENSE y NOTICE del repositorio base; la atribucion a Tencent y la preservacion de avisos deben revisarse antes de redistribuir.
- Contexto efectivo: el repositorio usa 8192 tokens en el ejemplo, pero no se declara si es el maximo absoluto del modelo base ni si hay degradacion posicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-4B
- Guia de ejecucion del zoo de modelos: https://modelzoo.xylolabs.com/m/wemm-embedding-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Organizacion Xylolabs en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de evaluacion del repositorio: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF/blob/main/BENCHMARKS.md, https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF/blob/main/accuracy.csv y https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF/blob/main/MANIFEST
- Script de inferencia: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF/blob/main/wemm_embed.py
