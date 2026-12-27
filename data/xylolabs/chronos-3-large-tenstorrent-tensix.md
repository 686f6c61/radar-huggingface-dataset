# Xylolabs/chronos-3-large-Tenstorrent-Tensix

## Resumen

`Xylolabs/chronos-3-large-Tenstorrent-Tensix` es una exportación cuantizada de `amazon/chronos-3-large`, el modelo de predicción de series temporales de Amazon, adaptada específicamente para aceleradores Tenstorrent Tensix (NPU). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y su propósito es ejecutar inferencia de forecasting sobre hardware Tenstorrent mediante el runner propio de Xylolabs.

El modelo hereda la tarea del original: forecasting de series temporales (pipeline `time-series-forecasting`) a partir de ficheros CSV con una columna `value` y, opcionalmente, `series_id`, con soporte de horizonte configurable (por ejemplo, 24 pasos). La diferencia frente al modelo base es el formato de almacenamiento: pesos empaquetados en tiles de Tensix con cuantización en bloque de punto flotante (`bfloat4_b` y `bfloat8_b`) sobre matrices GPTQ, en lugar de FP16.

Su relevancia radica en demostrar un flujo de cuantización y empaquetado específico para NPUs de Tenstorrent (TT-Metal/TTNN) con dos exportaciones (BFP4 y BFP8) y métricas publicadas sobre un chip Blackhole p300c. El repositorio ocupa 2,8 GB e incluye dos carpetas de pesos empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de series temporales derivado de amazon/chronos-3-large (arquitectura exacta del base no disponible); pesos empaquetados en tiles Tensix con cuantización en bloque de punto flotante (BFP) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (horizonte de ejemplo: 24 pasos; entrada de ejemplo: 120 puntos) |
| Tipos de cuantizacion | `bfloat4_b` (FFN) y `bfloat8_b` (atención del encoder) en la variante `bfp4-packed`; `bfloat8_b` (atención y FFN) en la variante `bfp8-packed`; cabeza cuantil y resto en `bf16`; calibración GPTQ |
| Idiomas soportados | No disponible (la salida es numérica, no lingüística) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors/paquetes Tensix (`tensix_pack.json`, `quant4.json`) empaquetados en `bfp4-packed/` (1336,61 MiB) y `bfp8-packed/` (1660,61 MiB) |

## Arquitectura y entrenamiento

Se trata de una conversión cuantizada (relación `base_model_relation: quantized`) de `amazon/chronos-3-large`, almacenado en origen en FP16. Xylolabs aplica cuantización post-entrenamiento de tipo GPTQ calibrada con series sintéticas generadas por el propio exportador (receta `chronos3-synthetic-v1`, licencia CC0-1.0), y después empaqueta las matrices cuantizadas como tiles de Tensix (`tensix_pack.json`, `quant4.json`) que se desempaquetan a `bf16` mediante `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`.

Los cambios respecto al modelo base están documentados en el fichero `NOTICE`. La única innovación técnica destacable descrita es el uso de formatos `bfloat4_b` y `bfloat8_b` (block floating point de 4 y 8 bits) compatibles con el hardware Tensix, lo que permite reducir el peso del repositorio (1336,61 MiB en BFP4 frente a 1660,61 MiB en BFP8) manteniendo la cabeza cuantil en `bf16`. No se publican en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset del modelo base ni si hubo RLHF/DPO; Chronos es un modelo de series temporales, no un LLM conversacional.

## Capacidades

- Predicción de series temporales (forecasting) a un horizonte configurable por CLI, con el horizonte 24 como ejemplo de la model card.
- Entrada por CSV con una columna `value` obligatoria y una columna opcional `series_id` para procesar varias series en el mismo fichero.
- Salida con cabeza cuantil (quantile head) mantenida en `bf16`.
- Inferencia por lotes: se publica un rendimiento para batch 32 en el benchmark del fabricante.
- Ejecución en NPUs Tenstorrent Tensix mediante `tensix-runner` v0.2.0 o superior.
- Dos exportaciones de precisión intercambiables (BFP4 y BFP8) según la necesidad de tamaño y coste energético.
- No dispone de capacidades de generación de texto, código, visión, audio ni tool calling, al tratarse de un modelo especializado en series temporales.

## Casos de uso

- Planificación de capacidad en infraestructura: usar el modelo para predecir demanda energética, carga de servidores o tráfico de red con un horizonte de 24 pasos a partir de históricos de valores, ejecutando la inferencia en NPUs Tenstorrent si ya se dispone de ese hardware.
- Previsión de ventas y stock en comercio electrónico: alimentar el modelo con series por `series_id` en un CSV y obtener cuantiles para dimensionar pedidos y stocks de seguridad.
- Mantenimiento predictivo de sensores industriales: emplear la salida cuantil para detectar desviaciones anticipadas en series de temperatura, vibración o consumo, aprovechando la inferencia por lotes con batch 32.
- Monitorización de métricas de observabilidad: predecir series de latencias o tasas de error con el runner CLI para alimentar alertas con umbrales cuantiles.
- Investigación académica en hardware alternativo: reproducir los benchmarks publicados sobre Blackhole p300c (AirPassengers, `120 -> 24` horizonte) y comparar MAE/MASE, consumo energético y latencia entre BFP4 y BFP8.
- Prototipado de forecasting en entornos de bajo consumo: desplegar la variante BFP4 en un TT-QuietBox 2 con 37,1 W medidos de consumo bajo carga para aplicaciones embebidas de predicción de series.
- Integración de forecasting en pipelines de datos: automatizar la descarga del modelo y la ejecución `tensix-runner forecast` desde scripts o agentes de código, tal como propone la model card.

## Benchmarks y rendimiento

Medidos por Xylolabs en un único chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) sobre el dataset AirPassengers con entrada de 120 puntos y horizonte 24, usando `tensix-runner forecast`.

| Carpeta | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Potencia (W) | Carga (s) |
|---|---|---|---|---|---|---|---|
| `bfp4-packed/` | 40,4 | 41,5 | 345,2 | 24,88 | 0,8708 | 37,1 | 19,2 |
| `bfp8-packed/` | 36,7 | 37,2 | 347,4 | 25,37 | 0,8877 | 33,3 | 20,0 |

No se han publicado en la información disponible resultados de benchmarks comparativos con modelos similares (por ejemplo, frente al modelo base en FP16 o frente a otros modelos de forecasting).

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (modelos Blackhole y Wormhole según las marcas mencionadas; benchmarks miden con Blackhole p300c). No está pensado para GPU convencional ni CPU.
- Memoria: el repositorio completo pesa 2,8 GB; la exportación BFP4 ocupa 1336,61 MiB y la BFP8 1660,61 MiB en disco. El requisito exacto de memoria NPU no está disponible.
- Carga del modelo: 19,2 s (BFP4) y 20,0 s (BFP8) medidas en Blackhole p300c.
- Latencia: mediana de 40,4 ms (BFP4) y 36,7 ms (BFP8) para una solicitud de 120 puntos a horizonte 24; media de 41,5 ms y 37,2 ms respectivamente.
- Rendimiento por lotes: 345,2 ms (BFP4) y 347,4 ms (BFP8) para un lote de 32 series.
- Consumo medido: 37,1 W (BFP4) y 33,3 W (BFP8).
- No cabe en GPU de consumo: no se ofrece ruta de ejecución en GPU o CPU en la información disponible.
- Software de despliegue: `tensix-runner` v0.2.0 o superior, con dependencia de `tensix-bfp-gptq` para desempaquetar a `bf16`; el entorno medido usa `ttnn 0.83.0`. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tarea | Precision / formato | Licencia | Hardware objetivo | Datos publicados |
|---|---|---|---|---|---|
| `Xylolabs/chronos-3-large-Tenstorrent-Tensix` (`bfp4-packed`) | Forecasting de series temporales | BFP4/BFP8 empaquetado Tensix, cabeza en `bf16` | Apache 2.0 | NPU Tenstorrent Tensix | 40,4 ms mediana, MAE 24,88, MASE 0,8708 en Blackhole p300c |
| `Xylolabs/chronos-3-large-Tenstorrent-Tensix` (`bfp8-packed`) | Forecasting de series temporales | BFP8 empaquetado Tensix, cabeza en `bf16` | Apache 2.0 | NPU Tenstorrent Tensix | 36,7 ms mediana, MAE 25,37, MASE 0,8877 en Blackhole p300c |
| `amazon/chronos-3-large` | Forecasting de series temporales | FP16 | Apache 2.0 | No disponible | No disponible en la información facilitada |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se facilita información sobre otros modelos de series temporales comparables, ni sobre el rendimiento del modelo base en FP16, por lo que la comparativa cuantitativa fuera de las dos variantes publicadas no está disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en forecasting de series temporales: no es un modelo de lenguaje y no debe usarse para texto, código u otras tareas.
- Los benchmarks se han medido en un único chip (Blackhole p300c) y sobre un dataset pequeño (AirPassengers, 144 observaciones) con un único horizonte; la generalización a otras series o lotes no está validada en la información disponible.
- La cuantización BFP4 produce una latencia ligeramente mayor (40,4 ms frente a 36,7 ms) y mayor consumo (37,1 W frente a 33,3 W) que BFP8, aunque con mejor MAE (24,88 frente a 25,37); la elección entre variantes depende del balance entre precisión y tamaño.
- Dependencia estricta de `tensix-runner` v0.2.0 o superior y del stack TT-NN/TT-Metal; no se garantiza funcionamiento en versiones previas ni en otro hardware.
- La cuantización GPTQ se ha calibrado con series sintéticas (receta `chronos3-synthetic-v1`), lo que puede introducir sesgos en series reales con distribuciones distintas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto reciente (creado el 2026-12-06) y sin validación amplia por la comunidad.
- Licencia Apache 2.0 heredada del modelo base, permisiva para uso comercial; deben respetarse las obligaciones de atribución y conservar `LICENSE` y `NOTICE`.
- Marcas de Tenstorrent: el proyecto es comunitario e independiente, no está avalado ni patrocinado por Tenstorrent Inc.; no debe presentarse como producto oficial.
- No se dispone de información sobre idiomas, sesgos demográficos ni riesgos de alucinación al no ser un modelo generativo de texto; las salidas numéricas pueden ser incorrectas y deben validarse antes de decisiones críticas en producción.
- Riesgo de invalidación de resultados: el rendimiento y la precisión reportados no incluyen intervalos de confianza ni repeticiones documentadas más allá de mediana, media y batch 32.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-large-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-large
- Modelo base (revisión específica): https://huggingface.co/amazon/chronos-3-large/tree/7145d9f8c5e26d06b13dd03a26cb3276e22be9f6
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de empaquetado/cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/chronos-3-large-tenstorrent-tensix/
