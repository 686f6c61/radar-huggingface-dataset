# nxtlvltech/B-Line-Mini-Inkling-2-Mini

## Resumen
B-Line-Mini-Inkling-2-Mini es un empaquetado de cuantizaciones y complementos de terceros, publicado por `nxtlvltech`, sobre el modelo base `thinkingmachines/Inkling-2-Mini` (derivado a su vez de `deepseek-ai/DeepSeek-V4.1-Flash-1214`). No es un modelo entrenado desde cero: es un conjunto de pesos cuantizados en formatos NVFP4, MXFP8, Q8, IQ3_S e IQ2_S, acompañado de adaptadores LoRA y módulos auxiliares, orientado a ejecutar el modelo con el motor B-Line sobre GPUs Intel Arc (Pro B70/B60/B50, B580 y B390) mediante SYCL.

El modelo mantiene una arquitectura de transformer con bucle de repetición (looped transformer): 26,4 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, 24 capas físicas que se visitan 48 veces. Cada subcarpeta del repositorio corresponde a un presupuesto de VRAM distinto (16,20 GiB para B70/B60, 11,78 GiB para B50, entre 9,19 y 9,84 GiB para B580) e incluye el tronco denso Q8_0 de 1,602 GiB, controladores recurrentes en BF16/F32 y los expertos MoE en sus formatos originales o cuantizados.

Su relevancia es acotada pero precisa: permite ejecutar un modelo MoE de 26,4B en GPUs Intel Arc de consumo con decodificación especulativa (drafters DBlaze/SelfSpec), cuantización de KV cache (KVQSA, DFlare) y ventanas de hasta 256K en 16 GB. La licencia es Apache-2.0 y el idioma soportado declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (MoE con 24 capas fisicas visitadas 48 veces) |
| Parametros totales | 26,4B |
| Parametros activos | ~3B |
| Longitud de contexto | Hasta 256K (segun tier: 32K, 64K, 128K o 256K con KV cache cuantizada) |
| Tipos de cuantizacion | NVFP4, MXFP8, Q8_0, IQ3_S, IQ2_S (mix IQ3_S/IQ2_S), KV int4/int8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 38,9 GB en total) |

## Arquitectura y entrenamiento
El modelo base es un transformer recurrente/de bucle: 24 capas fisicas que se recorren 48 veces (dos visitas por capa), con bloques MoE cuyos expertos enrutados se conservan bit-exactos en el tier NVFP4/MXFP8 (`L00..19 NVFP4` + `L20..23 MXFP8`). El tronco denso se protege frente a valores atipicos mediante un `Q8_0` de 1,602 GiB (SQNR minimo 43,00 dB, promedio 44,96 dB) y los controladores recurrentes del bucle se mantienen en BF16/F32 sin cuantizar.

El empaquetado no aporta detalles sobre el preentrenamiento original (tokens, composicion del dataset, RLHF/DPO): esa informacion no disponible en los datos proporcionados. Si documenta las innovaciones del empaquetado: decodificacion especulativa con drafters DBlaze-FT V4 (606 MiB) y LoRA SelfSpec de 62 MB (1 loop), cuantizacion de KV con KVQSA (45 MiB, hasta 256K) y DFlare, un graft `Engram-L18-Coda-V3` (54 MiB) en la capa 18, y la opcion de compartir `Model::lm_head` con `mtp/dflare.safetensors` (0,59 GiB) para ahorrar 463 MiB de VRAM.

## Capacidades
- Generacion de texto conversacional en ingles con el runtime B-Line v1.5.0+.
- Decodificacion especulativa mediante drafter DBlaze-FT V4 [texto ambiguo, eliminar] y SelfSpec LoRA.
- Contexto largo hasta 256K en el tier de 16 GB (B50, IQ3_S) con KVQSA y DFlare-i4.
- Cuantizacion de KV cache configurable (int8/int4) para ajustar el presupuesto de VRAM.
- Ejecucion sobre GPUs Intel Arc via SYCL (B70, B60, B50, B580, B390 Panther Lake).
- No se documentan tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta soporte multilingue mas alla del ingles.
- No se documenta un modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso
- Inferencia local en estacion de trabajo con Intel Arc Pro B70/B60: el tier NVFP4/MXFP8/Q8 (16,20 GiB, KL 0,0003) permite servir el modelo a ~77-81 tok/s en temperatura 1,0 y ~89,6 tok/s en greedy, con 32K de contexto en int8.
- Despliegue en Arc Pro B50 de 16 GB: el tier IQ3_S (11,78 GiB, KL 0,078) con DFlare-i4 cabe en 14,87 GiB y sostiene 256K de contexto a ~50 tok/s, adecuado para resumen de documentos largos y procesamiento de codigo extenso.
- Servicio en Arc B580 de 12 GB con modo rapido: el tier IQ2_S-Mix (9,84 GiB) alcanza ~63,85 tok/s con 32K/64K, util para asistentes interactivos de baja latencia en equipos de consumo.
- Procesamiento de contexto largo en 12 GB: el tier IQ2_S-128K (9,19 GiB) habilita 128K en 11,22 GiB de VRAM, apropiado para analisis de contratos o registros extensos en una unica pasada.
- Servicio por lotes / concurrencia moderada: con concurrencia C=8 los tiers sincronizan en ~128-145 tok/s efectivos, suficiente para chat multiusuario en una sola GPU Arc.
- Evaluacion e investigacion de tecnicas de cuantizacion extrema (IQ2_S, NVFP4, KV int4): el repositorio publica metricas KL por tier, lo que permite reproducir el compromiso calidad/VRAM con un gate de publicacion KL < 0,25.
- Prototipado de decodificacion especulativa: los complementos DBlaze y SelfSpec estan aislados en subcarpetas propias, facilitando medir su efecto sobre throughput sin cambiar los pesos base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento son metricas de cuantizacion y velocidad del runtime:

| Tier | Tamano texto | KL top-5 (int8/int4) | VRAM + contexto | Velocidad (1x Arc B70) |
|---|---:|---:|---|---|
| B70-B60-NVFP4-MXFP8-Q8 | 16,20 GiB | 0,0003 / 0,0025 | 18,03 GiB (32K int8) | 77,5-81,0 tok/s T=1,0; 89,6 greedy; 2.206 tok/s a 4K; C=8 142-145 |
| B50-16GB-IQ3_S | 11,78 GiB | 0,078 / 0,103 | 14,87 GiB (256K int4) | 50,1 tok/s T=1,0; 54,2 greedy; 43,5 plano; 1.191 tok/s a 4K; C=8 129,5 |
| B580-12GB-IQ2_S-Mix | 9,84 GiB | 0,115 / 0,135 | 11,18 GiB (32K) / 11,34 GiB (64K) | 63,85 tok/s T=1,0 (32K); 58,06 greedy (64K); 1.197 tok/s a 4K; C=8 128,8 |
| B580-12GB-IQ2_S-128K | 9,19 GiB | 0,128 / 0,157 | 11,22 GiB (128K int4) | 51,2 tok/s T=1,0; 56,5 greedy; 47,1 plano; 1.200 tok/s a 4K; C=8 128,6 |

Ademas, todos los tiers superan 5/5 en una rubrica greedy determinista con `--kv int4` y el gate de publicacion exige KL < 0,25.

## Requisitos de hardware
- VRAM en el repositorio: desde 11,18 GiB (tier IQ2_S-Mix con 32K) hasta 18,03 GiB (tier NVFP4/MXFP8/Q8 con 32K).
- GPU recomendadas: Intel Arc Pro B70 (32 GB) y Pro B60 (24 GB) para el tier de mayor calidad; Pro B50 (16 GB) para IQ3_S con 256K; Arc B580 (12 GB) para IQ2_S-Mix o IQ2_S-128K; Intel Panther Lake Arc B390.
- Cabe en GPU de consumo: si, en Arc B580 de 12 GB con los tiers IQ2_S (11,18-11,34 GiB de VRAM residente).
- El aviso declara compatibilidad solo con motores B-Line (v1.5.0+ / v1.5.1+) sobre SYCL; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: las velocidades publicadas son de generacion (tok/s) a 4K y a contexto completo por tier; no consta por separado el time-to-first-token.
- Soluciones intermedias: KV cache int4/int8, `DFlare` (i4/i8), y reduccion de 463 MiB compartiendo `lm_head` con el drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| B-Line-Mini-Inkling-2-Mini | 26,4B totales / ~3B activos | Hasta 256K (segun tier) | Apache-2.0 | HF (nxtlvltech) | Empaquetado Intel Arc; solo B-Line/SYCL |
| Inkling-2-Mini | 26,4B / ~3B (segun README) | No disponible | No disponible | HF (thinkingmachines) | Modelo base sin cuantizar |
| DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | HF (deepseek-ai) | Ancestro del Inkling-2-Mini; no disponible el detalle |

No hay datos publicados que permitan comparar rendimiento numerico con otros modelos.

## Limitaciones y advertencias
- El modelo solo declara ingles; no se documenta soporte multilingue.
- El empaquetado impone un motor concreto (B-Line) y un backend concreto (SYCL sobre Intel Arc): no hay rutas de despliegue en HIP/CUDA/ROCm, vLLM o llama.cpp documentadas.
- Las cuantizaciones IQ2_S e IQ2_S-Mix operan con KL top-5 de 0,115-0,157, lo que implica degradacion medible respecto a BF16.
- El repositorio se actualizo el 23 de diciembre de 2026 y llevaba 94 descargas y 0 likes: no hay validacion comunitaria ni historial de versiones.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay benchmarks de calidad.
- El tier de 256K solo es alcanzable en 16 GB con KV int4 y DFlare-i4, lo que introduce un error adicional de KV.
- Licencia Apache-2.0: permite uso comercial, pero los avisos de terceros sobre el modelo base y los LoRA drafter no estan documentados en el extracto disponible.
- El README esta dedicado a descargas y metricas de VRAM; no contiene datasheet del modelo base ni promesa de rendimiento fuera de las mediciones publicadas.

## Enlaces
- Pagina de Hugging Face: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini
- Arbol de archivos: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini/tree/main
- Tier B70-B60-NVFP4-MXFP8-Q8: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini/tree/main/B70-B60-NVFP4-MXFP8-Q8
- Tier B50-16GB-IQ3_S: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini/tree/main/B50-16GB-IQ3_S
- Tier B580-12GB-IQ2_S-Mix: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini/tree/main/B580-12GB-IQ2_S-Mix
- Tier B580-12GB-IQ2_S-128K: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini/tree/main/B580-12GB-IQ2_S-128K
- Complemento DBlaze-FT V4: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini/tree/main/DBlaze-FT-V4
- Complemento KVQSA-Global: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini/tree/main/KVQSA-Global
- Complemento SelfSpec-1Loop-LoRA: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini/tree/main/SelfSpec-1Loop-LoRA
- Complemento Engram-L18-Coda-V3: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini/tree/main/Engram-L18-Coda-V3
- Motor B-Line: https://github.com/nxtlvlyt/b-line
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo ancestro: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
