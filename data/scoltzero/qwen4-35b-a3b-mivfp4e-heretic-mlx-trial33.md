# scoltzero/Qwen4-35B-A3B-MIVFP4e-heretic-mlx-trial33

## Resumen

`Qwen4-35B-A3B-MIVFP4e-heretic-mlx-trial33` es un fine-tune "decensored" (abliterated) del modelo MoE `Qwen/Qwen4-35B-A3B`, derivado a su vez de `scoltzero/Qwen4-35B-A3B-MIVFP4e`. Lo publica el usuario `scoltzero` y se ha generado con su herramienta `heretic-mlx`, que aplica una tecnica de ablation de rango arbitrario (ARA) sobre las capas 19 a 28 para reducir los rechazos del modelo base manteniendo la coherencia (divergencia KL de 0,0526 frente al baseline).

El checkpoint esta empaquetado en el formato propietario `MIVFP4e` (`.miv` v2, tres ficheros desacoplados) y esta pensado para ejecutarse con el runtime `ninfer-metal` sobre Apple Silicon (M5 o superior, Metal 4 con NAX). El objetivo del autor es disponer de una variante sin censura del modelo Qwen4 MoE de 35B parametros totales y 3B activos, con soporte de vision, decodificacion especulativa (draft `DFlash2` y cabecera MTP) y offload de la tabla Engram a SSD.

El repo ocupa 52,1 GB y no registra descargas ni likes en el momento de la consulta. Es un experimento de investigacion (trial 33 de una busqueda de ablations), no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con vision tower VLM, cabecera MTP y tabla Engram/PLE |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MIVFP4e (effective_bpw 4.71); tabla Engram en q6 o q4; KV cache `affine4_g128` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.miv` v2 (3 ficheros: `model.miv`, `mtp.miv`, `engram.miv`) + `miv_rotation_basis.safetensors` (SpinQuant R1) |

Desglose de ficheros indicado en la model card:

| Fichero | Tamano | Contenido |
|---|---|---|
| `model.miv` | 19,36 GiB | Pesos del tronco + vision tower VLM sin perdida |
| `mtp.miv` | 0,46 GiB | Cabecera draft Multi-Token Prediction |
| `engram.miv` | 16,69 GiB | Tabla Engram/PLE en q6 (opcional `engram_q4.miv`, 11,92 GiB) |
| `miv_rotation_basis.safetensors` | no disponible | Base de rotacion SpinQuant R1 compartida |
| `reproduce/` | no disponible | `reproduce.json`, `lora_deltas.safetensors`, `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B parametros totales y 3B activos, con capacidad de vision (VLM) y una tabla Engram/PLE (probablemente embeddings posicionales o de memoria aprendida) que aqui se exporta por separado para permitir `mmap` y offload a SSD. El checkpoint incluye tambien una cabecera MTP (Multi-Token Prediction) que actua como draft para decodificacion especulativa, compatible con los drafts `DFlash2-Q8-v1` y `DFlash2-Q8-v2` del mismo autor, que comparten la base de rotacion SpinQuant R1.

Sobre el modelo cuantizado `MIVFP4e` se aplica una ablation de rango arbitrario (ARA) mediante `heretic-mlx`, con `selected_trial: 33`, `seed: 42` y `response_prefix: "</think>"`. La intervencion actua sobre las capas 19 a 28 con los siguientes parametros: `preserve_good_behavior_weight` 0,654, `steer_bad_behavior_weight` 0,00135, `overcorrect_relative_weight` 0,397 y `neighbor_count` 10. El resultado reportado es una reduccion de rechazos del 85,0 % al 7,0 % en una evaluacion de 100 prompts, con una divergencia KL de 0,0526 respecto al baseline. No se detalla el dataset de entrenamiento ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional y razonamiento (pipeline `text-generation`).
- Capacidad de vision declarada mediante el tag `vlm` y el vision tower incluido en `model.miv`.
- Modo de razonamiento con etiquetas think (el `response_prefix` de la ablation apunta a etiquetas think).
- Decodificacion especulativa mediante cabecera MTP propia y drafts `DFlash2` externos.
- Comportamiento "decensored": reduccion drastica de rechazos (7 % frente a 85 % en la evaluacion del autor).
- Soporte multilingue: no disponible (no se listan idiomas).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre ablation y alineacion: el checkpoint permite reproducir el experimento ARA (trial 33) con los ficheros de `reproduce/` y comparar la divergencia KL y la tasa de rechazos frente al baseline.
- Inferencia local en Apple Silicon: pensado para `ninfer-metal-serve` o `MIV.app` en equipos con M5 o superior, aprovechando Metal 4 y NAX para servir un MoE de 35B con solo 3B activos.
- Generacion de codigo y texto sin filtros de rechazo: util en pipelines internos donde los rechazos del modelo base interrumpen tareas legitimas (por ejemplo, analisis de seguridad ofensiva o redaccion de contenido sensible).
- Prototipado de decodificacion especulativa: combinado con los drafts `DFlash2-Q8-v1` (codigo, sin modo think, `T=0`, `B>=2`) y `DFlash2-Q8-v2` (`B=1` con modo think) para medir aceleracion en Metal.
- Offload de memoria en equipos con RAM unificada limitada: la tabla Engram separada permite `mmap` desde SSD y elegir entre `engram.miv` (q6) y `engram_q4.miv` (q4) segun el presupuesto de memoria.
- Evaluacion de capacidades de vision en local: el vision tower sin perdida permite probar tareas VLM en un entorno de escritorio macOS sin depender de la nube.
- Base para nuevos fine-tunes: al estar bajo Apache 2.0 y con los `lora_deltas.safetensors` publicados, sirve como punto de partida para experimentos de alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la evaluacion interna de la ablation:

| Metrica | Baseline | Modified (Trial 33) |
|---|---|---|
| Rechazos | 85/100 (85,0 %) | 7/100 (7,0 %) |
| Divergencia KL | 0 (por definicion) | 0,0526 |

No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 52,1 GB; los pesos del tronco son 19,36 GiB, la cabecera MTP 0,46 GiB y la tabla Engram 16,69 GiB (q6) o 11,92 GiB (q4). Con offload de Engram a SSD la huella residente baja de forma significativa.
- GPU recomendadas: Apple Silicon M5 o superior con Metal 4 y NAX (requisito explicito del runtime `ninfer-metal`). No se mencionan A100, H100 ni RTX.
- Compatibilidad con GPU consumer: no disponible; el checkpoint esta orientado a macOS 27+ y Apple M5+.
- Opciones de despliegue: `ninfer-metal-serve` y `MIV.app` (runtime `ninfer-metal`). Para formatos `oQ` o MLX estandar hay que reexportar con `heretic-mlx`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `scoltzero/Qwen4-35B-A3B-MIVFP4e-heretic-mlx-trial33` | 35B totales / 3B activos | no disponible | `.miv` v2 | Apache 2.0 | Variante abliterated, solo `ninfer-metal` |
| `scoltzero/Qwen4-35B-A3B-MIVFP4e` | 35B / 3B | no disponible | `.miv` v2 | Apache 2.0 | Baseline cuantizado sin ablation |
| `Qwen/Qwen4-35B-A3B` | 35B / 3B | no disponible | safetensors (presumible) | Apache 2.0 | Modelo original con alineacion de seguridad |
| `scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1` | draft head | no disponible | `.miv` | Apache 2.0 | Draft especulativo, no modelo completo |

## Limitaciones y advertencias

- El modelo ha sido deliberadamente "decensored": la tasa de rechazos baja al 7 %, lo que implica que puede generar contenido que el modelo original rechazaria. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- La ablation introduce una divergencia KL de 0,0526 respecto al baseline; no se documenta el impacto en tareas de razonamiento, codigo o vision.
- Formato propietario `.miv` v2: solo funciona con `ninfer-metal`; para otros runtimes hay que reexportar con `heretic-mlx`.
- Requiere Apple Silicon M5 o superior y macOS 27+; no hay soporte documentado para CUDA ni para GPUs de escritorio.
- Es un experimento (trial 33) con 0 descargas y 0 likes; no hay validacion de la comunidad ni benchmarks publicos.
- No se especifican los idiomas soportados ni la longitud de contexto.
- La tabla Engram anade 16,69 GiB (q6) o 11,92 GiB (q4), lo que puede exceder la RAM unificada de muchos equipos si no se usa offload a SSD.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-heretic-mlx-trial33
- Modelo base cuantizado: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime `ninfer-metal`: https://github.com/scoltzero/ninfer-metal
- Herramienta de exportacion `heretic-mlx`: https://github.com/scoltzero/heretic-mlx
- Draft especulativo v1: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1
- Draft especulativo v2: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2
