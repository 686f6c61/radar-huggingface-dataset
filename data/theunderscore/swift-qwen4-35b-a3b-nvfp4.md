# TheUnderscore/Swift-Qwen4-35B-A3B-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-NVFP4 es una cuantización NVFP4 de precisión mixta del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune de tipo MoE (mixture of experts) de la familia Qwen4 con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). La variante NVFP4 reduce el tamaño del repositorio de 113,7 GB a 46,9 GB mediante cuantización de los expertos MoE a float4 con grupo de 16 y de la tabla Ngram a FP8 E4M3, manteniendo en BF16 las capas de atención, embeddings, normas, `lm_head` y los bloques MTP (multi-token prediction).

El modelo está pensado para ejecutarse en hardware antiguo con limitaciones de memoria: la model card indica que se ha probado en 2 GPU V100-16GB con tensor parallelism 2, usando el runtime ReVolta (fork de vLLM) con offloading de KV cache y parámetros a host RAM. Incorpora decodificación especulativa mediante MTP con 3 tokens especulativos y soporte de contexto largo de hasta 131.072 tokens.

Es relevante porque demuestra que un MoE de 35B parámetros totales puede servir en GPUs consumer o de generación anterior (SM70) mediante cuantización NVFP4 agresiva y técnicas de offloading, algo que el vLLM estándar no permite (exige capacidad de cómputo 89 o superior). La licencia es Apache-2.0, heredada del fine-tune base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP y hyper-connections |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 131.072 tokens (configurado en el comando de ejemplo) |
| Tipos de cuantizacion | NVFP4 (float4, grupo 16) para expertos MoE; FP8 E4M3 per-tensor para tabla Ngram; BF16 para atención, embeddings, normas, lm_head, MTP y hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) con `hf_quant_config.json` y `quantization_config` en `config.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia Qwen4 con 35B parámetros totales y 3B activos, según la nomenclatura del modelo. Incluye bloques MTP (multi-token prediction) para decodificación especulativa, hyper-connections y una tabla Ngram (PLE/Engram) que en esta cuantización se almacena en FP8 E4M3 por tensor. El modelo base es un fine-tune de ukisai sobre Qwen4-35B-A3B, orientado a razonamiento con modo thinking y a tareas image-text-to-text.

La cuantización se realizó con `nvidia-modelopt` 0.48.0 usando cuantizadores de tensor (`NVFP4QTensor.quantize`, `FP8QTensor.quantize`), con método basado en amax y data-free, en streaming por CPU y un experto cada vez. Las proyecciones `gate_proj` y `up_proj` de cada experto se cuantizan como un único tensor fusionado para compartir una escala global (`amax / (6 * 448)`), requisito del path skinny MoE SM70 de ReVolta para evitar el fallback a TurboMind (+~1,45 GiB/GPU). El resultado es un `hf_quant_config.json` con `quant_algo: "MIXED_PRECISION"`, 40 grupos de expertos NVFP4 g16, tabla Ngram FP8 y una lista de 248 módulos excluidos en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el fine-tune base.

## Capacidades

- Generación de texto y razonamiento en modo thinking (benchmarkeado con `reasoning_effort="xhigh"` según la model card).
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Decodificación especulativa mediante MTP con 3 tokens especulativos.
- Contexto largo de hasta 131.072 tokens con KV cache en host.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el contexto largo son compatibles con flujos agénticos.
- Dos modos de prompting con parámetros de muestreo diferenciados: thinking (temperature 1.0, top_p 0.95, top_k 20) y non-thinking (temperature 0.7, top_p 0.80, top_k 20, presence_penalty 1.5).

## Casos de uso

- Inferencia en GPUs de generación anterior (V100-16GB): el modelo está específicamente cuantizado para caber en 2x V100-16GB con TP=2 y offloading a RAM, permitiendo servir un MoE de 35B en hardware que de otro modo no lo soportaría.
- Procesamiento de documentos largos con imagen y texto: la ventana de 131.072 tokens y el pipeline image-text-to-text permiten analizar informes, PDFs escaneados o capturas con contexto extenso en una sola pasada.
- Razonamiento con modo thinking en entornos con presupuesto de memoria ajustado: el modo `reasoning_effort="xhigh"` está pensado para tareas de razonamiento complejo donde la latencia es secundaria frente a la precisión.
- Despliegue con decodificación especulativa: el MTP integrado con 3 tokens especulativos reduce la latencia de generación en entornos con throughput limitado por memoria, como el escenario V100 con KV cache en host.
- Investigación sobre cuantización NVFP4 en MoE: el script `quantize-nvfp4-qwen4.py` y la configuración de precisión mixta sirven como referencia reproducible para cuantizar otros MoE con ModelOpt.
- Servicio de chat multi-turno con KV cache offloaded: la configuración de `long_context_kv` con `host_store_gib: 28` y política de evicción LRU permite mantener sesiones largas en memoria host sin agotar la VRAM.
- Evaluación de runtimes alternativos (ReVolta vs vLLM estándar): el modelo solo carga en ReVolta en SM70, por lo que es un caso de prueba para validar forks de vLLM con soporte de cuantización mixta y offloading.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo está diseñado para ejecutarse en 2x V100-16GB con TP=2, `gpu-memory-utilization 0.93`, `cpu-offload-gb 1` y `cpu-offload-params embed_tokens`. El repo pesa 46,9 GB, por lo que en BF16 completo (113,7 GB) no cabe en configuraciones consumer.
- GPU recomendadas: V100-16GB (SM70) en configuración 2x con ReVolta; el runtime estándar 1Cat-vLLM no soporta `modelopt_mixed` en SM70 (capacidad mínima 89), por lo que GPUs con capacidad 89+ (H100, L40S, RTX 4090) podrían usar vLLM estándar pero no se ha verificado en la información disponible.
- Cabe en consumer GPU: no en una sola; en 2x V100-16GB sí, con offloading a host RAM.
- Opciones de despliegue: ReVolta 0.3.0 (fork de vLLM) con tensor parallelism 2, decodificación especulativa MTP, `OffloadingConnector` con `TieringOffloadingSpec` y KV cache en host. vLLM estándar no es compatible en SM70.
- Latencia y throughput estimados: no disponibles. La configuración incluye `max-num-seqs 4` y `max-model-len 131072`, lo que sugiere un throughput moderado orientado a contexto largo más que a alta concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (según nombre) | 131.072 | NVFP4 + FP8 mixta | Apache-2.0 | Hugging Face, requiere ReVolta en SM70 |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 (113,7 GB) | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base original) | 35B totales / 3B activos | no disponible | BF16 | no disponible en la información | Hugging Face |

La ventaja principal de esta variante frente al fine-tune base es la reducción de 113,7 GB a 46,9 GB, que permite caber en 2x V100-16GB con offloading. Frente al Qwen4-35B-A3B original, añade el fine-tune de razonamiento y la cuantización NVFP4, pero pierde compatibilidad con runtimes estándar en SM70.

## Limitaciones y advertencias

- La cuantización NVFP4 de los expertos MoE puede degradar la calidad respecto al modelo en BF16; no se han publicado benchmarks comparativos en la información disponible.
- El modelo solo se ha probado en ReVolta 0.3.0 sobre 2x V100-16GB; el vLLM estándar (1Cat-vLLM) no puede cargar `modelopt_mixed` en SM70 (capacidad mínima 89).
- La cuantización es data-free (basada en amax), sin calibración con datos, lo que puede afectar a capas sensibles.
- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del modelo y está marcado como no verificado.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos del fine-tune.
- El uso comercial está permitido por la licencia Apache-2.0, pero conviene verificar la licencia del modelo base original Qwen4-35B-A3B, no incluida en la información proporcionada.
- La configuración de despliegue requiere offloading a host RAM (28 GiB de KV cache en host, `cpu-offload-gb 1`), lo que implica latencia adicional y dependencia de la memoria del sistema.
- El contexto máximo de 131.072 tokens está configurado en el comando de ejemplo, pero no se ha verificado su rendimiento efectivo con KV cache en host.

## Enlaces

- Hugging Face: https://huggingface.co/TheUnderscore/Swift-Qwen4-35B-A3B-NVFP4
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime ReVolta: https://github.com/Leonccaa/ReVolta
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
