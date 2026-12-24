# Xylolabs/chronos-3-large-Tenstorrent-Tensix

## Resumen

Chronos-3-large para Tenstorrent Tensix es una exportación cuantizada en formato block floating point (`bfloat4_b` y `bfloat8_b`) del modelo de predicción de series temporales `amazon/chronos-3-large`, publicada por Xylolabs para ejecutarse en NPUs Tenstorrent Tensix mediante el runtime `tensix-runner` (v0.2.0 o superior). El modelo original está desarrollado por Amazon y esta variante mantiene la licencia Apache 2.0.

El paquete ofrece dos carpetas con distinta precisión: `bfp4-packed/` (atención del encoder en `bfloat8_b` y FFN en `bfloat4_b`, 1336,61 MiB) y `bfp8-packed/` (atención y FFN en `bfloat8_b`, 1660,61 MiB), ambas con cabeza cuantil y resto del modelo en `bf16`. Las matrices cuantizadas se almacenan como tiles Tensix (`tensix_pack.json`, `quant4.json`) y se descomprimen a `bf16` mediante la librería `tensix_bfp.packed` de `tensix-bfp-gptq`.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo, sino de un artefacto de despliegue optimizado para hardware Tenstorrent Blackhole/Wormhole, con benchmarks medidos en una Blackhole p300c con `ttnn 0.83.0`. No incluye datos sobre arquitectura interna, número de parámetros ni contexto del modelo base, por lo que esos campos figuran como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada; el repo describe un bloque encoder con atención y FFN (modelo base `amazon/chronos-3-large`) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; los ejemplos usan ventana de entrada 120 y horizonte 24 |
| Tipos de cuantización | `bfloat4_b` y `bfloat8_b` (block floating point, GPTQ), con cabeza cuantil y resto en `bf16` |
| Idiomas soportados | No aplica (modelo de series temporales); "no disponibles" según la metadata |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`), no GGUF |

Precisión por carpeta:

| Carpeta | Precisión | Tamaño (MiB) |
|---|---|---:|
| `bfp4-packed/` | Encoder attn `bfloat8_b`; FFN `bfloat4_b`; cabeza cuantil y resto `bf16` | 1336,61 |
| `bfp8-packed/` | Encoder attn y FFN `bfloat8_b`; cabeza cuantil y resto `bf16` | 1660,61 |

## Arquitectura y entrenamiento

No se han publicado en la información disponible detalles sobre la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención o enfoque de modelado de series temporales). El repositorio indica únicamente que el modelo base es `amazon/chronos-3-large`, almacenado en FP16, y que la exportación separa atención del encoder, FFN y cabeza cuantil.

El proceso de cuantización emplea GPTQ con calibración sobre series sintéticas generadas por el exportador (receta `chronos3-synthetic-v1`, licencia CC0-1.0). Las matrices cuantizadas se empaquetan como tiles Tensix y se desempaquetan a `bf16` con `tensix_bfp.packed` de `tensix-bfp-gptq`. Los cambios respecto al modelo base están documentados en el archivo `NOTICE` del repositorio.

## Capacidades

- Predicción de series temporales univariadas/multivariadas mediante cabeceras cuantiles (pipeline `time-series-forecasting`).
- Entrada en CSV con columna `value` y columna opcional `series_id`, lo que permite procesar varias series en un mismo archivo.
- Salida con horizonte configurable (el ejemplo usa horizonte 24 sobre ventana de entrada 120).
- Ejecución por lotes: se reportan tiempos con batch 32.
- Inferencia en NPUs Tenstorrent Tensix vía `tensix-runner forecast`.
- No se documentan capacidades de generación de texto, código, visión, tool calling ni agentes.

## Casos de uso

- Previsión de demanda en retail: procesar CSV con `value` y `series_id` para generar predicciones por referencia y horizonte, aprovechando lotes de 32 series por ejecución en una única Blackhole.
- Monitorización de métricas de infraestructura: usar la ventana de 120 puntos para anticipar picos de CPU, latencia o tráfico por servicio identificado con `series_id`.
- Planificación energética en entornos con restricción de consumo: el benchmark reporta 37,1 W en `bfp4-packed` y 33,3 W en `bfp8-packed` durante la inferencia, lo que encaja en despliegues de borde con presupuesto térmico limitado.
- Predicción financiera de baja latencia: mediana de 40,4 ms con `bfp4-packed` y 36,7 ms con `bfp8-packed` por serie, adecuada para actualizaciones frecuentes de indicadores.
- Evaluación offline de modelos de forecasting: usar los dos exports para comparar precisión (MAE/MASE) frente a coste de memoria y latencia antes de fijar la precisión en producción.
- Prototipado en hardware alternativo: validar pipelines de forecasting en TT-QuietBox 2 sin depender de GPUs, con carga del modelo en torno a 19–20 s.

## Benchmarks y rendimiento

Medidos en una sola Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) sobre AirPassengers, ventana 120 y horizonte 24, con `tensix-runner forecast`:

| Carpeta | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Potencia (W) | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 40,4 | 41,5 | 345,2 | 24,88 | 0,8708 | 37,1 | 19,2 |
| `bfp8-packed/` | 36,7 | 37,2 | 347,4 | 25,37 | 0,8877 | 33,3 | 20,0 |

No se han publicado resultados de benchmarks del modelo base frente a alternativas en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, Wormhole según las menciones del repositorio). No hay soporte declarado para GPU NVIDIA/AMD ni para CPU.
- Memoria: los pesos empaquetados ocupan 1336,61 MiB (`bfp4-packed`) y 1660,61 MiB (`bfp8-packed`), además del overhead de desempaquetado a `bf16`.
- Runtime: `tensix-runner` v0.2.0 o superior y `ttnn 0.83.0` en los benchmarks; librería `tensix-bfp-gptq` para desempaquetar.
- No cabe en GPU de consumo: el formato de pesos es específico de Tensix (`tensix_pack.json`), no GGUF ni safetensors estándar utilizable por vLLM, llama.cpp u Ollama.
- Latencia: mediana de 36,7–40,4 ms por serie; 345,2–347,4 ms con batch 32.
- Consumo: 33,3–37,1 W durante la inferencia en Blackhole p300c; carga del modelo en 19,2–20,0 s.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Licencia | Hardware objetivo | Rendimiento disponible |
|---|---|---|---|---|---|
| Xylolabs/chronos-3-large-Tenstorrent-Tensix | Tiles Tensix safetensors | `bfloat4_b` / `bfloat8_b` + `bf16` | Apache 2.0 | Tenstorrent Tensix (Blackhole/Wormhole) | Mediana 40,4 ms / 36,7 ms; MAE 24,88 / 25,37 (AirPassengers) |
| amazon/chronos-3-large (base) | No disponible en el repo citado (FP16 según NOTICE) | Sin cuantizar (FP16) | Apache 2.0 | No disponible | No disponible en la información proporcionada |
| Otras alternativas de forecasting en Tensix | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los benchmarks provienen de un único dataset (AirPassengers) y una sola tarjeta; no hay validación multi-dominio ni comparativa con el modelo base sin cuantizar.
- El repo no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Requiere `tensix-runner` v0.2.0 o superior y librerías específicas; no es portable a ecosistemas estándar de inferencia.
- La cuantización a `bfloat4_b`/`bfloat8_b` introduce error adicional respecto al modelo base FP16: en el benchmark, MAE empeora de 25,37 (`bfp8`) a 24,88 en valor absoluto, aunque la relación no es estrictamente monotónica con la precisión, lo que exige validar en cada dominio.
- La calibración GPTQ se hizo con series sintéticas (receta `chronos3-synthetic-v1`, CC0-1.0), no con datos reales del usuario, lo que puede degradar el rendimiento fuera de la distribución de calibración.
- No hay información sobre sesgos, robustez ante series con valores atípicos o rendimiento multilingüe (no aplica para series temporales).
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el `LICENSE` y el `NOTICE` del repositorio.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/chronos-3-large-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-large
- Modelo base (revisión concreta): https://huggingface.co/amazon/chronos-3-large/tree/7145d9f8c5e26d06b13dd03a26cb3276e22be9f6
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/chronos-3-large-tenstorrent-tensix/
