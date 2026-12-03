# scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2-Q8

## Resumen

Qwen3.8-27B-MIVFP4e-DFlash2-Q8 es un modelo borrador (draft model) de decodificacion especulativa para el modelo objetivo scoltzero/Qwen3.8-27B-MIVFP4e, publicado por el usuario scoltzero. No es un modelo generativo autonomo: es un componente auxiliar que acelera la inferencia del modelo base mediante decodificacion especulativa por difusion de bloques (DFlash2), empaquetado en el formato propietario `.miv` del runtime ninfer-metal para Apple Silicon. Concretamente, es la variante cuantizada a Q8 (8,5 bits por peso) del draft DFlash2 en BF16, derivada del draft original z-lab/Qwen3.8-27B-DFlash2.

La relevancia de esta publicacion es de nicho pero muy concreta: demuestra que un draft de decodificacion especulativa puede cuantizarse a Q8 con absorcion offline de la base de rotacion SpinQuant R1 y mantener paridad bit-exacta (0-ULP) en la verificacion frente al draft BF16, reduciendo el tamano del artefacto un 42,1 % (de 3,58 GiB a 2,07 GiB) y liberando 1,70 GiB de memoria unificada. Sobre Apple M5 Ultra, el resultado medido es un incremento de velocidad de decodificacion del 4,9 % al 6,1 % respecto al draft BF16, con una tasa de aceptacion media identica.

El modelo esta atado a un ecosistema muy especifico: hardware Apple Silicon (M5 Ultra, Metal 4, extensiones NAX), el runtime ninfer-metal y el modelo objetivo MIVFP4e emparejado por la base R1. No es un modelo portable a CUDA ni a otros runtimes de inferencia convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel de 5 capas con difusion de bloques (block_size=8), sliding_window=2048, target_layer_ids=[5, 19, 33, 47, 61] |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | sliding window de 2048 tokens en el draft; soporta re-anclaje RoPE local > 256K / 1M en el runtime |
| Tipos de cuantizacion | Q8 affine group-64 (`oq_affine_q8_g64_bf16_v1`, 8,5 bpw) en 36 matrices de proyeccion; 45 tensores sensibles en BF16 (`direct_bf16_v1`) |
| Idiomas soportados | no disponible (heredados del modelo objetivo Qwen3.8) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.miv` v2 (model.miv, 2,074 GiB / 2,227 GB), layout de tiles `oq_nax_lane_g64_v2` |

## Arquitectura y entrenamiento

El draft DFlash2DraftModel consta de 5 capas con atencion de ventana deslizante de 2048 tokens y genera propuestas de bloque con block_size=8, condicionadas por las activaciones de las capas objetivo 5, 19, 33, 47 y 61 del modelo Qwen3.8-27B. La innovacion central es la decodificacion especulativa por difusion de bloques: en lugar de proponer tokens autoregresivamente, el draft produce un bloque completo que el modelo objetivo verifica en paralelo, con verificacion bit-exacta 0-ULP.

El proceso de cuantizacion es offline y combina dos tecnicas. Primero, la absorcion de la base de rotacion SpinQuant R1 (`spinquant.r1`, matriz 5120x5120 en `miv_rotation_basis.safetensors`) directamente en `dflash2.fc.weight` antes de cuantizar, lo que sincroniza el draft con el espacio rotado del modelo objetivo MIVFP4e. Segundo, la cuantizacion selectiva: las 36 matrices de proyeccion grandes (`fc`, `q/k/v/o_proj` y `gate/up/down_proj` de las 5 capas) pasan a Q8 affine group-64 en layout de tiles NAX zero-copy, mientras que los 45 tensores restantes (RMSNorms, convoluciones de atencion y MLP, codebooks y proyecciones del selector de candidatos) se mantienen en BF16 sin perdida. El SQNR agregado reportado es de 45,43 dB. No se dispone de informacion sobre el dataset de entrenamiento del draft original ni sobre fases de RLHF o DPO.

## Capacidades

- Aceleracion de inferencia: actua como speculator para el modelo objetivo Qwen3.8-27B-MIVFP4e, elevando la decodificacion de 59,54 tok/s (autoregresivo puro) a 116,38 tok/s en la comparativa de 3 prompts a 256 tokens con decodificacion greedy.
- Decodificacion especulativa por bloques: propone bloques de 8 tokens que el objetivo verifica en paralelo, con una media de 2,08 tokens aceptados por ronda (tasa del 30,3 %).
- Paridad bit-exacta: la verificacion 0-ULP se mantiene al 100 % (3/3) frente al draft BF16, sin degradacion de la distribucion de salida del modelo objetivo.
- Soporte de contexto largo: re-anclaje RoPE de ventana deslizante local por encima de 256K y 1M tokens (`omlx_m5_draft_cache_reanchor_rope`), con cero spill.
- Aislamiento de cache: separacion estricta de la paginacion ActKV-Lite y KVMem del modelo objetivo, sin interferencia en la expulsion de paginas.
- Optimizacion especifica para Apple M5 Ultra: tiles NAX precalculados y la mitad del ancho de banda DRAM del draft BF16 durante el paso de difusion (4,41 ms frente a 6,03 ms).
- No es un modelo de proposito general: no genera respuestas de forma autonoma, no soporta tool calling propio ni dispone de modo thinking independiente; todas esas capacidades pertenecen al modelo objetivo.

## Casos de uso

- Despliegue de Qwen3.8-27B en estaciones de trabajo Apple Silicon: el draft Q8 reduce el consumo de memoria unificada en 1,70 GiB frente al BF16 y acelera la decodificacion un 4,9 %, lo que permite ejecutar el modelo de 27B en un M5 Ultra de 256 GiB con mayor margen para cache KV y contexto largo.
- Servicio de inferencia interactiva con latencia ajustada: con 116,38 tok/s medios y picos de 125,17 tok/s en tareas de codigo, es adecuado para asistentes de chat o autocompletado donde el tiempo hasta el primer token y la velocidad sostenida son criticos.
- Razonamiento y generacion de codigo en produccion local: los picos medidos de 123,7 tok/s en razonamiento y 125,2 tok/s en codigo lo hacen viable para pipelines de generacion de codigo que se ejecutan en hardware de escritorio sin GPU dedicada.
- Procesamiento de documentos largos: con el re-anclaje RoPE y la verificacion KVMem, soporta escenarios de 95.985 tokens (NIAH multi-aguja al 100 %) con 119,4 tok/s de decodificacion y 19,87 GiB de UMA pico, util para analisis de contratos, informes o bases de codigo extensas.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible de cuantizacion de drafts con absorcion SpinQuant y verificacion 0-ULP, comparando directamente contra las variantes BF16 y MIVFP4 del mismo autor.
- Entornos con restriccion estricta de memoria: la variante Q8 es el punto intermedio entre el BF16 (3,58 GiB) y el MIVFP4 (1,27 GiB); cuando se requiere maxima fidelidad numerica con un ahorro moderado de memoria, el Q8 es la opcion conservadora.
- Evaluacion comparativa de speculators: la suite A/B controlada (`position_coupled_v1`, 723 kernels sin spill) permite medir el impacto de la cuantizacion del draft sobre throughput y aceptacion en un mismo modelo objetivo.

## Benchmarks y rendimiento

Comparativa de drafts sobre Apple M5 Ultra (80-GPU / 256 GiB, `affine4_g128`, 3 prompts de 256 tokens, greedy):

| Speculator | Tamano en disco | Decodificacion media | Pico (codigo / razonamiento / estructurado) | Aceptacion por ronda | UMA pico | Paridad 0-ULP |
|---|---:|---:|---:|---:|---:|---|
| AR (sin draft) | — | 59,54 tok/s | 59,59 (59,6 / 59,5 / 59,5) | — | 15,88 GiB | referencia |
| MTP nativo (embebido) | 0 B | 107,78 tok/s | 113,22 (113,2 / 110,2 / 99,9) | 1,75 (48,9 %) | 16,27 GiB | 100 % |
| DFlash2 BF16 (R1) | 3,585 GiB | 110,94 tok/s | 121,03 (121,0 / 116,4 / 95,4) | 2,12 (30,9 %) | 20,47 GiB | 100 % (3/3) |
| DFlash2-Q8 (8,5 bpw, R1) | 2,074 GiB (-42,1 %) | 116,38 tok/s (+4,9 %) | 125,17 (125,2 / 123,7 / 100,3) | 2,08 (30,3 %) | 18,77 GiB (-1,70 GiB) | 100 % (3/3) |
| DFlash2-MIVFP4 (4,5 bpw, R1) | 1,268 GiB (-64,6 %) | 119,71 tok/s (+7,9 %) | 127,62 (127,6 / 127,6 / 103,9) | 2,00 (29,1 %) | 17,86 GiB (-2,61 GiB) | 100 % (3/3) |

Suite A/B controlada (`position_coupled_v1`, T=0, D=7, 723 kernels `affine_nax` sin spill):

| Variante de draft | Tamano | Dim B/C (tok/s) | Latencia del draft | avg_acc | Dim D B=1 / 2 / 4 (tok/s) | Dim E 64K | UMA |
|---|---:|---:|---:|---:|---|---:|---:|
| DFlash2 BF16 + R1 | 3,58 GiB | 134,63 | 6,03 ms | 2,5581 | 121,34 / 195,15 / 239,48 | 33,32 | 20,03 GiB |
| DFlash2-Q8 + R1 | 2,07 GiB (-42,1 %) | 142,88 (+6,1 %) | 4,41 ms (-26,9 %) | 2,5581 (Δ 0,0000) | 126,90 / 199,17 / 241,14 | 33,90 | 18,33 GiB (-1,70 GiB) |
| DFlash2-MIVFP4 + FWHT64 + R1 | 1,27 GiB (-64,6 %) | 151,72 (+12,7 %) | 2,92 ms (-51,6 %) | 2,6085 | 132,56 / 205,41 / 254,85 | 35,50 (+6,5 %) | 17,42 GiB (-2,61 GiB) |

Prueba de contexto largo: 95.985 tokens con YaRN dinamico (orig_max 32K, factor 4,0x) y KVMem ActKV (B=8K, R=2K) supera el 100 % (3/3) de NIAH multi-aguja (10 % / 50 % / 90 %) con 39,5 s de TTFT, 119,4 tok/s de decodificacion, 4,17 aceptaciones por ronda, 1.389 paginas expulsadas por streaming y 19,87 GiB de UMA pico.

## Requisitos de hardware

- VRAM/UMA: el artefacto del draft ocupa 2,074 GiB en disco; el benchmark reporta 18,77 GiB de UMA pico con el modelo objetivo MIVFP4e cargado (frente a 20,47 GiB con el draft BF16).
- GPU soportadas: exclusivamente Apple Silicon con soporte Metal 4 y extensiones NAX; los benchmarks se realizaron en Apple M5 Ultra de 80 nucleos GPU y 256 GiB de memoria unificada. No hay soporte documentado para GPUs NVIDIA, AMD ni otras.
- GPU de consumo: no aplica en el sentido convencional; el modelo esta disenado para el SoC Apple M5 Ultra, no para tarjetas graficas discretas. No se documenta compatibilidad con otros chips de la familia M.
- Opciones de despliegue: unicamente el runtime ninfer-metal (GitHub: scoltzero/ninfer-metal), con los modulos `encoder/m5_mivfp4_quantize.py` y `packer/m5_artifact.py` para el empaquetado. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: paso de draft de 4,41 ms (frente a 6,03 ms en BF16); decodificacion media de 116,38 tok/s y pico de 125,17 tok/s en la comparativa de 3 prompts; 142,88 tok/s en la dimension B/C de la suite controlada; 119,4 tok/s en contexto largo de 95.985 tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Cuantizacion | Throughput (M5 Ultra) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| DFlash2-Q8 (este) | Draft especulativo DFlash2 | 2,074 GiB | Q8 8,5 bpw + R1 | 116,38 tok/s (+4,9 % vs BF16) | Apache 2.0 | Hugging Face, runtime ninfer-metal |
| DFlash2 BF16 | Draft especulativo DFlash2 | 3,585 GiB | BF16 sin perdida | 110,94 tok/s | Apache 2.0 | Hugging Face |
| DFlash2-MIVFP4 | Draft especulativo DFlash2 | 1,268 GiB | MIVFP4 4,5 bpw + FWHT64 + R1 | 119,71 tok/s (+7,9 % vs BF16) | Apache 2.0 | Hugging Face |
| MTP nativo (embebido) | Multi-token prediction integrado | 0 B | — | 107,78 tok/s | heredada del modelo base | integrado en el modelo objetivo |

Frente a los drafts de otros ecosistemas (EAGLE, Medusa o lookahead decoding), no se dispone de datos comparativos en la informacion proporcionada, ya que estos operan sobre runtimes CUDA y no son directamente equiparables en el entorno Apple Silicon de ninfer-metal.

## Limitaciones y advertencias

- Dependencia estricta del modelo objetivo: solo funciona emparejado con scoltzero/Qwen3.8-27B-MIVFP4e mediante la base de rotacion SpinQuant R1; usarlo con otro checkpoint rompe la paridad numerica.
- Dependencia de hardware y runtime: requiere Apple Silicon M5 Ultra con Metal 4 y NAX, y el runtime ninfer-metal. No es portable a CUDA, ROCm ni a frameworks de inferencia estandar.
- No es un modelo de proposito general: no responde prompts de forma autonoma, no tiene capacidades de vision, audio ni tool calling propias; su unica funcion es proponer tokens para el objetivo.
- Tasa de aceptacion moderada: 2,08 tokens aceptados por ronda (30,3 %) implica que una fraccion importante de las propuestas se descarta, con el coste de computo asociado en la verificacion.
- Ventana del draft limitada: la sliding window de 2048 tokens exige el mecanismo de re-anclaje RoPE del runtime para contextos largos; fuera de ninfer-metal ese soporte no existe.
- Sesgos y alucinacion: no se documentan sesgos propios del draft; al heredar la distribucion del modelo objetivo Qwen3.8, los riesgos de alucinacion del sistema final son los del objetivo, no los del speculator.
- Idiomas: no se especifican idiomas soportados en la model card; se asumen los del modelo objetivo, sin verificacion independiente.
- Madurez: 37 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0 que permite uso comercial, pero sin evidencia de validacion por terceros ni de soporte a largo plazo.
- La model card esta truncada en la seccion de checksums, por lo que no se dispone de los hashes de verificacion del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2-Q8
- Modelo objetivo: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e
- Draft BF16 de referencia: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2
- Draft MIVFP4 (4,5 bpw): https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2-MIVFP4
- Draft original upstream: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Runtime ninfer-metal: https://github.com/scoltzero/ninfer-metal
- Script de cuantizacion: https://github.com/scoltzero/ninfer-metal/tree/main/encoder
- Empaquetador de artefactos: https://github.com/scoltzero/ninfer-metal/tree/main/packer
