# Xylolabs/chronos-3-mini-Tenstorrent-Tensix

## Resumen

Chronos-3-mini-Tenstorrent-Tensix es una exportación cuantizada de amazon/chronos-3-mini, un modelo de predicción de series temporales, optimizada para los aceleradores NPU Tensix de Tenstorrent. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y proporciona dos variantes empaquetadas en formato tile de TT-NN: una BFP4 (60,14 MiB) y otra BFP8 (66,14 MiB).

El problema que resuelve es doble: por un lado, permite ejecutar un modelo de forecasting de series temporales sobre hardware Tenstorrent (Blackhole, Wormhole) mediante el runtime tensix-runner; por otro, ofrece una versión cuantizada con block-floating-point (bfloat4_b / bfloat8_b) que conserva la cabeza cuantílica en bf16, reduciendo el tamaño del checkpoint a decenas de megabytes.

Es relevante ahora porque Tenstorrent está desplegando sus NPUs en estaciones de trabajo y servidores (TT-QuietBox 2), y este tipo de exportaciones específicas para tensix demuestran que el pipeline de inferencia sobre tensores empaquetados (tensix_pack.json, quant4.json) es viable para modelos de forecasting ligeros, con latencias de decenas de milisegundos medidos en hardware real.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block-floating-point (bfloat4_b en FFN, bfloat8_b en atencion; cabeza cuantilica y resto en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | tensix tiles empaquetados (tensix_pack.json, quant4.json), safetensors en el repo, descomprimible a bf16 |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible los detalles de arquitectura del modelo base amazon/chronos-3-mini ni el proceso de entrenamiento original. La model card de este repositorio solo describe el proceso de cuantizacion y empaquetado: las matrices cuantizadas se exportan como TT-NN Tensix tiles y se desempaquetan a bf16 mediante tensix_bfp.packed del repositorio tensix-bfp-gptq.

En cuanto al proceso de cuantizacion, la calibracion GPTQ utilizada por el exportador recurre a series sinteticas generadas por la propia herramienta (receta chronos3-synthetic-v1, licencia CC0-1.0). El modelo base se almacena en FP16 y las variantes exportadas aplican bfloat8_b a la atencion del encoder, bfloat4_b a las capas FFN (en la variante BFP4) o bfloat8_b tambien en FFN (en la variante BFP8), dejando la cabeza cuantilica en bf16.

## Capacidades

- Prediccion de series temporales univariadas y multivariadas (columna `series_id` opcional).
- Generacion de multiples cuantiles de prediccion (cabeza cuantilica, evaluada con MAE y MASE en la model card).
- Inferencia en horizonte configurable (`--horizon`, por ejemplo 24 pasos).
- Ejecucion sobre NPUs Tenstorrent Tensix mediante tensix-runner v0.4.0 o superior (Blackhole, Wormhole).
- Empaquetado especifico para TT-NN con tiles tensix y desempaquetado a bf16.
- No hay evidencia de soporte de tool calling, agentes, vision ni idiomas: el pipeline declarado es exclusivamente `time-series-forecasting`.

## Casos de uso

- Prediccion de demanda en comercio minorista: ejecutar `tensix-runner forecast` sobre un CSV con columna `value` y, opcionalmente, `series_id` para obtener predicciones por SKU a horizonte configurable. Encaja en entornos con NPUs Tenstorrent donde se quiere baja latencia por consulta.
- Monitorizacion de series de telemetria industrial: usar las cuantiles de salida del modelo para obtener intervalos de prediccion sobre sensores y detectar desviaciones. La cuantizacion BFP4 permite servir muchos sensores en un mismo chip.
- Forecasting financiero de series cortas (por ejemplo, AirPassengers, 120 puntos -> horizonte 24): el benchmark de la model card muestra 10-11 ms medianos por inferencia en Blackhole p300c, adecuado para pipelines near-real-time.
- Batch de predicciones masivas: en modo batch-32 el modelo tarda ~37 ms por batch en Blackhole p300c, lo que lo hace util para scoring nocturno de miles de series.
- Prototipos de edge AI sobre TT-QuietBox 2: para equipos que desarrollan pipelines sobre Tenstorrent y necesitan un modelo de forecasting ligero (checkpoint de ~60-66 MiB) como ejemplo de despliegue full-tensix.
- Evaluacion comparativa de cuantizacion: comparar BFP4 frente a BFP8 (50,23 vs 48,49 MAE en AirPassengers) para decidir el trade-off precision/potencia (29,5 vs 33,0 W en el chip medido).

## Benchmarks y rendimiento

Medidos en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) sobre AirPassengers con entrada 120 pasos y horizonte 24:

| Variante | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Potencia (W) | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | 10,5 | 11,1 | 37,7 | 50,23 | 1,7580 | 29,5 | 0,3 |
| Xylolabs BFP8 (`bfp8-packed/`) | 11,6 | 12,0 | 37,2 | 48,49 | 1,6969 | 33,0 | 0,3 |

No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria del dispositivo: el checkpoint pesa 60,14 MiB (BFP4) y 66,14 MiB (BFP8); la memoria de trabajo depende del batch y del horizonte, no disponible en detalle.
- GPUs: el modelo esta disenado especificamente para NPUs Tenstorrent Tensix (Blackhole, Wormhole). El benchmark reportado usa un Blackhole p300c.
- No hay datos de ejecucion sobre GPUs consumer (RTX 4090, etc.) en la model card; el formato de pesos es especifico de tensix (tensix_pack.json, quant4.json) y se desempaqueta a bf16, por lo que una ejecucion en GPU requeriria conversion previa.
- Despliegue: tensix-runner v0.4.0 o superior, disponible en https://github.com/XylolabsInc/tensix-runner. La primera ejecucion compila kernels y tarda mas.
- Latencia y throughput: mediana 10,5 ms (BFP4) / 11,6 ms (BFP8) por inferencia; ~37 ms por batch de 32. Consumo 29,5 W (BFP4) / 33,0 W (BFP8); carga 0,3 s.

## Comparativa con modelos similares

| Modelo | Base | Formato | Licencia | Hardware objetivo | Rendimiento AirPassengers |
|---|---|---|---|---|---|
| Xylolabs BFP4 | amazon/chronos-3-mini | tensix bfloat4_b/bfloat8_b | Apache 2.0 | Tenstorrent Tensix | MAE 50,23 / MASE 1,7580 |
| Xylolabs BFP8 | amazon/chronos-3-mini | tensix bfloat8_b | Apache 2.0 | Tenstorrent Tensix | MAE 48,49 / MASE 1,6969 |
| amazon/chronos-3-mini | (original) | FP16 | Apache 2.0 | GPU/CPU | no disponible en esta información |

No hay comparativas publicadas frente a modelos de forecasting alternativos (por ejemplo, Chronos original, TimesFM o Moirai) en la informacion disponible.

## Limitaciones y advertencias

- Restriccion de hardware: los pesos estan empaquetados como tiles TT-NN Tensix (tensix_pack.json, quant4.json) y requieren tensix-runner v0.4.0 o superior; no son directamente cargables en frameworks estandar (vLLM, llama.cpp, Ollama, TGI).
- Precision reducida: BFP4 sacrifica exactitud (MAE 50,23 vs 48,49 en BFP8, ~3,6% peor), a cambio de menor consumo (29,5 W frente a 33,0 W).
- Riesgo de alucinacion y sesgos: no hay informacion sobre el modelo base; para forecasting, la fiabilidad dependera de la distribucion de series vistas durante el entrenamiento original, no disponible en esta ficha.
- La calibracion GPTQ usa series sinteticas (receta chronos3-synthetic-v1) generadas por el exportador, no datos reales; el sesgo de la calibracion puede trasladarse a la prediccion.
- Licencia: Apache 2.0 (heredada del modelo base). El modelo base del que deriva esta bajo la misma licencia; los cambios se listan en `NOTICE`.
- Marca: proyecto comunitario independiente, no afiliado a Tenstorrent Inc. "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- La primera ejecucion compila kernels y tarda mas de lo indicado en la tabla (0,3 s de carga no incluye compilacion de kernels).
- Repositorio con 0 descargas y 0 likes a fecha de la ficha: ecosistema muy nuevo, poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-mini (commit 5cb6b99d5bc3d8c2817dd54045e683835aba4746)
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/chronos-3-mini-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
