# sfxnz/DeepSeek-V4.1-Flash-1214-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3 es un pack cuantizado en formato EXL3 del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario sfxnz. Se trata de una cuantización de 3 bits (2,780 bpw) que reencoda únicamente los expertos MoE enrutados (capas backbone 0-39, 384 expertos por capa) mediante trellis EXL3 MCG con K entero por experto en {2, 3, 4}, mientras que el resto de tensores conservan sus dtypes originales MXFP8/MXFP4/BF16. El modelo pesa 307.617.885.394 parámetros según los metadatos del Hub y el repositorio ocupa 411,1 GB.

La relevancia de este pack es práctica: el modelo nativo en MXFP4/MXFP8 ocupa aproximadamente 510,3 GB y no cabe en la memoria unificada de dos nodos NVIDIA DGX Spark (GB10). Con esta cuantización de 2,780 bpw se consigue servir el modelo en tensor-parallel 2 sobre dos Spark con más de 2,27 millones de tokens de caché KV FP8 sin pérdida, lo que lo convierte en una opción para despliegues locales de gran escala en hardware de gama DGX Spark.

Al ser un pipeline `image-text-to-text`, el modelo soporta entrada multimodal de imagen y texto, además de generación conversacional. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags: moe; capas backbone 0-39 con 384 expertos por capa enrutados) |
| Parametros totales | 307.617.885.394 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explícita; el pack reporta capacidad de caché KV de 2.278.965 tokens con ventana de 500K y batch 8192 |
| Tipos de cuantizacion | EXL3 MCG trellis, 3 bits, 2,780 bpw medio en expertos enrutados (K por experto en {2,3,4}); resto de tensores en MXFP8/MXFP4/BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería vllm; requiere imagen específica `dsv41-flash-exl3-sm121:e23-1214`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE (Mixture of Experts). En este pack EXL3, las capas backbone 0-39 contienen 384 expertos enrutados por capa, y cada experto tiene su propio K entero (2, 3 o 4) para los tensores `gu` y `d`, lo que da una media de 2,779991 bpw en los expertos enrutados. La cuantización se realizó con ExLlamaV3 v1.7.4 usando `scaled_hessian=True` y `sigma_reg=0.010`, con Hessians de activación en dos etapas: la etapa 2 (capas 20-39) se capturó a través de las capas 0-19 ya cuantizadas en la etapa 1, sobre 534.456 tokens de calibración.

Los tensores no enrutados (incluido `head.weight`/`lm_head`, preservado en BF16 en disco y servido por defecto como MXFP8 online vía `DSV41_LMHEAD_MXFP8=1`, o BF16 sin pérdida con `DSV41_LMHEAD_MXFP8=0`) mantienen sus dtypes originales. Los expertos del drafter DSpark/MTP y las tablas Engram (que permanecen en NVMe en tiempo de servicio) no se reencodan. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Entrada multimodal imagen-texto (`image-text-to-text`), con smoke test de visión reportado como "vision Red".
- Razonamiento matemático: MMLU 94,74% y GSM8K 97% reportados en el pack.
- Generación de código y salida estructurada (benchmarks de decode específicos de código y structured).
- Tool calling / function calling: 24/24 en pruebas de herramientas, incluyendo llamadas paralelas.
- Razonamiento multi-paso y agentes: soporte de herramientas y pruebas de needle 9/9.
- Capacidades multilingües: no disponible (idiomas no declarados en el Hub).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un MoE de 307B en dos DGX Spark (GB10): el pack está diseñado específicamente para servir el modelo en tensor-parallel 2 sobre dos nodos Spark con RoCE directo, algo inviable con los pesos nativos MXFP4/MXFP8 (~510,3 GB).
- Atención al cliente automatizada de contexto largo: la caché KV FP8 sin pérdida de 2.278.965 tokens (con ventana de 500K) permite mantener conversaciones e historiales muy extensos sin truncar, útil en soporte técnico con documentación adjunta.
- Generación de código en producción: el modelo reporta 67,19/122,84 tok/s en decode de código/estructurado y soporta tool calling, lo que permite integrarlo en pipelines de CI/CD y asistentes de código con salida estructurada.
- Procesamiento de documentos con imagen: el pipeline `image-text-to-text` habilita extracción y razonamiento sobre capturas, diagramas o documentos escaneados junto con texto.
- Agentes multi-paso con herramientas: las pruebas 24/24 de tool calling (incluidas llamadas paralelas) y needle 9/9 lo hacen adecuado para flujos agénticos que consultan APIs y mantienen estado.
- Razonamiento matemático y análisis cuantitativo: con GSM8K 97% y MMLU 94,74%, es utilizable en tareas de cálculo y QA de dominio.
- Servicio de inferencia con SLO definidos: las curvas AIPerf (TTFT p50 530,7 ms a c=1; throughput 71,6 tok/s a c=4) permiten planificar capacidad para cargas interactivas y por lotes.

## Benchmarks y rendimiento

Resultados medidos en 2x DGX Spark con la imagen `e23-1214` (reloj GPU 2.177-2.184 MHz, KV cache 6,0 GiB, `DSV41_LMHEAD_MXFP8=1`):

| Metrica | Resultado |
|---|---|
| C1 Prose Decode (512 tok / greedy prose / prose_long) | 42,74 / 49,28 / 41,63 tok/s (56,9 / 52,6 ms/step) |
| C1 Code / Structured | 67,19 / 122,84 tok/s |
| C4 Aggregate (4 streams) | 100,41 / 92,80 / 135,60 / 288,71 tok/s (picos 113,17 / 177,02) |
| Cold Prefill (4K / 16K / 64K) | 2.711,1 / 3.721,0 / 4.272,8 tok/s (pico 64K: 4.407,1 tok/s) |
| Short-Prompt Cold TTFT (gateway / vLLM) | 80,1 ms / 83,5 ms |
| KV Cache Capacity (ventana 500K, batch 8192) | 2.278.965 tokens (6,0 GiB FP8; 4,56x @ 500K); 3.038.615 tokens con 8,0 GiB |
| Cold Startup | 95,5 s (WARMUP=0) / 100,1 s (WARMUP=1) |
| Calidad y smoke | 9/9 smoke OK, API PASS (0 violaciones), MMLU 94,74%, GSM8K 97%, tools 24/24, needle 9/9, vision Red |
| KL servido vs nativo 1214 (n=102.503) | 0,018067 nats/token, dnll +0,003078, top1 0,9598 (math 0,00611, code 0,00698, tool 0,00586, struct 0,00136) |

Curvas AIPerf SLO (512→256, 20 peticiones, gateway :8000):

| Concurrencia | TTFT p50 / p95 / p99 | ITL p50 / p95 | Throughput salida | Tasa de peticiones |
|---:|---|---|---:|---:|
| c=1 | 530,7 / 559,9 / 561,7 ms | 24,2 / 27,1 ms | 39,2 tok/s | 0,15 req/s |
| c=4 | 696,2 / 1.515,5 / 1.515,6 ms | 48,3 / 59,9 ms | 71,6 tok/s | 0,31 req/s |
| c=8 | 14.152,5 / 16.822,6 / 17.717,8 ms | 50,7 / 66,1 ms | 71,1 tok/s | 0,30 req/s |

No se han publicado resultados de benchmarks del modelo base en la información disponible más allá de los anteriores.

## Requisitos de hardware

- Dos nodos NVIDIA DGX Spark (GB10) en tensor-parallel 2, unidos por cable directo ConnectX RoCE (por defecto `HEAD_IP=10.100.8.1`, `WORKER_HOST=spark2`, `IFACE=enp1s0f1np1`, dual-rail RoCE `HCA=rocep1s0f1,roceP2p1s0f1`).
- Aproximadamente 450 GB de disco libre por nodo; los dos shards Engram ocupan ~95 GiB cada uno y se mantienen en NVMe en tiempo de servicio.
- Docker y `hf` (o `huggingface-cli`) en ambos nodos, y SSH sin contraseña del head al worker.
- No cabe en GPU de consumo (RTX 4090, etc.): el pack ocupa 411,1 GB y el modelo base nativo ~510,3 GB.
- Despliegue: vLLM en TP=2 con la imagen específica `dsv41-flash-exl3-sm121:e23-1214` (los wheels estándar de vLLM y ExLlamaV3 no cargan packs EXL3 con K mixto por experto). El repositorio de receta incluye `run.sh`/`stop.sh` y un gateway API en `http://<head>:8000/v1`.
- Latencia y throughput medidos: 80,1 ms de TTFT en prompt corto, 39,2 tok/s a c=1 y 71,6 tok/s a c=4 en el gateway; hasta 288,71 tok/s en el stream estructurado de C4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3 (este) | 307.617.885.394 | no disponible (KV 2,28M tokens @ 500K) | EXL3 3 bits, 2,780 bpw | MIT | Hugging Face (sfxnz) |
| DeepSeek-V4.1-Flash-1214 (base) | 307.617.885.394 | no disponible | MXFP4/MXFP8 nativo (~510,3 GB) | no disponible | Hugging Face (deepseek-ai) |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo documentado es el modelo base del que deriva este pack; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware muy específico (2x DGX Spark GB10 con RoCE) y una imagen Docker concreta; no es un pack portable a GPUs de consumo ni a vLLM estándar.
- La cuantización introduce una degradación medible: KL de 0,018067 nats/token frente al nativo y top1 de 0,9598; aceptable para la mayoría de usos, pero relevante en tareas sensibles a precisión.
- Los idiomas soportados no están declarados en el Hub; no se puede garantizar cobertura multilingüe.
- No hay datos publicados sobre sesgos, alucinación o seguridad del modelo base en la información disponible.
- El modelo base no declara su licencia en esta ficha; la licencia MIT corresponde al pack de cuantización, conviene verificar la del modelo original antes de uso comercial.
- El rendimiento a concurrencia c=8 degrada fuertemente el TTFT (p50 de 14,15 s), por lo que no es adecuado para cargas de alta concurrencia interactiva.
- Los pesos Engram residen en NVMe, por lo que el rendimiento puede depender de la velocidad del almacenamiento local.
- El repositorio ocupa 411,1 GB y requiere xet habilitado en Hugging Face (`HF_XET_HIGH_PERFORMANCE=1`); deshabilitar xet provoca descargas problemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta (GitHub): https://github.com/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3-2.78bpw-vLLM-2x-DGX-Spark
- Todas las recetas: https://github.com/sfxnz/spark-recipes
- Telemetría del clúster: https://github.com/sfxnz/sparkline
