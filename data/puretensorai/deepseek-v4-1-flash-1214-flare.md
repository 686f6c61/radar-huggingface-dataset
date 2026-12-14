# PureTensorAI/DeepSeek-V4.1-Flash-1214-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-FLARE es un núcleo de ejecución precompilado y firmado digitalmente por PureTensorAI para el modelo base DeepSeek-V4.1-Flash-1214 de DeepSeek, empaquetado con el runtime NVIDIA Hyperflare ("Flare"). No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue optimizado para 4 GPUs NVIDIA Blackwell gb202 (sm_120), como las RTX PRO 6000 Blackwell Max-Q de 96 GB, conectadas por PCIe 5.0 sin NVLink.

El artefacto incluye kernels SM120 autotuneados (2.281), grafos CUDA capturados (144 por rango, 576 en total) y una receta de servicio completa con decodificación especulativa MTP (7 tokens draft, presupuesto adaptativo de verificación de 256). El modelo base es un MoE con ventana de contexto de 1.048.576 tokens (1M), cuantización mixta MXFP4/NVFP4/FP8/BF16, soporte de visión y una huella estática de 76,08 GiB por GPU (304,3 GiB en total).

Su relevancia radica en que demuestra cómo servir un modelo MoE de contexto 1M en hardware consumer/workstation Blackwell sin NVLink, con throughput sostenido de ~614-621 tok/s en decodificación single-stream y hasta 4.666 tok/s en concurrencia de 64 agentes. El repositorio está en proceso de subida (483 GiB, 197 archivos en la rama `gb202`) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con atención MLA; runtime NVIDIA Hyperflare |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (compresión de escalas de expertos 1-bit CSF inline), NVFP4 (cabeza draft), FP8 (cabeza Markov), BF16 (cómputo MLA) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Payload propietario Hyperflare/Flare (197 archivos, 483 GiB, rama `gb202`); no es safetensors ni GGUF estándar |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Rama / revisión | `gb202` (sm_120, TP=4) |
| Concurrencia máxima | 64 peticiones simultáneas |
| Tamaño de chunk de prefill | 16.384 tokens (packed, row-sharded) |
| Especulación MTP | 7 tokens draft (anchos 1..8), presupuesto adaptativo de verificación 256, 80 grafos especulativos |
| Soporte de visión | Activado (`--image-concurrency 4`) |
| Grafos CUDA capturados | 144 por rango (576 total), 2.281 kernels SM120 autotuneados |
| Huella estática GPU | 76,08 GiB/GPU (304,3 GiB en 4 GPUs) |
| Tablas de embedding Engram | 188,8 GiB (RAM o NVMe) |
| Capacidad de KV cache en VRAM | 5,24M tokens (reserva `-13G`) / 18,52M tokens (reserva `-2G`) |
| Tiempo de arranque en frío | 25,1 s (`flare v0.7.4`, Engram en disco) / 27,8 s (`flare main`, Engram en RAM + caché de prefijo 64G) |
| Compatibilidad de runtime | Verificado en `flare v0.7.4` y `flare main` (`2b4676d`) |
| Namespace del publicador | PureTensorAI |
| Ed25519 SHA-256 del publicador | `8df015fa69db57a53f193dcdd230af31580979b412b4960ebe7c07e11ac76a59` |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un Mixture of Experts con atención MLA (Multi-head Latent Attention), según se deduce de la referencia "BF16 MLA compute" en la model card. La cuantización es mixta y específica por componente: los expertos usan MXFP4 con compresión de escalas CSF de 1 bit inline, la cabeza draft usa NVFP4, la cabeza Markov usa FP8 y el cómputo de atención MLA se mantiene en BF16. El artefacto FLARE no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), ya que es un empaquetado de inferencia, no un checkpoint de entrenamiento.

La innovación técnica del paquete FLARE reside en la optimización del runtime: compilación AOT con Ignition (hyperflare-recipes), 2.281 kernels SM120 autotuneados, 144 grafos CUDA capturados por rango y decodificación especulativa MTP con 7 tokens draft y presupuesto adaptativo de verificación de 256. El prefill se hace en chunks de 16.384 tokens con row-sharding, y las tablas de embedding Engram (188,8 GiB) pueden residir en RAM o NVMe, lo que permite mantener 5,24M o 18,52M tokens en la KV cache de VRAM según la reserva configurada. El runtime está firmado con Ed25519 bajo la clave de PureTensorAI.

## Capacidades

- Generación de texto con ventana de contexto de 1.048.576 tokens.
- Razonamiento y modo "thinking" (la model card menciona benchmarks con thinking off; el modelo base soporta etiquetas think).
- Generación de código: los benchmarks incluyen tareas de coding en vivo (`code-v1`, tarea de coding de 48K tokens, `fraser-webhook`).
- Soporte de visión activado (`--image-concurrency 4`).
- Concurrencia de hasta 64 peticiones simultáneas con throughput agregado de hasta 4.666 tok/s.
- Decodificación especulativa MTP con 7 tokens draft y verificación adaptativa.
- Prefill de hasta 145K tokens en 2,31 s (63,0K tok/s) en configuración stock.
- Capacidad de agentes multi-paso: los benchmarks `c1` a `c64` simulan de 1 a 64 agentes concurrentes.
- Tool calling / function calling: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo mantiene 1M tokens de contexto y una KV cache de 5,24M-18,52M tokens en VRAM, lo que permite conversaciones multi-turno extensas con historial completo sin truncar. El throughput de 691 tok/s en single-stream (`c1`) y 4.666 tok/s en 64 agentes (`c64`) lo hace viable para despliegues con muchas sesiones concurrentes.
- Generación de código en producción sobre repositorios grandes: con 48K tokens de contexto en una tarea de coding en vivo, el modelo sostiene 741,6 tok/s (stock) y 824,7 tok/s de pico (OC), con prefill de 59,3K-62,8K tok/s. Adecuado para asistentes de código que necesitan leer archivos completos del repositorio.
- Análisis de documentos extensos (hasta 145K tokens de prefill en 2,31 s): útil para procesar contratos, informes o expedientes completos en una sola pasada, con TTFT de 2,12 s para 128K tokens.
- Orquestación de agentes multi-paso: la concurrencia de 64 peticiones con grafos CUDA capturados y especulación MTP permite ejecutar enjambres de agentes sobre una sola workstation de 4 GPUs, con 4.861 tok/s agregados en configuración OC.
- Asistencia de programación interactiva de baja latencia: TTFT de 41,4 ms en prompts cortos (`code-v1`, 217 tokens) y 607,6-668,5 tok/s de decodificación, adecuado para autocompletado y pair programming en tiempo real.
- Procesamiento multimodal con visión: el soporte de visión con `--image-concurrency 4` permite tareas de análisis de imágenes o documentos escaneados combinadas con el contexto de 1M tokens.
- Servicio de inferencia self-hosted en workstation Blackwell: para equipos con 4x RTX PRO 6000 Blackwell Max-Q (96 GB cada una) que quieran servir un MoE de 1M de contexto sin depender de la nube ni de NVLink.

## Benchmarks y rendimiento

Los benchmarks publicados son de throughput y latencia del runtime FLARE sobre 4x RTX PRO 6000 Blackwell Max-Q (325 W stock), Threadripper PRO 9975WX, 512 GiB DDR5, driver 620.70.10, thinking off. No se publican benchmarks de calidad tipo MMLU, HumanEval o GSM8K.

Concurrencia y throughput de codebase (`bmx-suite-1`, T=0,01):

| Escena | Stock (`+0/+0 MHz`, `-13G`, 5,24M KV) | Tuned + NVML OC (`+400/+3000 MHz`, `-2G`, 18,52M KV) |
|---|---|---|
| `c1` (1 agente, 1.100 tok) | 691 tok/s (1,6 s) | 715 tok/s (1,5 s) |
| `c8` (8 agentes, 8.800 tok) | 1.825 tok/s (4,8 s) | 1.910 tok/s (4,6 s) |
| `c16` (16 agentes, 17.600 tok) | 2.619 tok/s (6,7 s) | 2.695 tok/s (6,5 s) |
| `c32` (32 agentes, 35.200 tok) | 3.706 tok/s (9,5 s) | 3.822 tok/s (9,2 s) |
| `c64` (64 agentes, 70.400 tok) | 4.666 tok/s (15,1 s) | 4.861 tok/s (14,5 s) |
| `ctx32k` (16 x 32K ctx) | 841 tok/s (17,1 s) | 882 tok/s (16,3 s) |
| `ctx128k` (1 x 125K ctx) | 288 tok/s (5,2 s) | 311 tok/s (4,7 s) |

Escalado single-stream en contexto largo (`lmx_bench`, mediana de 5 ejecuciones, `--no-think`):

| Prompt | Tokens de entrada | Stock decode / prefill | OC (`+400/+3000`) decode / prefill |
|---|---|---|---|
| `code-v1` | 217 | 607,6 tok/s (TTFT 41,4 ms) | 668,5 tok/s (pico 725,0, TTFT 40,3 ms) |
| `fraser-webhook` | 2.675 | 631,9 tok/s (29,5K prefill) | 677,5 tok/s (30,7K prefill) |
| `L32K` | 32.243 | 620,7 tok/s / 58,5K tok/s (TTFT 0,55 s) | 698,7 tok/s / 64,9K tok/s (TTFT 0,50 s) |
| `L128K` | 128.872 | 613,5 tok/s / 60,8K tok/s (TTFT 2,12 s) | 692,6 tok/s / 64,0K tok/s (TTFT 2,01 s) |
| Tarea de coding en vivo 48K | 47.985 | 741,6 tok/s sostenido (789,1 pico) / 59,3K prefill | 738,5 tok/s sostenido (824,7 pico) / 62,8K prefill |
| Prefill en frío 145K | 145.620 | 63,0K tok/s (TTFT 2,31 s) | 67,1K tok/s (TTFT 2,17 s) |

La velocidad de decodificación se mantiene plana de 217 a 129K tokens (~614-621 tok/s stock; ~693-699 tok/s OC) sin errores Xid.

## Requisitos de hardware

- VRAM estimada: 76,08 GiB por GPU, 304,3 GiB en total en 4 GPUs (huella estática del runtime).
- GPUs objetivo: 4x NVIDIA Blackwell gb202 (sm_120), por ejemplo 4x RTX PRO 6000 Blackwell Max-Q o Workstation de 96 GB GDDR7 cada una, con PCIe 5.0 x16 sin NVLink.
- No cabe en GPU consumer: la huella de 304,3 GiB y el requisito de 4 GPUs sm_120 lo excluyen de RTX 4090, RTX 5090 o similares.
- Almacenamiento adicional: las tablas de embedding Engram ocupan 188,8 GiB y pueden residir en RAM o NVMe (`--embedding-table-storage ram` o `disk`).
- Host recomendado: AMD Threadripper PRO 9975WX con 512 GiB DDR5 (configuración de los benchmarks).
- Prerrequisitos de host: `amd_iommu=off iommu=off`, `NVreg_OpenRmEnableUnsupportedGpus=1`, `NVreg_EnableGpuFirmware=1`, `NVreg_ForceP2P=0x11`, `NVreg_EnablePCIERelaxedOrderingMode=1`, y verificación con `flare doctor`.
- Opciones de despliegue: runtime NVIDIA `flare` (v0.7.4 o main) con `hyperflare-inference`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 41,4 ms en prompts cortos; 2,12 s para 128K tokens; decodificación sostenida de ~614-741 tok/s single-stream; hasta 4.861 tok/s agregados con 64 agentes en OC.
- Arranque en frío: 25,1 s (Engram en disco) o 27,8 s (Engram en RAM + caché de prefijo 64G).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El artefacto es un empaquetado de inferencia específico para 4x Blackwell gb202, y la model card no incluye comparativas con otros modelos o runtimes.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FLARE | no disponible | 1.048.576 | 691-4.861 tok/s (según concurrencia) | MIT | Repo en subida (483 GiB, rama `gb202`) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio estaba en proceso de subida en el momento de la consulta (2026-12-14): 483 GiB y 197 archivos pendientes de commit en la rama `gb202`. No está listo para descarga completa.
- Requiere hardware muy específico: 4 GPUs NVIDIA Blackwell sm_120 sin NVLink, con configuración de kernel y módulos NVIDIA concretos. No funciona en otras arquitecturas.
- El formato de pesos es propietario del runtime Hyperflare/Flare; no es safetensors ni GGUF, por lo que no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- La cuantización MXFP4/NVFP4/FP8 del runtime puede degradar la calidad respecto al checkpoint original en BF16; la model card no publica evaluaciones de calidad.
- Los benchmarks publicados miden solo throughput y latencia, no calidad (MMLU, HumanEval, GSM8K no disponibles).
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- La licencia MIT aplica al artefacto; el modelo base también es MIT según la model card, pero conviene verificar los términos del runtime `hyperflare-inference` (Apache-2.0) y de las recetas.
- El rendimiento depende de la configuración de host (IOMMU desactivado, P2P forzado, orden relajado PCIe); sin ella el throughput multi-GPU puede degradarse.
- Las tablas Engram de 188,8 GiB añaden requisitos de RAM o NVMe que no están incluidos en la huella de VRAM.
- La configuración OC (`+400/+3000 MHz`, 325 W) puede afectar a la estabilidad y a la garantía del hardware.

## Enlaces

- Hugging Face: https://huggingface.co/PureTensorAI/DeepSeek-V4.1-Flash-1214-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime NVIDIA hyperflare-inference: https://github.com/NVIDIA/hyperflare-inference
- Recetas NVIDIA hyperflare-recipes: https://github.com/NVIDIA/hyperflare-recipes
- Receta de servicio y scripts: https://github.com/puretensor/DeepSeek-V4.1-Flash-1214-Flare-4x-RTX-PRO-6000-MaxQ
