# Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF

## Resumen

WeMM-Embedding-Omni-35B-A3B-GGUF es una cuantizacion en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-35B-A3B, publicada por Xylolabs. El modelo original lo desarrolla Tencent y esta disenado para generar embeddings densos de texto e imagen, orientados a tareas de recuperacion (retrieval), busqueda semantica y clasificacion. Esta version GGUF permite ejecutar el modelo en llama.cpp, lo que habilita su despliegue en infraestructura menos especializada que la requerida por los pesos en BF16.

El modelo cuenta con 34.151.555.712 parametros totales (unos 34,2 mil millones) y una arquitectura con componentes de atencion y Gated DeltaNet, ademas de un proyector de vision independiente (mmproj) para procesar imagenes. Soporta embeddings con truncamiento Matryoshka (MRL), con anchos de 64, 128, 256, 512, 1024 y 2048 dimensiones, lo que permite ajustar el coste de almacenamiento y busqueda segun la aplicacion.

La relevancia de esta publicacion radica en que ofrece cuantizaciones Q4_K_M-XL y Q3_K_M con una fidelidad medida frente al modelo BF16 original: la Q4_K_M-XL alcanza una similitud coseno media de 0,99723 sobre 2.170 textos, con un tamano de 22,66 GB. Incluye ademas un cliente en Python (wemm_embed.py) que reproduce fielmente el pooling original del checkpoint, un aspecto critico para que los embeddings sean comparables con los generados por el modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y Gated DeltaNet (mapea al conversor Qwen3.5 en llama.cpp); incluye torre de vision (proyector mmproj) |
| Parametros totales | 34.151.555.712 (34,2 B) |
| Parametros activos | no disponible (no se confirma que sea MoE pese al sufijo A3B) |
| Longitud de contexto | 8.192 tokens en el ejemplo de despliegue de la model card (valor de configuracion usado, no limite declarado del modelo) |
| Tipos de cuantizacion | Q4_K_M-XL (22,66 GB), Q3_K_M (16,55 GB); proyector en F16/F32 |
| Idiomas soportados | no disponible (la evaluacion incluye textos en coreano y codigo, pero no se declara una lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye imatrix.gguf y mmproj-F16.gguf |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con dos vias: un modelo de lenguaje con capas de atencion y Gated DeltaNet (una variante de estado recurrente lineal) y una torre de vision que proyecta caracteristicas visuales al espacio del modelo de lenguaje mediante un proyector independiente. La conversion a GGUF se realizo desde el checkpoint tencent/WeMM-Embedding-Omni-35B-A3B en el commit cc7a823eade190c8d8d53ae2d02b4bec5ef3a339, con llama.cpp b13072 y un cambio local en el conversor: la arquitectura WeMM se mapea al conversor de Qwen3.5, se omite el escalar logit_scale, no se declara bloque MTP (el checkpoint no lo tiene), las proyecciones de entrada de atencion y Gated DeltaNet se mantienen como tensores separados, y el tipo de pooling LAST y el token de embedding se escriben en la cabecera.

Las cuantizaciones Q4_K_M-XL y Q3_K_M se generaron con llama-quantize usando una importance matrix derivada de 2.600 parrafos de calibracion renderizados en el formato de entrada del modelo. La Q4_K_M-XL conserva las capas de atencion y Gated DeltaNet en BF16. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original. La innovacion tecnica destacable de esta publicacion es la reproducibilidad del pooling: el cliente wemm_embed.py reproduce el pooling bf16_prefix del checkpoint (truncado a la anchura Matryoshka, conversion a BF16 y normalizacion L2 en BF16), y su salida es bit-identica al pooling original en PyTorch para 2.048, 256 y 64 valores sobre 200 vectores almacenados.

## Capacidades

- Generacion de embeddings densos de texto para recuperacion semantica, busqueda y clasificacion (pipeline feature-extraction).
- Embeddings multimodales: procesa imagenes mediante el proyector mmproj-F16 y las proyecta al mismo espacio que el texto.
- Embeddings con truncamiento Matryoshka (MRL) en anchos de 64, 128, 256, 512, 1024 y 2048 dimensiones.
- Instrucciones por consulta: el cliente renderiza el turno de usuario como `<|im_start|>user\n{instruction}\n{text}<|im_end|>`, lo que permite embeddings condicionados por instruccion.
- Soporte de codigo y textos multilingues en la evaluacion (se midieron pasajes de Wikipedia en coreano y codigo).
- Integracion con llama.cpp mediante llama-server con `--embeddings --pooling last`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio; el audio requiere un runtime propio y no esta cubierto por esta publicacion.

## Casos de uso

- Busqueda semantica de documentacion tecnica: indexar parrafos con embeddings de 256 o 512 dimensiones (truncamiento Matryoshka) para reducir el almacenamiento en un 75-87 % frente a 2.048 dimensiones, manteniendo una similitud coseno de 0,99787 y 0,99851 respectivamente frente al modelo BF16 en la evaluacion publicada.
- Recuperacion aumentada por generacion (RAG) en produccion: usar la cuantizacion Q4_K_M-XL con llama-server para generar embeddings de fragmentos y consultas, aprovechando que las metricas SciFact (nDCG@10 de 0,8402 y Recall@10 de 0,9567) se mantienen cercanas al modelo de referencia.
- Busqueda multimodal texto-imagen: el proyector mmproj-F16 permite embeber fotografias y consultas textuales en el mismo espacio, util para catalogos de productos, archivos de imagenes o busqueda por descripcion.
- Verificacion de similitud y deduplicacion de corpus: comparar embeddings de pasajes para detectar duplicados o contenido casi identico en grandes repositorios, usando anchos de 64 dimensiones para un cribado rapido y 2.048 para la decision final.
- Clasificacion y clustering de textos: generar embeddings de documentos y aplicar clasificadores ligeros o algoritmos de clustering sobre los vectores, con la ventaja de que el modelo base esta entrenado para representaciones semanticas de alta calidad.
- Despliegue en infraestructura con memoria limitada: la cuantizacion Q3_K_M (16,55 GB, 3,88 bits por peso) conserva el 99,8 %, 100,4 % y 99,1 % del Recall@10 de SciFact del modelo BF16 en las anchuras de 2.048, 256 y 64, lo que la hace viable en GPUs de 24 GB.
- Evaluacion de sistemas de recuperacion en investigacion: al ser reproducible y bit-identica al pooling original, permite comparar resultados con los del checkpoint en PyTorch sin sesgo por la cuantizacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (similitud coseno media frente al modelo BF16 sobre 2.170 textos; SciFact con 300 consultas y 2.400 documentos):

| Metrica | Q4_K_M-XL | Q3_K_M |
|---|---|---|
| Tamano (bytes) | 22.662.696.864 | 16.545.830.816 |
| Coseno a 2.048 dim. | 0,99723 | 0,97760 |
| Coseno a 256 dim. | 0,99787 | 0,98294 |
| Coseno a 64 dim. | 0,99851 | 0,98804 |
| SciFact nDCG@10 | 0,8402 | 0,8363 |
| SciFact Recall@10 | 0,9567 | 0,9533 |

La model card indica que la Q4_K_M-XL supera al mejor GGUF publico de igual o mayor tamano (coseno medio de 0,99723 frente a 0,99682) y que su tamano es 0,97 veces el de ese archivo. La Q3_K_M, por debajo de 4,5 bits por peso, se evalua contra un umbral de usabilidad del 80 % del Recall@10 del BF16 en cada anchura, y lo supera ampliamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un modelo de embeddings y no de generacion.

## Requisitos de hardware

- VRAM estimada: unos 22,7 GB para Q4_K_M-XL y 16,6 GB para Q3_K_M, mas aproximadamente 0,9 GB del proyector mmproj-F16 si se procesan imagenes.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para la Q4_K_M-XL con margen; RTX 4090 (24 GB) para la Q4_K_M-XL en el limite y con holgura para la Q3_K_M.
- Cabe en GPU de consumo: si, la Q3_K_M en GPUs de 24 GB (RTX 3090, RTX 4090) y la Q4_K_M-XL en GPUs de 24 GB solo si se limita el contexto o se descarga parte en CPU con `-ngl`.
- Opciones de despliegue: llama.cpp (llama-server con `--embeddings --pooling last -ngl 99 -c 8192`) y el cliente wemm_embed.py incluido; tambien es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B-GGUF (esta ficha) | 34,2 B | 8.192 (config. de ejemplo) | GGUF | Apache-2.0 | Multimodal texto-imagen, MRL hasta 2.048 dim. |
| tencent/WeMM-Embedding-Omni-35B-A3B (original) | 34,2 B | no disponible | safetensors (BF16) | Apache-2.0 | Referencia de fidelidad; requiere PyTorch y mas memoria |
| Mejor GGUF publico de igual o mayor tamano (sin identificar) | no disponible | no disponible | GGUF | no disponible | Coseno medio de 0,99682 frente al BF16, inferior a la Q4_K_M-XL de Xylolabs |

No se dispone de datos de benchmarks comparativos con otros modelos de embeddings de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de fidelidad cubre solo texto; la precision de las entradas de imagen no se midio para este tamano, aunque usa los mismos tensores del proyector F16 publico.
- El audio no esta cubierto: la torre de audio requiere su propio runtime y no forma parte de esta publicacion.
- La normalizacion propia de llama-server (`embd_normalize` 2) opera en FP32 sobre las 2.048 dimensiones e ignora la anchura Matryoshka, por lo que difiere ligeramente del pooling original; se recomienda usar wemm_embed.py para reproducir el comportamiento exacto.
- Es imprescindible usar la misma anchura (64, 128, 256, 512, 1024 o 2048) para consultas y documentos, y ordenar por similitud coseno.
- La Q3_K_M esta por debajo de 4,5 bits por peso y se recomienda solo para entornos con memoria limitada; su coseno a 2.048 dimensiones baja a 0,97760.
- No se declara una lista de idiomas soportados; la cobertura multilingue solo esta evidenciada por pasajes en coreano en la evaluacion.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada; al ser un modelo de embeddings, el riesgo se traslada a la calidad de la recuperacion, no a la generacion de texto.
- Licencia Apache-2.0, que permite uso comercial con atribucion; deben consultarse los archivos LICENSE y NOTICE del repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Comparativa de GGUF y metricas: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Cliente de embeddings: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/blob/main/wemm_embed.py
