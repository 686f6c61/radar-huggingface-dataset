# Xylolabs/WeMM-Embedding-Omni-9B-GGUF

## Resumen

WeMM-Embedding-Omni-9B-GGUF es la conversion a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs para su uso con llama.cpp. El modelo genera representaciones vectoriales de texto e imagen (embeddings) con soporte de Matryoshka Representation Learning, lo que permite truncar el vector de salida a dimensiones desde 64 hasta 4096 sin reentrenamiento. Cuenta con 7.935.693.312 parametros y una ventana de contexto de 8192 tokens segun la configuracion de ejemplo de llama-server.

Su relevancia radica en que es una de las pocas conversiones GGUF de un modelo de embedding multimodal de aproximadamente 8B con cuantizacion de matrices ponderada por importancia (imatrix) y validacion de precision frente al modelo original en BF16. El repositorio ocupa 50.2 GB e incluye el proyector visual en F16 para entradas de imagen. Se distribuye bajo licencia Apache-2.0, compatible con uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador multimodal (texto + vision) con proyeccion Matryoshka; detalles internos no disponibles |
| Parametros totales | 7.935.693.312 (aproximadamente 7,9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens segun la configuracion de ejemplo de llama-server |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, Q2_K (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj F16 (0,92 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre los datos de entrenamiento del modelo base tencent/WeMM-Embedding-Omni-9B en la informacion proporcionada. La conversion GGUF mantiene el modelo como extractor de caracteristicas (pipeline feature-extraction) y expone un token final de embedding (ID 248077) cuyo estado oculto crudo es el que se usa para generar los vectores. El script wemm_embed.py extrae ese estado, recorta a la dimension deseada (de 64 a 4096), convierte a BF16 y normaliza L2 en BF16.

La caracteristica tecnica destacable de la conversion es el uso de imatrix para las cuantizaciones inferiores a 8 bits, junto con un proyector visual mantenido en F16 (en lugar de Q8_0) porque la cuantizacion del proyector introduce deriva en las activaciones visuales por token que degrada la recuperacion cross-modal. El soporte de Matryoshka permite usar dimensiones reducidas sin penalizacion apreciable en recuperacion: en el modelo se reportan cosenos superiores a 0,99 frente a BF16 incluso a 64 dimensiones para las cuantizaciones de 4-6 bits.

## Capacidades

- Generacion de embeddings de texto con dimensiones configurables (64 a 4096) via Matryoshka.
- Generacion de embeddings de imagen mediante el proyector visual mmproj-F16, con marca de media `<__media__>` en llama-server.
- Recuperacion cross-modal texto-imagen e imagen-texto (I2C y C2I).
- Compatibilidad con llama.cpp y llama-server (flag `--embeddings --pooling last`).
- Integrable en pipelines de busqueda semantica y RAG por su salida de vectores normalizados.
- No incluye soporte de audio (requiere el runtime upstream WeMM-Embedding).
- No es un modelo generativo: la pipeline es feature-extraction, no chat.

## Casos de uso

- Busqueda semantica de texto en corpus grandes: usar embeddings truncados a 256 o 512 dimensiones para reducir memoria y latencia del indice, manteniendo cosenos cercanos a 0,999 frente a BF16 segun los datos de la model card.
- Recuperacion multimodal en galerias de imagenes: indexar imagenes con el proyector F16 y consultar con texto (por ejemplo, "que grabacion contiene gente hablando", caso explicito del quickstart), con Recall@1 superior al 98 % en Flickr30k segun la model card.
- RAG sobre documentacion tecnica y cientifica: el modelo muestra nDCG@10 de 0,80 en SciFact con Q8_0, adecuado para recuperacion de pasajes.
- Sistemas de recomendacion basados en similitud: embeddings normalizados de 64-256 dimensiones para calcular similitud coseno en tiempo real sobre catalogos de productos con imagen y descripcion.
- Moderacion o deduplicacion de contenido visual: comparar embeddings de imagenes para detectar duplicados o contenido cercano sin servicio de vision adicional.
- Despliegue en entornos con VRAM limitada: usar Q4_K_M (5,49 GB) o Q3_K_M (4,19 GB) en GPUs consumer para recuperacion aproximada con coseno superior a 0,997 o 0,979 respectivamente.
- Clasificacion zero-shot por similitud: agrupar textos o imagenes comparando el embedding contra prototipos de clase mediante similitud coseno.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks academicos clasicos. Los datos disponibles son:

| Cuantizacion | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 11.345.722.176 | 0,99986 | 0,99990 | 0,99994 | 0,8053 | 0,9310 |
| Q8_0 | 8.445.754.176 | 0,99963 | 0,99975 | 0,99985 | 0,8040 | 0,9277 |
| Q6_K | 6.524.085.696 | 0,99915 | 0,99942 | 0,99966 | 0,8062 | 0,9310 |
| Q5_K_M | 5.767.882.176 | 0,99833 | 0,99888 | 0,99937 | 0,8056 | 0,9260 |
| Q4_K_M | 5.485.995.456 | 0,99702 | 0,99793 | 0,99879 | 0,8020 | 0,9277 |
| Q3_K_M | 4.185.662.912 | 0,97987 | 0,98607 | 0,99159 | 0,8031 | 0,9320 |
| IQ3_M | 3.977.520.576 | 0,97970 | 0,98641 | 0,99222 | 0,8001 | 0,9327 |
| Q2_K | 3.492.701.632 | 0,95193 | 0,96739 | 0,98119 | 0,8334 | 0,9367 |

Las cuantizaciones marcadas con asterisco en la model card estan por debajo de 4,5 bpw y se recomiendan para entornos con memoria limitada. Adicionalmente, con Q8_0 y mmproj-F16 sobre 300 imagenes de Flickr30k, el coseno medio frente a BF16 es 0,99774, con I2C R@1 del 98,0 % y C2I R@1 del 99,0 %. No se han publicado resultados de benchmarks academicos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 3,5 GB (Q2_K, 3,49 GB de pesos) y 11,3 GB (Q8_0-XL) para los pesos; anadir el proyector mmproj-F16 (0,92 GB) si se usan imagenes y el consumo de activaciones con contexto de 8192.
- GPU recomendadas: tarjetas con al menos 12 GB de VRAM para Q8_0 con imagenes y margen para contexto largo; A100 o H100 para servidores de recuperacion con alto throughput y contexto completo.
- GPU consumer: cabe en RTX 4090 (24 GB) con cualquier cuantizacion y en tarjetas de 8 GB usando Q4_K_M (5,49 GB) o inferiores, con margen reducido para el mmproj y el contexto.
- Opciones de despliegue: llama.cpp y llama-server (con `--embeddings --pooling last`), con el script `wemm_embed.py` para el pooling de prefijo Matryoshka; tambien compatible con Ollama y otros frontales de llama.cpp, segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos competidores en la informacion proporcionada para realizar una comparativa cuantitativa. Como referencia cualitativa, el modelo base comparable directo es tencent/WeMM-Embedding-Omni-9B en BF16 (mismo modelo sin cuantizar), frente al cual las cuantizaciones GGUF presentan los cosenos de la tabla de benchmarks. No se han encontrado otros embeddings multimodales de tamano cercano con datos evaluados en este repositorio.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-GGUF | 7,9B | 8192 (ejemplo) | Apache-2.0 | GGUF | Conversion cuantizada validada frente a BF16 |
| tencent/WeMM-Embedding-Omni-9B | 7,9B | No disponible | Apache-2.0 | BF16 (original) | Referencia de precision en la model card |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no sirve para chat ni generacion de texto.
- No soporta audio en esta conversion; requiere el runtime upstream WeMM-Embedding.
- Las cuantizaciones de baja precision (Q2_K, IQ3_M, Q3_K_M) reducen el coseno frente a BF16 por debajo de 0,99 y pueden degradar la recuperacion en dominios sensibles.
- El proyector visual debe mantenerse en F16; cuantizarlo con Q8_0 introduce deriva de activaciones visuales por token que perjudica la recuperacion cross-modal.
- Los idiomas soportados no estan declarados en los metadatos; el comportamiento multilingue no esta verificado.
- No hay resultados de benchmarks academicos publicados en la informacion disponible; las metricas reportadas miden fidelidad a la cuantizacion, no calidad absoluta.
- El modelo hereda los sesgos del modelo base tencent/WeMM-Embedding-Omni-9B, no caracterizados en la model card.
- Uso comercial permitido por la licencia Apache-2.0, sujeta a las obligaciones estandar de atribucion y NOTICE.
- Requiere pasar las imagenes con la marca de media `<__media__>` configurada en `LLAMA_MEDIA_MARKER`, lo que condiciona la integracion en pipelines propios.
- El repositorio ocupa 50.2 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF/blob/main/accuracy.csv
- MANIFEST: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF/blob/main/MANIFEST
