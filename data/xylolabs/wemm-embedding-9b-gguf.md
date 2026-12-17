# Xylolabs/WeMM-Embedding-9B-GGUF

## Resumen

WeMM-Embedding-9B-GGUF es la version cuantizada en formato GGUF de WeMM-Embedding-9B, un modelo de embedding multimodal desarrollado originalmente por Tencent y convertido a llama.cpp por Xylolabs. El modelo convierte texto e imagenes en representaciones vectoriales densas de hasta 4096 dimensiones, con soporte de Matryoshka Representation Learning (MRL) que permite truncar el vector a 256 o 64 dimensiones sin reentrenar. Con 7.935.693.312 parametros, esta pensado para tareas de recuperacion, busqueda semantica y ranking multimodal.

La relevancia de esta ficha radica en que ofrece una via de despliegue local y eficiente en memoria: el repositorio incluye ocho cuantizaciones (desde Q2_K de 3,49 GB hasta Q8_0-XL de 11,35 GB) mas un proyector multimodal F16 de 0,92 GB para entradas de imagen. La model card reporta metricas de fidelidad frente al modelo BF16 original (similitud coseno de 0,99553 en Q4_K_M a 4096 dimensiones) y resultados en SciFact y Flickr30k, lo que permite elegir el compromiso precision/memoria con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo embedding multimodal; el repo GGUF no detalla la arquitectura interna) |
| Parametros totales | 7.935.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso de llama-server emplea `-c 8192` |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, Q2_K (mas proyector mmproj-F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con `wemm_embed.py` para pooling de prefijo Matryoshka en BF16) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base tencent/WeMM-Embedding-9B ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO). Lo que si se documenta es el mecanismo de extraccion de embeddings: el modelo genera un token especial `` (ID 248077) y `wemm_embed.py` lee el estado oculto crudo de ese token final, lo recorta a la dimension solicitada (de 64 a 4096) y lo normaliza L2 en BF16.

La innovacion tecnica destacable en esta conversion es el soporte de Matryoshka Representation Learning (MRL) mediante pooling de prefijo: el vector de 4096 dimensiones puede truncarse a 256 o 64 dimensiones manteniendo alta fidelidad respecto al BF16 original (coseno de 0,99991 en Q8_0-XL a 64 dimensiones). Ademas, la cuantizacion emplea imatrix (matriz de importancia) para preservar la calidad en bits bajos, y se incluye un proyector multimodal separado (`WeMM-Embedding-9B-mmproj-F16.gguf`, 0,92 GB) para procesar imagenes.

## Capacidades

- Generacion de embeddings de texto con dimensiones configurables entre 64 y 4096 (MRL).
- Embeddings multimodales: procesa imagenes mediante el proyector mmproj-F16 y las proyecta al mismo espacio vectorial que el texto.
- Recuperacion y ranking semantico: similitud coseno entre consultas y documentos, evaluado en SciFact.
- Recuperacion imagen-texto e imagen-imagen: evaluado en Flickr30k (I2C R@1 94,3%, C2I R@1 96,3% con Q8_0 + mmproj-F16).
- Compatible con llama.cpp y llama-server en modo `--embeddings --pooling last`.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Busqueda semantica de documentacion tecnica: indexar articulos y consultar por similitud coseno con embeddings de 256 o 64 dimensiones, reduciendo el coste de almacenamiento del indice vectorial gracias a MRL.
- Recuperacion aumentada (RAG) en local: usar llama-server con `--embeddings` para generar embeddings de chunks de texto sin depender de APIs externas, con Q4_K_M (5,49 GB) como compromiso razonable de calidad y memoria.
- Busqueda multimodal de imagenes: indexar un catalogo de fotos con el proyector mmproj-F16 y recuperar imagenes a partir de consultas en texto (C2I) o viceversa (I2C), como demuestra la evaluacion en Flickr30k.
- Deduplicacion y clustering de contenidos: calcular embeddings de 64 dimensiones para agrupar documentos o imagenes similares en pipelines de moderacion o curacion de datos.
- Verificacion de afirmaciones cientificas: emplear el modelo como retriever en tareas tipo SciFact (nDCG@10 de 0,6171-0,6452 segun cuantizacion) para localizar evidencia relevante.
- Clasificacion zero-shot por prototipos: comparar el embedding de una consulta con embeddings de etiquetas precalculadas para enrutar tickets o clasificar imagenes sin entrenamiento adicional.
- Despliegue en entornos con memoria limitada: las variantes Q3_K_M (4,19 GB) e IQ3_M (3,98 GB) permiten ejecutar el modelo en GPUs consumer, aceptando una caida de coseno hasta ~0,972-0,973 frente a BF16.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo BF16 original reportadas en la model card (similitud coseno media sobre 2.170 textos y nDCG@10/Recall@10 en SciFact con 300 consultas):

| Cuantizacion | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XL | 11.345.722.176 | 0,99980 | 0,99985 | 0,99991 | 0,6188 | 0,7731 |
| Xylolabs Q8_0 | 8.445.754.176 | 0,99948 | 0,99961 | 0,99977 | 0,6209 | 0,7698 |
| Xylolabs Q6_K | 6.524.085.696 | 0,99879 | 0,99909 | 0,99948 | 0,6174 | 0,7764 |
| Xylolabs Q5_K_M | 5.767.882.176 | 0,99764 | 0,99820 | 0,99895 | 0,6240 | 0,7848 |
| Xylolabs Q4_K_M | 5.485.995.456 | 0,99553 | 0,99663 | 0,99803 | 0,6171 | 0,7764 |
| Xylolabs Q3_K_M | 4.185.662.912 | 0,97315 | 0,97968 | 0,98750 | 0,6451 | 0,7820 |
| Xylolabs IQ3_M | 3.977.520.576 | 0,97208 | 0,97925 | 0,98772 | 0,6212 | 0,7742 |
| Xylolabs Q2_K | 3.492.701.632 | 0,93622 | 0,95184 | 0,97145 | 0,6452 | 0,8178 |

Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M y Q2_K) estan marcadas como destinadas a entornos con memoria limitada. En imagenes, con Q8_0 + mmproj-F16 sobre 300 imagenes de Flickr30k, la similitud coseno media frente a BF16 es 0,99575, con I2C R@1 del 94,3% y C2I R@1 del 96,3%.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,5 GB (Q2_K) y ~11,4 GB (Q8_0-XL) solo para los pesos; anadir ~0,92 GB si se usa el proyector multimodal F16 y margen para el contexto KV.
- GPU recomendadas: para Q8_0-XL, GPUs de 16 GB o mas (RTX 4080/4090, A100, H100); para Q4_K_M-Q5_K_M, GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070); para Q3_K_M e inferiores, GPUs de 6-8 GB.
- Cabe en GPU consumer: si, en RTX 3060 12 GB o superiores con cuantizaciones Q4_K_M o menores; las variantes Q3_K_M e IQ3_M caben en tarjetas de 6-8 GB.
- Opciones de despliegue: llama.cpp y llama-server (`--embeddings --pooling last -ngl 99 -c 8192`, con `LLAMA_MEDIA_MARKER='<__media__>'` para imagenes), acompanado del script `wemm_embed.py` para el pooling MRL.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (embeddings multimodales de ~8B en GGUF). Los unicos datos de referencia son los del propio modelo base tencent/WeMM-Embedding-9B en BF16, frente al cual se miden las cuantizaciones de esta ficha.

## Limitaciones y advertencias

- Es un modelo de extraccion de caracteristicas (feature-extraction), no un modelo generativo: no produce texto ni responde instrucciones.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M, Q2_K) degradan notablemente la fidelidad (coseno ~0,936-0,973 frente a BF16) y deben reservarse para entornos con poca memoria.
- El uso con imagenes requiere el proyector mmproj-F16 y la variable de entorno `LLAMA_MEDIA_MARKER='<__media__>'`; omitirla impide procesar imagenes correctamente.
- La extraccion de embeddings depende del token `` (ID 248077) y del script `wemm_embed.py`; usar otro metodo de pooling puede alterar los resultados.
- La longitud de contexto y los idiomas soportados no estan documentados en la model card; el ejemplo usa 8192 tokens, pero no se garantiza ese limite como maximo.
- Sesgos y riesgo de alucinacion: no aplica de forma directa al no ser generativo, pero los sesgos del corpus de entrenamiento del modelo base pueden reflejarse en los espacios de embedding.
- Licencia Apache-2.0, permisiva para uso comercial, heredada del modelo base tencent/WeMM-Embedding-9B; conviene revisar `NOTICE` y `LICENSE` del repositorio.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Xylolabs/WeMM-Embedding-9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-9B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-9B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-9B-GGUF/blob/main/accuracy.csv
- MANIFEST: https://huggingface.co/Xylolabs/WeMM-Embedding-9B-GGUF/blob/main/MANIFEST
- Repositorio de Xylolabs (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
