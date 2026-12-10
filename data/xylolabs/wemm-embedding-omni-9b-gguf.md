# Xylolabs/WeMM-Embedding-Omni-9B-GGUF

## Resumen

WeMM-Embedding-Omni-9B-GGUF es la conversion a formato GGUF del modelo multimodal de embeddings `tencent/WeMM-Embedding-Omni-9B`, publicada por Xylolabs para su uso con llama.cpp. El modelo original, desarrollado por Tencent, genera representaciones vectoriales (embeddings) conjuntas de texto e imagen en un mismo espacio semantico, lo que permite tareas de recuperacion y similitud cruzada entre modalidades. Esta version GGUF incluye el modelo de lenguaje en cuantizacion Q8_0 y el proyector de vision en F16, manteniendo la precision del checkpoint original en el proyector.

El modelo cuenta con 7.935.693.312 parametros (aproximadamente 7,9 mil millones) y una ventana de contexto operativa de 8192 tokens segun el ejemplo de despliegue de la model card. Su arquitectura subyacente se mapea al conversor de Qwen3.5 en llama.cpp, lo que sugiere una base transformer de tipo decoder con pooling de ultimo estado oculto sobre un token especial de embedding. La relevancia de esta publicacion radica en que permite ejecutar un modelo de embeddings multimodales de casi 8B en hardware de consumo mediante llama.cpp, algo poco habitual en modelos de esta categoria.

La licencia Apache-2.0 del modelo original se mantiene en la conversion, lo que facilita su uso comercial. El repositorio incluye ademas la matriz de importancia (`imatrix.gguf`) para generar cuantizaciones de menor numero de bits y un cliente Python (`wemm_embed.py`) que reproduce fielmente el pooling del checkpoint original. La cobertura de audio no esta incluida en estos ficheros y requiere el runtime propio de la torre de audio de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (mapeado al conversor Qwen3.5 en llama.cpp), con proyector de vision y pooling de ultimo estado oculto sobre token de embedding |
| Parametros totales | 7.935.693.312 (aprox. 7,9B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8192 tokens (segun ejemplo de despliegue con `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (publicada); prevista generacion de cuantizaciones de menor bit mediante `imatrix.gguf`; proyector en F16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo de lenguaje Q8_0 y proyector mmproj-F16); pesos originales en safetensors |

## Arquitectura y entrenamiento

El modelo original es un transformer de tipo decoder con una cabeza de embeddings que produce representaciones vectoriales a partir del ultimo estado oculto del token especial `` (ID 248077). La conversion GGUF anade este token a cada entrada y configura el pooling de tipo LAST en la cabecera del fichero. El proyector de vision transforma las representaciones visuales al espacio del modelo de lenguaje, permitiendo embeddings conjuntos de texto e imagen. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

Una innovacion destacable es el soporte de Matryoshka Representation Learning (MRL), que permite truncar el vector de embedding a dimensiones de 64, 128, 256, 512, 1024, 2048 o 4096 valores manteniendo la coherencia semantica. El cliente `wemm_embed.py` aplica el pooling `bf16_prefix` del checkpoint: conserva los primeros N valores, los convierte a BF16 y normaliza L2 en BF16. La conversion se realizo con llama.cpp b13072 (`ad10e73c`) y una modificacion local del conversor que omite el escalar `logit_scale` y escribe el tipo de pooling y el token de embedding en la cabecera. No se dispone de informacion sobre tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de embeddings de texto en un espacio vectorial de hasta 4096 dimensiones, con truncamiento MRL a 64, 128, 256, 512, 1024, 2048 o 4096.
- Generacion de embeddings de imagen mediante el proyector de vision, alineados en el mismo espacio semantico que los de texto.
- Recuperacion multimodal cruzada: busqueda de imagenes a partir de consultas textuales y viceversa.
- Similitud semantica texto-texto para tareas de ranking y deduplicacion.
- Soporte de dimension variable para optimizar almacenamiento y latencia en indices vectoriales.
- No cubre audio: la torre de audio del modelo original requiere un runtime independiente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking, ya que se trata de un modelo de embeddings y no de generacion.

## Casos de uso

- Busqueda semantica multimodal: indexar un catalogo de imagenes y recuperarlas mediante consultas en lenguaje natural, usando el proyector de vision para generar embeddings de imagen y el modelo de lenguaje para los de consulta, con dimensiones truncadas a 256 o 512 para reducir el coste del indice.
- Deduplicacion de contenido visual: generar embeddings de imagenes a 128 dimensiones y agrupar por similitud coseno para detectar duplicados en grandes repositorios, aprovechando el truncamiento MRL para acelerar la comparacion.
- Sistemas de recomendacion basados en contenido: representar articulos, descripciones y fotografias en un mismo espacio vectorial para calcular afinidades usuario-item sin necesidad de un modelo generativo.
- Recuperacion aumentada (RAG) sobre documentos con figuras: combinar embeddings de texto y de imagenes de un mismo documento para recuperar pasajes relevantes ante consultas mixtas.
- Moderacion de contenido: comparar embeddings de publicaciones (texto e imagen) contra un conjunto de referencia de contenido problematico y marcar similitudes por encima de un umbral.
- Clasificacion zero-shot de imagenes: usar prototipos textuales de cada clase como consultas y asignar la clase cuya similitud coseno sea mayor, sin entrenamiento adicional.
- Despliegue en hardware de consumo: ejecutar el modelo en una GPU consumer mediante llama.cpp con la cuantizacion Q8_0 y el proyector F16, adecuado para prototipos y entornos de desarrollo sin acceso a clusters.

## Benchmarks y rendimiento

La model card incluye una tabla de control de calidad con las columnas "Pooled cosine vs BF16" y "SciFact nDCG@10" para la cuantizacion Q8_0, pero ambas aparecen con estado "pending". No se han publicado resultados de benchmarks en la informacion disponible.

| Cuantizacion | Tamano (bytes) | Cosine vs BF16 | SciFact nDCG@10 | Estado |
|---|---:|---|---:|---|
| Q8_0 | 8.445.754.176 | pendiente | pendiente | pendiente |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,5 GB para el modelo Q8_0 mas unos 0,9 GB para el proyector F16, lo que suma en torno a 9,4 GB en total.
- GPU recomendadas: tarjetas con al menos 12 GB de VRAM para margen operativo, como RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en modelos con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090). En tarjetas de 8 GB seria necesario reducir el numero de capas descargadas a GPU (`-ngl`).
- Opciones de despliegue: llama.cpp mediante `llama-server` con las opciones `--embeddings --pooling last --mmproj` y `-ngl 99`; el cliente `wemm_embed.py` reproduce el pooling del checkpoint. No se documenta soporte en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada para establecer una comparativa rigurosa. Los modelos de embedding multimodal de tamano similar (como las familias CLIP o SigLIP, o embeddings de texto de 7-8B) no aparecen referenciados en la model card.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-GGUF | 7,9B | 8192 | Apache-2.0 | Si |
| Alternativas multimodales de embedding | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las comprobaciones de calidad de la cuantizacion Q8_0 (cosine vs BF16 y SciFact nDCG@10) figuran como pendientes, por lo que no hay validacion publicada del impacto de la conversion GGUF en la calidad de los embeddings.
- El pooling del servidor (`embd_normalize` 2) se ejecuta en FP32 sobre los 4096 valores y no aplica el truncamiento MRL; para reproducir el comportamiento del checkpoint es necesario usar `wemm_embed.py` con `"embd_normalize": -1`.
- La torre de audio no esta incluida; el modelo no genera embeddings de audio con estos ficheros.
- No se documentan los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- Riesgo de sesgos y alucinacion inherente al modelo base de Tencent; no se detallan evaluaciones de sesgo en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y de los datos de entrenamiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El contexto de 8192 tokens es limitado para documentos largos; para textos mayores sera necesario fragmentar.

## Enlaces

- Repositorio Hugging Face de la conversion GGUF: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Modelo base original: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- GGUF oficial de Tencent (incluye torre de audio): https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-GGUF
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
