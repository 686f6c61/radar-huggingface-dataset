# philbert440/Qwen4-35B-A3B-NVFP4A16

## Resumen

Qwen4-35B-A3B-NVFP4A16 es una cuantización de precisión reducida del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario philbert440. Se trata de una compresión GPTQ en formato NVFP4A16 (pesos de 4 bits E2M1 con escalas de bloque E4M3FN y escala global float32) empaquetada con `compressed-tensors`, pensada específicamente para ejecutarse en GPUs Tesla V100 de 32 GB (arquitectura SM70) mediante una build parcheada de vLLM denominada 1Cat-vLLM.

El interés de esta ficha no está en el modelo base, sino en la receta de cuantización y en la ingeniería de despliegue: el autor conserva a precisión de origen las partes sensibles (embeddings, `lm_head`, atención, capas de atención lineal GDN, expertos compartidos, router, hyper-connections, cabeza MTP y módulo visual) y solo cuantifica los expertos enrutados del MoE y los shards de n-gramas PLE. El resultado es un repositorio de 46,9 GB (11 shards safetensors) que mantiene el contexto nativo de 1.048.576 tokens con visión y decodificación especulativa DFlash2 (k=7).

El modelo base es un MoE multimodal de arquitectura híbrida (atención + GDN linear attention) con 56.823.261.843 parámetros totales según safetensors y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B). La licencia Apache 2.0 y el soporte de tool calling y razonamiento lo sitúan en la categoría de modelos abiertos de propósito general con capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal GDN, hyper-connections y cabeza MTP; módulo visual multimodal |
| Parametros totales | 56.823.261.843 (según safetensors del repo) |
| Parametros activos | Aproximadamente 3.000 millones por token (sufijo A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos (rope_theta 10000000, sin YaRN ni escalado RoPE) |
| Tipos de cuantizacion | NVFP4A16 (GPTQ, E2M1 4-bit, group_size=16, escalas E4M3FN, escala global float32); FP8 global en shards PLE; resto en precisión de origen |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`), 11 shards, 46,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atención clásica con capas de atención lineal GDN (Gated Delta Net) y hyper-connections, una arquitectura híbrida que reduce el coste de atención en contextos largos. Incluye una cabeza MTP (multi-token prediction) que sirve de soporte para decodificación especulativa nativa, y un módulo visual (`visual.*`) que lo convierte en un modelo image-text-to-text. El MoE enruta cada token a un subconjunto de expertos, de modo que solo unos 3.000 millones de parámetros se activan por paso.

La cuantización de philbert440 se aplicó con GPTQ capa a capa en streaming sobre los expertos MoE enrutados, con búsqueda de clipping basada en Hessiana diagonal. El conjunto de calibración son 2.097.152 tokens (1.024 secuencias de 2.048 tokens): 512 de OpenThoughts3-1.2M, 256 de Magpie-Reasoning-V1-150K y 256 de wikitext-2-raw-v1. Además, los 128 shards de n-gramas PLE (160.003.584 filas, 19,074 GiB) se cuantizaron a FP8 global. Embeddings, `lm_head`, atención, GDN, expertos compartidos, router, hyper-connections, `mtp` y el tower visual se mantuvieron en BF16/FP16. El autor reporta una divergencia KL frente a los logits BF16 de referencia de 0,049861 en prefill (8.160 tokens, top-1 92,855%) y 0,062409 en decode8 con la configuración INT8 QSA + H2048 QPN8 (top-1 93,235%).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) activable mediante `--reasoning-parser qwen3`.
- Comprensión de imagen y texto (pipeline image-text-to-text) gracias al tower visual preservado a precisión completa.
- Tool calling y function calling, con parser `qwen3_coder` y `--enable-auto-tool-choice`.
- Capacidad de agente: el autor verifica 3/3 en pruebas `mm_tool` (thinking, tool, vision) en configuraciones de 1, 2 y 4 V100.
- Contexto extremadamente largo: 1.048.576 tokens nativos, con needle-in-a-haystack 10/10 en 1 V100 y 9/9 en 4 V100.
- Decodificación especulativa DFlash2 (k=7) soportada mediante el draft RadixArk/Qwen4-35B-A3B-Dflash2.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos largos: contratos, expedientes o codebases completos de hasta un millón de tokens en una sola pasada, aprovechando el contexto nativo sin escalado RoPE y la ventana de KV en host (`hot=262K` en 1 V100).
- Agentes con tool calling en producción: integración con parsers `qwen3_coder` y modo thinking para pipelines que requieren llamadas a funciones y razonamiento intermedio verificable.
- Procesamiento de documentación técnica con imágenes: diagramas de arquitectura, capturas de pantalla o figuras de papers combinados con texto, gracias al módulo visual intacto.
- Evaluación de razonamiento científico: el autor reporta 84,85% estricto en GPQA Diamond (168/198), lo que lo hace adecuado para asistentes de investigación que necesitan respuestas verificables con traza de razonamiento.
- Despliegue en infraestructura legacy V100: organizaciones con clústeres de Tesla V100 de 32 GB pueden servir un MoE multimodal de 56.800 millones de parámetros con la build 1Cat-vLLM, sin necesidad de migrar a H100.
- Generación de código asistida con contexto de repositorio completo: el contexto de 1M tokens permite incluir múltiples ficheros y el historial de commits en el prompt, con tool calling para ejecutar tests.
- Servicio de chat de baja concurrencia en una sola GPU: con `--max-num-seqs 1` y 221,4 tok/s en C1 T=0.0, es viable para prototipos y entornos de desarrollo con una única V100.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre V100-SXM2-32GB sin throttling, con 1Cat-vLLM 1.6.1+cu128.qwen4sm70, DFlash2 k=7 y KV INT8:

| Benchmark | Configuración | Resultado |
|---|---|---|
| GPQA Diamond (estricto) | 1 V100 y 4 V100, xhigh | 168/198 (84,85%), 0 errores |
| GPQA Diamond (lenient) | 1 V100 | 169/198 (85,35%) |
| WikiText-2 perplexity | seq_len 2048, stride 512, 578 ventanas | 6,6919 |
| Needle-in-a-haystack 1M | 1 V100 VLM | 10/10 |
| Needle-in-a-haystack 1M | 4 V100 TP=4 | 9/9 |
| KLD vs BF16 (prefill 8.160 tok) | QPN8=0 | 0,049861 (top-1 92,855%) |
| KLD vs BF16 (decode8) | INT8 QSA + H2048 QPN8=1 | 0,062409 (top-1 93,235%) |
| KLD long-context (65.600 tok) | INT8 QSA vs FP16 | 0,013034 (top-1 94,824%) |
| KLD long-context (131.136 tok) | INT8 QSA vs FP16 | 0,011578 (top-1 96,777%) |

Throughput medido (tok/s):

| Configuración | C1 T=0.0 | C1 T=1.0 | C2 / C4 / C8 |
|---|---:|---:|---:|
| 1 V100 (TP=1, VLM, host-KV 262K) | 221,4 | 154,5 | — |
| 2 V100 (TP=2 NV2, GPU 1M) | 254,0 | 174,1 | 338,2 / 487,8 / — |
| 4 V100 (TP=4, GPU 1M) | 302,0 | 250,8 | 419,2 / 608,6 / 761,8 |

Prefill y decode en 1M tokens: 2.397 tok/s de prefill y 111,9 tok/s de decode en 1 V100; 6.291 tok/s y 184,9 tok/s en 4 V100.

## Requisitos de hardware

- VRAM: el repo pesa 46,9 GB, por lo que no cabe en GPUs consumer de 24 GB. En 1 V100 de 32 GB se sirve con `--gpu-memory-utilization 0.96` y offload de KV a host (`hot=262K`, `VLLM_QWEN4EXP_PLE_HOST_GIB=20`), lo que exige RAM de sistema adicional.
- GPU recomendadas: Tesla V100 32 GB (SM70) en configuraciones de 1, 2 o 4 unidades según el autor. No se documenta soporte para A100, H100 ni RTX 4090 en la información proporcionada.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) con los pesos actuales; no se han publicado variantes GGUF para llama.cpp.
- Despliegue: exclusivamente vLLM con la build 1Cat-vLLM 1.6.1+cu128.qwen4sm70 (wheel `qwen4-sm70-20261205-v2`) y los scripts de philbert440/qwen4-v100. Requiere `--trust-remote-code`, `--dtype float16`, `--kv-cache-dtype int8_per_token_head`, `--max-model-len 1048576` y el draft DFlash2.
- Latencia y throughput: 221,4 tok/s (C1 T=0.0) en 1 V100; 302,0 tok/s en 4 V100. Decode a 1M tokens: 111,9 tok/s en 1 V100 y 184,9 tok/s en 4 V100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4A16 (este) | 56,8B totales / ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face, vLLM SM70 |
| Qwen/Qwen4-35B-A3B (base BF16) | 56,8B totales / ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Draft especulativo (no disponible) | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4A16 introduce degradación medible: KLD de 0,049861 en prefill y 0,062409 en decode8 frente a BF16, con top-1 de 92,855% y 93,235% respectivamente. No es equivalente al modelo original.
- El despliegue depende de una build no oficial de vLLM (1Cat-vLLM) y de variables de entorno específicas (`VLLM_SM70_QWEN4_*`, `VLLM_PLE_CPU_OFFLOAD`, `VLLM_QWEN4EXP_PLE_HOST_GIB`). No funciona con vLLM upstream sin parches.
- Requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene auditar los ficheros antes de desplegar en producción.
- La configuración de 1 V100 con VLM y host-KV limita `--max-num-seqs 1`, por lo que la concurrencia es muy baja; para servir a múltiples usuarios hacen falta 2 o 4 GPUs.
- El autor no documenta los idiomas soportados ni evalúa sesgos; no hay información sobre comportamiento multilingüe ni sobre riesgos de alucinación medidos.
- El repositorio tiene 109 descargas y 1 like en el momento de la ficha, por lo que la validación comunitaria es mínima.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base Qwen4-35B-A3B y del draft DFlash2 de RadixArk.
- El contexto de 1M tokens en 1 V100 requiere offload de KV a host, lo que añade latencia y consumo de RAM del sistema; el rendimiento cae a 111,9 tok/s en decode frente a 184,9 tok/s en 4 V100.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/Qwen4-35B-A3B-NVFP4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de scripts y wheel SM70: https://github.com/philbert440/qwen4-v100
- Dataset de calibración OpenThoughts3-1.2M: https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M
- Dataset de calibración Magpie-Reasoning-V1-150K: https://huggingface.co/datasets/Magpie-Align/Magpie-Reasoning-V1-150K
- Dataset de calibración WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
