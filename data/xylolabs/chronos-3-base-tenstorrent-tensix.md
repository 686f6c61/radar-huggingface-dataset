# Xylolabs/chronos-3-base-Tenstorrent-Tensix

## Resumen

`Xylolabs/chronos-3-base-Tenstorrent-Tensix` es una exportación cuantizada del modelo de series temporales `amazon/chronos-3-base`, adaptada específicamente para ejecutarse en aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole) mediante el stack `tt-metal`/`ttnn`/`tt-forge`. El modelo resuelve el problema de predicción de series temporales (forecasting) de forma zero-shot, tomando una serie histórica y generando una distribución de valores futuros mediante una cabeza de cuantiles.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue listo para producción en hardware NPU alternativo a GPU. Xylolabs empaqueta los pesos en formato de tiles Tensix con cuantización de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`), lo que reduce el tamaño del repositorio a menos de 1 GB y permite inferencia en un único chip Blackhole p300c con latencias medianas de 27-29 ms por serie en el benchmark AirPassengers (horizonte 24).

El repositorio ofrece dos variantes: `bfp4-packed/` (447,08 MiB) y `bfp8-packed/` (543,08 MiB), ambas derivadas del modelo base en FP16 y publicadas bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base `amazon/chronos-3-base`, orientado a time-series forecasting) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `bfloat4_b` (FFN en variante bfp4), `bfloat8_b` (atención y FFN en variante bfp8), `bf16` (cabeza de cuantiles y resto) |
| Idiomas soportados | No disponible (tarea numérica de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`), safetensors en el repo, descomprimibles a `bf16` vía `tensix_bfp.packed` |
| Tamaño del repositorio | 0,9 GB |
| Pipeline | `time-series-forecasting` |
| Modelo base | `amazon/chronos-3-base` (FP16) |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, Wormhole) |
| Requisitos de runtime | `tensix-runner` commit `e4361257` o posterior |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada del checkpoint `amazon/chronos-3-base` (almacenado en FP16 en el commit `82143e8cca0640097599f53020829e66423e1f20`). La arquitectura original de Chronos no se detalla en la model card, pero la disposición de las capas cuantizadas revela una estructura típica de transformer: atención del encoder, red feed-forward (FFN) y una cabeza de predicción de cuantiles que permanece en `bf16` para preservar la precisión de la salida.

La cuantización se realiza mediante GPTQ sobre series sintéticas generadas por el propio exportador (receta `chronos3-synthetic-v1`, licencia CC0-1.0). Los pesos cuantizados se almacenan como tiles Tensix y se descomprimen a `bf16` en tiempo de carga mediante la librería `tensix_bfp.packed` del proyecto `tensix-bfp-gptq`. La variante `bfp4-packed/` aplica `bfloat8_b` a la atención del encoder y `bfloat4_b` a la FFN; la variante `bfp8-packed/` aplica `bfloat8_b` tanto a atención como a FFN. El resto del modelo (cabeza de cuantiles y capas no cuantizadas) permanece en `bf16`.

## Capacidades

- Predicción de series temporales (forecasting) zero-shot sobre series univariadas con identificador opcional (`series_id`).
- Generación de predicciones probabilísticas mediante cabeza de cuantiles (quantile head), no solo valores puntuales.
- Soporte de inferencia por lotes (batch-32 documentado en benchmarks).
- Entrada en CSV con columna `value` obligatoria y `series_id` opcional.
- Ejecución nativa en NPU Tenstorrent Tensix mediante `tensix-runner forecast`.
- No se documentan capacidades de generación de texto, código, visión, tool calling ni agentes: el modelo está especializado exclusivamente en forecasting numérico.

## Casos de uso

- Predicción de demanda en retail: ingestión de históricos de ventas por SKU (`series_id`) y generación de horizontes de 24 pasos con intervalos de confianza derivados de la cabeza de cuantiles, útil para planificación de inventario.
- Monitorización de métricas de infraestructura: forecasting de series como latencia, uso de CPU o tráfico de red en un chip Blackhole p300c con latencias de ~28 ms por serie, adecuado para alertas proactivas en entornos de borde.
- Previsión energética: estimación de carga eléctrica o generación renovable a partir de series históricas, aprovechando la naturaleza probabilística de la salida para cuantificar incertidumbre.
- Planificación financiera: proyección de series de tesorería, flujos de caja o indicadores operativos con horizonte corto (24 periodos) en lotes de 32 series simultáneas.
- Detección de anomalías por residuo: comparar el valor observado con la predicción del modelo para flaggear desviaciones en series de sensores industriales.
- Despliegue en entornos sin GPU: sustitución de inferencia en GPU por NPU Tenstorrent en escenarios de borde o centros de datos con restricciones de consumo energético, gracias a la cuantización `bfloat4_b`/`bfloat8_b`.
- Evaluación comparativa de precisión/coste: uso de las dos variantes (`bfp4-packed` y `bfp8-packed`) para medir el compromiso entre MAE/MASE y latencia en un pipeline de forecasting.

## Benchmarks y rendimiento

Medidos en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) sobre el dataset AirPassengers con ventana de entrada 120 y horizonte 24, usando `tensix-runner forecast`:

| Variante | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 28,7 | 29,4 | 176,1 | 31,65 | 1,1075 | 9,6 |
| `bfp8-packed/` | 27,0 | 27,9 | 171,4 | 33,95 | 1,1883 | 10,6 |

Observación: la variante `bfp4-packed` obtiene mejor MAE (31,65 frente a 33,95) y mejor MASE (1,1075 frente a 1,1883) que `bfp8-packed`, con una latencia ligeramente superior (28,7 ms frente a 27,0 ms en mediana). No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c documentado; Wormhole mencionado en las marcas registradas).
- VRAM estimada: no aplica en el sentido de GPU; el modelo reside en memoria del chip Tensix. Tamaño en disco: 447,08 MiB (`bfp4-packed`) y 543,08 MiB (`bfp8-packed`).
- GPU recomendadas: no aplica; el artefacto está empaquetado para Tensix y no se documenta ejecución en GPU.
- Cabe en consumer GPU: no procede; el formato de pesos es específico de Tensix (`tensix_pack.json`, `quant4.json`).
- Opciones de despliegue: `tensix-runner` (commit `e4361257` o posterior) con `ttnn 0.83.0`; descarga vía `hf download` con `--include "bfp4-packed/*"` o `"bfp8-packed/*"`.
- Latencia y throughput: mediana 27-29 ms por serie en Blackhole p300c; batch-32 en ~171-176 ms; tiempo de carga 9,6-10,6 s.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/chronos-3-base-Tenstorrent-Tensix` | Exportación cuantizada para Tensix | 0,9 GB (repo) | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `amazon/chronos-3-base` | Modelo base FP16 | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos de forecasting zero-shot (p. ej. Chronos-Bolt, TimesFM) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre esta exportación y alternativas en la información proporcionada. La comparación relevante es con el modelo base `amazon/chronos-3-base` en FP16: la exportación Tensix reduce el tamaño a menos de 1 GB y habilita ejecución en NPU, a costa de una cuantización GPTQ sobre datos sintéticos.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en forecasting numérico de series temporales; no ofrece generación de texto, código, visión ni capacidades de agente.
- La cuantización GPTQ se calibró con series sintéticas (`chronos3-synthetic-v1`), no con datos reales del dominio de destino; puede degradar la precisión en distribuciones alejadas de las sintéticas.
- Los benchmarks publicados se limitan a AirPassengers (120 → 24); no hay evidencia de rendimiento en otros dominios (finanzas, energía, infraestructura).
- La variante `bfp4-packed` presenta mejor MAE/MASE que `bfp8-packed` en el benchmark publicado, lo que sugiere que la calibración o el empaquetado pueden introducir efectos no monótonos; conviene validar ambas variantes en el caso de uso concreto.
- Dependencia estricta de `tensix-runner` (commit `e4361257` o posterior) y `ttnn 0.83.0`; no hay soporte documentado para GPU, CPU ni otros runtimes.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de los términos de la licencia del modelo base y de las dependencias (`tensix-runner`, `tensix-bfp-gptq`).
- No se documentan sesgos, idiomas ni riesgos de alucinación en el sentido de modelos de lenguaje; al ser un modelo numérico, el riesgo principal es la deriva de predicción fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-base
- Commit del modelo base: https://huggingface.co/amazon/chronos-3-base/tree/82143e8cca0640097599f53020829e66423e1f20
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Librería de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Activos de marca Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
