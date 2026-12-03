# scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2

## Resumen

Qwen3.8-27B-MIVFP4e-DFlash2 es un modelo borrador (draft model) de decodificación especulativa por difusión de bloques, diseñado para emparejarse exclusivamente con el modelo objetivo `scoltzero/Qwen3.8-27B-MIVFP4e`. Lo desarrolla el usuario scoltzero y se distribuye con licencia Apache 2.0. Su función no es generar texto de forma autónoma, sino acelerar la inferencia del modelo objetivo prediciendo bloques de tokens que luego se verifican de forma exacta (bit-exact, 0-ULP) contra el modelo grande.

Se apoya en la arquitectura DFlash2, un draft model de 5 capas con block_size=8, ventana deslizante de 2048 tokens y extracción de estados de las capas 5, 19, 33, 47 y 61 del modelo objetivo. La variante MIVFP4e añade una absorción ortogonal SpinQuant R1 offline y un empaquetado sin pérdida en formato `.miv` (BF16 directo), con un tamaño de 3.585 GiB (3.849 GB) y 81 tensores en un único contenedor de copia cero.

Es relevante porque está optimizado específicamente para Apple Silicon de gama M5 o superior (Metal 4 NAX, `MTLGPUFamilyApple10+`) mediante la librería `ninfer-metal`, y demuestra aceleraciones medibles (hasta +12,7 % en decodificación frente a la variante BF16 sin cuantizar) manteniendo paridad de verificación del 100 % con el modelo objetivo. No obstante, su utilidad está estrictamente acotada al ecosistema Apple M5 y al modelo objetivo con el que fue empaquetado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft model de difusión de bloques, 5 capas, block_size=8, sliding_window=2048, target_layer_ids=[5, 19, 33, 47, 61]) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana deslizante de 2.048 tokens en el draft; re-anclaje RoPE para posiciones objetivo > 262.144 (512K/1M bajo Dynamic YaRN) |
| Tipos de cuantización | BF16 (`direct_bf16_v1`); variantes hermanas Q8 (8,5 bpw) y MIVFP4 (4,5 bpw) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.miv` (contenedor de copia cero, 81 tensores, 3.585 GiB / 3.849 GB) |

## Arquitectura y entrenamiento

El modelo es un draft model de decodificación especulativa basado en DFlash2, con 5 capas y un esquema de difusión de bloques de tamaño 8 sobre una ventana deslizante de 2.048 tokens. Extrae estados ocultos de cinco capas del modelo objetivo (5, 19, 33, 47 y 61) para alinear sus predicciones. La innovación principal es la absorción ortogonal SpinQuant R1 aplicada offline sobre `dflash2.fc.weight`, pre-multiplicada contra `miv_rotation_basis.safetensors` del modelo objetivo, lo que preserva la alineación exacta de estados ocultos con cero sobrecoste de rotación en tiempo de ejecución.

El empaquetado `direct_bf16_v1` es sin pérdida y agrupa los 81 tensores en un único contenedor `.miv` de copia cero. El draft mantiene un KV en anillo aislado del mecanismo de evicción del objetivo (`ActKV-Lite` / `KVMem`), y cuando las posiciones lógicas del objetivo superan 262.144 (512K/1M bajo Dynamic YaRN), la función `omlx_m5_draft_cache_reanchor_rope` re-ancla las coordenadas RoPE del draft dentro del rango [0, 2048) sin degradación de la aceptación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Decodificación especulativa por difusión de bloques: predice bloques de 8 tokens que el modelo objetivo verifica de forma exacta (0-ULP, paridad bit-exact 100 %).
- Aceleración de inferencia del modelo objetivo `scoltzero/Qwen3.8-27B-MIVFP4e` en Apple Silicon M5 o superior.
- Aceptación media de 2,12 tokens por ronda (30,9 %) en la variante BF16, y 2,00 (29,1 %) en la variante MIVFP4.
- Soporte de contexto largo mediante re-anclaje RoPE para posiciones objetivo de 512K y 1M.
- Aislamiento estricto del KV del draft respecto a la evicción del objetivo.
- No es un modelo generativo autónomo: no produce texto por sí mismo sin el modelo objetivo emparejado.

## Casos de uso

- Aceleración de inferencia local en Mac con M5 Ultra: emparejar este draft con `scoltzero/Qwen3.8-27B-MIVFP4e` bajo `ninfer-metal` para elevar la decodificación de 59,54 tok/s (AR sin draft) a 110,94 tok/s (BF16) o 119,71 tok/s (MIVFP4).
- Servicio de chat interactivo de baja latencia: usar el draft para reducir el tiempo entre tokens en conversaciones multi-turno, con una latencia de draft de 2,92 ms en la variante MIVFP4.
- Procesamiento de documentos largos: aprovechar el re-anclaje RoPE para mantener la aceptación del draft en contextos de 512K y 1M tokens (180,5 tok/s T2 a 512K; 171,3 tok/s T2 a 1M).
- Inferencia por lotes en hardware Apple: beneficiarse del escalado con batch (132,56 / 205,41 / 254,85 tok/s para B=1/2/4 en la variante MIVFP4).
- Investigación en decodificación especulativa: comparar variantes BF16, Q8 y MIVFP4 del mismo draft bajo condiciones controladas (`position_coupled_v1`) para estudiar el compromiso entre tamaño, latencia y aceptación.
- Reducción de huella de memoria en UMA: emplear la variante MIVFP4 para liberar 2,61 GiB de memoria unificada frente al draft BF16, útil en configuraciones con memoria limitada.
- Evaluación de recuperación en contexto largo (NIAH): validar el comportamiento del draft en pruebas de aguja en pajar a 64K, 128K, 512K y 1M con paridad de resultados 3/3.

## Benchmarks y rendimiento

Comparativa de drafts emparejados con `scoltzero/Qwen3.8-27B-MIVFP4e` (`affine4_g128`, 3 prompts de 256 tokens, greedy):

| Speculator | Tamano en disco | Decode medio | Pico decode (coding/reasoning/structured) | Acc/ronda (tasa) | Pico UMA | Paridad 0-ULP |
|---|---:|---:|---:|---:|---:|---|
| AR (sin draft) | — | 59,54 tok/s | 59,59 (59,6/59,5/59,5) | — | 15,88 GiB | (base T=1 QMV) |
| MTP nativo (embebido) | 0 B | 107,78 tok/s | 113,22 (113,2/110,2/99,9) | 1,75 (48,9 %) | 16,27 GiB | 100 % |
| DFlash2 (BF16, R1) | 3,585 GiB | 110,94 tok/s | 121,03 (121,0/116,4/95,4) | 2,12 (30,9 %) | 20,47 GiB | 100 % (3/3) |
| DFlash2-Q8 (8,5 bpw, R1) | 2,074 GiB (-42,1 %) | 116,38 tok/s (+4,9 %) | 125,17 (125,2/123,7/100,3) | 2,08 (30,3 %) | 18,77 GiB (-1,70 GiB) | 100 % (3/3) |
| DFlash2-MIVFP4 (4,5 bpw, R1) | 1,268 GiB (-64,6 %) | 119,71 tok/s (+7,9 %) | 127,62 (127,6/127,6/103,9) | 2,00 (29,1 %) | 17,86 GiB (-2,61 GiB) | 100 % (3/3) |

Suite A/B controlada (`position_coupled_v1`, T=0, D=7, 723 kernels `affine_nax` sin spill):

| Variante | Tamano | Dim B/C (tok/s) | Latencia draft | avg_acc | Dim D B=1/2/4 (tok/s) | Dim E 64K | UMA |
|---|---:|---:|---:|---:|---|---:|---:|
| DFlash2 (BF16 + R1) | 3,58 GiB | 134,63 | 6,03 ms | 2,5581 | 121,34/195,15/239,48 | 33,32 | 20,03 GiB |
| DFlash2-Q8 (Q8 + R1) | 2,07 GiB (-42,1 %) | 142,88 (+6,1 %) | 4,41 ms (-26,9 %) | 2,5581 (Δ 0,0000) | 126,90/199,17/241,14 | 33,90 | 18,33 GiB (-1,70 GiB) |
| DFlash2-MIVFP4 (MIVFP4 + FWHT64 + R1) | 1,27 GiB (-64,6 %) | 151,72 (+12,7 %) | 2,92 ms (-51,6 %) | 2,6085 | 132,56/205,41/254,85 | 35,50 (+6,5 %) | 17,42 GiB (-2,61 GiB) |

Escalado en contexto largo (`affine4_g128`):

| Escenario | Prefill (tok/s) | Decode (tok/s) | Pico UMA | NIAH |
|---|---:|---:|---:|---|
| 64K (65.573 tok, actkv_lite B=8K) | 34,53 s (1.899) | 124,39 T1 / 157,82 T2 (+24,1 % vs off) | 26,65 GiB | 3/3 T1, 2/2 T2 |
| 128K (131.109 tok, kvmem_actkv B=16K) | 95,60 s (1.371) | 97,97 T1 / 140,68 T2 (+20,5 % vs off) | 34,15 GiB | 3/3 T1, 2/2 T2 |
| 512K (505.626 tok, 2,0x YaRN + actkv_lite) | 223,9 s (2.258) | 97,2 T1 / 180,5 T2 (159,4 ms TTFT T2) | 21,72 GiB | 3/3 T1, 3/3 T2 |
| 1M (1.024.032 tok, 4,0x YaRN + kvmem_actkv) | 479,0 s (2.138) | 99,7 T1 / 171,3 T2 (373,0 ms TTFT T2) | 22,58 GiB | 3/3 T1, 3/3 T2 |

## Requisitos de hardware

- VRAM/UMA estimada: el draft BF16 ocupa 3,585 GiB en disco y eleva el pico UMA a 20,47 GiB emparejado con el objetivo; la variante MIVFP4 reduce el draft a 1,268 GiB y el pico a 17,86 GiB (ahorro de 2,61 GiB).
- GPU recomendadas: exclusivamente Apple Silicon M5 o superior (`MTLGPUFamilyApple10+`, Metal 4 NAX). No hay soporte documentado para NVIDIA, AMD ni otras GPUs.
- Cabe en consumer GPU: no aplica en el sentido tradicional; el hardware objetivo es un Mac con chip M5 Ultra y memoria unificada.
- Opciones de despliegue: `ninfer-metal` (librería específica, disponible en GitHub). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de draft de 2,92 ms (MIVFP4), 4,41 ms (Q8) y 6,03 ms (BF16). Throughput de decodificación de 110,94 a 151,72 tok/s según variante y configuración; prefill de 1.371 a 2.258 tok/s en contextos de 64K a 1M.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Decode (tok/s) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Qwen3.8-27B-MIVFP4e-DFlash2 (BF16) | Draft DFlash2 | 3,585 GiB | 2.048 (draft) | 110,94 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-MIVFP4e-DFlash2-Q8 | Draft DFlash2 | 2,074 GiB | 2.048 (draft) | 116,38 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-MIVFP4e-DFlash2-MIVFP4 | Draft DFlash2 | 1,268 GiB | 2.048 (draft) | 119,71 | Apache 2.0 | Hugging Face |
| MTP nativo (embebido en objetivo) | Multi-token prediction | 0 B | — | 107,78 | (hereda del objetivo) | Integrado |

Las tres variantes DFlash2 comparten arquitectura y solo difieren en el esquema de cuantización del draft; la comparación relevante es frente al MTP nativo embebido en el modelo objetivo, que no requiere draft externo pero ofrece menor throughput y menor aceptación por ronda (1,75 frente a 2,12 del BF16).

## Limitaciones y advertencias

- No es un modelo autónomo: requiere emparejarse exclusivamente con `scoltzero/Qwen3.8-27B-MIVFP4e`, ya que `dflash2.fc.weight` está proyectado ortogonalmente con la base SpinQuant R1 del objetivo. Usarlo con otro modelo rompe la alineación.
- Dependencia de hardware muy restrictiva: solo Apple Silicon M5 o superior con Metal 4 NAX. No hay soporte para otras plataformas.
- Dependencia de la librería `ninfer-metal`, de un único autor, lo que limita la portabilidad y el soporte comunitario.
- El modelo objetivo tiene 27B de parámetros; el draft solo acelera, no reduce los requisitos del objetivo.
- La ventana del draft es de 2.048 tokens con re-anclaje RoPE para contextos largos; la calidad de aceptación en contextos extremos depende del mecanismo de re-anclaje y de la configuración de YaRN.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; heredados en última instancia del modelo objetivo.
- Idiomas soportados: no disponibles en la model card.
- Licencia Apache 2.0 permite uso comercial, pero la viabilidad práctica está limitada por el hardware y la librería requeridos.
- No se documentan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para el draft, solo métricas de throughput, latencia y aceptación.

## Enlaces

- Hugging Face: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2
- Modelo objetivo: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e
- Draft upstream: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Variante Q8: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2-Q8
- Variante MIVFP4: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2-MIVFP4
- Repositorio y runtime: https://github.com/scoltzero/ninfer-metal
