# oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash

## Resumen

Qwen3.5-4B-ja-receipt-MMFlash es un modelo drafter especulativo de cinco capas (`DFlashDraftModel`) desarrollado por Oneiron (`oneiron-dev`) para acelerar la inferencia de `oneiron-dev/Qwen3.5-4B-ja-receipt`, un modelo Qwen3.5 de 4B especializado en OCR de recibos japoneses. No es un modelo generativo autonomo: es un borrador que propone tokens que el modelo objetivo valida, reduciendo el coste por token en decodificacion autoregresiva bajo esquema JSON estricto.

El modelo resuelve el cuello de botella de latencia en extraccion de campos estructurados (`date`, `total`, `tax`, `issuer`) a partir de imagenes de recibos en japones. Segun la model card, con los mismos pesos BF16 publicados y ajustando la longitud de borrador de `k = 7` a `k = 15` junto con `--async-scheduling`, la velocidad de decodificacion de un recibo individual en una RTX 4090 pasa de `0.652 rec/s` a `2.200 rec/s` (`3.37x`), y hasta `2.600 rec/s` (`3.99x`) combinando pesos objetivo en FP8 con una variante D-PACE v2 del drafter.

Es relevante ahora porque demuestra que el ajuste de configuracion de servicio (longitud de borrador, scheduling asincrono, cuantizacion del objetivo) puede aportar mas rendimiento que reentrenar pesos, y porque publica un benchmark reproducible sobre el split de test de `JaWildText receipt_kie` con metricas de precision, paridad de campos y VRAM pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas (`DFlashDraftModel`), drafter especulativo para Qwen3.5-4B |
| Parametros totales | 537.427.200 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); FP8 solo en el modelo objetivo en los experimentos reportados |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, sha256 prefijo `f18c0e50358802f9`) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo de cinco capas basado en `DFlashDraftModel`, adaptado para servir como borrador de `oneiron-dev/Qwen3.5-4B-ja-receipt` en vLLM. En decodificacion especulativa, el drafter propone `k` tokens por paso que el modelo objetivo verifica en paralelo; la longitud media aceptada reportada es de `7.74` tokens por paso con `c = 1` y `8.14` con `c = 16`, lo que explica la ganancia de velocidad sin cambios en los pesos.

Los datos de entrenamiento del drafter no se detallan en la informacion disponible. La model card cita como datasets asociados `llm-jp/jawildtext` y `raihan-js/invoice-check-jp`, y el modelo base es `FSCCS/Qwen3.5-4B-MMFlash` junto con `oneiron-dev/Qwen3.5-4B-ja-receipt`. No se especifica numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la variante D-PACE v2 del drafter (sha256 prefijo `6a5ceb6209eb004a`), que se usa junto con pesos objetivo en FP8 y `TRITON_ATTN` para alcanzar `2.600 rec/s` a `c = 1` y `5.118 rec/s` a `c = 16`.

## Capacidades

- Decodificacion especulativa para el modelo objetivo `Qwen3.5-4B-ja-receipt` en vLLM, con `k = 15` y `--async-scheduling`.
- Extraccion de campos estructurados de recibos japoneses: `date`, `total`, `tax` e `issuer`, bajo esquema JSON estricto con `xgrammar`.
- Soporte de `top_logprobs = 5` para calibracion LTT en la misma pasada de inferencia.
- Compatibilidad con atencion `FLASH_ATTN` (BF16) y `TRITON_ATTN` (FP8).
- Soporte de batching: `c = 16`, `c = 24` y `c = 48` reportados en el benchmark.
- Idiomas: japones e ingles (heredados del modelo objetivo y de los datasets citados).
- No es un modelo de proposito general: no genera texto libre ni mantiene conversaciones por si mismo; su funcion es proponer tokens para el modelo objetivo.

## Casos de uso

- Digitalizacion masiva de recibos japoneses: el drafter acelera la extraccion de los cuatro campos (`date`, `total`, `tax`, `issuer`) con `97.4%` de paridad exacta de cuatro campos frente al control BF16, lo que permite procesar lotes de facturas en menos tiempo en una sola GPU.
- Procesamiento por lotes en servidor con una RTX 4090: a `c = 16` el sistema alcanza `4.586 rec/s` con `0.06%` de dispersion entre rondas, adecuado para pipelines nocturnos de contabilidad.
- Servicio de baja latencia por recibo individual: a `c = 1` la mediana es `2.200 rec/s` (`455 ms` por recibo aproximadamente), util para interfaces donde el usuario sube una foto y espera el resultado en menos de un segundo.
- Despliegue con cuantizacion FP8 y D-PACE v2: `5.118 rec/s` a `c = 16` con latencia mediana de `2755.6 ms` por ronda, `2.82x` menor que el control FP8 sin drafter a `c = 48`, para maximizar throughput con VRAM limitada (`22864 MiB` pico).
- Extraccion con calibracion de confianza: al mantener `top_logprobs = 5` en la misma pasada, se pueden filtrar recibos con baja confianza para revision humana sin una segunda llamada al modelo.
- Integracion en pipelines de contabilidad o ERP: el esquema JSON estricto con `xgrammar` garantiza salida parseable (`499/500` parse OK en BF16 con drafter), reduciendo reintentos y logica de reparacion.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el benchmark publicado con `k = 7` frente a `k = 15` y con y sin `--async-scheduling` sirve como referencia reproducible para ingenieros que ajustan vLLM.

## Benchmarks y rendimiento

Resultados del run `JO-149c-q4b-mmflash-v2-frontier-heldout` en una RTX 4090, con esquema JSON estricto (`xgrammar`), `--no-enable-prefix-caching` simetrico y decodificacion greedy (`temperature = 0`). Precision, `c = 16`, `c = 24` y calibracion sobre los `500` recibos del split TEST de `JaWildText`; velocidades `c = 1` en tres rondas sobre `30` recibos.

| Configuracion de servicio | Parse OK | `c = 1` mediana rec/s (dispersion) | `c = 1` vs BF16 | Batch (`c = 16`, o `c = 48` en la ultima fila) media rec/s (dispersion) | `c = 24` rec/s | `tau` en vivo (`c = 1` / `c = 16`) | TEST ACR | Paridad exacta de cuatro campos | VRAM pico MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Qwen3.5-4B-ja-receipt` BF16 (sin drafter) | 499 / 500 | 0.652 (3.33%) | 1.00x | 3.234 (16.86%) | — | 1.00 / 1.00 | 48.6% | control | 20514 |
| `Qwen3.5-4B-ja-receipt` BF16 + este drafter (`k = 15`, async) | 499 / 500 | 2.200 (8.14%) | 3.37x | 4.586 (0.06%) | 4.582 | 7.74 / 8.14 | 49.4% | 97.4% | 21980 |
| `Qwen3.5-4B-ja-receipt` FP8 + drafter D-PACE v2 (`k = 15`, async) | 497 / 500 | 2.600 (7.69%) | 3.99x | 5.118 (0.06%) | 5.123 | 7.76 / 8.16 | 48.8% | 84.6% | 22864 |
| `Qwen3.5-4B-ja-receipt` FP8 control async batch (`c = 48`) | 499 / 500 | — | — | 5.085 (0.08%) | — | 1.00 / 1.00 | 48.8% | 84.4% | 22760 |

Datos adicionales reportados:

- Precision ACR en los `500` recibos TEST: `49.4%` (`247/500`) con drafter frente a `48.6%` (`243/500`) del control; `0` aciertos solo sin drafter, `4` solo con drafter, McNemar bilateral `p = 0.125`.
- Paridad exacta de cuatro campos: `date` `100.0%`, `total` `100.0%`, `tax` `99.8%`, `issuer` `97.6%`.
- Ronda uno en frio: `2.0396 rec/s` con drafter BF16 frente a `0.6462 rec/s` del control (`3.16x`); con FP8 + D-PACE v2, `2.4182 rec/s` (`3.74x`).
- Latencia p50 extremo a extremo en ronda uno: `2755.6 ms` a `c = 16` y `4295.55 ms` a `c = 24` con FP8 + D-PACE v2; `7769.15 ms` en el control FP8 a `c = 48`.
- La ganancia frente a la primera tarjeta (`1.62 rec/s`, `2.96x` a `k = 7` sin scheduling asincrono, run `JO-139b`) procede de la configuracion de servicio, no de nuevos pesos.
- Control `c = 16` con carga transitoria de CPU en la primera ronda: `2.961 rec/s` en ronda uno y `3.506 rec/s` en ronda dos; frente a la ronda tranquila, los speedups son `1.31x` (BF16 + drafter) y `1.46x` (FP8 + D-PACE v2).

## Requisitos de hardware

- VRAM pico medida en el benchmark: `21980 MiB` con BF16 + este drafter y `22864 MiB` con FP8 + D-PACE v2, en una unica GPU.
- GPU de referencia: una RTX 4090 (24 GB). El sistema completo (modelo objetivo 4B mas drafter) cabe en una GPU de consumo de 24 GB, aunque el margen es estrecho (`21980 MiB` de pico).
- GPU recomendadas para produccion: RTX 4090 (validada), A100 40/80 GB o H100 para mayor margen de memoria y batching; no hay mediciones publicadas en estas GPU.
- Opciones de despliegue: vLLM con `FLASH_ATTN` (BF16) o `TRITON_ATTN` (FP8), `--async-scheduling`, `--no-enable-prefix-caching` y esquema JSON con `xgrammar`. No se mencionan llama.cpp, Ollama ni TGI.
- Throughput y latencia: `2.200 rec/s` a `c = 1` y `4.586 rec/s` a `c = 16` en BF16; `2.600 rec/s` a `c = 1`, `5.118 rec/s` a `c = 16` y `5.123 rec/s` a `c = 24` en FP8 con D-PACE v2.
- El drafter en si es pequeno (`537.427.200` parametros, repo de `1.1 GB`), por lo que el grueso de la VRAM corresponde al modelo objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-ja-receipt-MMFlash (este drafter) | 537,4 M | no disponible | `2.200 rec/s` a `c = 1`, `4.586 rec/s` a `c = 16` (BF16 + drafter) | Apache-2.0 | Hugging Face, `oneiron-dev` |
| Qwen3.5-4B-ja-receipt (sin drafter) | no disponible | no disponible | `0.652 rec/s` a `c = 1`, `3.234 rec/s` a `c = 16` | Apache-2.0 | Hugging Face, `oneiron-dev` |
| Qwen3.5-4B-ja-receipt + drafter D-PACE v2 (FP8) | no disponible | no disponible | `2.600 rec/s` a `c = 1`, `5.118 rec/s` a `c = 16` | Apache-2.0 | Hugging Face, `oneiron-dev` |
| FSCCS/Qwen3.5-4B-MMFlash (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face, `FSCCS` |

La comparativa se limita a variantes del mismo modelo objetivo porque no se dispone de datos de otros drafters especulativos para OCR de recibos japoneses en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no funciona de forma autonoma: requiere `oneiron-dev/Qwen3.5-4B-ja-receipt` como modelo objetivo en vLLM. Usarlo con otro modelo objetivo no esta validado.
- Precision absoluta limitada: `49.4%` de ACR en el split TEST de `JaWildText`, aunque la paridad exacta de cuatro campos con el control es del `97.4%`. La mejora sobre el control no es estadisticamente significativa (`p = 0.125`).
- El drafter no mejora la precision; su funcion es acelerar. Cualquier error del modelo objetivo se mantiene.
- Con FP8 + D-PACE v2 la paridad exacta de cuatro campos baja al `84.6%` y el parse OK a `497/500`, frente a `499/500` en BF16.
- La ventana de contexto no esta documentada; el rendimiento en recibos largos o con muchas lineas de detalle no esta medido.
- Idiomas limitados a japones e ingles; no hay evaluacion en castellano ni en otros idiomas.
- El benchmark se ejecuto con `temperature = 0` y esquema JSON estricto; el comportamiento con muestreo estocastico o texto libre no esta reportado.
- La dispersion de `c = 1` en BF16 con drafter es del `8.14%`, mayor que la del control (`3.33%`), por lo que la latencia individual puede variar.
- La medicion del control `c = 16` se vio afectada por carga de CPU en el host; las cifras de speedup frente a la media del control estan sesgadas al alza (`1.42x` y `1.58x` brutos frente a `1.31x` y `1.46x` con host tranquilo).
- Licencia Apache-2.0: permite uso comercial, pero el modelo objetivo y los datasets asociados (`llm-jp/jawildtext`, `raihan-js/invoice-check-jp`) deben verificarse por separado antes de desplegar en produccion.
- Repositorio con 53 descargas y 0 likes en el momento de la consulta: ecosistema de soporte y comunidad muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash
- Modelo objetivo: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt
- Modelo base: https://huggingface.co/FSCCS/Qwen3.5-4B-MMFlash
- Sitio del autor: https://oneiron.dev
- Dataset `llm-jp/jawildtext`: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset `raihan-js/invoice-check-jp`: https://huggingface.co/datasets/raihan-js/invoice-check-jp
- Repositorio vLLM: https://github.com/vllm-project/vllm
