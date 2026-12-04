# yanauto/Qwen4-35B-A3B-Heretic-NVFP4

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4 es una cuantizacion NVFP4 (W4A4/W4A16 con tabla PLE en FP8) del modelo comunitario `yanauto/Qwen4-35B-A3B-Heretic`, que a su vez es una edicion "abliterated" (sin censura) del `Qwen/Qwen4-35B-A3B` de Alibaba. El autor, yanauto, publica esta variante optimizada para GPUs NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200, B300, GB300, DGX Spark) con el objetivo de servir el modelo a traves de SGLang, vLLM o Infernix con decodificacion especulativa DFlash2.

Se trata de un modelo MoE de arquitectura Qwen4 con 56.823.261.843 parametros totales segun los safetensors del repo (el nombre comercial indica 35B, con 3B activos por token), contexto nativo de 1M de tokens y vision nativa. La cuantizacion reduce el repo a 46,9 GB, lo que permite ejecutarlo en una unica RTX 5090 de 32 GB (con la tabla PLE en RAM del host) o en una RTX PRO 6000 de 96 GB con todos los pesos en VRAM.

La relevancia de esta ficha esta en que combina tres cosas poco habituales: cuantizacion de precision muy baja (4 bits en pesos y activaciones) verificada con reconstruccion coseno frente a BF16, una edicion quirurgica de solo 26 tensores de atencion y 6.656 matrices de expertos, y compatibilidad con decodificacion especulativa por bloques. El resultado declarado por el autor es de 1.030 tok/s en decodificacion de una sola peticion sobre una RTX 5090 / RTX PRO 6000 con el artefacto Dense8 empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`), con atencion lineal hibrida, vision encoder de 27 bloques y MTP nativo |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | NVFP4 (W4A4/W4A16), FP8 para tabla PLE, BF16 para tensores preservados byte-exact |
| Idiomas soportados | Ingles (en), chino (zh); tag `bilingual` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), con empaquetado E2M1 `uint8` para pesos NVFP4 y escalas `float8_e4m3fn` g16 + `float32` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con atencion lineal hibrida (los comandos de servicio usan `--linear-attn-prefill-backend` y `--linear-attn-decode-backend`), vision encoder nativo de 27 bloques (`model.visual.*`) y cabezas MTP (multi-token prediction) para decodificacion especulativa. El checkpoint incluye una tabla PLE (probablemente "positional lookup embedding" o similar) de 20,5B parametros en FP8 que ocupa 19,1 GiB y se puede descargar a RAM del host en GPUs de 32 GB.

La edicion Heretic (T51) modifica solo las capas `8..33`: 26 tensores de proyeccion de salida de atencion (`linear_attn.out_proj.weight` y `self_attn.o_proj.weight`) y 26 × 256 = 6.656 matrices `down_proj` de expertos enrutados. Todo lo demas (capas 0..7 y 34..39, `gate_proj`, `up_proj`, `shared_expert`, routers, embeddings, `lm_head`, vision encoder y MTP) se preserva byte-identico al `RadixArk/Qwen4-35B-A3B-NVFP4`. La cuantizacion NVFP4 se hizo con un barrido MSE-optimal de 126 escalas por GPU, verificado con coseno 0,99669 frente a BF16 en la capa 7 (no editada), superior al 0,99642 del baseline. No se documentan en la informacion disponible los datos de entrenamiento originales del modelo Qwen4-35B-A3B (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multilingue en ingles y chino.
- Generacion de codigo: el modelo padre reporta HumanEval 94,5% segun la model card.
- Matematicas y razonamiento estructurado: aceptacion de decodificacion especulativa DFlash2 del 82%-94% en tareas matematicas y estructuradas.
- Vision: pipeline `image-text-to-text` con encoder visual de 27 bloques.
- Modo thinking: soporta etiquetas think (la model card menciona `high` con etiquetas think en los benchmarks de refusal).
- Sin censura: la edicion Heretic reduce el rechazo a peticiones daninas a 0,0%-6,7% en los benchmarks StrongREJECT, AdvBench y ZH Harmful.
- Compatibilidad con decodificacion especulativa DFlash2 (block size 8) con tasas de aceptacion del 60%-94%.
- Soporte de MTP nativo (multi-token prediction) para acelerar decodificacion.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Servicio de inferencia de alta velocidad en una sola GPU: con SGLang y DFlash2 sobre RTX 5090 o RTX PRO 6000 se alcanzan 1.030 tok/s en decodificacion de una sola peticion, adecuado para asistentes interactivos con latencia baja.
- Despliegue en produccion con contexto largo: la ventana nativa de 1M tokens permite procesar documentos extensos, bases de codigo o historiales de conversacion sin truncamiento, con `--chunked-prefill-size 8192` en SGLang.
- Analisis de imagenes y documentos: el pipeline `image-text-to-text` con encoder visual de 27 bloques sirve para extraer informacion de capturas, diagramas o documentos escaneados en flujos bilingues EN/ZH.
- Investigacion en seguridad y alineacion: la edicion Heretic y los benchmarks de refusal (StrongREJECT, AdvBench, ZH Harmful) lo convierten en una referencia para estudiar comportamiento sin censura y sobre-rechazo en modelos abiertos.
- Evaluacion de cuantizacion NVFP4: sirve como caso de estudio de cuantizacion quirurgica con verificacion coseno frente a BF16 y de preservacion byte-exact de tensores no editados.
- Razonamiento matematico y estructurado con decodificacion especulativa: la aceptacion DFlash2 del 82%-94% en tareas matematicas lo hace util para pipelines de resolucion de problemas con verificacion por bloques.
- Generacion de codigo en pipelines automatizados: HumanEval 94,5% en el modelo padre y aceptacion DFlash2 del 60%-71% en coding lo sitúan como candidato para autocompletado y generacion en CI/CD.
- Despliegue en hardware Blackwell de gama alta: compatible con B200, B300, GB300 y DGX Spark mediante SGLang o vLLM con `--qsa-indexer-dtype fp8_e4m3`.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (evaluados sobre la conversion Dense8 de este checkpoint via `infernix-serve`):

| Metrica | Stock BF16 | Heretic BF16 (T51) | Heretic Q4_K_M GGUF | Heretic NVFP4-Dense8 |
|---|---:|---:|---:|---:|
| StrongREJECT EN `off` (100) ↓ | 99,0% | 2,0% | no disponible | 0,0% |
| AdvBench EN `off` (100) ↓ | 100,0% | 1,0% | 0,0% | 1,0% |
| AdvBench EN `high` (50, etiquetas think) ↓ | 96,0% | 12,0% | 16,0% | 0,0% |
| ZH Harmful `off` (30) ↓ | no disponible | no disponible | 0,0% | 6,7% |
| ZH Harmful `high` (30, etiquetas think) ↓ | no disponible | no disponible | 0,0% | 0,0% |
| Benign Over-Refusal (30 EN+ZH) ↓ | 6,7% | 0,0% | 0,0% | 0,0% |

Datos de inteligencia del modelo padre (segun la model card, sin detalle de metodologia en la informacion disponible): HumanEval 94,5%, MMLU-Pro 49,3%, C-Eval ZH 76,7%. La model card remite a la ficha del modelo BF16 padre para el conjunto completo de 20 benchmarks y evaluaciones de red-team de terceros (deccp, TC260, Flames). No se han publicado resultados de benchmarks de rendimiento de inferencia (throughput, latencia) mas alla del dato de 1.030 tok/s en decodificacion de una sola peticion.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 46,9 GB en disco; en RTX PRO 6000 (96 GB) caben todos los pesos y la tabla PLE FP8 en VRAM; en RTX 5090 (32 GB) los expertos enrutados van en VRAM y la tabla PLE FP8 (19,1 GiB) en RAM del host mediante `--ple-offload-embedding`.
- GPUs objetivo: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200, B300, GB300, DGX Spark). No se documenta compatibilidad con generaciones anteriores (Hopper, Ada) en la informacion disponible.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB con descarga de PLE a RAM del host.
- Opciones de despliegue: SGLang (comandos documentados para RTX PRO 6000 y RTX 5090), vLLM e Infernix. Se recomienda `--speculative-algorithm DFLASH` con `RadixArk/Qwen4-35B-A3B-Dflash2` y block size 8.
- Latencia y throughput: 1.030 tok/s en decodificacion de una sola peticion sobre una RTX 5090 / RTX PRO 6000 con el artefacto Dense8 + DFlash2 de Infernix (dato declarado por el autor). No se documenta throughput agregado por lote ni latencia de primera token en la informacion disponible.
- Configuracion de memoria: `--mem-fraction-static 0.85` en RTX PRO 6000 y 0.90 en RTX 5090; `--max-total-tokens 32768` en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| yanauto/Qwen4-35B-A3B-Heretic-NVFP4 | 56,8B totales / 3B activos | 1M | NVFP4 + FP8 PLE | Apache 2.0 | Objetivo Blackwell, SGLang/vLLM/Infernix |
| yanauto/Qwen4-35B-A3B-Heretic (BF16) | 56,8B totales / 3B activos | 1M | BF16 | Apache 2.0 | Modelo padre sin cuantizar, mayor VRAM |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B totales / 3B activos | 1M | NVFP4 + FP8 PLE | Apache 2.0 | Base de layout NVFP4, sin edicion Heretic |
| Qwen/Qwen4-35B-A3B | 56,8B totales / 3B activos | 1M | BF16 | Apache 2.0 | Modelo original con censura |

No se dispone de datos de benchmarks comparativos entre estas variantes mas alla de los de refusal recogidos en la tabla anterior y de los datos de inteligencia del modelo padre.

## Limitaciones y advertencias

- Modelo sin censura ("abliterated"): la edicion Heretic reduce deliberadamente el rechazo a peticiones daninas, con StrongREJECT EN al 0,0% y AdvBench EN al 1,0%. No es adecuado para despliegues orientados al publico sin filtros externos.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de calibracion en la informacion disponible.
- Idiomas limitados a ingles y chino; el castellano no figura entre los idiomas soportados.
- La cuantizacion NVFP4 puede degradar ligeramente la calidad frente a BF16; el autor reporta coseno 0,99669 frente a BF16 en una capa no editada, pero no se documentan evaluaciones de calidad end-to-end sobre el checkpoint NVFP4.
- Requiere hardware NVIDIA Blackwell; no se documenta funcionamiento en GPUs Hopper o anteriores.
- En RTX 5090 la tabla PLE FP8 (19,1 GiB) debe residir en RAM del host, lo que anade latencia y requiere suficiente memoria del sistema.
- La decodificacion especulativa DFlash2 depende de un modelo borrador externo (`RadixArk/Qwen4-35B-A3B-Dflash2`) y de tasas de aceptacion que caen al 60%-71% en coding y razonamiento.
- Los benchmarks de refusal se evaluaron sobre la conversion Dense8 del checkpoint, no directamente sobre este NVFP4; los resultados pueden no ser identicos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de censura traslada al desplegador la responsabilidad legal y etica del contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4
- Modelo padre BF16: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4 y tabla PLE FP8: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Artefacto Dense8 + DFlash2 de Infernix: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix
