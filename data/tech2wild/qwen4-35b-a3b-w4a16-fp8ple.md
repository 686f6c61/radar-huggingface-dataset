# Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE

## Resumen

Qwen4-35B-A3B-W4A16-FP8PLE es una compilación cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Tech2wild. El objetivo es claro: permitir que un modelo MoE de gran tamaño (56.800 millones de parámetros totales, 3.000 millones activos por token) se ejecute en dos tarjetas RTX 3090 de 24 GB mediante vLLM con tensor parallel 2, algo imposible con el checkpoint BF16 original. La receta combina expertos enrutados en INT4 (W4A16, grupo 32, simétrico) con la tabla de embeddings n-gram (PLE/Engram) en FP8 E4M3 copiada byte a byte del release FP8 oficial de Qwen, y deja el resto de pesos en BF16.

La arquitectura subyacente es un transformer MoE con atención lineal Gated DeltaNet, atención dispersa con indexador, hiper-conexiones y una torre de visión, lo que le confiere capacidades image-text-to-text. El checkpoint ocupa 45,7 GB (42,6 GiB) y, con TP2, deja 12,0 GiB de pesos por GPU; la tabla n-gram de 20,5 GB se descarga a NVMe mediante `--engram-config.disk_offload` y solo se leen las filas necesarias en cada paso. Es relevante ahora porque demuestra que es viable servir un MoE multimodal de esta escala en hardware Ampere consumer con velocidades de decodificación de 150-174 tok/s por stream y ventanas de contexto que alcanzan 262.144 tokens en configuración estándar y hasta 491.520 tokens con KV en FP8.

La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es image-text-to-text. El autor publica scripts de cuantización, lanzadores y benchmarks en un repositorio de GitHub, lo que facilita la reproducibilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal Gated DeltaNet, atención dispersa con indexador, hiper-conexiones, torre de visión y tabla de embeddings n-gram (PLE/Engram) |
| Parámetros totales | 56.823.261.843 (56,8B) |
| Parámetros activos | 3B (A3B, según denominación del modelo base) |
| Longitud de contexto | 262.144 tokens (configuración estándar); hasta 491.520 tokens con KV en FP8 |
| Tipos de cuantización | W4A16 INT4 (expertos enrutados, grupo 32, simétrico, compressed-tensors pack-quantized); FP8 E4M3 (tabla n-gram); BF16 (resto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas de expertos enrutados más una capa MTP (multi-token prediction), con 256 expertos por capa. Incorpora atención lineal Gated DeltaNet combinada con atención dispersa e indexador, hiper-conexiones y una torre de visión que habilita la entrada de imágenes. La tabla de embeddings n-gram (PLE/Engram) actúa como tabla de búsqueda, no como multiplicación matricial, y en BF16 ocuparía 41 GB por sí sola; por eso se reutiliza directamente el FP8 E4M3 del release oficial.

La cuantización de este checkpoint se realizó sin datos de calibración: round-to-nearest a INT4 para los expertos enrutados (33,0B parámetros), eligiendo la escala de cada grupo de 32 pesos por minimización del error cuadrático medio. Los 20,5B parámetros de la tabla n-gram se copiaron sin cambios desde Qwen/Qwen4-35B-A3B-FP8. Los 3,3B restantes (embeddings de tokens, lm_head, atención lineal, atención dispersa, expertos compartidos, routers, hiper-conexiones, proyecciones y normas PLE, torre de visión y pesos no-expertos de MTP) permanecen en BF16. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni sobre etapas de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, con modo thinking activado por defecto y modo no-thinking configurable.
- Comprensión de imágenes (pipeline image-text-to-text): el autor valida respuestas sobre una imagen sintética con círculo rojo, cuadrado azul y el número 43.
- Tool calling / function calling: validado con una llamada a `get_weather` para Tokio en grados Celsius.
- Razonamiento matemático básico: validado con el problema del bate y la pelota y el conteo de letras "r" en "strawberry".
- Decodificación especulativa mediante MTP (multi-token prediction) y drafter externo DFlash2 de RadixArk.
- Soporte de contexto largo: needle recall 3 de 3 superado a 420K tokens en las configuraciones con KV en FP8.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en producción sobre hardware consumer: con 12,0 GiB de pesos por GPU y KV en BF16, dos RTX 3090 pueden servir un asistente multi-turno con 262.144 tokens de contexto a 163,8 tok/s en prosa y 187,1 tok/s en código por stream.
- Agentes de código en pipelines de CI/CD: la configuración con drafter DFlash2 alcanza 329,4 tok/s en código con un solo stream y 855 tok/s agregados con 4 streams, adecuada para generación y revisión automatizada de parches.
- Análisis de documentos largos: con KV en FP8 y MAXLEN=491520, el pool de KV llega a 684.195 tokens, lo que permite procesar contratos, informes o expedientes completos sin truncar.
- Automatización con tool calling: el modelo invoca funciones externas correctamente, lo que permite integrarlo en flujos de atención al cliente que consultan APIs de pedidos, clima o inventario.
- Procesamiento multimodal de capturas y documentos escaneados: la torre de visión permite extraer información de imágenes junto con texto en un mismo prompt.
- Inferencia en clúster pequeño sin NVLink: la tier 5 ofrece 151,1 tok/s con prompts mixtos en dos tarjetas sin puente NVLink, útil para despliegues de bajo presupuesto.
- Servicio con múltiples usuarios concurrentes: con NVLink y MTP=1 se obtienen 135-141 tok/s por stream con 4 streams concurrentes y 495 tok/s agregados.

## Benchmarks y rendimiento

Calidad frente al release FP8 oficial de Qwen (temperatura 0, thinking off):

| Comprobación | Este build | Qwen4-35B-A3B-FP8 |
|---|---|---|
| Chat (capital de Australia + 17 x 23) | pass | pass |
| Imagen (círculo rojo, cuadrado azul, número 43) | pass | pass |
| Tool call (`get_weather`, Tokio, celsius) | pass | pass |
| NLL media, 6 textos fijos, 885 tokens | 0,979 (PPL 2,66) | 0,987 (PPL 2,68) |
| Acuerdo top-1 con FP8 | 92,7% | n/a |

Velocidad en 2x RTX 3090, TP2, vLLM:

| Configuración | Decode 1 stream | 4 concurrentes por stream | 4 x 512 tokens total | TTFT corto / 2,3K / 9,1K |
|---|---|---|---|---|
| NCCL P2P off, MTP off | 113 tok/s | 84-86 tok/s | 330 tok/s | 0,04 / 0,59 / 2,33 s |
| NCCL P2P off, MTP=1 | 151 tok/s | 113 tok/s | n/a | 0,05 / 0,64 / 2,46 s |
| NVLink P2P, MTP off | 118 tok/s | 98-99 tok/s | 388 tok/s | 0,04 / 0,30 / 1,15 s |
| NVLink P2P, MTP=1 | 172-174 tok/s | 135-141 tok/s | 495 tok/s | 0,05 / 0,29 / 1,16 s |

Por tiers (thinking off, respuestas de 512 tokens, util 0,94 salvo tier 1 a 0,90):

| Tier | 1 stream prosa / código | 4 streams prosa / código (total) | Pool KV / contexto máximo |
|---|---|---|---|
| 1. MTP=1, KV BF16 | 163,8 / 187,1 | 499 / 572 | 386.103 / 262.144 |
| 2. DFlash2 | 152,2 / 329,4 | 418 / 855 | 343.826 / 262.144 |
| 3. MTP=1 + KV FP8 | 151,1 / 170,5 | 473 / 539 | 684.195 / 491.520 |
| 4. DFlash2 + KV FP8 | 150,7 / 322,6 | 398 / 822 | 612.976 / 491.520 |
| 5. Sin NVLink, MTP=1 | 151,1 (mixto) | n/a | igual que tier 1 |

MTP=3 midió 147 tok/s con un stream y P2P off, ligeramente por debajo de MTP=1.

## Requisitos de hardware

- VRAM: 12,0 GiB de pesos por GPU con TP2; pico de 22,4 de 24 GiB por tarjeta bajo carga con `--gpu-memory-utilization 0.94`.
- GPU recomendadas: 2x RTX 3090 (probado), cualquier par de tarjetas Ampere de 24 GB con soporte de tensor parallel en vLLM.
- Almacenamiento: 45,7 GB para el checkpoint más 20,5 GB de la tabla n-gram en NVMe para el offload de Engram.
- Cabe en GPU consumer: sí, en 2x RTX 3090; no cabe en una sola tarjeta de 24 GB.
- Opciones de despliegue: vLLM con imagen `qwen4`, tensor parallel 2, `--engram-config.disk_offload`; DFlash2 requiere un parche de dos archivos incluido como diff en el repositorio.
- Red: NVLink entre las tarjetas recomendado (mejora TTFT de 2,3K de 0,59 s a 0,30 s); sin NVLink funciona con P2P off.
- Throughput: hasta 174 tok/s por stream y 495 tok/s agregados con 4 streams en la configuración NVLink + MTP=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este build (Qwen4-35B-A3B W4A16) | 56,8B totales / 3B activos | 262.144 (491.520 con KV FP8) | INT4 expertos + FP8 n-gram + BF16 resto | Apache 2.0 | 2x RTX 3090 |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales / 3B activos | No disponible | BF16 | Apache 2.0 | GPUs de mayor VRAM |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales / 3B activos | No disponible | FP8 | Apache 2.0 | GPUs con soporte FP8 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible (drafter) | No disponible | No disponible | No disponible | Complemento de decodificación especulativa |

## Limitaciones y advertencias

- La cuantización INT4 de expertos es data-free (round-to-nearest con escala por MSE), sin calibración con datos reales; el acuerdo top-1 con FP8 es del 92,7%, lo que implica divergencias en aproximadamente 7 de cada 100 tokens.
- El modo thinking está activado por defecto en el modelo base; los benchmarks de velocidad se midieron con thinking off y respuestas de 512 tokens, por lo que el rendimiento en producción con razonamiento extendido será menor.
- La tabla n-gram requiere offload a disco: sin NVMe rápido, la latencia de lectura de filas puede degradar el throughput.
- DFlash2 depende de un parche de vLLM no oficial (diff de dos archivos) y de un drafter externo que no forma parte del checkpoint; su disponibilidad futura no está garantizada.
- El contexto máximo de 491.520 tokens solo se alcanza con KV en FP8 y MAXLEN configurado; con KV BF16 el máximo práctico es 262.144 tokens.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar los términos del release original de Qwen.
- El autor es un particular (Tech2wild), no el equipo oficial de Qwen; el soporte y las actualizaciones dependen de un tercero.
- El repositorio tiene 2.211 descargas y 13 likes, con creación y actualización el mismo día (4 de diciembre de 2026), lo que indica poca validación comunitaria acumulada.

## Enlaces

- Hugging Face: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio con scripts, lanzadores y benchmarks: https://github.com/tonyd2wild/Qwen4-35B-A3B-RTX3090
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Paper referenciado (arXiv 2408.11743): https://arxiv.org/abs/2408.11743
- Paper referenciado (arXiv 2602.06036): https://arxiv.org/abs/2602.06036
