# zsample1/Hy4.1-flash-NVFP4-Hyperflare-GB10

## Resumen
`Hy4.1-flash-NVFP4-Hyperflare-GB10` es una receta de despliegue e inferencia (no un modelo entrenado desde cero) publicada por `zsample1` para ejecutar el checkpoint NVFP4 de Tencent `Hy4.1-flash` sobre NVIDIA DGX Spark (GB10, `sm_121`) con el runtime NVIDIA Hyperflare `flare v0.7.11`. El paquete aporta un parche de 22 modulos (`hy41_recipe.patch`, 25 archivos) que implementa la arquitectura del modelo en `hyperflare-recipes` sin modificar el motor Rust, junto con un sidecar de steering de rechazo (`hy41-refusal-steering.safetensors`, 678 KB) aplicable por peticion y decodificacion especulativa DFly2.1 integrada.

El modelo base es un transformer hibrido de 42 capas con 12 capas DSA (attention con sinks aprendibles) y 30 capas SWA, 4 flujos FP32 iHC, un modulo LatentMoE en NVFP4 de 512 expertos con `top_k=16` y una tabla Engram BF16 de 4 capas (118 GiB). La receta permite servirlo en 1 o 2 DGX Spark, con Engram en disco o cacheada en RAM, y mediciones verificadas de hasta 44,34 tok/s en decodificacion C=1 (TP=2) y 84,71 tok/s agregados con concurrencia 4.

Su relevancia es practica: documenta un procedimiento reproducible de exportacion, servido y benchmark en hardware Blackwell GB10 con cuantizacion NVFP4 y validacion numerica frente a referencia FP32 (15/15 pruebas de paridad). El repositorio Hugging Face ocupa 0.0 GB porque no distribuye los pesos: solo parche, sidecar, benchmarks y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 42 capas (12 DSA con sinks aprendibles + 30 SWA), 4 flujos FP32 iHC, LatentMoE NVFP4 de 512 expertos (`top_k=16`), 4 capas Engram BF16 (118 GiB) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 512 expertos y `top_k=16`) |
| Longitud de contexto | hasta 1M tokens (capacidad de KV cache medida: 3.714.560 tokens en TP=1 y 1.815.808 tokens en TP=2) |
| Tipos de cuantizacion | NVFP4 (checkpoint base); pesos no incluidos en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE), licencia `other` en metadatos |
| Formato de pesos | No se distribuyen pesos; sidecar en safetensors (`flare-runtime-steering-v2`); core exportado mediante `ignition export` |

## Arquitectura y entrenamiento
La arquitectura del modelo base, segun la receta, es un transformer hibrido de 42 capas: 12 capas DSA (attention con sinks aprendibles) y 30 capas SWA (sliding window attention), con 4 flujos FP32 iHC. El bloque de mezcla de expertos es un LatentMoE cuantizado en NVFP4 con 512 expertos y `top_k=16`. Ademas incorpora un modulo Engram BF16 de 4 capas y 118 GiB, que actua como tabla de embeddings consultable desde disco o cacheada en RAM.

La inferencia usa decodificacion especulativa DFly2.1 con `block_size=8` y hasta 7 tokens de borrador, sin paginas KV adicionales; las tasas de aceptacion medidas por profundidad (1 a 7) son 69,5 / 58,1 / 44,0 / 35,1 / 26,8 / 20,4 / 17,5 %, con 3,87 tokens por ronda en TP=2. Se anade un sidecar de steering de rechazo de rango 2 basado en SVD en 28 capas (10..37), controlable por peticion con `core_parameters.steering_scale` en [0.0, 1.0], donde 0.0 es bit-identico a los pesos originales.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO del modelo base. La paridad numerica frente a referencia FP32 se valido en SM121 con 15/15 pruebas: coseno 0,999729/0,999767 en DSA, 0,999734/0,999720 en SWA y 0,999992 en NVFP4 LatentMoE.

## Capacidades
- Generacion de texto autoregresiva con ventana de contexto de hasta 1M tokens (sujeta a la capacidad de KV cache del despliegue).
- Razonamiento multi-paso y matematicas: en las pruebas del autor se reportan 54,2 tok/s en tareas de matematicas y 55,3 tok/s en razonamiento (TP=2).
- Generacion de codigo: 35,69 tok/s en decodificacion C=1 con DFly2.1 en TP=1.
- Decodificacion especulativa integrada (DFly2.1, `block_size=8`, hasta 7 tokens de borrador).
- Control de comportamiento por peticion mediante steering de rechazo (`steering_scale` de 0.0 a 1.0), sin recargar el servidor.
- Servicio de API compatible con `/v1/chat/completions` en el runtime `flare`.
- Ejecucion en paralelo tensor (TP=2) con rendimiento sobre RoCEv2 y cache de Engram en RAM.
- Soporte de tool calling / function calling: no disponible en la documentacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Idiomas: no disponibles.

## Casos de uso
- Servicio de chat de baja concurrencia en un unico DGX Spark: con TP=1 y DFly2.1 el modelo ofrece 27,59 tok/s medios en C=1 y 293-297 ms de TTFT, suficiente para asistentes interactivos internos sin agrupacion de GPU.
- Despliegue de dos nodos para mayor rendimiento: con TP=2 y Engram cacheada en RAM se alcanzan 44,34 tok/s en C=1, 54,59 tok/s en decodificacion media con prefijo y 84,71 tok/s agregados en C=4, adecuado para cargas de produccion moderada sobre dos nodos GB10.
- Procesamiento de documentos largos: la capacidad de KV cache (hasta 1,8-3,7 millones de tokens) permite tareas de resumen, extraccion y analisis sobre contextos extensos con reutilizacion de prefijo (98,2 % de reutilizacion medida en la variante TP=1).
- Asistentes de programacion locales: el modelo genera codigo a 35,69 tok/s en TP=1 y puede servirse por API compatible con OpenAI, integrandose en editores o pipelines internos.
- Investigacion en cuantizacion y paridad numerica: la receta incluye pruebas de paridad SM121 frente a FP32 y scripts de benchmark, utiles para validar NVFP4 y attention hibrida DSA/SWA.
- Control de seguridad en inferencia: el sidecar de steering de rechazo permite ajustar por peticion cuantas capas de steering se aplican, util para moderacion sin reentrenar ni recargar pesos.
- Benchmarking y replicabilidad en DGX Spark: el parche y los JSON de resultados permiten reproducir las mediciones del autor en configuraciones GB10 de 1 y 2 nodos.
- Pruebas de sistemas de memoria externa (Engram): permite comparar almacenamiento en disco frente a cache en RAM, con latencias de recogida de 292,1 us frente a 7.627 us en el modo NVMe.

## Benchmarks y rendimiento

Configuracion: `bench_head_to_head.py --max-tokens 256 --prefix-tokens 2048 --concurrency 4 --warmup 1 --temperature 0.0 --seed 1234`, DGX Spark GB10 SM121, `flare v0.7.11`, 10/10 ejecuciones correctas y 0 errores.

| Metrica | TP=1 sin drafter | TP=1 DFly2.1 + steering | TP=2 DFly2.1 + Engram en RAM |
|---|---:|---:|---:|
| GPU residente / Engram | 81,5 GiB / disco (118 GiB) | 84,0 GiB / disco (118 GiB) | 43,14 GiB por rango / 52 GB en RAM |
| Arranque en frio hasta listo | 22,5 s | 24,7 s | 52,3 s |
| Capacidad de KV cache | 3.714.560 tokens | 3.337.472 tokens | 1.815.808 tokens (14,1 GiB por rango, C=8) |
| Decodificacion media C=1 | 16,79 tok/s | 27,59 tok/s (codigo 35,69; caliente 41,15) | 44,34 tok/s (matematicas 54,2; razonamiento 55,3; pico 72,47) |
| TTFT media C=1 | 293,5 ms | 297,1 ms | 187,1 ms |
| TTFT prefijo frio / caliente | 3.090,7 / 292,0 ms | 3.071,5 / 295,9 ms | 2.222,4 / 188,7 ms |
| Agregado C=4 | 36,60 tok/s | 50,57 tok/s | 84,71 tok/s (GPU 91,5-94,9 tok/s) |
| Latencia media de Engram | 678 us | 7.627 us | 292,1 us (13,5 us en tablas en RAM) |
| Aceptacion DFly2.1 (profundidades 1-7) | no aplica | 69,0 / 50,8 / 37,6 / 30,7 / 25,3 / 19,6 / 17,1 % | 69,5 / 58,1 / 44,0 / 35,1 / 26,8 / 20,4 / 17,5 % |

Paridad numerica SM121 frente a referencia FP32 (15/15 PASS): coseno 0,999729 (DSA prefill) y 0,999767 (DSA decode); 0,999734 (SWA prefill) y 0,999720 (SWA decode); 0,999992 (LatentMoE NVFP4 con 512 expertos y `top_k=16`).

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware
- GPU exigida: NVIDIA DGX Spark con GB10 (`sm_121`), en configuracion de 1 o 2 nodos conectados por RoCEv2. No hay datos para otra familia de GPU.
- Memoria en TP=1 sin drafter: 81,5 GiB de GPU residente mas 118 GiB de Engram en disco.
- Memoria en TP=1 con DFly2.1 y steering: 84,0 GiB de GPU residente mas 118 GiB de Engram en disco.
- Memoria en TP=2: 43,14 GiB por rango, 52 GB de RAM para cache de Engram (3 de 4 tablas, 44,3 GiB en RAM y 7,9 GiB de cache caliente).
- No cabe en GPU de consumo: el requisito minimo observado (81,5 GiB de GPU residente en TP=1) supera la VRAM de cualquier tarjeta consumer conocida; no se documenta ninguna configuracion alternativa.
- Despliegue: runtime NVIDIA Hyperflare `flare v0.7.11` (`NVIDIA/hyperflare-inference`), con exportacion previa mediante `ignition export`; no se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Opciones de despliegue relevantes: `--steering-sidecar` para steering por peticion, `--mtp-draft-tokens 7` para DFly2.1, `--embedding-table-storage disk` y `--embedding-table-cache-size 52G` para Engram en RAM.
- Arranque en frio: 22,5 s (TP=1 sin drafter), 24,7 s (TP=1 con DFly2.1) y 52,3 s (TP=2 con Engram en RAM).
- Rendimiento: hasta 44,34 tok/s C=1 y 84,71 tok/s agregados en C=4 con TP=2; exportacion estimada en 15-20 minutos por nodo GB10 con `--autotune-effort off`.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Hy4.1-flash-NVFP4-Hyperflare-GB10` (esta receta) | Receta de despliegue sobre `tencent/Hy4.1-flash` | NVFP4 | hasta 1M tokens | 44,34 tok/s C=1 y 84,71 tok/s C=4 en TP=2 (GB10) | MITNC-1.0 | Repo Hugging Face con parche y sidecar; pesos exportados localmente |
| `tencent/Hy4.1-flash` | Modelo base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `RadixArk/Hy4.1-flash-NVFP4` | Checkpoint cuantizado en NVFP4 | NVFP4 | no disponible | no disponible | no disponible | Hugging Face |
| `NVIDIA/hyperflare-inference` (`flare v0.7.11`) | Runtime de inferencia | no aplica | no aplica | Motor usado en los benchmarks citados | no disponible | GitHub |

No se dispone de datos de benchmarks comparativos frente a otros modelos fuera de los tres elementos de la misma familia arriba indicados.

## Limitaciones y advertencias
- El repositorio no contiene pesos: hay que exportar localmente desde `RadixArk/Hy4.1-flash-NVFP4` con `ignition export`, lo que requiere el entorno Hyperflare.
- Hardware restringido: la receta esta verificada unicamente en NVIDIA DGX Spark GB10 (`sm_121`); no hay validacion en otras GPU.
- Consumo de memoria elevado: 81,5-84,0 GiB de GPU en TP=1 y 118 GiB de Engram, lo que impide su ejecucion en GPU de consumo.
- El modulo Engram introduce dependencia de almacenamiento: el acceso desde disco NVMe medido es de 7.627 us de media frente a 292,1 us con cache en RAM, con impacto directo en la latencia.
- La latencia de arranque en TP=2 con Engram en RAM (52,3 s) es mas del doble que en TP=1.
- Licencia MITNC-1.0: prohibe explicitamente el uso con Claude; debe revisarse `LICENSE` antes de integrarlo en produccion o en pipelines con herramientas de terceros.
- Riesgo de alucinacion no evaluado en la documentacion disponible; tampoco hay datos sobre sesgos.
- Idiomas soportados no disponibles: no puede asumirse cobertura multilingue sin verificacion.
- El sidecar de steering de rechazo altera el comportamiento del modelo por peticion; con `steering_scale` mayor que 0.0 no es bit-identico a los pesos base en las capas 10..37.
- Soporte de tool calling, agentes y contexto multimodal no documentado.
- Datos ausentes que obligan a validacion propia: parametros totales y activos, corpus de entrenamiento, resultados de benchmarks academicos y latencia bajo otras concurrencias.
- Las cifras de rendimiento proceden del autor y de un unico conjunto de pruebas (`10/10` OK) con temperatura 0.0 y semilla fija; no hay replicacion independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zsample1/Hy4.1-flash-NVFP4-Hyperflare-GB10
- Repositorio GitHub de la receta: https://github.com/ZackSample/hyperflare-dgx-spark/tree/main/hy41-nvfp4-dfly21
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Checkpoint NVFP4: https://huggingface.co/RadixArk/Hy4.1-flash-NVFP4
- Runtime de inferencia Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Licencia: https://huggingface.co/zsample1/Hy4.1-flash-NVFP4-Hyperflare-GB10/blob/main/LICENSE
