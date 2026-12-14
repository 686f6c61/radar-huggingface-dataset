# Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF

## Resumen

WeMM-Embedding-Omni-35B-A3B-GGUF es la cuantizacion en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-35B-A3B, publicada por Xylolabs. El modelo original lo desarrolla Tencent y esta disenado para generar representaciones vectoriales (embeddings) de texto e imagenes, no para generacion de texto libre. Esta ficha cubre especificamente la version cuantizada para llama.cpp, que permite ejecutar un modelo de 34.151.555.712 parametros en hardware mas modesto manteniendo una alta fidelidad respecto al modelo original en BF16.

La relevancia de esta publicacion radica en el trabajo de cuantizacion: Xylolabs afirma que su archivo Q4_K_M-XL alcanza una similitud coseno media de 0.99723 frente al modelo BF16, ligeramente superior a la del mejor GGUF publico de tamano igual o mayor (0.99682), con un tamano de 22,66 GB. Ademas, la version soporta embeddings Matryoshka (MRL), lo que permite truncar el vector a 64, 128, 256, 512, 1024 o 2048 dimensiones.

El modelo base emplea una arquitectura hibrida con atencion y Gated DeltaNet, segun se deduce de la procedencia descrita en la model card (mapeo al conversor de Qwen3.5, proyecciones separadas de atencion y Gated DeltaNet). El contexto de entrenamiento configurado en el ejemplo de uso es de 8192 tokens. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y Gated DeltaNet (mapeado al conversor Qwen3.5 en llama.cpp) |
| Parametros totales | 34.151.555.712 (34,15 mil millones) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 8192 tokens (configuracion de ejemplo en llama-server) |
| Tipos de cuantizacion | Q4_K_M-XL, IQ4_XS, Q3_K_M; proyector de vision en F16 |
| Idiomas soportados | no disponible (la calibracion incluye pasajes en coreano e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el repo base |
| Dimension de embedding | 2048, con truncamiento Matryoshka a 64, 128, 256, 512, 1024 |
| Token de embedding | ID 248077 (``) |
| Pooling | LAST (ultimo estado oculto del token de embedding) |

## Arquitectura y entrenamiento

El modelo base es un modelo de embeddings multimodales que combina un decodificador de lenguaje con una torre de vision (proyector mmproj) y, segun la model card, una torre de audio que no esta cubierta en esta conversion GGUF. La arquitectura interna se describe como hibrida: incluye capas de atencion y capas Gated DeltaNet, con proyecciones de entrada separadas para ambas, tal y como se detalla en la seccion de procedencia. El modelo genera el embedding como el estado oculto final del token `` que se anade a cada entrada, y aplica un pooling de tipo LAST seguido de un prefijo de dimensiones y normalizacion L2 en BF16.

La cuantizacion se realizo con llama.cpp b13072 y un conversor modificado localmente. Q4_K_M-XL y Q3_K_M usan una importance matrix generada a partir de 2600 parrafos de calibracion renderizados en el formato de entrada del modelo; Q4_K_M-XL mantiene las capas de atencion y Gated DeltaNet en BF16. IQ4_XS tambien emplea la importance matrix. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de embeddings de texto: representaciones vectoriales de 2048 dimensiones con truncamiento Matryoshka.
- Embeddings multimodales de imagen: el proyector F16 permite procesar imagenes junto al decodificador de lenguaje.
- Recuperacion de informacion: disenado para busqueda semantica y ranking por similitud coseno.
- Soporte Matryoshka (MRL): permite usar vectores de 64 a 2048 dimensiones con degradacion controlada.
- Compatibilidad con llama.cpp: se ejecuta mediante llama-server con `--embeddings`.
- Cliente de referencia `wemm_embed.py` que reproduce el pooling original bit a bit.
- Capacidad de audio: la torre de audio existe en el modelo original pero no esta cubierta por esta conversion GGUF.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar parrafos de manuales y recuperar fragmentos relevantes mediante similitud coseno con vectores de 256 o 512 dimensiones, reduciendo el almacenamiento sin perder precision significativa.
- Sistemas RAG (generacion aumentada por recuperacion): usar el modelo como recuperador denso en un pipeline que alimente a un LLM generador, aprovechando la ventana de 8192 tokens para indexar fragmentos largos.
- Busqueda multimodal de imagenes: indexar un catalogo de imagenes con el proyector F16 y recuperarlas mediante consultas de texto, util en gestion de activos digitales o comercio electronico.
- Clasificacion y clustering de textos: generar embeddings de resenas o tickets y agruparlos por tematica para analisis de voz del cliente.
- Deteccion de duplicados y near-duplicates: comparar embeddings de 64 dimensiones para un filtrado rapido y barato en grandes volumenes de documentos.
- Evaluacion de similitud semantica en coreano e ingles: la calibracion incluye pasajes en coreano, lo que sugiere utilidad en entornos multilingues acotados a esos idiomas.

## Benchmarks y rendimiento

Los datos publicados comparan la fidelidad de las cuantizaciones respecto al modelo BF16, no el rendimiento absoluto en tareas estandar como MMLU o HumanEval (el modelo no es generativo).

| Metrica | Q4_K_M-XL | IQ4_XS | Q3_K_M |
|---|---:|---:|---:|
| Tamano (bytes) | 22.662.696.864 | 18.458.193.824 | 16.545.830.816 |
| Coseno medio a 2048 dim | 0.99723 | 0.99109 | 0.97760 |
| Coseno medio a 256 dim | 0.99787 | 0.99295 | 0.98294 |
| Coseno medio a 64 dim | 0.99851 | 0.99518 | 0.98804 |
| SciFact nDCG@10 | 0.8402 | 0.8339 | 0.8363 |
| SciFact Recall@10 | 0.9567 | 0.9500 | 0.9533 |

La comparacion con el mejor GGUF publico de tamano igual o mayor da coseno medio de 0.99682 para el publico frente a 0.99723 para Q4_K_M-XL. IQ4_XS (4,32 bits por peso) conserva el 99,5%, 100,0% y 97,2% del Recall@10 de BF16 en las tres anchuras; Q3_K_M (3,88 bits por peso) conserva el 99,8%, 100,4% y 99,1%. El proyector F16 (899.283.072 bytes) es bit a bit identico al proyector F16 publico.

## Requisitos de hardware

- VRAM estimada: aproximadamente 23 GB para Q4_K_M-XL, 19 GB para IQ4_XS y 17 GB para Q3_K_M, mas el proyector F16 (~0,9 GB) y el contexto.
- GPU recomendadas: A100 40GB, H100, RTX 6000 Ada (48GB) o dos RTX 4090 en paralelo para Q4_K_M-XL.
- Consumer GPU: Q3_K_M e IQ4_XS pueden caber en una RTX 4090 de 24GB con contexto reducido; Q4_K_M-XL queda justo y probablemente requiera offloading parcial a CPU.
- Despliegue: llama.cpp mediante `llama-server` con `--embeddings --pooling last -ngl 99 -c 8192` y `--mmproj` para vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B-GGUF (este) | 34,15B | 8192 | 2048 (MRL) | Apache-2.0 | GGUF |
| GGUF publico de referencia (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible | GGUF |
| Modelo base tencent/WeMM-Embedding-Omni-35B-A3B | 34,15B | no disponible | 2048 (MRL) | Apache-2.0 | safetensors |

No se dispone de datos sobre modelos comparables de otros autores en la informacion proporcionada; la unica comparacion documentada es contra el "mejor GGUF publico de igual o mayor tamano", sin identificarlo.

## Limitaciones y advertencias

- La model card advierte que las comprobaciones de precision cubren solo texto; la precision con imagenes no se midio para este tamano, aunque se usan los mismos tensores del proyector F16.
- La torre de audio no esta cubierta: requiere su propio runtime y no funciona con esta conversion.
- La normalizacion propia de llama-server (`embd_normalize` 2) se ejecuta en FP32 sobre las 2048 dimensiones e ignora la anchura Matryoshka, por lo que difiere ligeramente del pooling original; se recomienda usar `wemm_embed.py`.
- Es imprescindible usar la misma anchura de embedding para consultas y documentos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes enganosas en dominios fuera de la distribucion de calibracion.
- Sesgos conocidos: no disponibles.
- Idiomas: la calibracion incluye coreano e ingles; el resto de idiomas no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero se debe consultar `NOTICE` para atribuciones del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Comparativa de cuantizaciones: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
