# Xylolabs/chronos-3-mini-Tenstorrent-Tensix

## Resumen

Xylolabs/chronos-3-mini-Tenstorrent-Tensix es una exportación cuantizada de amazon/chronos-3-mini, un modelo de forecast de series temporales, adaptada para ejecutarse en aceleradores Tenstorrent Tensix (NPUs). El modelo original de Amazon se ha convertido a formatos de bloque de coma flotante (block floating point) `bfloat4_b` y `bfloat8_b`, empaquetados en tiles de TT-NN, para su despliegue en hardware Tenstorrent mediante el runtime `tensix-runner`.

El repositorio incluye dos carpetas: `bfp4-packed/` (60,14 MiB), que usa `bfloat8_b` en la atención del encoder y `bfloat4_b` en la FFN, y `bfp8-packed/` (66,14 MiB), que usa `bfloat8_b` tanto en atención como en FFN. El resto de componentes (cabeza de cuantiles y otros) permanecen en `bf16`.

Es relevante porque permite ejecutar un modelo de forecasting de series temporales en hardware Tenstorrent (Blackhole p300c, Wormhole) con latencias de 11,8-13,1 ms por inferencia y tamaños de repositorio inferiores a 70 MiB, lo que facilita despliegues en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer para series temporales (base: amazon/chronos-3-mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point: `bfloat4_b`, `bfloat8_b` (tile-packed TT-NN); resto en `bf16` |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetado en tiles TT-NN (`tensix_pack.json`, `quant4.json`) |

## Arquitectura y entrenamiento

El modelo base amazon/chronos-3-mini es un modelo de forecasting de series temporales basado en encoder transformer, almacenado en FP16 en el repositorio original de Amazon. Esta exportación no reentrena el modelo, sino que aplica cuantización GPTQ con calibración sobre series sintéticas generadas por el exportador (receta `chronos3-synthetic-v1`, CC0-1.0), y empaqueta las matrices cuantizadas en tiles de Tensix.

La cuantización usa block floating point con formatos `bfloat4_b` y `bfloat8_b`, nativos de TT-NN. Las matrices cuantizadas se almacenan como tiles Tensix (`tensix_pack.json`, `quant4.json`) y se desempaquetan a `bf16` mediante `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`. La cabeza de cuantiles y el resto de capas se mantienen en `bf16`. Requiere `tensix-runner` versión `e4361257` o posterior.

## Capacidades

- Forecasting de series temporales univariadas y multivariadas (columna `series_id` opcional).
- Predicción probabilística mediante cabeza de cuantiles (el modelo base Chronos produce cuantiles).
- Inferencia por lotes (batch-32 medido en benchmarks).
- Ejecución en NPUs Tenstorrent Tensix (Blackhole, Wormhole) mediante `tensix-runner`.
- Entrada en CSV con columna `value` y `series_id` opcional.
- No es un modelo de texto: no soporta generación de lenguaje, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Predicción de demanda en retail: el modelo puede generar forecasts a horizonte fijo (por ejemplo, 24 pasos) a partir de históricos CSV, con latencias de ~12 ms por inferencia en Blackhole p300c, adecuado para reajustes frecuentes.
- Monitorización de métricas de infraestructura: forecasting de series como CPU, latencia o tráfico con ventanas de entrada (por ejemplo, 120 pasos) para detectar anomalías y planificar capacidad.
- Planificación energética: predicción de consumo o generación renovable con modelos de cuantiles que permiten estimar intervalos de incertidumbre.
- Despliegue en el borde con Tenstorrent: al ocupar menos de 70 MiB y ejecutarse en NPUs Tensix de bajo consumo, es apto para dispositivos con restricciones de memoria y potencia.
- Procesamiento por lotes de múltiples series: el soporte de batch-32 (44-46 ms) permite predecir cientos de series en paralelo en un solo chip.
- Integración en pipelines de analítica: la entrada CSV y la CLI `tensix-runner forecast` facilitan la incorporación en flujos ETL o jobs programados.
- Evaluación comparativa de precisión de cuantización: las dos carpetas (`bfp4-packed` y `bfp8-packed`) permiten medir el compromiso entre tamaño, latencia y error (MAE/MASE) en el hardware objetivo.

## Benchmarks y rendimiento

Medidos en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) sobre AirPassengers (`120 -> 24` horizonte) con `tensix-runner forecast`:

| Carpeta | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 13,1 | 14,6 | 46,1 | 50,23 | 1,7580 | 0,7 |
| `bfp8-packed/` | 11,8 | 12,8 | 44,4 | 48,49 | 1,6969 | 0,6 |

No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c medido; Wormhole mencionado en trademarks).
- Tamaño en disco: 60,14 MiB (`bfp4-packed`) y 66,14 MiB (`bfp8-packed`); repositorio total de 0,1 GB.
- No está pensado para GPU convencional: los pesos están empaquetados en tiles TT-NN y requieren `tensix-runner`.
- Despliegue: `tensix-runner forecast <carpeta> --input FILE.csv --horizon 24`; descarga con `hf download`.
- Latencia: 11,8-13,1 ms mediana por inferencia (horizonte 24); 44,4-46,1 ms en batch-32.
- Tiempo de carga: 0,6-0,7 s.
- VRAM/consumo: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/chronos-3-mini-Tenstorrent-Tensix | Cuantizado BFP para Tensix | 60-66 MiB | Apache 2.0 | Tenstorrent Tensix | Hugging Face |
| amazon/chronos-3-mini | Base FP16 | no disponible | Apache 2.0 | GPU/CPU genérica | Hugging Face |
| Chronos (versiones previas de Amazon) | Forecast de series temporales | no disponible | Apache 2.0 | GPU/CPU | Hugging Face |

La comparativa con otros modelos de forecasting de series temporales (por ejemplo, familias Chronos, TimesFM o Moirai) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una exportación cuantizada: la cuantización `bfloat4_b`/`bfloat8_b` introduce error adicional respecto al modelo base FP16 (MAE 50,23 frente a 48,49 en el benchmark medido).
- Requiere hardware Tenstorrent y `tensix-runner` `e4361257` o posterior; no se ejecuta en GPU o CPU convencionales sin conversión adicional.
- Los benchmarks publicados se limitan a un único dataset (AirPassengers) y un horizonte (24); el rendimiento en otras series puede variar.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni multilingüismo.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` para los cambios respecto al modelo base.
- Riesgo de alucinación en el sentido de forecasts poco fiables fuera de la distribución de entrenamiento; no disponible información sobre sesgos específicos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-mini
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
