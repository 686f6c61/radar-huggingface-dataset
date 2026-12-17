# Xylolabs/chronos-3-large-Tenstorrent-Tensix

## Resumen

`Xylolabs/chronos-3-large-Tenstorrent-Tensix` es una exportación cuantizada de `amazon/chronos-3-large`, un modelo de predicción de series temporales desarrollado originalmente por Amazon, adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack `tt-metal`/`ttnn` y el runner `tensix-runner`. El modelo resuelve el problema de forecasting univariante y multivariante sobre series temporales, produciendo predicciones con intervalos de cuantiles.

La relevancia de esta ficha radica en que es una de las pocas distribuciones públicas de un modelo de series temporales empaquetado en formato de tiles Tensix con cuantización de bloque en punto flotante (`bfloat4_b` y `bfloat8_b`), lo que permite ejecutar inferencia sobre NPUs de Tenstorrent en lugar de GPU convencionales. Se ofrecen dos carpetas: `bfp4-packed/` (1336,61 MiB) y `bfp8-packed/` (1660,61 MiB), ambas derivadas del modelo base en FP16.

El repositorio ocupa 2,8 GB, se publica bajo licencia Apache 2.0 y está etiquetado con el pipeline `time-series-forecasting`. No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de series temporales `amazon/chronos-3-large`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (en los benchmarks se usa ventana de entrada de 120 pasos y horizonte de 24) |
| Tipos de cuantizacion | `bfloat8_b` (atención del encoder y FFN en `bfp8-packed`; solo atención del encoder en `bfp4-packed`), `bfloat4_b` (FFN en `bfp4-packed`), `bf16` (cabeza de cuantiles y resto); empaquetado en tiles Tensix con `tensix_pack.json` y `quant4.json` |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); se desempaquetan a `bf16` mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `amazon/chronos-3-large`, ni el número de tokens de entrenamiento, ni si se aplicó RLHF/DPO u otras técnicas de alineación. Lo que sí se documenta es la transformación aplicada por Xylolabs: una cuantización GPTQ con calibración sobre series sintéticas generadas por el propio exportador (receta `chronos3-synthetic-v1`, licencia CC0-1.0), seguida de un empaquetado en tiles Tensix compatible con TT-NN.

Las matrices cuantizadas se almacenan como tiles Tensix y se desempaquetan a `bf16` en tiempo de carga mediante `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`. La diferencia entre las dos carpetas es la precisión asignada a cada bloque: en `bfp4-packed/` la atención del encoder usa `bfloat8_b` y el FFN usa `bfloat4_b`; en `bfp8-packed/` tanto atención como FFN usan `bfloat8_b`. La cabeza de cuantiles y el resto de capas permanecen en `bf16` en ambas variantes. El modelo base se almacena en FP16 y los cambios respecto a él se detallan en el fichero `NOTICE`.

## Capacidades

- Predicción de series temporales (forecasting) con salida de cuantiles, según el pipeline `time-series-forecasting`.
- Soporte de entrada CSV con columna `value` obligatoria y columna opcional `series_id`, lo que permite procesar múltiples series en un mismo fichero.
- Generación de horizontes de predicción configurables (en los benchmarks se emplea horizonte 24 sobre ventana de 120).
- Ejecución en aceleradores Tenstorrent Tensix (Blackhole p300c y, por el etiquetado, Wormhole) mediante `tensix-runner` y `ttnn`.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo; el modelo es específicamente numérico y de series temporales.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Predicción de demanda en retail: el modelo puede consumir series históricas de ventas por SKU (columna `series_id` para separar productos) y producir cuantiles de demanda a horizonte 24, útiles para planificación de stock y reposición.
- Monitorización de infraestructura: forecasting de métricas de CPU, memoria o latencia por servidor para detectar desviaciones antes de que se conviertan en incidentes, aprovechando la inferencia de baja latencia (37,8 ms de mediana en Blackhole p300c).
- Planificación energética: predicción de carga eléctrica o generación renovable a partir de series históricas, con intervalos de cuantiles para dimensionar reservas y márgenes de seguridad.
- Análisis financiero de series temporales: proyección de indicadores económicos o de tráfico con ventanas de 120 pasos, usando la variante `bfp8-packed/` cuando se prioriza fidelidad numérica (MAE 25,37 frente a 24,88 en `bfp4-packed/` en el benchmark publicado).
- Despliegue en entornos edge con NPU Tenstorrent: al ejecutarse sobre Blackhole p300c mediante `tensix-runner`, encaja en escenarios donde no hay GPU disponible pero sí hardware Tenstorrent, con carga del modelo en torno a 32-34 segundos.
- Procesamiento por lotes de múltiples series: el benchmark de batch-32 (396,0 ms en `bfp4-packed/` y 395,6 ms en `bfp8-packed/`) indica que el modelo es adecuado para pipelines offline que predicen decenas de series simultáneamente.
- Investigación en cuantización de bajo bit: sirve como referencia reproducible para evaluar el impacto de `bfloat4_b`/`bfloat8_b` en modelos de series temporales, dado que se publican métricas MAE y MASE de ambas variantes.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los medidos en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) sobre el dataset AirPassengers con ventana `120 -> 24` y el comando `tensix-runner forecast`:

| Carpeta | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 37,8 | 38,9 | 396,0 | 24,88 | 0,8708 | 33,8 |
| `bfp8-packed/` | 40,7 | 46,6 | 395,6 | 25,37 | 0,8877 | 31,6 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo está diseñado para ejecutarse en NPUs Tenstorrent Tensix, no en GPU. El tamaño en disco es de 1336,61 MiB (`bfp4-packed/`) y 1660,61 MiB (`bfp8-packed/`), con un repositorio total de 2,8 GB.
- GPU recomendadas: no disponible; el formato de pesos es específico de tiles Tensix y no se indica compatibilidad con CUDA.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en RTX 4090 u otras GPU consumer.
- Hardware objetivo: Tenstorrent Blackhole p300c (benchmarks publicados) y, según el etiquetado, Wormhole. Requiere `tensix-runner` en versión `e4361257` o posterior.
- Opciones de despliegue: `tensix-runner forecast` sobre `ttnn`/`tt-metal`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 37,8 ms (`bfp4-packed/`) y 40,7 ms (`bfp8-packed/`) por inferencia individual; 396,0 ms y 395,6 ms respectivamente para batch-32; tiempo de carga de 33,8 s y 31,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/chronos-3-large-Tenstorrent-Tensix` | no disponible | no disponible (ventana 120 en benchmarks) | MAE 24,88 / MASE 0,8708 (`bfp4`); MAE 25,37 / MASE 0,8877 (`bfp8`) en AirPassengers | Apache 2.0 | Hugging Face, formato Tensix |
| `amazon/chronos-3-large` (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, FP16 |
| Otras alternativas de forecasting de series temporales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (por ejemplo, otros modelos de forecasting de Amazon u otros proveedores), ya que la documentación proporcionada solo referencia el modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni limitaciones idiomáticas; al ser un modelo numérico de series temporales, el riesgo de alucinación textual no aplica, pero sí el de predicciones fuera de rango en series con cambios de régimen.
- Los benchmarks publicados se limitan a un único dataset (AirPassengers) y a una única ventana `120 -> 24`; el rendimiento en otros dominios o horizontes no está verificado.
- La cuantización `bfloat4_b` en el FFN de `bfp4-packed/` implica pérdida de precisión frente a `bfp8-packed/`; en el benchmark publicado, `bfp4-packed/` obtiene mejor MAE (24,88 frente a 25,37) pero peor MASE (0,8708 frente a 0,8877), por lo que la elección de variante debe validarse en el dominio concreto.
- El formato de pesos es específico de Tenstorrent Tensix y requiere `tensix-runner` `e4361257` o posterior; no es directamente portable a GPU ni a otros stacks de inferencia.
- La calibración GPTQ se realizó con series sintéticas (`chronos3-synthetic-v1`), lo que puede introducir sesgo respecto a distribuciones reales de series temporales.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el fichero `LICENSE` y revisar `NOTICE` para los cambios respecto al modelo base.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-large-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-large
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Assets del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
