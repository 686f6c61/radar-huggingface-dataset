# Xylolabs/chronos-3-small-Tenstorrent-Tensix

## Resumen

`Xylolabs/chronos-3-small-Tenstorrent-Tensix` es una exportación cuantizada del modelo de series temporales `amazon/chronos-3-small`, adaptada específicamente para las NPU Tensix de Tenstorrent (Blackhole y Wormhole). Xylolabs publica dos variantes empaquetadas en tiles: `bfp4-packed` (atención del encoder en `bfloat8_b`, FFN en `bfloat4_b` y última capa del FFN en `bfloat8_b`) y `bfp8-packed` (atención y FFN en `bfloat8_b`), con el resto de parámetros en `bf16`.

El modelo resuelve el problema de predicción de series temporales (pipeline `time-series-forecasting`) y es relevante porque lleva un modelo de forecasting de Amazon a hardware no-GPU: las NPU Tensix de Tenstorrent, con un formato de punto flotante en bloque (block floating point, BFP) y empaquetado en tiles propio de TT-NN. La cuantización se realizó mediante GPTQ con series sintéticas generadas por el exportador (receta `chronos3-synthetic-v1`, CC0-1.0).

El repositorio ocupa 0,3 GB y la licencia es Apache 2.0, heredada del modelo base. La inferencia requiere `tensix-runner` (commit `e4361257` o posterior) y el despaquetado de matrices cuantizadas se realiza con `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de forecasting de series temporales; encoder con atención y FFN, más cabeza de cuantiles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point empaquetado en tiles Tensix), resto en `bf16` |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`tensix_pack.json`, `quant4.json`) |

## Arquitectura y entrenamiento

El modelo base `amazon/chronos-3-small` es un modelo de forecasting de series temporales con encoder de atención y FFN, y una cabeza de predicción de cuantiles. La exportación de Xylolabs mantiene esa estructura y aplica cuantización GPTQ con calibración sobre series sintéticas generadas por el propio exportador (receta `chronos3-synthetic-v1`, licencia CC0-1.0). Las matrices cuantizadas se almacenan como tiles nativos de TT-NN y se despaquetan a `bf16` en tiempo de carga mediante `tensix_bfp.packed`.

La variante `bfp4-packed` cuantiza el FFN a `bfloat4_b` (salvo el último bloque, que queda en `bfloat8_b`), mientras que la atención del encoder y la cabeza de cuantiles permanecen en `bfloat8_b`. La variante `bfp8-packed` mantiene atención y FFN en `bfloat8_b`, con la cabeza de cuantiles y el resto en `bf16`. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO.

## Capacidades

- Predicción de series temporales univariadas y multivariadas (columna `value` y `series_id` opcional en CSV de entrada).
- Generación de pronósticos con horizonte configurable (por ejemplo, `120 -> 24` en los benchmarks publicados).
- Predicción por cuantiles mediante la cabeza de cuantiles del modelo base.
- Ejecución nativa en NPU Tensix de Tenstorrent (Blackhole p300c y, por extensión de la plataforma, Wormhole).
- Inferencia en lote (benchmark con batch 32).
- No dispone de capacidades de texto, visión, tool calling ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Pronóstico de demanda en retail: usar el modelo para predecir ventas por SKU con horizonte configurable (por ejemplo, 24 pasos) a partir de un CSV con `series_id`, aprovechando la inferencia en lote para procesar miles de series en una NPU Tensix.
- Predicción de carga eléctrica: alimentar series horarias de consumo y obtener pronósticos a corto plazo con la cabeza de cuantiles para estimar intervalos de incertidumbre.
- Monitorización de infraestructura: predecir métricas de CPU, memoria o latencia por servicio para detección temprana de anomalías y planificación de capacidad.
- Forecasting financiero en entornos de bajo consumo: desplegar en hardware Tenstorrent sin GPU para predecir series de precios o volúmenes con latencia de decenas de milisegundos.
- Planificación de inventario y logística: generar pronósticos por almacén y producto con la variante `bfp8-packed` cuando la precisión (MASE 0.7642 en AirPassengers) sea prioritaria frente al tamaño.
- Investigación en hardware alternativo: evaluar el impacto de la cuantización BFP4/BFP8 en modelos de forecasting comparando MAE y MASE entre `bfp4-packed` y `bfp8-packed` en el mismo chip.
- Integración en pipelines de datos: usar `tensix-runner forecast` como paso de un flujo batch que lee CSV y genera pronósticos con horizonte configurable.

## Benchmarks y rendimiento

Medidos en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) sobre AirPassengers (`120 -> 24`) con `tensix-runner forecast`:

| Carpeta | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 16.1 | 17.0 | 84.5 | 23.98 | 0.8393 | 2.6 |
| `bfp8-packed/` | 16.2 | 17.2 | 82.9 | 21.84 | 0.7642 | 2.5 |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (benchmarks en Blackhole p300c; la model card menciona Wormhole como marca de Tenstorrent).
- No es ejecutable en GPU convencional ni en CPU con los formatos empaquetados; requiere `tensix-runner` `e4361257` o posterior y `ttnn 0.83.0` para los benchmarks publicados.
- Tamaño en disco: 168,89 MiB (`bfp4-packed`) y 195,75 MiB (`bfp8-packed`); repositorio completo de 0,3 GB.
- Tiempo de carga medido: 2,6 s (`bfp4-packed`) y 2,5 s (`bfp8-packed`).
- Latencia por inferencia: mediana de 16,1-16,2 ms; media de 17,0-17,2 ms.
- Throughput en lote: 84,5 ms (`bfp4-packed`) y 82,9 ms (`bfp8-packed`) para batch 32.
- Opciones de despliegue: `tensix-runner forecast` (CLI) sobre el directorio empaquetado; despaquetado con `tensix_bfp.packed` de `tensix-bfp-gptq`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/chronos-3-small-Tenstorrent-Tensix` (`bfp8-packed`) | no disponible | no disponible | MASE 0.7642 en AirPassengers (Blackhole p300c) | Apache 2.0 | Hugging Face, requiere Tensix |
| `amazon/chronos-3-small` (base, FP16) | no disponible | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `Xylolabs/chronos-3-small-Tenstorrent-Tensix` (`bfp4-packed`) | no disponible | no disponible | MASE 0.8393 en AirPassengers (Blackhole p300c) | Apache 2.0 | Hugging Face, requiere Tensix |

No se dispone de datos de otros modelos comparables de forecasting en la información proporcionada.

## Limitaciones y advertencias

- Solo se ejecuta en NPU Tenstorrent Tensix con `tensix-runner` `e4361257` o posterior; no hay soporte para GPU, CPU ni otros aceleradores en los formatos publicados.
- La cuantización `bfloat4_b` degrada la precisión: MASE pasa de 0.7642 (`bfp8-packed`) a 0.8393 (`bfp4-packed`) y MAE de 21.84 a 23.98 en AirPassengers.
- Los benchmarks se limitan a un único dataset (AirPassengers) y a un único chip (Blackhole p300c); no hay evidencia publicada de rendimiento en otros dominios ni en Wormhole.
- La calibración GPTQ se realizó con series sintéticas (`chronos3-synthetic-v1`), no con datos reales del dominio de aplicación; puede haber sesgo hacia la distribución sintética.
- No hay información sobre sesgos, idiomas (no aplica a texto) ni límites de contexto del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación no aplica en el sentido habitual, pero un pronóstico fuera de la distribución de entrenamiento puede ser arbitrariamente inexacto sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-small-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-small
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Assets de marca: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
