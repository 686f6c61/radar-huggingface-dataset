# oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash

## Resumen

LightOnOCR-3-4B-ja-receipt-MMFlash es un modelo borrador (draft model) de decodificación especulativa de cinco capas, desarrollado por Oneiron (oneiron-dev), diseñado para acelerar la inferencia de su modelo objetivo LightOnOCR-3-4B-ja-receipt y de su variante cuantizada LightOnOCR-3-4B-ja-receipt-W4A16 en tareas de OCR de recibos y facturas japonesas. No es un modelo generativo independiente, sino un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica, reduciendo la latencia de decodificación sin degradar la precisión.

El modelo se apoya en la arquitectura Qwen3.5 (base FSCCS/Qwen3.5-4B-MMFlash) y se ha entrenado on-policy dentro de vLLM para funcionar bajo decodificación con esquema JSON estricto (xgrammar) y sin caché del procesador multimodal. Su relevancia radica en que consigue aceleraciones de entre 3,70x y 4,92x en un único RTX 4090 sobre conjuntos de recibos japoneses reales (JaWildText) y facturas cualificadas (BizDocVQA), manteniendo la precisión del modelo objetivo y con una huella de memoria reducida (fichero safetensors de ~1 GB en BF16, cargado en FP8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlashDraftModel de 5 capas (borrador especulativo sobre base Qwen3.5) |
| Parametros totales | 537.427.200 (metadatos del Hub); 58 tensores canónicos BF16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos canónicos), FP8 (carga en runtime con `"quantization": "fp8"`) |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.074.860.544 bytes, sha256 prefijo `3d0f7bba02e4be80`) |

## Arquitectura y entrenamiento

El modelo es un `DFlashDraftModel` de cinco capas que actúa como borrador especulativo (speculative decoding) para los modelos objetivo LightOnOCR-3-4B-ja-receipt (BF16 y W4A16-g128 Marlin). Se entrenó on-policy en vLLM, lo que significa que el borrador se ajustó con las distribuciones de tokens generadas por el propio modelo objetivo bajo las condiciones reales de decodificación (esquema JSON estricto con xgrammar, sin caché de prefijos ni caché del procesador multimodal). El checkpoint contiene 58 tensores BF16 canónicos y se carga en FP8 en tiempo de ejecución para reducir el consumo de VRAM.

Los datasets citados en la model card son `llm-jp/jawildtext` (recibos japoneses reales) y `raihan-js/invoice-check-jp` (facturas japonesas). El modelo está pensado para funcionar con `k = 15` tokens candidatos por paso, con atención `FLASH_ATTN` o `TRITON_ATTN` según la variante del objetivo, y con `--async-scheduling` activado. La innovación técnica principal es la combinación de decodificación especulativa con el framework MMFlash de Oneiron sobre un objetivo multimodal de OCR, logrando longitudes medias aceptadas (tau) cercanas a 9,3-9,6 tokens por paso.

## Capacidades

- Decodificación especulativa para OCR multimodal de recibos y facturas japonesas (no genera texto por sí solo; acelera al modelo objetivo).
- Aceleración de inferencia bajo esquema JSON estricto (xgrammar) con `temperature = 0`.
- Compatibilidad con objetivos en BF16, FP8 online y W4A16-g128 Marlin.
- Soporte de procesamiento multimodal sin caché del procesador (`--mm-processor-cache-gb 0`).
- Funcionamiento en modo single-stream (`c = 1`) y batched (`c = 16`, `c = 24`).
- Integración con vLLM mediante `--async-scheduling` y atención `FLASH_ATTN` / `TRITON_ATTN`.
- Idiomas: japonés (ja) e inglés (en).

## Casos de uso

- Procesamiento masivo de recibos japoneses en producción: el borrador acelera la lectura de recibos `2-View` de JaWildText de 0,4951 a 1,8337 rec/s en BF16 (`c = 1`) y de 2,846 a 3,8471 rec/s en batch (`c = 16`), lo que reduce coste por documento en pipelines de digitalización contable.
- Extracción de campos estructurados de facturas cualificadas (適格請求書): sobre BizDocVQA `1-View`, el borrador eleva el throughput de 0,5319 a 2,0415 rec/s en BF16 y alcanza 4,4964 rec/s en `c = 16`, manteniendo un 74,56% de ACR y un 100% de paridad exacta en los cuatro campos.
- Despliegue en GPU de consumo única: todo el benchmark se ejecutó en un solo RTX 4090, por lo que el borrador permite servir OCR japonés de alta precisión en hardware asequible sin renunciar a la latencia.
- Sistemas de verificación fiscal o auditoría documental: la paridad exacta de los cuatro campos (fecha, total, impuesto, número) superior al 98,8% en recibos y 100% en facturas BF16 hace viable su uso en flujos donde un error de importe es crítico.
- Integración en servidores vLLM existentes: al ser un borrador compatible con `--async-scheduling`, `FLASH_ATTN` y `TRITON_ATTN`, se puede añadir a un despliegue vLLM ya operativo sin cambiar el modelo objetivo.
- Escenarios de bajo presupuesto de VRAM: la carga en FP8 del borrador (~1 GB de safetensors) permite combinarlo con objetivos W4A16-g128 Marlin, logrando 4,71x de aceleración en recibos y 4,92x en facturas con un consumo reducido.
- Procesamiento batch de alto volumen: con `c = 24` se alcanzan 3,8580 rec/s en recibos BF16 y 3,9979 rec/s con objetivo W4A16, útil para cargas nocturnas de digitalización.

## Benchmarks y rendimiento

Los datos provienen de la certificación held-out `JO-168-lo4b-w4a16-mmflash-v3b-heldout-cert`, ejecutada en un único RTX 4090 con `temperature = 0`, esquema JSON estricto (xgrammar), `--no-enable-prefix-caching` y `--mm-processor-cache-gb 0`.

Recibos japoneses reales (JaWildText TEST, n = 500, 2-View):

| Objetivo | c = 1 (rec/s) | Aceleración c = 1 | c = 16 (rec/s) | Aceleración c = 16 | Precisión TEST | Paridad 4 campos |
|---|---|---|---|---|---|---|
| BF16 | 0,4951 -> 1,8337 | 3,70x | 2,846 -> 3,8471 | 1,35x | 49,6% (248/500) | 98,8% |
| FP8 online | 2,1432 | 4,33x | 4,2957 | 1,51x | 50,0% (250/500) | 89,8% |
| W4A16-g128 Marlin | 2,3296 | 4,71x | 3,9875 | no disponible | 49,2% (246/500) | 89,0% |

Facturas cualificadas japonesas (BizDocVQA, n = 114, 1-View):

| Objetivo | c = 1 (rec/s) | Aceleración c = 1 | c = 16 (rec/s) | Aceleración c = 16 | ACR | Paridad 4 campos |
|---|---|---|---|---|---|---|
| BF16 | 0,5319 -> 2,0415 | 3,84x | 3,1885 -> 4,4964 | 1,41x | 74,56% (85/114) | 100,0% |
| FP8 online | 2,3600 | 4,44x | 5,0298 | 1,58x | 75,44% (86/114) | 99,12% |
| W4A16-g128 Marlin | 2,6192 | 4,92x | 4,6833 | 1,47x | 78,07% (89/114) | 96,49% |

Otros datos destacados: longitud media aceptada (tau) de 9,5327 en BF16 `c = 1` (recibos) y 9,5621 en BizDocVQA BF16 `c = 1`; reducción de decodificación de 1765,96 ms a 165,9 ms con W4A16 (10,64x de speedup en decode); McNemar p = 1,0 en BF16 recibos y BizDocVQA, lo que indica ausencia de degradación estadísticamente significativa.

## Requisitos de hardware

- VRAM estimada: ~1 GB para el borrador en BF16 (safetensors de 1.074.860.544 bytes); menor en carga FP8. Se suma a la VRAM del modelo objetivo LightOnOCR-3-4B-ja-receipt (~4B parámetros en BF16 o su variante W4A16).
- GPU recomendada: RTX 4090 (todos los benchmarks se ejecutaron en una sola unidad). No se han publicado resultados en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, en RTX 4090; no hay datos para GPU con menos VRAM.
- Opciones de despliegue: vLLM con `--async-scheduling`, atención `FLASH_ATTN` o `TRITON_ATTN`, carga del borrador con `"quantization": "fp8"`, `--no-enable-prefix-caching` y `--mm-processor-cache-gb 0`.
- Latencia y throughput: hasta 1,8337 rec/s (BF16 c = 1) y 3,8471 rec/s (BF16 c = 16) en recibos; 2,0415 rec/s (BF16 c = 1) y 4,4964 rec/s (BF16 c = 16) en facturas; 15,07 ms/step en BF16 recibos y 8,81 ms/step en W4A16 recibos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Aceleración / función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-4B-ja-receipt-MMFlash (este) | 537.427.200 (borrador) | no disponible | 3,70x-4,92x en OCR japonés | Apache-2.0 | Hugging Face (oneiron-dev) |
| LightOnOCR-3-4B-ja-receipt (objetivo BF16) | ~4B (según nombre) | no disponible | Modelo objetivo sin borrador | Apache-2.0 (asumida, no confirmada en la información) | Hugging Face (oneiron-dev) |
| LightOnOCR-3-4B-ja-receipt-W4A16 (objetivo cuantizado) | ~4B (según nombre) | no disponible | Objetivo W4A16-g128 Marlin | no disponible | Hugging Face (oneiron-dev) |

No se dispone de información sobre otros borradores especulativos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo LightOnOCR-3-4B-ja-receipt o su variante W4A16 para generar texto; por sí solo no produce salidas útiles.
- Los benchmarks se limitaron a un único RTX 4090; no hay datos de escalado en A100, H100 ni en configuraciones multi-GPU.
- La precisión absoluta del sistema completo es moderada: 49,6% en recibos JaWildText TEST y 74,56% en BizDocVQA BF16, por lo que no es apto para extracción sin verificación en flujos críticos.
- La paridad exacta de los cuatro campos baja al 89,0% en W4A16 (recibos) y al 96,49% en W4A16 (facturas), lo que implica riesgo de errores en importes o fechas con objetivos cuantizados.
- El modelo está especializado en japonés (ja) e inglés (en); no se ha evaluado en otros idiomas.
- Requiere configuración específica de vLLM (`--async-scheduling`, `--no-enable-prefix-caching`, `--mm-processor-cache-gb 0`, cuantización FP8 del borrador); no se ha validado en otros motores de inferencia como llama.cpp u Ollama.
- La licencia Apache-2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datasets de entrenamiento (llm-jp/jawildtext, raihan-js/invoice-check-jp) que puedan afectar a la redistribución.
- No se han publicado datos sobre sesgos, alucinación en texto libre ni comportamiento fuera del dominio de recibos y facturas japonesas.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash
- Modelo objetivo BF16: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt
- Modelo objetivo W4A16: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-W4A16
- Modelo base: https://huggingface.co/FSCCS/Qwen3.5-4B-MMFlash
- Dataset JaWildText: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset invoice-check-jp: https://huggingface.co/datasets/raihan-js/invoice-check-jp
- Web del autor: https://oneiron.dev
