# Xylolabs/WeMM-Embedding-Omni-3B-GGUF

## Resumen

WeMM-Embedding-Omni-3B-GGUF es la conversion a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-3B, realizada por Xylolabs. El modelo original, desarrollado por Tencent, resuelve la tarea de generar representaciones vectoriales (embeddings) conjuntas para texto e imagen dentro de un mismo espacio semantico, lo que permite busqueda cross-modal, recuperacion de informacion y clasificacion sobre entradas heterogeneas. La relevancia de esta version radica en que permite ejecutar el modelo en llama.cpp sin depender del stack de PyTorch, con cuantizaciones que van desde Q5_K_M hasta Q8_0-XL.

La arquitectura subyacente combina atencion transformer con capas Gated DeltaNet (un mecanismo de estado lineal recurrente) y un proyector visual independiente, segun se deduce de la procedencia declarada en la model card (mapeo al conversor Qwen3.5 de llama.cpp y presencia de proyecciones de entrada de atencion y Gated DeltaNet separadas). Los pesos en safetensors suman 1.881.329.472 parametros, pese a la denominacion comercial "3B" del checkpoint original.

El modelo emplea pooling sobre el estado oculto final de un token especial de embedding (ID 248077) y soporta dimensiones Matryoshka (64, 128, 256, 512, 1024 y 2048), lo que permite truncar los vectores con perdida controlada de calidad. Esta ficha describe exclusivamente la version GGUF publicada por Xylolabs; los datos de rendimiento del repositorio figuran como "pending" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas Gated DeltaNet, mas proyector visual (mapeado al conversor Qwen3.5 de llama.cpp) |
| Parametros totales | 1.881.329.472 (pesos safetensors del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de despliegue de llama-server; no se declara un maximo oficial |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M; proyector en F16 (y F32); imatrix para Q6_K y Q5_K_M |
| Idiomas soportados | no disponible (la model card menciona pasajes de calibracion en coreano e ingles, sin declarar cobertura oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un encoder de embeddings multimodales que combina bloques de atencion transformer con capas Gated DeltaNet, un mecanismo de estado lineal que reduce el coste computacional en secuencias largas. La representacion se obtiene tomando el estado oculto final de un token de embedding anadido al final de cada entrada, seguido de un pooling de prefijo en BF16 y normalizacion L2. El proyector visual (mmproj-F16, 668.226.656 bytes) es bit-identico al de Tencent y se encarga de alinear las caracteristicas de imagen con el espacio de texto.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; la model card de esta conversion no los detalla. La innovacion tecnica destacable es el soporte nativo de Matryoshka Representation Learning (MRL), que permite truncar el vector de 2048 dimensiones a 1024, 512, 256, 128 o 64 valores manteniendo coherencia semantica. La conversion se realizo con llama.cpp b13072 y un conversor modificado localmente: se omite el escalar `logit_scale`, no se declara bloque MTP y se preservan las proyecciones de atencion y Gated DeltaNet como tensores separados. Q8_0 cuantiza todas las matrices, incluida la tabla de tokens; Q8_0-XL mantiene atencion y Gated DeltaNet en BF16.

## Capacidades

- Generacion de embeddings de texto con pooling sobre token especial y dimensiones Matryoshka (64 a 2048).
- Embeddings de imagen mediante el proyector visual F16, alineados con el espacio de texto para busqueda cross-modal.
- Recuperacion de informacion y ranking por similitud coseno (evaluado con SciFact nDCG@10 y Recall@10).
- Feature extraction para pipelines de clasificacion, clustering y deduplicacion semantica.
- Soporte de instrucciones por turno: el cliente `wemm_embed.py` renderiza la entrada con la plantilla `<|im_start|>user\n{instruction}\n{text}<|im_end|>`.
- Compatibilidad con endpoints de llama.cpp (`--embeddings --pooling last`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Audio no cubierto en esta conversion: la torre de audio de Tencent requiere su propio runtime.

## Casos de uso

- Busqueda semantica multilingue en documentacion tecnica: indexar parrafos con vectores de 256 dimensiones (prefijo Matryoshka) para reducir el almacenamiento un 87,5 % respecto a 2048, manteniendo la similitud coseno dentro de tolerancia.
- Recuperacion cross-modal en catalogos de producto: embedir imagenes con el proyector F16 y consultas textuales con el mismo modelo, permitiendo busquedas del tipo "buscar productos similares a esta foto" mediante similitud coseno.
- Deduplicacion de corpus y control de calidad de datasets: comparar embeddings de 64 dimensiones para detectar pasajes casi duplicados en pipelines de limpieza, con coste de inferencia minimo.
- Clasificacion zero-shot de tickets de soporte: usar los vectores como features de entrada a un clasificador ligero (regresion logistica o kNN) sobre categorias predefinidas, sin reentrenar el encoder.
- Moderacion de contenido asistida: calcular similitud contra un banco de ejemplos etiquetados para priorizar revisiones humanas, aprovechando el contexto de 8192 tokens para entradas largas.
- Sistemas RAG con restricciones de VRAM: desplegar Q5_K_M (1,41 GB) en GPU consumer para generar embeddings en tiempo real junto a un LLM generativo, liberando memoria para el modelo de generacion.
- Evaluacion de similitud entre pares de frases en tareas de traduccion o parafrasis, usando el prefijo de 2048 dimensiones cuando la precision sea prioritaria sobre el coste.

## Benchmarks y rendimiento

La model card declara una tabla de evaluacion con las columnas Cosine 2048, Cosine 256, Cosine 64, SciFact nDCG@10 y SciFact Recall@10, pero todos los valores figuran como "pending" en el momento de la consulta. No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Q8_0-XL | Q8_0 | Q6_K | Q5_K_M |
|---|---|---|---|---|
| Cosine 2048 | pending | pending | pending | pending |
| Cosine 256 | pending | pending | pending | pending |
| Cosine 64 | pending | pending | pending | pending |
| SciFact nDCG@10 | pending | pending | pending | pending |
| SciFact Recall@10 | pending | pending | pending | pending |

La metodologia declarada compara cada cuantizacion contra el modelo BF16 original sobre 2.170 textos (2.000 parrafos de calibracion y 170 pasajes reservados de Wikipedia coreana y codigo), y SciFact usa 300 consultas de test contra 2.400 documentos. Un fichero se considera apto si no supera en tamano al GGUF de Tencent, su coseno es superior con intervalo bootstrap del 95 % por encima de cero en al menos una anchura y no inferior en ninguna, y sus metricas SciFact no caen mas alla de ese intervalo. Para ficheros por debajo de 4,5 bits por peso se exige al menos el 80 % del Recall@10 del modelo BF16 en cada anchura.

## Requisitos de hardware

- VRAM estimada para inferencia: Q5_K_M 1,41 GB, Q6_K 1,56 GB, Q8_0 2,01 GB, Q8_0-XL 2,45 GB, mas el proyector F16 de 0,67 GB si se procesan imagenes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para texto en Q5_K_M; A100, H100 o L40S para despliegues de alto throughput con multiples workers.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB y similares, con margen amplio para el contexto de 8192 tokens.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last -ngl 99 -c 8192`), y por extension cualquier frontend compatible como Ollama o llama-cpp-python. No se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| WeMM-Embedding-Omni-3B-GGUF (Xylolabs) | 1,88 B | 8192 (ejemplo) | Texto + imagen | Apache-2.0 | GGUF | Cuantizaciones Q5_K_M a Q8_0-XL, MRL |
| tencent/WeMM-Embedding-Omni-3B-GGUF (original) | 1,88 B | no disponible | Texto + imagen + audio | Apache-2.0 | GGUF | Mantiene tabla de tokens, atencion y Gated DeltaNet en BF16; su Q4_K_M promedia 10,7 bits por peso |
| tencent/WeMM-Embedding-Omni-3B (safetensors) | 1,88 B | no disponible | Texto + imagen + audio | Apache-2.0 | safetensors | Requiere PyTorch y el codigo de Tencent |
| Modelos de embeddings texto de ~1-2 B (p. ej. familia Qwen3-Embedding) | no disponible | no disponible | Solo texto | no disponible | safetensors, GGUF | No se dispone de comparacion numerica en la informacion proporcionada |

## Limitaciones y advertencias

- Los benchmarks del repositorio estan pendientes: no hay evidencia publicada de que las cuantizaciones preserven la calidad del modelo BF16.
- La evaluacion de esta conversion cubre solo texto; la precision con entradas de imagen no se midio para este tamano, aunque se usa el mismo proyector que Tencent.
- El audio no esta soportado: requiere la torre de audio de Tencent y su runtime especifico.
- El pooling nativo de llama-server (`embd_normalize` 2) opera en FP32 sobre las 2048 dimensiones e ignora la anchura Matryoshka; para reproducir el comportamiento original hay que usar `wemm_embed.py` con `"embd_normalize": -1` y truncar manualmente.
- Es imprescindible usar la misma anchura Matryoshka para consultas y documentos; mezclar dimensiones invalida el ranking por similitud coseno.
- Riesgo de sesgo y alucinacion: no evaluado en la informacion disponible. Al ser un modelo de embeddings, el riesgo se manifiesta como recuperacion de pasajes irrelevantes o sesgados, no como texto generado.
- Cobertura idiomatica no declarada oficialmente; la calibracion incluye pasajes en coreano e ingles, por lo que el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF
- Modelo base en GGUF (Tencent): https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-GGUF
- Modelo base en safetensors: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
- Ficheros de evaluacion incluidos en el repo: `BENCHMARKS.md`, `accuracy.csv`, `MANIFEST`
