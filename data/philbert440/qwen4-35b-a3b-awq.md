# philbert440/Qwen4-35B-A3B-AWQ

## Resumen

Qwen4-35B-A3B-AWQ es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario philbert440. Se trata de una variante GPTQ con formato W4A16-AWQ (group_size=32, zero_point=true, version gemm) disenada especificamente para ejecutar el modelo en GPUs Tesla V100 de 32 GB (arquitectura SM70), hardware que carece de soporte nativo para tipos de dato de 4 bits como NVFP4 y que historicamente ha quedado excluido de los kernels optimizados de vLLM. El modelo base es un transformer disperso de tipo MoE con capacidades de imagen-texto, y la cuantizacion preserva el contexto nativo completo de 1.048.576 tokens.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo base de nueva generacion con arquitectura MoE, atencion lineal GDN, hiper-conexiones y shards PLE de n-gramas, del que no hay fichas publicas en castellano. Por otro, muestra un caso practico de ingenieria de cuantizacion orientada a hardware legacy: el autor mantiene un fork propio de vLLM (1Cat-vLLM) con kernels para SM70, decodificacion especulativa DFlash2 y cache KV INT8, con resultados medidos de hasta 608,9 tok/s en configuracion de 4 GPUs.

El repositorio ocupa 47,4 GB repartidos en 11 shards de safetensors, con 56.823.261.843 parametros totales declarados en los pesos (cifra que incluye embeddings, shards PLE y cabezas, superior a los 35B del nombre comercial). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion lineal GDN, hiper-conexiones y shards PLE de n-gramas |
| Parametros totales | 56.823.261.843 (segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens nativos (rope_theta 10.000.000, sin escalado YaRN/RoPE) |
| Tipos de cuantizacion | GPTQ W4A16-AWQ, 4 bits, group_size=32, zero_point=true, version gemm; FP8 global en los 128 shards PLE; resto de componentes en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 47,42 GB / 44,16 GiB), con SHA256SUMS |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con aproximadamente 35B parametros totales y 3B activos por token, e incorpora componentes poco habituales: atencion lineal GDN, hiper-conexiones, un modulo de prediccion especulativa interno (mtp), una torre visual (prefijo visual.*) y 128 shards PLE de n-gramas con 160.003.584 filas repartidas en 4 shards (19,074 GiB). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La cuantizacion se realizo con GPTQ por capas en streaming, con busqueda de recorte basada en Hessiana diagonal aplicada a todos los expertos MoE enrutados. La calibracion uso 1.024 muestras de 2.048 tokens (2.097.152 tokens en total): 512 de OpenThoughts3-1.2M, 256 de Magpie-Reasoning-V1-150K y 256 de wikitext-2-raw-v1. Se preservaron en precision original las embeddings, lm_head, autoatencion, atencion lineal GDN, expertos compartidos, puertas del router, hiper-conexiones, mtp y la torre visual. Los shards PLE se cuantizaron globalmente a FP8. La revision BF16 de referencia esta fijada en 849378c8db0d4537b7c6731738147378729d8920.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento (thinking) soportado mediante el parser qwen3 de vLLM.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre visual preservada en precision original.
- Tool calling y function calling, con parser qwen3_coder y soporte de eleccion automatica de herramienta.
- Capacidades de agente: el autor reporta pruebas mm_tool superadas (thinking, tool y vision) en configuraciones TP=2 y TP=4.
- Contexto extremo de 1.048.576 tokens, validado con pruebas needle-in-a-haystack 9/9 en 4x V100.
- Decodificacion especulativa DFlash2 con k=7 para acelerar la generacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 1M tokens permite ingerir manuales, informes o expedientes completos junto con sus figuras y tablas en una sola pasada, sin troceado ni recuperacion externa.
- Atencion al cliente multimodal: conversaciones multi-turno donde el usuario adjunta capturas o fotos, con tool calling para consultar sistemas internos y ventana de contexto amplia para mantener el historial completo.
- Agentes de automatizacion con vision: pipelines donde el modelo decide que herramienta invocar a partir de una imagen y un objetivo textual, usando el parser qwen3_coder y el modo thinking para planificar.
- Reutilizacion de infraestructura V100: organizaciones con clústeres de Tesla V100 de 32 GB pueden servir un modelo MoE multimodal de ultima generacion sin migrar a A100/H100, en configuraciones de 1, 2 o 4 GPUs.
- Razonamiento cientifico y técnico: el resultado reportado de 85,35% en GPQA Diamond (169/198) lo hace adecuado para preguntas de nivel experto en dominios STEM, con la salvedad de que la cifra procede de una unica evaluacion del autor.
- Procesamiento por lotes de alto rendimiento: con 4x V100 y DFlash2 k=7 se alcanzan 608,9 tok/s en concurrencia 8, lo que permite tareas de generacion masiva (resumen, extraccion, clasificacion) con coste de hardware amortizado.
- Evaluacion e investigacion de cuantizacion: sirve como referencia para estudiar el impacto de W4A16-AWQ frente a NVFP4A16 en el mismo modelo base, con perplejidad WikiText-2 de 6,7083 publicada.

## Benchmarks y rendimiento

Resultados medidos por el autor en V100-SXM2-32GB sin throttling (1530 MHz SM / 1026 MHz HBM2), con 1Cat-vLLM 1.6.1+cu128.qwen4sm70 y DFlash2 k=7:

| Configuracion | C1 T=0.0 (tok/s) | C1 T=1.0 (tok/s) | C2 / C4 / C8 (tok/s) | 1M decode / needle | mm_tool |
|---|---:|---:|---:|---:|---|
| 1x V100 (TP=1, language-model-only) | 119,8-124,5 | 99,1 | no disponible | 9/9 | 2/2 |
| 2x V100 (TP=2 NV2) | 165,7-166,4 | 129,8 | 235,9 / 342,7 / no disponible | no disponible | 3/3 |
| 4x V100 (TP=4, pure-GPU 1M) | 252,5-253,2 | 198,9 | 324,3 / 429,3 / 608,9 | 137,8 tok/s, 9/9 | 3/3 |

| Metrica adicional | Valor |
|---|---|
| GPQA Diamond (198/198, TP=4, DFlash2 k=7, xhigh) | 169/198 (85,35%), 0 errores |
| Perplejidad WikiText-2 (seq_len 2048, stride 512, 578 ventanas) | 6,7083 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos en las mismas condiciones.

## Requisitos de hardware

- VRAM: el repositorio pesa 47,42 GB, por lo que no cabe en una sola GPU de 24 GB. En TP=1 sobre V100 de 32 GB se necesita `--language-model-only` para el contexto completo de 1M; con vision y contexto completo hacen falta al menos 2 GPUs.
- El autor senala que la metadata de escalas y sesgos de W4A16-AWQ (group_size 32) consume 1,89 GiB mas de VRAM en TP=1 que la variante NVFP4A16.
- GPUs objetivo: Tesla V100 de 32 GB (SM70), en configuraciones de 1, 2 o 4 unidades. No hay datos publicados sobre A100, H100 ni RTX 4090 en la informacion disponible.
- En consumer GPU: no disponible; el modelo no cabe en GPUs de 24 GB o menos sin offloading.
- Despliegue: vLLM mediante el fork 1Cat-vLLM 1.6.1+cu128.qwen4sm70 (wheel con sha256 4413b4fa...). El autor publica scripts para TP=1/2/4 en el repositorio qwen4-v100. Existe una variante GGUF del mismo autor para llama.cpp, aunque no se detalla su rendimiento.
- Ajustes relevantes: `--kv-cache-dtype int8_per_token_head`, `--max-num-seqs 16` (TP=4) u 8 (TP=2), `--gpu-memory-utilization 0.90` o 0.95, `VLLM_QWEN4EXP_PLE_HOST_GIB=10` en TP=2 y `VLLM_PLE_CPU_OFFLOAD=0` en TP=4.
- Throughput: entre 119,8 y 253,2 tok/s en decodificacion individual segun numero de GPUs, y hasta 608,9 tok/s con concurrencia 8 en 4x V100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AWQ (este) | 56,8B totales, 3B activos | 1.048.576 | W4A16-AWQ 4 bits | Apache 2.0 | V100 32 GB (SM70) |
| Qwen4-35B-A3B-NVFP4A16 (mismo autor) | 56,8B totales, 3B activos | 1.048.576 | NVFP4A16 | Apache 2.0 | V100 32 GB, menor VRAM en TP=1 |
| Qwen4-35B-A3B-GGUF (mismo autor) | 56,8B totales, 3B activos | no disponible | GGUF con imatrix, MTP y mmproj | Apache 2.0 | CPU/GPU mixto via llama.cpp |
| Qwen4-35B-A3B (base, BF16) | 56,8B totales, 3B activos | 1.048.576 | BF16 | Apache 2.0 | GPUs de alta capacidad |

No se dispone de datos de rendimiento comparativo frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo cuantizado a 4 bits: la perdida de precision frente al BF16 original no esta cuantificada con benchmarks comparativos en la informacion disponible; la perplejidad de 6,7083 en WikiText-2 corresponde solo a esta variante.
- Las cifras de rendimiento y de GPQA Diamond proceden del autor del modelo, en su propio fork de vLLM y sobre hardware concreto; no han sido replicadas de forma independiente.
- Dependencia de un fork no oficial de vLLM (1Cat-vLLM) y de un wheel concreto; la integracion con vLLM upstream no esta garantizada.
- En TP=1 el modelo solo cubre el contexto completo de 1M en modo language-model-only; la vision requiere 2 o 4 GPUs para convivir con el contexto completo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de sesgo ni de robustez.
- Idiomas soportados no declarados: no hay garantia documentada de calidad en castellano.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de los pesos derivados y del modelo base deben verificarse en el repositorio original de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/Qwen4-35B-A3B-AWQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4A16: https://huggingface.co/philbert440/Qwen4-35B-A3B-NVFP4A16
- Variante GGUF: https://huggingface.co/philbert440/Qwen4-35B-A3B-GGUF
- Variante MLX 4-bit: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-6bit
- Modelo especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor y recetas: https://github.com/philbert440/qwen4-v100
