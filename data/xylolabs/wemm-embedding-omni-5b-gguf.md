# Xylolabs/WeMM-Embedding-Omni-5B-GGUF

## Resumen

WeMM-Embedding-Omni-5B es un modelo de embedding multimodal desarrollado por Tencent, distribuido originalmente en formato Transformers. Esta ficha cubre la conversion a GGUF publicada por Xylolabs, que permite ejecutar el modelo en llama.cpp para extraccion de caracteristicas (feature extraction) sobre texto e imagen. El modelo base cuenta con 4.205.131.776 parametros (aproximadamente 4,2 mil millones) y produce embeddings de hasta 2.560 dimensiones con soporte de truncamiento Matryoshka (MRL) a 1.024, 512, 256, 128 o 64 dimensiones.

La relevancia de esta version GGUF reside en la comparacion directa con los ficheros oficiales de Tencent: el Q8_0 de Xylolabs ocupa 4.481.739.232 bytes (0,85 veces el tamano del Q4_K_M de Tencent) y alcanza una similitud coseno media de 0,99969 frente al modelo BF16, superior al 0,99568 del Q4_K_M original. Esto permite desplegar un modelo de embedding multimodal de calidad casi BF16 en hardware mas modesto mediante llama.cpp.

La arquitectura subyacente combina atencion estandar con capas Gated DeltaNet (arquitectura hibrida), segun se deduce del proceso de conversion descrito (mapeo al conversor Qwen3.5, proyecciones de atencion y Gated DeltaNet separadas). La licencia es Apache 2.0, lo que facilita el uso comercial. El repositorio incluye el proyector de vision en F16 y un cliente Python (`wemm_embed.py`) que reproduce el pooling original del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y capas Gated DeltaNet (mapeado al conversor Qwen3.5 en llama.cpp) |
| Parametros totales | 4.205.131.776 (aprox. 4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en el ejemplo de despliegue con `-c 8192`) |
| Tipos de cuantizacion | Q8_0-XL, Q4_K_M-XL, Q8_0, Q6_K, Q5_K_M, Q3_K_M; proyector de vision en F16 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; se mencionan pasajes de calibracion en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina mecanismos de atencion con capas Gated DeltaNet, segun se refleja en la procedencia de la conversion: el conversor de llama.cpp mapea la arquitectura WeMM al conversor de Qwen3.5, mantiene las proyecciones de entrada de atencion y Gated DeltaNet como tensores separados (igual que los ficheros de Tencent) y omite el escalar `logit_scale`. No se declara bloque MTP porque el checkpoint no lo contiene. El modelo genera embeddings tomando el estado oculto final de un token `` (ID 248077) que el GGUF anade a cada entrada, con pooling de tipo LAST.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO): no disponible. La innovacion tecnica destacable de esta conversion es el uso de una importance matrix (imatrix) generada a partir de 2.600 parrafos de calibracion renderizados en el formato de entrada del modelo, aplicada a Q4_K_M-XL, Q6_K, Q5_K_M y Q3_K_M. Ademas, las variantes "-XL" mantienen las capas de atencion y Gated DeltaNet en BF16 mientras cuantizan el resto, y Q8_0-XL preserva esas mismas capas en BF16. El soporte Matryoshka permite truncar el embedding a 64, 128, 256, 512, 1.024 o 2.560 valores y aplicar normalizacion L2 en BF16 sobre el prefijo, replicando exactamente el pooling original de PyTorch.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y ranking, con pooling sobre el token ``.
- Embeddings multimodales de imagen: el proyector de vision `mmproj-F16` es bit-identico a cada tensor del `mmproj.gguf` de Tencent.
- Soporte de truncamiento Matryoshka (MRL) a 64, 128, 256, 512, 1.024 y 2.560 dimensiones, util para busqueda en dos fases (recuperacion con dimension baja y re-ranking con dimension completa).
- Extraccion de caracteristicas via `llama-server` con `--embeddings --pooling last`.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- Capacidad multilingue parcial: la evaluacion incluye pasajes en coreano, aunque no se declara una lista formal de idiomas.
- No cubre audio: la torre de audio de Tencent requiere su propio runtime y no esta incluida en esta conversion.

## Casos de uso

- Busqueda semantica de documentacion tecnica: indexar parrafos y consultas con embeddings de 256 o 512 dimensiones (Matryoshka) para reducir el coste de almacenamiento y acelerar la busqueda por similitud coseno, con re-ranking opcional a 2.560 dimensiones.
- Recuperacion aumentada (RAG) sobre bases de conocimiento: usar el modelo como encoder de consultas y documentos dentro de un pipeline con llama.cpp o vLLM, aprovechando que el Q5_K_M (3.074.473.152 bytes) mantiene coseno 0,99815 frente a BF16.
- Busqueda multimodal texto-imagen: el proyector F16 permite embeber imagenes y consultas textuales en el mismo espacio, adecuado para catalogos de productos o archivos fotograficos.
- Deduplicacion y clustering de contenido: generar embeddings de 64 dimensiones para agrupar documentos o pasajes similares con coste minimo de memoria.
- Clasificacion y filtrado de contenido: usar los embeddings como caracteristicas de entrada para clasificadores ligeros (spam, moderacion, categorizacion tematica).
- Evaluacion de similitud en investigacion: comparar recuperacion sobre SciFact con nDCG@10 y Recall@10, ya que el repositorio incluye `accuracy.csv` y `BENCHMARKS.md` con resultados reproducibles.
- Despliegue en entornos con memoria limitada: el Q3_K_M (2.261.550.272 bytes, 4,30 bits por peso) conserva el 99,9 %, 99,0 % y 98,9 % del Recall@10 de BF16 en las tres anchos evaluados, adecuado para hardware de gama baja.

## Benchmarks y rendimiento

Resultados publicados en la model card. La similitud coseno se mide frente al modelo BF16 sobre 2.170 textos (2.000 parrafos de calibracion y 170 pasajes reservados de Wikipedia en coreano y codigo). SciFact usa 300 consultas de test contra 2.400 documentos, a 2.560 dimensiones.

| Fichero | Tamano (bytes) | Coseno 2560 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XL | 5.704.395.232 | 0,99984 | 0,99985 | 0,99985 | 0,8190 | 0,9260 |
| Xylolabs Q4_K_M-XL | 4.515.445.952 | 0,99699 | 0,99768 | 0,99832 | 0,8164 | 0,9293 |
| Xylolabs Q8_0 | 4.481.739.232 | 0,99969 | 0,99974 | 0,99978 | 0,8191 | 0,9249 |
| Xylolabs Q6_K | 3.463.541.952 | 0,99918 | 0,99940 | 0,99955 | 0,8209 | 0,9327 |
| Xylolabs Q5_K_M | 3.074.473.152 | 0,99815 | 0,99864 | 0,99901 | 0,8184 | 0,9293 |
| Xylolabs Q3_K_M | 2.261.550.272 | 0,97806 | 0,98391 | 0,98894 | 0,8124 | 0,9249 |

Comparacion declarada con los ficheros de Tencent: el Q8_0 de Xylolabs (0,99969 de coseno) supera al Q6_K y Q4_K_M de Tencent; el Q4_K_M-XL supera al Q4_K_M de Tencent; y el Q8_0 ocupa 0,85 veces el tamano del Q4_K_M de Tencent. No se publican resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K, ya que es un modelo de embedding y no generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB (Q3_K_M), 3,1 GB (Q5_K_M), 3,5 GB (Q6_K), 4,5 GB (Q8_0 y Q4_K_M-XL) y 5,7 GB (Q8_0-XL), mas el proyector de vision F16 de 672.423.008 bytes si se procesan imagenes.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones mayores; A100 o H100 no son necesarias para este tamano, pero ofrecen mayor throughput en despliegues por lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB), incluso con el proyector de vision cargado.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--embeddings --pooling last -ngl 99 -c 8192`; el cliente `wemm_embed.py` aplica el pooling correcto. Para el modelo base en Transformers se puede usar el codigo de Tencent. No se menciona soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-5B (Xylolabs GGUF) | 4,2 B | 8.192 | 64-2.560 (MRL) | Apache 2.0 | GGUF |
| WeMM-Embedding-Omni-5B (Tencent, original) | 4,2 B | no disponible | 64-2.560 (MRL) | Apache 2.0 | safetensors, GGUF |
| Modelos de embedding de texto de ~4-7 B (por ejemplo, familia Qwen3-Embedding) | no disponible | no disponible | variable | variable | safetensors, GGUF |

La comparacion cuantitativa disponible se limita a los ficheros GGUF de Tencent: el Q8_0 de Xylolabs es 0,85 veces el tamano del Q4_K_M de Tencent y logra coseno 0,99969 frente a 0,99568. No se proporcionan comparaciones con otros modelos de embedding de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Las comprobaciones de esta conversion cubren solo texto; la precision con entradas de imagen no se midio para este tamano, aunque usa el mismo proyector que los ficheros de Tencent.
- El audio no esta cubierto: la torre de audio de Tencent requiere su propio runtime.
- La normalizacion propia de `llama-server` (`embd_normalize` 2) opera en FP32 sobre los 2.560 valores e ignora el ancho Matryoshka; para reproducir el comportamiento original hay que usar `wemm_embed.py` con `"embd_normalize": -1`.
- Es necesario usar el mismo ancho de dimension para consultas y documentos, y ordenar por similitud coseno.
- Q3_K_M esta por debajo de 4,5 bits por peso y se recomienda solo para uso con memoria limitada; su coseno a 2.560 dimensiones cae a 0,97806.
- No se declara lista de idiomas soportados; el rendimiento fuera de los idiomas de calibracion (con pasajes en coreano) no esta medido.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada; al ser un modelo de embedding, el riesgo se traslada al ranking y la recuperacion, no a la generacion.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el fichero `NOTICE` de atribucion incluido en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-5B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B
- GGUF oficial de Tencent: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-GGUF
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de comparacion incluidos en el repo: `BENCHMARKS.md`, `accuracy.csv`, `MANIFEST`, `wemm_embed.py`
- Paper, blog o demo: no disponible en la informacion proporcionada.
