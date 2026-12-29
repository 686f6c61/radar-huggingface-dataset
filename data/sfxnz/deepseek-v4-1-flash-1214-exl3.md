# sfxnz/DeepSeek-V4.1-Flash-1214-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3 es un pack cuantizado en formato EXL3 (3 bits efectivos, 2.780 bpw de media) del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario sfxnz en Hugging Face. Se trata de un modelo Mixture-of-Experts multimodal (image-text-to-text) con 307.617.885.394 parámetros totales en sus pesos, reencodificado específicamente para poder ejecutarse en dos nodos NVIDIA DGX Spark (GB10) con tensor-parallel 2.

La relevancia de este pack está en el ajuste de hardware: el modelo original en MXFP4/MXFP8 ocupa unos 510,3 GB y no cabe en la memoria unificada (UMA) de dos DGX Spark. Al recuantizar únicamente los expertos MoE enrutados (capas backbone 0-39, 384 expertos por capa) a EXL3 MCG con K entero por experto en {2, 3, 4}, el autor consigue que el modelo quepa manteniendo más de 2,27 millones de tokens de caché KV FP8 sin pérdida. El repositorio ocupa 411,1 GB y la licencia es MIT, lo que facilita su uso comercial y su integración en despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text; pesos reencodificados con EXL3 MCG |
| Parametros totales | 307.617.885.394 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el pack documenta presupuestos de KV de hasta 3.038.615 tokens en 8,0 GiB) |
| Tipos de cuantizacion | EXL3 MCG 3 bits (media 2,779991 bpw, K por experto en {2, 3, 4}); MXFP8, MXFP4 y BF16 en tensores no enrutados; MXFP8 opcional para lm_head |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato vLLM, EXL3) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, una arquitectura Mixture-of-Experts con 307.617.885.394 parámetros totales y capacidades multimodales (pipeline image-text-to-text). Sobre las 40 capas backbone (0-39) se distribuyen 384 expertos enrutados por capa. Este pack concreto no entrena el modelo: reencoda exclusivamente los expertos MoE enrutados a formato EXL3 MCG (`cb=1`) en trellis, asignando a cada experto un entero `K` en {2, 3, 4} tanto para las matrices gate-up (`K_gu`) como para la matriz down (`K_d`). El resultado es una media de 2,779991 bpw (routed_bpw = 2,780), codificado con ExLlamaV3 v1.7.4 (`scaled_hessian=True`, `sigma_reg=0.010`).

La cuantización se realizó con Hessianos de activación on-manifold en dos etapas: la etapa 2 (capas 20-39) se capturó atravesando las capas 0-19 ya cuantizadas en la etapa 1, sobre 534.456 tokens de calibración. El `head.weight` (lm_head) en BF16 original se conserva en disco y por defecto se sirve como MXFP8 cuantizado en línea (`DSV41_LMHEAD_MXFP8=1`) o en BF16 sin pérdida (`DSV41_LMHEAD_MXFP8=0`). Los expertos drafter DSpark/MTP y el resto de tensores no enrutados conservan sus dtypes originales MXFP8/MXFP4/BF16, y las tablas Engram permanecen en NVMe durante el servicio.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Razonamiento y matematicas: el model-index reporta 97 % en GSM8K y 94,74 % en MMLU (panel 4x57).
- Tool calling / function calling con argumentos exactos: verificacion de 24/24 Tools Exact Args en pruebas del autor.
- Recuperacion en contexto largo (needle retrieval): 9/9 en la verificacion declarada y 4/4 en needle concurrente a 65K segun las mediciones del pack.
- Capacidades multimodales image-text-to-text: el pack incluye verificacion de vision (PASS) en el arranque en caliente.
- Modo de razonamiento (Thinking On) documentado en las mediciones de serving.
- El pack esta pensado para servir con vLLM y permite almacenar las tablas Engram en NVMe mientras el resto del modelo permanece en memoria.
- Idiomas concretos: no disponible (no se listan en los metadatos).

## Casos de uso

- Razonamiento matematico y analisis cuantitativo en entornos con privacidad de datos: el modelo obtiene 97 % en GSM8K y se puede desplegar en dos DGX Spark locales sin salida a Internet, adecuado para equipos que no pueden enviar datos a APIs externas.
- Asistentes conversacionales multi-turno de contexto largo: el pack soporta presupuestos de KV de hasta 3.038.615 tokens en 8,0 GiB, lo que permite mantener conversaciones o documentos de muy largo alcance sin reanudar la sesion.
- Automatizacion con tool calling en pipelines internos: la verificacion de 24/24 Tool Exact Args sugiere que las llamadas a funciones emiten argumentos precisos, integrables en flujos de trabajo automatizados.
- Recuperacion sobre corpus extensos: con needle retrieval 9/9 y 4/4 a 65K concurrente, el modelo puede actuar como motor de Q&A sobre documentacion tecnica o legal larga.
- Analisis multimodal de imagenes y texto: al ser image-text-to-text y verificar vision en el arranque, sirve para tareas como extraccion de datos de capturas, diagramas o documentos escaneados.
- Evaluacion de cuantizacion y serving en hardware Blackwell: la ficha documenta KL de 0,018067 nats/token frente al modelo nativo, lo que convierte al pack en una referencia para equipos que quieran auditar el impacto de EXL3 en produccion.
- Despliegue local de un modelo de 307.000 millones de parametros: constituye una de las pocas vias documentadas para servir un modelo de esta escala en dos nodos DGX Spark con mas de 2,27 millones de tokens de KV.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el model-index de la model card (no verificados de forma independiente):

| Dataset / Tarea | Metrica | Valor |
|---|---|---|
| GSM8K | Accuracy | 97 % |
| MMLU (panel 4x57) | Accuracy | 94,74 % |
| Tool Calling (custom) | Tools Exact Args | 24/24 |
| Long-Context (custom) | Needle Retrieval | 9/9 |
| Verificacion de calidad | Teacher-Forced NLL | 0,147926 |

Mediciones de serving del pack en 2x DGX Spark (Round 48 default sobre la imagen `e23-1214`, reloj 2.177-2.200 MHz, swap=0):

| Metrica | Round 48 default | Baseline stock e23-1214 |
|---|---|---|
| Decode C1 (T=0,8, Thinking On) | 39,6 tok/s (TTFT 317,8 ms) | pendiente de la medicion Non-Greedy Prose |
| Decode C2 / C3 / C4 agregado | 59,6 / 69,7 / 73,1 tok/s (30,4 / 24,4 / 20,1 tok/s por stream) | pendiente de la medicion Non-Greedy Prose |
| Cold Prefill (4K / 16K / 64K / 128K) | 2.951,2 / 4.398,4 / 4.999,5 / 4.960,8 tok/s | 2.711,1 / 3.721,0 / 4.272,8 tok/s / N/A |
| Short-Prompt TTFT (:8000 gateway) | 172,5 ms mediana | 138-170 ms |
| Packed KV Pool (4x500K) | 3,50-3,75 GiB (swap=0) | 6,0 GiB (2,28M tokens) |
| Cold Startup (incluye vision) | 50,70-54,82 s | 100,1 s |
| KV por defecto verificado | 8,0 GiB, 3.038.615 tokens (6,08x @ 500K) | — |

Impacto de la cuantizacion (KL frente a nativo DeepSeek-V4.1-Flash-1214, n=102.503): 0,018067 nats/token, dnll=+0,003078, top-1=0,9598.

## Requisitos de hardware

- VRAM / memoria unificada: el despliegue de referencia utiliza dos nodos NVIDIA DGX Spark (GB10) con tensor-parallel 2; repositorio de 411,1 GB, con aproximadamente 450 GB de disco libre por nodo. Los shards Engram ocupan unos 95 GiB cada uno.
- GPU recomendadas: dos DGX Spark (GB10) enlazados por cable directo ConnectX RoCE, con `HEAD_IP`, `WORKER_HOST`, `IFACE` y `HCA` configurados. No se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabeza en consumer GPU: no disponible; el pack esta pensado para UMA de DGX Spark, no para GPUs consumer.
- Opciones de despliegue: vLLM con la imagen de receta `dsv41-flash-exl3-sm121:e23-1214`, tensor-parallel 2, gateway de API DeepSeek en `http://<head>:8000/v1`. Los wheels estandar de vLLM y ExLlamaV3 no cargan packs EXL3 con K mixto por experto.
- Requisitos de sistema: Docker y el CLI `hf` en ambos nodos, SSH sin contraseña del head al worker, `HF_XET_HIGH_PERFORMANCE=1` habilitado (no definir `HF_HUB_DISABLE_XET`).
- Throughput y latencia medidos: decode C1 de 39,6 tok/s, TTFT de 317,8 ms, cold prefill de 2.951,2 tok/s a 4K y 4.960,8 tok/s a 128K, arranque en frio de 50,70-54,82 s.
- Memoria de cache KV: 8,0 GiB verificados para 3.038.615 tokens; con 6,0 GiB la prueba Round 48 mantuvo un pool de 4x500K.

## Comparativa con modelos similares

| Modelo | Parametros totales | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (nativo) | 307,6B | MXFP4 / MXFP8 / BF16 (~510,3 GB) | no disponible | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-EXL3 (este pack) | 307,6B | EXL3 2,780 bpw + no enrutados en MXFP8/MXFP4/BF16 (411,1 GB) | no disponible (hasta 3.038.615 tokens de KV) | MIT | Hugging Face (sfxnz) |

No se dispone en la informacion proporcionada de modelos alternativos con los que comparar parametros, contexto o rendimiento, por lo que la comparativa se limita al pack frente a su modelo base nativo.

## Limitaciones y advertencias

- La cuantizacion EXL3 a 2,780 bpw introduce divergencia frente al modelo nativo: KL de 0,018067 nats/token y top-1 de 0,9598 segun las mediciones del autor. Aunque el autor la describe como de baja perdida, no es exacta.
- El pack requiere una imagen de vLLM modificada (`dsv41-flash-exl3-sm121:e23-1214`); los wheels estandar de vLLM y ExLlamaV3 no cargan este formato, lo que limita la portabilidad.
- Hardware muy especifico: solo se documenta ejecucion en 2x NVIDIA DGX Spark con tensores paralelos 2 via ConnectX RoCE; no hay instrucciones para otros entornos.
- Las tablas Engram permanecen en NVMe durante el servicio, lo que puede penalizar la latencia en consultas que las requieran y exige almacenamiento de disco rapido.
- Licencia MIT del pack, pero el modelo base (deepseek-ai/DeepSeek-V4.1-Flash-1214) tiene condiciones propias no detalladas en la informacion proporcionada; conviene revisar la licencia del modelo base antes de uso comercial.
- No se listan idiomas soportados, lo que impide verificar el rendimiento en castellano u otros idiomas no ingleses.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos; al igual que otros modelos de lenguage de gran escala, puede generar contenido incorrecto.
- Los benchmarks del model-index no estan verificados (`verified: false`); las mediciones de serving provienen de la propia receta del autor.
- La disponibilidad de descargas del pack es muy baja (360 descargas, 3 likes), lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fit Explorer: https://huggingface.co/spaces/sfxnz/dgx-spark-fit-explorer
- Recetas (Spark Recipes): https://github.com/sfxnz/spark-recipes
- Sparkline: https://github.com/sfxnz/sparkline
- Receta de despliegue 2x DGX Spark: https://github.com/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3-2.78bpw-vLLM-2x-DGX-Spark
- Perfil X del autor: https://x.com/sfxnz
- Comando de descarga: `hf download sfxnz/DeepSeek-V4.1-Flash-1214-EXL3 --revision 72eafca558ce82ae241ee81e9937a64e843ce26c`
