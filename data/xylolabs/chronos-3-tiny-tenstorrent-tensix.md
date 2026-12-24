# Xylolabs/chronos-3-tiny-Tenstorrent-Tensix

## Resumen

Xylolabs/chronos-3-tiny-Tenstorrent-Tensix es una exportación cuantizada de amazon/chronos-3-tiny, un modelo de series temporales de Amazon, adaptada específicamente para su ejecución en las NPU Tensix de Tenstorrent mediante el stack tt-metal/ttnn y el runtime tensix-runner (v0.2.0 o superior). El modelo original se ha convertido a formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) propietarios de la arquitectura Tensix, lo que permite desplegar un modelo de forecasting sobre hardware centrado en eficiencia energética en lugar de GPU convencionales.

El repositorio ofrece dos variantes de precisión empaquetadas en formato de tiles Tensix: bfp4-packed (atención del codificador en bfloat8_b, FFN en bfloat4_b) de 35,16 MiB, y bfp8-packed (atención y FFN en bfloat8_b) de 37,41 MiB. La cuantización se ha realizado mediante PTQ con GPTQ y datos sintéticos de calibración generados por el propio exportador (receta chronos3-synthetic-v1, con licencia CC0-1.0).

La relevancia actual del modelo radica en que demuestra la viabilidad de ejecutar tareas de forecasting de series temporales con cuantización agresiva (bfloat4_b) sobre aceleradores no-GPU de bajo consumo (27-30 W en Blackhole p300c), con latencias medias inferiores a 10 ms para horizontes de 24 pasos. El repositorio fue creado el 6 de diciembre de 2026 y actualizado el 23 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Chronos-3-tiny de Amazon; arquitectura exacta no detallada en la información proporcionada) |
| Parametros totales | No disponible (tamaño del repo: 0.0 GB; artefactos empaquetados: 35,16 MiB y 37,41 MiB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible; en la evaluación de Blackhole p300c se usa ventana de entrada 120 -> horizonte 24 |
| Tipos de cuantizacion | bfloat4_b (block floating point 4 bits), bfloat8_b (block floating point 8 bits), bf16 para cabeza cuantil y resto |
| Idiomas soportados | No disponibles (modelo numérico de series temporales, no textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json) que se desempaquetan a bf16 mediante tensix_bfp.packed; no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada del modelo base amazon/chronos-3-tiny, almacenado originalmente en FP16. La arquitectura exacta del modelo base (tipo transformer, número de capas, dimensión, etc.) no se detalla en la información proporcionada; únicamente se identifican componentes internos: un "encoder" con bloques de atención y FFN, y una "quantile head" (cabeza cuantil) que permanece en bf16 en ambas variantes exportadas.

El proceso de cuantización es un PTQ con GPTQ aplicado sobre matrices que se almacenan en tiles TT-NN Tensix. La variante bfp4-packed cuantiza la atención del encoder a bfloat8_b y el FFN a bfloat4_b; la bfp8-packed cuantiza tanto atención como FFN a bfloat8_b. La calibración de GPTQ usa series temporales sintéticas generadas por el propio exportador bajo la receta chronos3-synthetic-v1 (licencia CC0-1.0). No se especifican datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) porque no están disponibles en la información proporcionada.

Las innovaciones técnicas destacables son: el uso de block floating point (bfloat4_b/bfloat8_b) para reducir huella de memoria manteniendo precisión aceptable en forecasting, el empaquetado específico para tiles Tensix (tensix_pack.json, quant4.json), y la compatibilidad con tensix-runner v0.2.0+ que gestiona la ejecución en NPU Blackhole/Wormhole.

## Capacidades

- Predicción de series temporales univariadas y multivariadas (pipeline tag: time-series-forecasting).
- Forecasting con ventana de entrada y horizonte configurable (en el benchmark se usa 120 -> 24; el horizonte se pasa como argumento `--horizon`).
- Probabilístico: la presencia de "quantile head" indica salida por cuantiles (no solo punto estimado).
- Soporte de múltiples series en un mismo fichero CSV (columna opcional `series_id`).
- Procesamiento por lotes: el benchmark incluye un resultado Batch-32 (31,9 ms en bfp4-packed y 29,7 ms en bfp8-packed).
- No se documentan capacidades de generación de texto, código, matemáticas conversacionales, visión, tool calling ni razonamiento multi-paso; el modelo está especializado en series temporales.

## Casos de uso

- Planificación de demanda en retail e inventarios: el modelo puede predecir la demanda futura en ventanas de horizonte 24 a partir de 120 observaciones históricas, con latencia media inferior a 10 ms en Blackhole p300c, lo que permite ejecutar forecasting por SKU en tiempo casi real.
- Monitorización de infraestructura y capacidad: forecasting de métricas de CPU, memoria, tráfico de red u otros indicadores operativos con ventana fija, aprovechando el bajo consumo energético (27-30 W) para despliegues prolongados sin GPU.
- Predicción de series financieras o de consumo energético: el soporte de salida por cuantiles permite estimar intervalos de predicción además del punto medio, útil para gestión de riesgo o dimensionamiento de reservas.
- Ejecución en entornos de borde (edge) sobre NPU Tensix: con 35-37 MiB de peso, el modelo cabe en memoria de un chip Tensix y puede desplegarse en gateways o dispositivos remotos usando tensix-runner sin dependencia de CUDA.
- Evaluación de precisión en cuantización agresiva: investigadores pueden comparar bfp4-packed frente a bfp8-packed en sus propias series (el benchmark muestra diferencias de MAE 34,41 vs 42,75 y MASE 1,2044 vs 1,4960 en AirPassengers), usando los ficheros empaquetados como referencia reproducible.
- Generación de datos sintéticos o experimentos de investigación: la receta de calibración chronos3-synthetic-v1 (CC0-1.0) y el código de tensix-bfp-gptq permiten reentrenar la cuantización o reproducir el proceso de exportación sobre modelos relacionados.

## Benchmarks y rendimiento

Datos publicados por el autor en Blackhole p300c (TT-QuietBox 2, ttnn 0.83.0), dataset AirPassengers, ventana 120 -> horizonte 24, usando `tensix-runner forecast`:

| Carpeta | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Potencia (W) | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 9,3 | 9,8 | 31,9 | 34,41 | 1,2044 | 27,4 | 0,1 |
| bfp8-packed | 9,8 | 10,5 | 29,7 | 42,75 | 1,4960 | 29,6 | 0,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de series temporales. Tampoco hay comparativas contra el modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM: no aplica; el destino es NPU Tensix, no GPU. Los artefactos pesan 35,16 MiB (bfp4-packed) y 37,41 MiB (bfp8-packed).
- Hardware objetivo: chips Tenstorrent Tensix (Blackhole p300c fue el usado en los benchmarks; la model card menciona Blackhole y Wormhole como marcas de Tenstorrent). No se indica compatibilidad con GPU convencionales (CUDA, ROCm).
- ¿Cabe en GPU de consumo? No disponible; el modelo no está exportado en formatos estándar (safetensors, GGUF) para GPU consumer. Para ejecutarlo en GPU habría que volver a exportar desde amazon/chronos-3-tiny (FP16).
- Opciones de despliegue: tensix-runner v0.2.0+ (CLI `tensix-runner forecast`), stack tt-metal/ttnn/tt-forge, desempaquetado con tensix-bfp-gptq (tensix_bfp.packed).
- Latencia y throughput: mediana 9,3-9,8 ms por predicción individual; 29,7-31,9 ms para lote de 32; carga de 0,1 s; consumo de 27,4-29,6 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/chronos-3-tiny-Tenstorrent-Tensix (bfp4) | No disponible (35,16 MiB) | No disponible (ventana 120 en benchmark) | MAE 34,41 / MASE 1,2044 en AirPassengers | Apache 2.0 | HF, requiere hardware Tensix |
| Xylolabs/chronos-3-tiny-Tenstorrent-Tensix (bfp8) | No disponible (37,41 MiB) | No disponible (ventana 120 en benchmark) | MAE 42,75 / MASE 1,4960 en AirPassengers | Apache 2.0 | HF, requiere hardware Tensix |
| amazon/chronos-3-tiny (base) | No disponible | No disponible | No disponible en la información proporcionada | Apache 2.0 | HF, FP16 |

No se dispone de datos de rendimiento de amazon/chronos-3-tiny en FP16 en la información proporcionada, por lo que no es posible cuantificar la pérdida exacta por cuantización frente al original. No se identifican otros modelos directamente comparables en la información disponible.

## Limitaciones y advertencias

- Especialización estricta: el modelo solo ejecuta forecasting de series temporales; no es un LLM y no sirve para generación de texto, código ni diálogo.
- Dependencia de hardware: requiere tensix-runner v0.2.0+ y un chip Tenstorrent Tensix (Blackhole o Wormhole). No se indica compatibilidad con CUDA, ROCm ni CPU.
- Pérdida de precisión por cuantización: bfp4-packed tiene MAE 34,41 frente a 42,75 de bfp8-packed en AirPassengers, pero no se ha cuantificado la degradación frente al modelo base en FP16.
- Datos de calibración sintéticos: la cuantización GPTQ se ha calibrado con series sintéticas (chronos3-synthetic-v1), lo que puede introducir sesgo respecto a distribuciones reales.
- Sin datos lingüísticos ni multilingües: no se documentan idiomas ni capacidades textuales.
- Riesgo de alucinación numérica: como modelo de forecasting, las predicciones son estimaciones estadísticas y no deben usarse como garantía en dominios críticos (finanzas, salud) sin validación adicional.
- Licencia Apache 2.0 heredada del modelo base; es un proyecto comunitario independiente sin afiliación a Tenstorrent Inc. (las marcas Tensix, Blackhole y Wormhole son propiedad de Tenstorrent).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de adopción ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-tiny-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-tiny (revisión 2e83f1493447bff4ff28c9e810298afca3d52273)
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/chronos-3-tiny-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Exportador tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
