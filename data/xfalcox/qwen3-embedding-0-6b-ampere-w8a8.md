# xfalcox/Qwen3-Embedding-0.6B-Ampere-W8A8

## Resumen

Qwen3-Embedding-0.6B-Ampere-W8A8 es una cuantizacion INT8 W8A8 con rotacion Hadamard-128 y GPTQ del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicada por el usuario xfalcox. Su objetivo es acelerar la inferencia de embeddings en GPUs NVIDIA Ampere (A100 / SM80) utilizando el soporte nativo `humming` de vLLM, sin necesidad de plugins ni forks personalizados.

El modelo resuelve el cuello de botella de throughput en pipelines de recuperacion y RAG que generan embeddings a gran escala: segun la model card, ofrece entre 1,50x y 1,74x mas throughput que Hugging Face Text Embeddings Inference (TEI 1.10.1 FP16) y entre un 16 % y un 17 % mas que vLLM BF16 sin cuantizar sobre una unica A100 80GB, manteniendo una similitud coseno media de 0,99814 frente al modelo BF16 y compatibilidad de recuperacion sin reindexar bases de datos vectoriales existentes.

Es relevante porque demuestra una cuantizacion de pesos y activaciones a INT8 que aprovecha los Tensor Cores INT8 de SM80 (624 TOPS, el doble que BF16) manteniendo la fidelidad semantica, con un checkpoint de 717 MiB frente a los 1,14 GiB en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-Embedding-0.6B (pooling, feature-extraction) |
| Parametros totales | 265.475.072 (metadatos del Hub); checkpoint cuantizado de 717 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de referencia en vLLM) |
| Tipos de cuantizacion | INT8 W8A8 con GPTQ Block-Cholesky en base rotada Hadamard-128 (`hadamard_block_size: 128`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 717 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer de embeddings Qwen3-Embedding-0.6B, con 28 capas (`layers.0..27`) y capas lineales `qkv_proj`, `o_proj`, `gate_up_proj` y `down_proj` (112 capas lineales en total). La cuantizacion aplica GPTQ Block-Cholesky en una base rotada Hadamard-128 en linea: los pesos se cuantizan a INT8 simetrico por canal (`b_dtype: "int8"`) en las 112 capas lineales del transformer, y las activaciones a INT8 dinamico por token (`input_quant_mode: "dynamic_token"`), ejecutandose de forma nativa en los Tensor Cores INT8 de SM80. Se mantienen sin cuantizar en BF16 `embed_tokens` (310 MiB), las normalizaciones (`input_layernorm`, `post_attention_layernorm`, `q_norm`, `k_norm`) y la `norm` final.

La model card indica que el fallback esta deshabilitado (`allow_fallback: false`) para garantizar ejecucion real en INT8 SM80 en lugar de volver silenciosamente a BF16. Frente a SmoothQuant CUTLASS, que no se pliega limpiamente en `o_proj` ni `down_proj` y baja a 0,9814 de similitud coseno y 94,08 % de acuerdo de signo binario, la rotacion Hadamard-128 en linea permite alcanzar 0,99814 de coseno y 98,03 % de acuerdo de signo binario sin penalizacion de latencia en lotes pequenos. No se dispone de informacion sobre el dataset de entrenamiento ni sobre procedimientos de RLHF/DPO, ya que la cuantizacion se aplica sobre un modelo base preentrenado.

## Capacidades

- Generacion de embeddings de texto para tareas de feature-extraction y recuperacion semantica.
- Integracion con vLLM mediante ���l metodo de cuantizacion nativo `humming` (sin plugins personalizados).
- Servidor compatible con la API OpenAI `/v1/embeddings`, con soporte de `encoding_format: "base64"`.
- Uso con `sentence-transformers` (etiqueta declarada en el modelo).
- Compatibilidad con Text Embeddings Inference (TEI) como referencia comparativa de despliegue.
- Soporte de prefijos de instruccion (`Instruct: ...\nQuery:`) para aprovechar el cache de prefijos en vLLM.
- Ejecucion en GPUs NVIDIA Ampere o superiores con `--dtype bfloat16` obligatorio.
- Hasta 8192 tokens de contexto por entrada en la configuracion recomendada.

## Casos de uso

- Recuperacion aumentada (RAG) a gran escala: el modelo genera embeddings para indexar y consultar bases de datos vectoriales; su fidelidad coseno de 0,99814 frente al modelo BF16 permite reutilizar indices existentes sin reindexar y su throughput de 166,3k tok/s en lotes cortos reduce el coste de latencia en consultas interactivas.
- Busqueda semantica sobre corpus documentales: con 8192 tokens de contexto por documento se pueden embeber articulos, informes o patentes completos sin truncado, manteniendo una latencia estable con CUDA graphs de prefill en vLLM.
- Clasificacion y deduplicacion de documentos: el modelo produce representaciones de entrada para similitud coseno y clustering; su ejecucion en INT8 sobre A100 permite procesar lotes masivos con menor huella de VRAM (checkpoint de 717 MiB frente a 1,14 GiB).
- Re-embedding incremental de documentos editados: gracias al cache de prefijos activado por defecto en vLLM, con ~75 GiB de VRAM libre en una A100 80GB se pueden cachear aproximadamente 700k tokens, lo que acelera la reevaluacion de documentos cuyo prefijo no cambia.
- Pipeline de monitorizacion de contenido en tiempo real: la configuracion con `--api-server-count 4` alcanza 1.351-1.383 req/s en entradas de 128 tokens, adecuada para servicios de moderacion o deteccion de duplicados con alto trafico HTTP.
- Despliegue de bajo coste en infraestructura Ampere: al ejecutarse en Tensor Cores INT8 de SM80 y mantener los tensores criticos en BF16, permite obtener mayores tasas de procesamiento que TEI FP16 en las mismas A100 sin reentrenamiento ni ajuste de calidad.

## Benchmarks y rendimiento

Resultados verificados en una unica NVIDIA A100-SXM4-80GB, con cache de prefijos desactivado y entradas unicas, segun la model card. La fila de 512 tokens está truncada en la informacion disponible.

| Carga de trabajo (entradas unicas sin cache) | TEI 1.10.1 FP16 (por defecto) | vLLM 0.36 BF16 (`api=4`) | Este modelo W8A8 Humming (`api=4`) | Mejora vs TEI |
|---|---:|---:|---:|---:|
| `B=1`, 128 tok, `C=128` (alta RPS, corto) | 918/s (113,0k tok/s) | 1.216/s (149,8k tok/s) | 1.351/s (166,3k tok/s) (170,3k b64) | 1,47x (1,51x) |
| `B=1`, 512 tok, `C=128` (peticiones concurrentes) | 237/s (117,3k tok/s) | 355/s (175,5k tok/s) | 410/s (202,7k tok/s) (204,1k b64) | 1,73x (1,74x) |

Ademas, la model card reporta una similitud coseno media de 0,99814 y un acuerdo de signo binario del 98,03 % frente al modelo BF16, y una mejora de throughput del 16 %-17 % frente a vLLM BF16 sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint cuantizado ocupa 717 MiB en disco (frente a 1,14 GiB en BF16); la VRAM en memoria depende de `--max-model-len`, `--max-num-seqs` y del cache de prefijos (en una A100 80GB quedan ~75 GiB libres para cache).
- GPU recomendadas: NVIDIA A100 (SM80) es el objetivo declarado; la model card indica compatibilidad con Ampere (SM80) o superiores, incluyendo Ada (SM89) y Hopper (SM90).
- No se recomienda ejecutar en GPUs Turing (SM75) ni en modo FP16, porque Qwen3-Embedding-0.6B presenta ~3.500-6.400 activaciones masivas en la capa 2 (`mlp.down_proj`) que desbordan FP16 (65.504) durante las transformaciones Hadamard-128 en linea.
- Opciones de despliegue: `vllm serve` desde vLLM 0.36.0 (o imagen `vllm/vllm-openai:nightly`) con `humming-kernels>=0.1.20`, y la API OpenAI `/v1/embeddings`. El autor incluye `Dockerfile.a100` y `serve-a100.sh` en el repositorio.
- Configuracion de rendimiento recomendada: `--dtype bfloat16`, `--runner pooling`, `--max-model-len 8192`, `--max-num-batched-tokens 32768`, `--max-num-seqs 512`, `--api-server-count 4` y `cudagraph_capture_sizes` hasta 16384.
- Latencia y throughput estimados: 1.351 req/s (166,3k tok/s) en `B=1` con 128 tokens y 410 req/s (202,7k tok/s) con 512 tokens sobre una A100 80GB; sin 4 servidores de API, el rendimiento en `B=1` cae a ~660 req/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / cuantizacion | Throughput (A100 80GB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B-Ampere-W8A8 | ~265M | 8192 | INT8 W8A8 + Hadamard-128 GPTQ | 1.351 req/s (128 tok), 410 req/s (512 tok) | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-Embedding-0.6B (BF16 en vLLM 0.36) | ~265M | 8192 | BF16 | 1.216 req/s (128 tok), 355 req/s (512 tok) | Apache-2.0 | Hugging Face, vLLM |
| TEI 1.10.1 FP16 (FlashQwen3) | ~265M | 8192 | FP16 | 918 req/s (128 tok), 237 req/s (512 tok) | Apache-2.0 (modelo base) | Contenedor TEI |

Los datos de contexto y parametros de las alternativas corresponden al mismo modelo base Qwen3-Embedding-0.6B; no se dispone de comparativas detalladas con otros modelos de embeddings de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La ejecucion con `--dtype float16` puede desbordar por activaciones masivas en la capa 2; es obligatorio usar `--dtype bfloat16` y GPUs SM80 o superiores.
- No compatible con GPUs Turing (SM75) sin BF16 nativo.
- Requiere una version de vLLM con soporte nativo de `humming` (verificada en vLLM 0.36.0) y `humming-kernels>=0.1.20`; no funciona con forks o plugins personalizados.
- `allow_fallback: false` desactiva el respaldo a BF16: si el kernel INT8 no esta disponible, la ejecucion falla en lugar de ejecutarse en precision alternativa.
- La similitud coseno frente al modelo BF16 es de 0,99814, no identica; aunque la model card la califica de lossless para recuperacion, existe una diferencia numerica minima en los embeddings generados.
- Los datos de idiomas no estan disponibles en la informacion proporcionada; no se puede confirmar el soporte multilingue desde esta ficha.
- Los benchmarks estan medidos en una unica A100 80GB con cache de prefijos desactivado; el rendimiento en otros modelos de GPU no esta verificado en la informacion disponible.
- No se proporciona informacion sobre sesgos, riesgos de alucinacion en tareas generativas (el modelo es de embeddings) ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xfalcox/Qwen3-Embedding-0.6B-Ampere-W8A8
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Contenedor TEI 1.10.1: ghcr.io/huggingface/text-embeddings-inference:1.10
- Imagen vLLM: vllm/vllm-openai:nightly
- Documentacion de vLLM y soporte `humming`: no disponible en la informacion proporcionada
- Repositorio, paper o blog del autor: no disponible en la informacion proporcionada
