# Xylolabs/chronos-3-tiny-Tenstorrent-Tensix

## Resumen

Chronos-3-tiny para Tenstorrent Tensix es una exportación cuantizada del modelo de forecasting de series temporales `amazon/chronos-3-tiny`, publicada por Xylolabs. El repositorio no contiene el modelo original en FP16, sino dos carpetas con pesos empaquetados en tiles de Tensix (`bfp4-packed/` y `bfp8-packed/`) listos para ejecutarse en NPUs de Tenstorrent mediante `tensix-runner` y las librerías `tt-metal`/`ttnn`.

El problema que resuelve es la ejecución de un modelo de predicción de series temporales sobre hardware de Tenstorrent (Blackhole, Wormhole) con precisión de bloque flotante (`bfloat4_b` y `bfloat8_b`), algo que el checkpoint original en FP16 no permite directamente. La relevancia está en que demuestra una ruta de cuantización GPTQ específica para el formato de tiles de Tensix, con tamaños de 35,16 MiB y 37,41 MiB y latencias de decenas de milisegundos en un chip Blackhole p300c.

El pipeline declarado es `time-series-forecasting`, la licencia es Apache 2.0 (heredada del modelo base) y el repositorio se publicó el 6 de diciembre de 2026, con actualizaciones el 12 y el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base de forecasting de series temporales; el export describe un encoder con atención y FFN) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (FFN) y `bfloat8_b` (atención del encoder), con cabeza cuantílica y resto en `bf16`; empaquetado en tiles Tensix |
| Idiomas soportados | No disponible (modelo numérico de series temporales, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`tensix_pack.json`, `quant4.json`), no GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo base es `amazon/chronos-3-tiny`, un modelo de forecasting de series temporales. La exportación de Xylolabs no reentrena el modelo: aplica cuantización GPTQ con calibración sobre series sintéticas generadas por el propio exportador (receta `chronos3-synthetic-v1`, licencia CC0-1.0) y reorganiza los pesos en el formato de tiles de Tensix.

Según la model card, la variante `bfp4-packed/` usa `bfloat8_b` en la atención del encoder y `bfloat4_b` en el FFN, dejando la cabeza cuantílica y el resto en `bf16`; la variante `bfp8-packed/` usa `bfloat8_b` tanto en atención como en FFN. Las matrices cuantizadas se almacenan como tiles TT-NN y se desempaquetan a `bf16` mediante `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`. No se detalla el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO.

## Capacidades

- Predicción de series temporales univariadas y multivariadas mediante la columna `series_id` opcional del CSV de entrada.
- Generación de cuantiles (cabeza cuantílica) para intervalos de predicción, no solo un punto estimado.
- Forecasting con horizonte configurable (el ejemplo de benchmark usa horizonte 24 sobre AirPassengers con ventana de 120 puntos).
- Ejecución en NPUs Tenstorrent Tensix (Blackhole p300c validado; Wormhole mencionado como marca del fabricante).
- Inferencia por lotes (batch 32 medido en los benchmarks).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Predicción de demanda en retail: el modelo recibe una serie histórica en CSV con columna `value` y opcionalmente `series_id`, y devuelve un horizonte de 24 pasos; encaja en entornos donde ya se dispone de hardware Tenstorrent y se quiere evitar CPU/GPU.
- Monitorización de métricas de infraestructura: forecasting de series de latencia o uso de CPU por servicio, aprovechando el batch 32 para predecir muchas series simultáneamente en 31,3 ms (variante `bfp4-packed`).
- Planificación energética: predicción de consumo eléctrico por contador a partir de series históricas, con cuantiles para dimensionar márgenes de seguridad.
- Control de inventario y logística: estimación de rotación de stock por referencia usando `series_id` para procesar múltiples SKUs en una sola pasada.
- Evaluación de modelos de forecasting en investigación: el export sirve para comparar la degradación de precisión entre `bfloat4_b` y `bfloat8_b` (MAE 34,41 frente a 42,75 y MASE 1,2044 frente a 1,4960 en AirPassengers).
- Integración en pipelines de borde con NPU: despliegue en TT-QuietBox 2 o sistemas con Blackhole p300c donde el consumo energético o la disponibilidad de GPU no permiten usar PyTorch en CUDA.
- Prototipado de cuantización específica para Tensix: uso de `tensix-bfp-gptq` y `tensix-runner` como referencia para exportar otros modelos al formato de tiles.

## Benchmarks y rendimiento

Medidos en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) sobre AirPassengers con ventana 120 y horizonte 24, mediante `tensix-runner forecast`:

| Carpeta | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 9,3 | 10,0 | 31,3 | 34,41 | 1,2044 | 0,3 |
| `bfp8-packed/` | 16,5 | 18,4 | 42,6 | 42,75 | 1,4960 | 0,2 |

No se han publicado resultados de benchmarks del modelo base `amazon/chronos-3-tiny` en FP16 en la información disponible, por lo que no se puede cuantificar la pérdida exacta frente al original.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c validado; Wormhole no validado en la información disponible).
- Tamaño en disco: 35,16 MiB (`bfp4-packed/`) y 37,41 MiB (`bfp8-packed/`).
- No se indica VRAM ni memoria de dispositivo necesaria; el modelo se ejecuta en la NPU, no en GPU convencional.
- No cabe ni está pensado para GPU consumer (RTX 4090, etc.) en su formato actual: los pesos están empaquetados en tiles Tensix y requieren `tensix_bfp.packed` para desempaquetar a `bf16`.
- Despliegue: `tensix-runner` (commit `e4361257` o posterior), con `ttnn 0.83.0` en los benchmarks; descarga vía `hf download` con `--include "bfp4-packed/*"`.
- Latencia: 9,3 ms de mediana por inferencia en `bfp4-packed/` y 16,5 ms en `bfp8-packed/`; throughput batch-32 de 31,3 ms y 42,6 ms respectivamente.
- Tiempo de carga: 0,3 s (`bfp4-packed/`) y 0,2 s (`bfp8-packed/`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/chronos-3-tiny-Tenstorrent-Tensix (`bfp4-packed`) | No disponible | No disponible | MAE 34,41 / MASE 1,2044 en AirPassengers; 9,3 ms mediana en Blackhole p300c | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| Xylolabs/chronos-3-tiny-Tenstorrent-Tensix (`bfp8-packed`) | No disponible | No disponible | MAE 42,75 / MASE 1,4960; 16,5 ms mediana | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| amazon/chronos-3-tiny (base, FP16) | No disponible | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de forecasting comparables (por ejemplo, familias Chronos, TimesFM o Moirai) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio solo contiene pesos empaquetados en tiles Tensix; no es utilizable con PyTorch, vLLM, llama.cpp ni Ollama sin el toolchain de Tenstorrent (`tensix-runner`, `ttnn`, `tensix-bfp-gptq`).
- Requiere `tensix-runner` en el commit `e4361257` o posterior; versiones anteriores no son compatibles.
- La cuantización introduce degradación medible: `bfp4-packed` tiene mejor MAE y MASE que `bfp8-packed` en el benchmark publicado, lo que sugiere que la calibración GPTQ compensa la menor precisión nominal, pero no hay comparación con el modelo FP16 original.
- Los benchmarks se han medido en un único dataset (AirPassengers) y un único chip (Blackhole p300c); no hay evidencia de generalización a otras series o hardware.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe porque el modelo opera sobre datos numéricos, no texto.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El tamaño del repositorio figura como 0.0 GB en los metadatos de Hugging Face, lo que puede indicar que los pesos no están subidos o que el recuento no se ha actualizado; conviene verificar la descarga antes de integrarlo en producción.
- No se especifica la longitud de contexto ni el número de parámetros del modelo base, datos necesarios para dimensionar cargas de trabajo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-tiny-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-tiny
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Recursos gráficos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
