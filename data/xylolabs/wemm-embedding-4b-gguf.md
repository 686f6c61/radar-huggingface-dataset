# Xylolabs/WeMM-Embedding-4B-GGUF

## Resumen

WeMM-Embedding-4B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-4B, publicada por Xylolabs para su uso con llama.cpp. El modelo original es un transformer de unos 4.205 millones de parametros que genera representaciones vectoriales tanto de texto como de imagenes en un espacio compartido, lo que permite busqueda y recuperacion cross-modal (texto-imagen, imagen-texto, imagen-imagen).

La particularidad de esta publicacion es que incluye cuantizaciones en multiples niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M y Q2_K) generadas con imatrix, junto con un proyector visual separado en F16 (0,67 GB) para entradas de imagen. Ademas, el modelo soporta Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a dimensiones menores (de 64 a 4096) sin reentrenar, algo muy util para reducir costes de almacenamiento e indice en sistemas de recuperacion a gran escala.

Es relevante ahora porque ofrece una alternativa ejecutable en local (CPU o GPU consumer via llama.cpp) para pipelines RAG multimodales, con licencia Apache-2.0, algo poco comun en modelos de embeddings de este tamano y con capacidad multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base tencent/WeMM-Embedding-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.131.776 (~4,2 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de ejecucion de la model card) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M, Q2_K (generadas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual en GGUF F16 |

## Arquitectura y entrenamiento

La model card de esta version no describe la arquitectura interna del modelo base: solo indica que se trata de un modelo de embeddings multimodales con soporte MRL y que la cuantizacion se ha realizado con imatrix sobre los pesos del checkpoint `41a4fafdd262` de tencent/WeMM-Embedding-4B. El pipeline declarado es `feature-extraction`.

El proceso de cuantizacion de Xylolabs mantiene el proyector visual en F16 en lugar de cuantizarlo a Q8_0, porque segun la model card la cuantizacion Q8_0 del proyector introduce deriva en las activaciones visuales por token y degrada la recuperacion cross-modal. El script `wemm_embed.py` lee el estado oculto bruto del token final `` (ID 248077), recorta a la dimension solicitada (64 a 4096), convierte a BF16 y normaliza L2 en BF16. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de embeddings de texto y de imagen en un espacio vectorial compartido (multimodal embedding).
- Recuperacion cross-modal: texto a imagen, imagen a texto e imagen a imagen.
- Matryoshka Representation Learning (MRL): truncado de embeddings a dimensiones entre 64 y 4096 sin reentrenar.
- Inferencia local con llama.cpp (`llama-server` con `--embeddings`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No es un modelo generativo: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Busqueda semantica de documentos en local: el modelo indexa pasajes de hasta 8192 tokens y permite recuperacion por similitud coseno sin depender de APIs externas, usando cuantizaciones Q4_K_M o Q5_K_M para reducir memoria.
- RAG multimodal: combinando el GGUF de texto con el proyector `mmproj-F16` se pueden indexar imagenes y recuperarlas mediante consultas en lenguaje natural (por ejemplo, buscar "fotos de personas hablando" en un archivo de imagenes).
- Deduplicacion y clustering de imagenes: los embeddings de imagen (I2C R@1 del 95,0% frente a BF16 segun la model card) permiten agrupar imagenes similares en catalogos o archivos fotograficos.
- Filtrado de contenido en pipelines de moderacion: embeddings truncados a 64 o 256 dimensiones para clasificar rapidamente texto e imagen contra prototipos de referencia.
- Busqueda en bases de conocimiento cientificas: los resultados de SciFact (nDCG@10 de 0,5973 con Q4_K_M) indican un comportamiento razonable para recuperacion de literatura tecnica.
- Sistemas de recomendacion visual: representaciones compartidas texto-imagen para sugerir productos a partir de descripciones textuales o de una imagen de referencia.
- Despliegue en entornos con memoria limitada: la variante Q2_K (1,91 GB) permite ejecutar el modelo en maquinas modestas, a costa de una similitud coseno media de 0,91058 frente a BF16.

## Benchmarks y rendimiento

La model card publica similitud coseno media frente a BF16 sobre 2.170 textos (dimensiones 4096, 256 y 64) y resultados de recuperacion en SciFact (300 consultas):

| Cuantizacion | Tamano (bytes) | Coseno 2560 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XL | 5.704.395.264 | 0,99981 | 0,99984 | 0,99986 | 0,5978 | 0,7700 |
| Xylolabs Q8_0 | 4.481.739.264 | 0,99961 | 0,99971 | 0,99977 | 0,5957 | 0,7717 |
| Xylolabs Q6_K | 3.463.541.984 | 0,99891 | 0,99923 | 0,99943 | 0,5837 | 0,7599 |
| Xylolabs Q5_K_M | 3.074.473.184 | 0,99741 | 0,99821 | 0,99874 | 0,5921 | 0,7606 |
| Xylolabs Q4_K_M | 2.976.937.184 | 0,99494 | 0,99637 | 0,99736 | 0,5973 | 0,7621 |
| Xylolabs IQ3_M | 2.162.672.864 | 0,96942 | 0,97826 | 0,98404 | 0,5886 | 0,7482 |
| Xylolabs Q2_K | 1.914.957.024 | 0,91058 | 0,93528 | 0,95317 | 0,6816 | 0,8521 |

Adicionalmente, sobre 300 imagenes de Flickr30k con Q8_0 + mmproj-F16, la similitud coseno media frente a BF16 es de 0,99744, con I2C R@1 del 95,0% y C2I R@1 del 95,0%. La model card advierte que las cuantizaciones por debajo de 4,5 bpw estan pensadas para entornos con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB con Q8_0 (4.481.739.264 bytes), 3,0 GB con Q4_K_M (2.976.937.184 bytes) y 1,9 GB con Q2_K (1.914.957.024 bytes), mas 0,67 GB del proyector visual F16 si se procesan imagenes.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q8_0 con proyector visual (por ejemplo RTX 3060 8 GB, RTX 4060 8 GB, RTX 4090, A100, H100). El modelo cabe en GPU consumer de gama media.
- Tamano del repositorio completo: 24,5 GB, por lo que conviene descargar solo el archivo de cuantizacion necesario.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last -ngl 99 -c 8192`), con soporte de `LLAMA_MEDIA_MARKER='<__media__>'` para imagenes. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos de embeddings multimodales en la informacion proporcionada. La referencia mas directa es el modelo base sin cuantizar, tencent/WeMM-Embedding-4B (BF16, licencia Apache-2.0), frente al cual esta publicacion ofrece ejecucion en llama.cpp con perdida minima de similitud coseno (0,99961 con Q8_0). No se dispone de comparaciones con alternativas como CLIP, SigLIP o modelos de embeddings de texto de tamano similar.

## Limitaciones y advertencias

- El modelo no es generativo: no sirve para tareas de generacion de texto, razonamiento ni agentes.
- Idiomas soportados no disponibles; no se puede garantizar rendimiento multilingue sin evaluacion propia.
- Las cuantizaciones por debajo de 4,5 bpw (IQ3_M y Q2_K) degradan notablemente la similitud coseno frente a BF16 (0,96942 y 0,91058 respectivamente); la model card las destina a entornos con memoria limitada.
- El proyector visual debe mantenerse en F16: cuantizarlo a Q8_0 introduce deriva en las activaciones visuales y perjudica la recuperacion cross-modal.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero la calidad de recuperacion depende de la similitud coseno; con Q2_K los falsos positivos en recuperacion pueden aumentar.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso.
- La longitud de contexto de 8192 tokens aparece solo en el ejemplo de ejecucion; no se confirma como limite maximo oficial del modelo.
- Los resultados de SciFact con Q2_K (nDCG@10 de 0,6816) son superiores a los de Q8_0 (0,5978), lo que sugiere que las metricas de recuperacion sobre ese conjunto no son monotonicas con la precision de cuantizacion y deben interpretarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-4B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF/blob/main/accuracy.csv
- MANIFEST: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF/blob/main/MANIFEST
