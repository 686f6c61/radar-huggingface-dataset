# WANAB3/Muse-Glimmer-1.5-30B-Hybrid-Supreme-QSA

## Resumen

Muse-Glimmer-1.5-30B-Hybrid-Supreme-QSA es un derivado "uncensored" (abliterado) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicado por el usuario WANAB3 bajo licencia Apache 2.0. El modelo combina los pesos base con un indexador de atención dispersa QSA (tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer) y con el borrador especulativo DFlash-2 de Meta, empaquetado en ficheros `.rad` de Radiance para inferencia con contexto de hasta 1M de tokens y caché KV en BF16 sobre 2× AMD Radeon AI PRO R9700.

La edición "Hybrid Supreme" aplica una modificación quirúrgica de 70 tensores (`self_attn.o_proj` y `mlp.down_proj` en las capas L13..L47) mediante un método denominado FP64 Curvature-Weighted DWM con ortogonalización de subespacios, con el objetivo declarado de eliminar rechazos (0/44 en la evaluación del autor) manteniendo una perplejidad casi idéntica al modelo original (+0,02% en 5 dominios). El repositorio incluye pesos completos en BF16 (unos 55,5 GiB en 12 shards safetensors), el indexador QSA (105,6 MiB) y dos paquetes `.rad` preconstruidos (24,18 GiB y 46,90 GiB).

Es relevante para desarrolladores que trabajen en despliegues multimodales de contexto muy largo (hasta 1.048.576 tokens) sobre hardware AMD ROCm, ya que el autor publica configuraciones listas para usar con tensor parallelism (`TP=2`) y datos de rendimiento medidos en ese escenario concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención dispersa QSA y decodificación especulativa DFlash-2; detalles internos de la arquitectura base no disponibles |
| Parametros totales | 30B segun el nombre del modelo; desglose por componente no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en la configuración `.rad` con caché KV BF16; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); paquete `.rad` IQR-V4 con mezcla Fisher-MCKP (`u4/u5/u6/u7` kTrellisMad + `i8` en `attn_k/v`, FWHT-128, GPTQ con Hessiana completa); paquete `.rad` BF16-X12 sin pérdida (0 ULP) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 12 shards), safetensors para el indexador QSA, `.rad` (Radiance) |

## Arquitectura y entrenamiento

El modelo es un derivado del base multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, que procesa entradas de imagen y texto (pipeline `image-text-to-text`). Sobre esa base se han integrado dos componentes adicionales: un indexador de atención dispersa QSA de 39 tensores (`*.self_attn.indexer.*`) que permite seleccionar bloques de atención con un presupuesto de 2048 tokens y tamaño de bloque 4, con 13 capas de atención completa, y el borrador especulativo DFlash-2 para decodificación especulativa, presente únicamente en los paquetes `.rad`.

La modificación "abliterada" se realizó en una sola pasada con un método de edición de pesos denominado FP64 Curvature-Weighted DWM, basado en hessianas de 5 dominios con ortogonalización exacta de subespacios (valores reportados de ortogonalidad de 1,04e-17 y 1,21e-17). Solo se editaron 70 tensores (`self_attn.o_proj` y `mlp.down_proj` en L13..L47, con `alpha_eff = 2.000` y desplazamiento de Frobenius del 2,07%–5,79%). Embeddings, `lm_head`, el codificador y proyector de visión, las proyecciones Q/K/V/gate/up y las capas L00..L12 y L48..L51 quedaron intactas. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imagen y texto (pipeline image-text-to-text); el codificador de visión y el proyector no han sido modificados respecto al base.
- Atención dispersa mediante QSA para contextos muy largos con presupuesto configurable (evaluado con `budget=2048`, `block_size=4`).
- Decodificación especulativa con DFlash-2 en los paquetes `.rad` para acelerar la generación.
- Comportamiento "uncensored": el autor reporta 0/44 rechazos y 0/44 pivotes suaves en su evaluación interna.
- Capacidad multilingüe: no disponible (el autor no publica la lista de idiomas).
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada; el resto de capacidades específicas (modo thinking, audio, etc.) no están documentadas.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo admite entradas imagen-texto y, en configuración `.rad`, contexto de hasta 1M de tokens, lo que permite procesar informes, contratos o expedientes completos con figuras y tablas en una sola pasada sin troceado.
- Asistentes conversacionales de contexto largo: los datos del autor muestran TTFT de 74,3 ms a 32K y 150,3 ms a 500K en multi-turno, adecuado para chat con historial extenso y baja latencia percibida.
- Investigación sobre edición de pesos y abliteración: el repositorio publica el recibo por tensor (`hybrid_bake_receipt.json`) y los datos de recall del indexador (`qsa_recall_hybrid.json`), lo que lo convierte en una referencia reproducible para estudiar técnicas de modificación quirúrgica de modelos.
- Evaluación de atención dispersa en producción: con Recall@2048 medido entre 76,78% y 90,35% en L15..L47 a 12K de contexto, sirve para estudiar el compromiso entre coste de atención y calidad en contextos largos.
- Despliegue en clústeres AMD ROCm: las configuraciones YAML para 2× R9700 con `TP=2` y caché KV BF16 permiten validar pipelines de inferencia sobre hardware AMD sin adaptar manualmente el stack.
- Procesamiento por lotes de alta concurrencia: el prefill medido de 5.822,4 tok/s a 8K y 4.373,2 tok/s a 1M en frío indica viabilidad para ingestas masivas de contexto largo en pipelines offline.
- Generación de código o matemáticas: no hay evidencia en la información disponible de que el modelo base o este derivado destaquen en estas tareas; no se recomienda como caso de uso principal sin evaluación propia.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados por el autor son de inferencia en su configuración de referencia (2× R9700, `.rad` IQR-V4, caché KV BF16):

| Metrica | Valor |
|---|---|
| Decode a 1.048.576 tokens (T=0,7) | 200,2 tok/s |
| Decode a 1.048.576 tokens (T=0) | 136,9 tok/s |
| Prefill en frío a 8K | 5.822,4 tok/s |
| Prefill en frío a 500K | 5.031,8 tok/s |
| Prefill en frío a 1M | 4.373,2 tok/s |
| TTFT multi-turno a 32K | 74,3 ms |
| TTFT multi-turno a 500K | 150,3 ms |
| VRAM libre por tarjeta a 1M | 10,69 GiB |
| Perplejidad 5 dominios (33.342 tokens) | 4,1431 vs 4,1423 del stock (+0,02%) |
| Tasa de rechazo | 0/44 (0,0%) |
| Pivotes suaves | 0/44 (0,0%) |
| Recall@2048 QSA a 12K (L15..L47) | 76,78%–90,35% (media 13 capas: 78,80%; pico L27: 90,35%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Pesos BF16 completos: unos 55,5 GiB en disco; para inferencia en BF16 se necesita VRAM equivalente más la caché KV, no cuantificada en la información disponible.
- Paquete `.rad` IQR-V4: 24,18 GiB en disco; el autor reporta que con 2× R9700 y contexto de 1M quedan 10,69 GiB libres por tarjeta.
- Paquete `.rad` BF16-X12: 46,90 GiB en disco.
- GPU de referencia: 2× AMD Radeon AI PRO R9700 (`gfx1201`) con ROCm, mediante el repositorio WANAB3/r9700x2-extreme.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el autor solo documenta el despliegue en R9700.
- Opciones de despliegue: Radiance (`.rad` + YAML, recomendado por el autor); `transformers` para los safetensors BF16; conversión a GGUF mencionada como posible, con la advertencia de que los 39 tensores del indexador QSA deben ignorarse o eliminarse del índice si el runtime no los soporta.
- Latencia y throughput: ver tabla de benchmarks (200,2 tok/s de decode a 1M y 4.373,2 tok/s de prefill a 1M en 2× R9700).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Hybrid-Supreme-QSA | 30B | hasta 1M (config. `.rad`) | Apache 2.0 | Derivado abliterado con QSA y DFlash-2; sin benchmarks estándar publicados |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | Apache 2.0 | Modelo base de Meta Superintelligence Labs; sin modificación de pesos |
| tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer | no disponible | no disponible | Apache 2.0 | Solo el indexador QSA (39 tensores, 105,6 MiB) |
| meta-models/Muse-Glimmer-1.5-30B-DFlash-2 | no disponible | no disponible | Apache 2.0 | Borrador especulativo para decodificación DFlash-2 |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar rechazos; esto implica que puede generar contenido sensible o inapropiado sin las salvaguardas del modelo base. No es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no hay evaluación publicada al respecto; el cambio de perplejidad es mínimo (+0,02%), pero no se han medido tasas de alucinación.
- La información de idiomas no está disponible, por lo que no se puede garantizar cobertura multilingüe.
- Los datos de calidad y rendimiento los publica el propio autor; no hay validación independiente ni benchmarks estándar (MMLU, HumanEval, etc.).
- La ventana de 1M tokens solo está documentada en la configuración `.rad` sobre 2× R9700; en `transformers` con safetensors el contexto efectivo no está especificado.
- El indexador QSA requiere soporte específico en el runtime; si se usa `transformers` o GGUF sin soporte QSA, los 39 tensores del indexador deben ignorarse o eliminarse del índice.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/WANAB3/Muse-Glimmer-1.5-30B-Hybrid-Supreme-QSA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- QSA Indexer: https://huggingface.co/tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer
- DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-DFlash-2
- Repositorio de inferencia: https://github.com/WANAB3/r9700x2-extreme
- Datos de recall QSA: `qsa_recall_hybrid.json` (en el repositorio del modelo)
- Recibo de edición de pesos: `hybrid_bake_receipt.json` (en el repositorio del modelo)
