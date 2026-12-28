# Xylolabs/WeMM-Embedding-Omni-5B-GGUF

## Resumen

WeMM-Embedding-Omni-5B-GGUF es la conversion a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-5B, publicada por Xylolabs para su uso con llama.cpp. El modelo original de Tencent genera representaciones vectoriales (embeddings) de texto e imagen en un espacio compartido, lo que permite tareas de recuperacion cross-modal, busqueda semantica y clasificacion sin necesidad de un generador de texto.

La relevancia de esta version radica en que permite ejecutar un modelo de embeddings multimodal de aproximadamente 4.200 millones de parametros en GPUs de consumo mediante cuantizacion GGUF, manteniendo una fidelidad muy alta respecto al modelo original en BF16. Incluye soporte de Matryoshka Representation Learning (MRL), de modo que los vectores pueden truncarse de 2560 a 64 dimensiones con una perdida minima de calidad.

La ficha se centra en la variante GGUF, que cubre entradas de texto e imagen; el audio requiere el runtime original de WeMM-Embedding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo de embeddings multimodal con proyector de vision) |
| Parametros totales | 4.205.131.776 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K (segun la seccion de hardware de la model card) |
| Tipos de cuantizacion | Q8_0-XL, Q4_K_M-XL, Q8_0, Q6_K, Q5_K_M, Q3_K_M; proyector de vision en F16 (mmproj-F16.gguf, 0.67 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en esta publicacion) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base tencent/WeMM-Embedding-Omni-5B (tipo de transformer, composicion del dataset o metodo de entrenamiento). Lo que si se conoce es que se trata de un modelo de feature extraction multimodal que produce embeddings de texto e imagen en un espacio comun, con soporte de Matryoshka Representation Learning para truncar la dimension del embedding.

La version GGUF anade un script auxiliar, wemm_embed.py, que lee el hidden state del token final de embedding (ID 248077), recorta el vector a la dimension deseada (entre 64 y 2560), lo convierte a BF16 y lo normaliza L2 en BF16. El proyector de vision se mantiene en F16 porque la cuantizacion Q8_0 introduce deriva en las activaciones visuales por token que perjudica la recuperacion cross-modal.

## Capacidades

- Generacion de embeddings de texto e imagen en un espacio vectorial compartido.
- Recuperacion cross-modal (busqueda texto-a-imagen e imagen-a-texto).
- Matryoshka Representation Learning: truncado de vectores de 2560 a 64 dimensiones.
- Busqueda semantica y similitud por coseno.
- Compatibilidad con llama.cpp y llama-server (flag --embeddings --pooling last).
- Uso mediante API compatible con endpoints (tag endpoints_compatible).
- Capacidad multimodal de imagen mediante el proyector mmproj-F16.gguf.
- Sin soporte de audio en la variante GGUF (requiere el runtime original).
- No es un modelo generativo: no produce texto ni responde instrucciones.

## Casos de uso

- Busqueda semantica de documentos: indexar un corpus con embeddings de 256 o 64 dimensiones para reducir el coste de almacenamiento y acelerar la busqueda vectorial, recuperando los fragmentos mas relevantes por similitud coseno.
- Recuperacion texto-a-imagen: indexar una base de imagenes con el proyector F16 y consultar con texto (por ejemplo, "que grabacion contiene personas hablando"), usando el script wemm_embed.py para generar ambos tipos de vector.
- Clasificacion y deduplicacion de contenido: generar embeddings de textos o imagenes y agrupar por vecindad para detectar duplicados o asignar categorias con un clasificador ligero sobre los vectores.
- Sistemas RAG ligeros: integrar los embeddings generados con llama-server en pipelines de recuperacion aumentada con contexto de hasta 32K tokens por documento.
- Filtrado de imagenes en memoria limitada: desplegar la variante Q3_K_M (aprox. 2,2 GB) en equipos con 4 GB de VRAM para tareas de recuperacion visual donde no se necesita maxima precision.
- Evaluacion de fidelidad de cuantizacion: usar las tablas de similitud coseno y SciFact nDCG@10 de la model card para elegir la cuantizacion adecuada a cada presupuesto de memoria y calidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (similitud coseno media frente a BF16 sobre 2.170 textos y metricas de recuperacion en SciFact con 300 consultas):

| Variante | Tamano (bytes) | Coseno 2560 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 5.704.395.232 | 0,99984 | 0,99985 | 0,99985 | 0,8190 | 0,9260 |
| Q4_K_M-XL | 4.515.445.952 | 0,99699 | 0,99768 | 0,99832 | 0,8164 | 0,9293 |
| Q8_0 | 4.481.739.232 | 0,99969 | 0,99974 | 0,99978 | 0,8191 | 0,9249 |
| Q6_K | 3.463.541.952 | 0,99918 | 0,99940 | 0,99955 | 0,8209 | 0,9327 |
| Q5_K_M | 3.074.473.152 | 0,99815 | 0,99864 | 0,99901 | 0,8184 | 0,9293 |
| Q3_K_M | 2.261.550.272 | 0,97806 | 0,98391 | 0,98894 | 0,8124 | 0,9249 |

La variante Q3_K_M (por debajo de 4,5 bits por peso) esta indicada para entornos con memoria limitada. No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de embeddings.

## Requisitos de hardware

- Segun la model card, Q8_0 cabe en una GPU de 8 GB con contexto de 32K.
- VRAM estimada: Q3_K_M ~2,3 GB, Q5_K_M ~3,1 GB, Q6_K ~3,5 GB, Q4_K_M-XL ~4,5 GB, Q8_0 ~4,5 GB y Q8_0-XL ~5,7 GB, mas el proyector de vision F16 (0,67 GB) si se procesan imagenes.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 8 GB de VRAM para Q8_0 y soporte de llama.cpp. GPU como RTX 4090 o A100/H100 son suficientes con holgura.
- Opciones de despliegue: llama.cpp y llama-server (comando de ejemplo en la model card), con API compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos de embeddings en la informacion disponible. La unica comparativa disponible dentro de la propia publicacion es entre cuantizaciones del mismo modelo (ver tabla de benchmarks).

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-Omni-5B-GGUF | 4,2 B | 32K | Texto e imagen | Apache-2.0 | GGUF |
| tencent/WeMM-Embedding-Omni-5B | no disponible | no disponible | Texto, imagen y audio | Apache-2.0 | no disponible |
| Otros modelos de embeddings | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no admite conversacion ni respuestas textuales.
- No soporta audio: requiere el runtime original de WeMM-Embedding.
- Riesgo de alucionacion: no aplica de forma directa al no generar texto, pero los resultados de recuperacion pueden verse afectados por sesgos en los datos de entrenamiento del modelo base, que no se detalla en la informacion.
- Idiomas soportados: no disponible; la cobertura linguistica no esta documentada en esta publicacion.
- La cuantizacion Q3_K_M degrada notablemente la similitud coseno (0,978 en 2560 dimensiones) y debe evitarse en tareas sensibles.
- El proyector de vision debe mantenerse en F16; cuantizarlo con Q8_0 perjudica la recuperacion cross-modal.
- Es necesario configurar la variable LLAMA_MEDIA_MARKER='<__media__>' al pasar imagenes a llama-server.
- La licencia Apache-2.0 coincide con el modelo base y permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-5B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-5b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ficheros de referencias: BENCHMARKS.md, accuracy.csv y MANIFEST en el repositorio del modelo.
