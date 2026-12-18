# oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash

## Resumen

Qwen3.5-4B-ja-receipt-MMFlash es un drafter especulativo de cinco capas (`DFlashDraftModel`) desarrollado por Oneiron (`oneiron-dev`) para acelerar la inferencia de su modelo OCR japonés `oneiron-dev/Qwen3.5-4B-ja-receipt` en vLLM. No es un modelo generativo independiente: es un modelo auxiliar que predice tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el número de pasos de decodificación necesarios para extraer campos estructurados de recibos japoneses.

El repositorio pesa 1,1 GB y declara 537.427.200 parámetros en los metadatos del Hub, aunque la model card describe explícitamente una arquitectura de cinco capas que "toca" las capas 1, 8, 15, 22 y 29 del modelo base. La ganancia publicada es de 3,37x en velocidad de decodificación de un solo recibo (de 0,652 a 2,200 rec/s en BF16 con `k = 15` y `--async-scheduling` sobre una RTX 4090), manteniendo una paridad exacta de cuatro campos del 97,4% respecto al control sin drafter.

Es relevante ahora porque demuestra que el ajuste de los parámetros de servicio (`k = 15`, scheduling asíncrono) sobre los mismos pesos publicados aporta más rendimiento que reentrenar el drafter, y porque publica un benchmark reproducible con esquema JSON estricto (`xgrammar`) y decodificación greedy sobre 500 recibos held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlashDraftModel` de 5 capas (drafter especulativo sobre Qwen3.5-4B) |
| Parametros totales | 537.427.200 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); variante D-PACE v2 para pairing con target FP8 |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, sha256 prefijo `f18c0e50358802f9`) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo de cinco capas que extrae representaciones de las capas 1, 8, 15, 22 y 29 del modelo objetivo `Qwen3.5-4B-ja-receipt` para proponer tokens candidatos. El modelo objetivo los verifica en un solo paso de forward, de modo que la longitud media aceptada por paso alcanza 7,74 tokens con concurrencia `c = 1` y 8,14 con `c = 16`. La model card indica que la mejora respecto a la primera versión de la ficha (1,62 rec/s, 2,96x con `k = 7` sin scheduling asíncrono) proviene íntegramente de los ajustes de servicio y no de pesos nuevos.

Los datasets citados en las etiquetas son `llm-jp/jawildtext` (corpus japonés) y `raihan-js/invoice-check-jp` (facturas japonesas). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Existe una variante separada del drafter, denominada D-PACE v2 (sha256 prefijo `6a5ceb6209eb004a`), pensada para emparejarse con pesos objetivo en FP8 y que alcanza 2,600 rec/s a `c = 1` y 5,118 rec/s a `c = 16`.

## Capacidades

- Decodificación especulativa para el modelo objetivo `oneiron-dev/Qwen3.5-4B-ja-receipt` en vLLM.
- Aceleración de extracción de campos estructurados (KIE) de recibos japoneses bajo esquema JSON estricto con `xgrammar`.
- Compatibilidad con decodificación greedy (`temperature = 0`) y con `top_logprobs = 5` para calibración LTT en la misma pasada.
- Soporte de `--async-scheduling` y de longitudes de borrador configurables (`k = 15`).
- Emparejamiento con pesos objetivo en BF16 (`FLASH_ATTN`) y en FP8 (`TRITON_ATTN`).
- No es un modelo de propósito general: no genera texto libre, no hace tool calling ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Procesamiento masivo de recibos japoneses en producción: el drafter eleva el throughput de un solo recibo de 0,652 a 2,200 rec/s en BF16 sobre una RTX 4090, lo que permite procesar lotes de miles de documentos con una sola GPU consumer.
- Extracción de campos estructurados con esquema JSON estricto: al mantener la paridad exacta de cuatro campos en el 97,4% de los casos (fecha 100,0%, total 100,0%, impuesto 99,8%, emisor 97,6%), es adecuado para pipelines contables que exigen salida validada por `xgrammar`.
- Servicio de baja latencia con concurrencia moderada: con `c = 16` y FP8 más D-PACE v2 se alcanzan 5,118 rec/s con una latencia mediana de 2.755,6 ms por ronda, un 2,82x menor que el batching sin drafter a `c = 48`.
- Calibración de confianza en la misma pasada: la combinación con `top_logprobs = 5` permite mantener activa la calibración LTT sin penalizar el throughput, útil para sistemas que descartan documentos de baja confianza.
- Despliegue en infraestructura limitada: el pico de VRAM medido es de 21.980 MiB en BF16 con drafter y 22.864 MiB en FP8 con D-PACE v2, lo que cabe en una única GPU de 24 GB.
- Evaluación comparativa de estrategias de serving: el benchmark publicado con `--no-enable-prefix-caching` simétrico y tres rondas sirve como referencia reproducible para decidir entre drafter, batching asíncrono o FP8.

## Benchmarks y rendimiento

Resultados de `JO-149c-q4b-mmflash-v2-frontier-heldout` sobre 500 recibos held-out de `JaWildText TEST` (precisión, `c = 16`, `c = 24` y calibración) y 30 recibos para `c = 1` (tres rondas), en una RTX 4090, esquema JSON estricto con `xgrammar` y decodificación greedy:

| Configuracion de serving | Parse OK | `c = 1` mediana rec/s (dispersion) | `c = 1` vs BF16 | Batch (`c = 16`, o `c = 48` en la ultima fila) rec/s medio (dispersion) | `c = 24` rec/s | `tau` en vivo (`c = 1` / `c = 16`) | TEST ACR | Paridad exacta de cuatro campos | VRAM pico MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Qwen3.5-4B-ja-receipt` BF16 (sin drafter) | 499 / 500 | 0,652 (3,33%) | 1,00x | 3,234 (16,86%) | — | 1,00 / 1,00 | 48,6% | control | 20.514 |
| `Qwen3.5-4B-ja-receipt` BF16 + este drafter (`k = 15`, async) | 499 / 500 | 2,200 (8,14%) | 3,37x | 4,586 (0,06%) | 4,582 | 7,74 / 8,14 | 49,4% | 97,4% | 21.980 |
| `Qwen3.5-4B-ja-receipt` FP8 + drafter D-PACE v2 (`k = 15`, async) | 497 / 500 | 2,600 (7,69%) | 3,99x | 5,118 (0,06%) | 5,123 | 7,76 / 8,16 | 48,8% | 84,6% | 22.864 |
| `Qwen3.5-4B-ja-receipt` FP8 control async batch (`c = 48`) | 499 / 500 | — | — | 5,085 (0,08%) | — | 1,00 / 1,00 | 48,8% | 84,4% | 22.760 |

Notas publicadas: la precisión en los 500 recibos TEST es del 49,4% (247/500) con drafter frente al 48,6% (243/500) del control (0 aciertos solo sin drafter, 4 solo con drafter, McNemar bilateral `p = 0,125`). La ronda en frío de `c = 1` rinde 2,0396 rec/s frente a 0,6462 del control (3,16x). El control a `c = 16` sufrió carga transitoria de CPU en la primera ronda (2,961 rec/s, recuperando a 3,506 rec/s en la segunda); frente a esa ronda en reposo, los speedups son 1,31x para BF16 + drafter y 1,46x para FP8 + D-PACE v2. Con FP8 y D-PACE v2, la latencia mediana p50 de la primera ronda a `c = 16` es de 2.755,6 ms y a `c = 24` de 4.295,55 ms, frente a 7.769,15 ms del control sin drafter a `c = 48`.

## Requisitos de hardware

- VRAM pico medida: 21.980 MiB en BF16 con drafter y 22.864 MiB en FP8 con D-PACE v2, ambos sobre una RTX 4090 de 24 GB.
- GPU recomendadas: RTX 4090 (todos los benchmarks publicados se ejecutaron en una sola unidad). No hay datos publicados para A100, H100 ni otras GPU.
- Cabe en GPU consumer de 24 GB; no se ha medido en GPU de 16 GB o menos.
- Opciones de despliegue: vLLM con `FLASH_ATTN` para BF16 y `TRITON_ATTN` para FP8, `--async-scheduling`, `k = 15` y `--no-enable-prefix-caching` (este último aplicado de forma simétrica en todos los brazos del benchmark).
- Throughput y latencia: 2,200 rec/s a `c = 1` en BF16 + drafter (3,37x sobre 0,652 rec/s) y 5,118 rec/s a `c = 16` en FP8 + D-PACE v2; longitud media aceptada de 7,74 a 8,14 tokens por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash` (este drafter) | 537.427.200 | no disponible | 2,200 rec/s a `c = 1` en BF16; 3,37x sobre el control | Apache-2.0 | Hugging Face, 78 descargas |
| `oneiron-dev/Qwen3.5-4B-ja-receipt` (modelo objetivo) | no disponible | no disponible | 0,652 rec/s a `c = 1` sin drafter | no disponible en la informacion | Hugging Face |
| `FSCCS/Qwen3.5-4B-MMFlash` (modelo base del drafter) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Variante D-PACE v2 del drafter | no disponible | no disponible | 2,600 rec/s a `c = 1`; 5,118 rec/s a `c = 16` | Apache-2.0 (mismo repositorio) | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un drafter especulativo: no funciona de forma autónoma y requiere el modelo objetivo `oneiron-dev/Qwen3.5-4B-ja-receipt` en vLLM.
- La precisión de extracción sobre los 500 recibos TEST es del 49,4% (ACR), por lo que no es apto para extracción sin verificación humana o reglas de validación posteriores.
- En FP8 con D-PACE v2 la paridad exacta de cuatro campos cae al 84,6% frente al 97,4% en BF16, y los parse OK bajan a 497/500 (frente a 499/500 en BF16).
- El benchmark se ejecutó en una única RTX 4090 con `temperature = 0` y `--no-enable-prefix-caching`; no hay datos de generalización a otras GPU, otros esquemas JSON ni otros dominios de documentos.
- El control a `c = 16` presentó una dispersión del 16,86% por carga de CPU del host, por lo que las cifras de speedup en batching deben interpretarse con esa salvedad.
- La ventana de contexto del drafter no está documentada; el rendimiento con documentos largos o recibos de múltiples páginas no está medido.
- No se detallan sesgos conocidos ni evaluación multilingüe más allá de las etiquetas `ja` y `en`; los datos de entrenamiento citados son exclusivamente japoneses.
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende de pesos base cuyo régimen no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash
- Modelo objetivo: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt
- Modelo base del drafter: https://huggingface.co/FSCCS/Qwen3.5-4B-MMFlash
- Sitio del autor: https://oneiron.dev
- Dataset `llm-jp/jawildtext`: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset `raihan-js/invoice-check-jp`: https://huggingface.co/datasets/raihan-js/invoice-check-jp
