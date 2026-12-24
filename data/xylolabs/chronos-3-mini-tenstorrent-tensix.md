# Xylolabs/chronos-3-mini-Tenstorrent-Tensix

## Resumen

Chronos-3-mini para Tenstorrent Tensix es una exportación cuantizada del modelo de forecasting de series temporales `amazon/chronos-3-mini`, publicada por Xylolabs el 6 de diciembre de 2026 y actualizada el 23 de diciembre de 2026. El modelo está empaquetado en tiles nativos de TT-NN (`tensix_pack.json`, `quant4.json`) para ejecutarse en NPUs Tensix de Tenstorrent (arquitectura Blackhole y Wormhole) mediante el runner `tensix-runner` v0.2.0 o superior.

La propuesta resuelve un problema concreto de despliegue: llevar un modelo de forecasting de series temporales a aceleradores Tensix con cuantización en bloque de punto flotante (block floating point, BFP), en concreto `bfloat4_b` y `bfloat8_b`. Se ofrecen dos carpetas: `bfp4-packed/` (atención del encoder en `bfloat8_b`, FFN en `bfloat4_b`, cabeza de cuantiles y resto en `bf16`; 60,14 MiB) y `bfp8-packed/` (atención y FFN en `bfloat8_b`, resto en `bf16`; 66,14 MiB).

Es relevante porque demuestra inferencia de series temporales en hardware no-GPU con latencias de milisegundos (10,5-11,6 ms de mediana en una única chip Blackhole p300c) y consumo de 29,5-33,0 W, lo que abre la puerta a forecasting en el borde con presupuesto energético restringido. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de amazon/chronos-3-mini (transformer encoder con cabeza de cuantiles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b`, `bfloat4_b` (block floating point / GPTQ) y `bf16` para cabeza de cuantiles y resto |
| Idiomas soportados | No disponible (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles TT-NN (`tensix_pack.json`, `quant4.json`) en safetensors; no son pesos estándar HF, requieren `tensix-runner` |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada de `amazon/chronos-3-mini`, un modelo de forecasting de series temporales del que la model card no detalla el número de parámetros ni la configuración de capas. Por la descripción de las carpetas se infiere una arquitectura de transformer encoder con atención y FFN cuantizables de forma independiente, más una cabeza de cuantiles que se mantiene en `bf16`. La cuantización emplea GPTQ con punto flotante en bloque (BFP), calibrado con series sintéticas generadas por el propio exportador (`chronos3-synthetic-v1`, licencia CC0-1.0).

Los pesos cuantizados se almacenan como tiles Tensix nativos en `tensix_pack.json` y `quant4.json` y se desempaquetan a `bf16` mediante `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`. No se indica ninguna innovación adicional de entrenamiento (RLHF, DPO, decodificación especulativa ni attention lineal) en la información disponible. El modelo base se almacena en FP16 y los cambios respecto a él se documentan en el archivo `NOTICE`.

## Capacidades

- Forecasting de series temporales univariadas y con identificador de serie opcional (`series_id`).
- Entrada en CSV con columna `value` obligatoria y `series_id` opcional; salida con horizonte configurable (por ejemplo, 24 pasos).
- Predicción probabilística mediante cabeza de cuantiles (la estructura de carpetas distingue una "quantile head" en `bf16`).
- Inferencia por lotes: se reporta rendimiento con batch-32 (37,2-37,7 ms).
- Ejecución en NPUs Tenstorrent Tensix mediante `tensix-runner` v0.2.0 o posterior.
- No se indica soporte de tool calling, agentes, visión ni audio; es un modelo de forecasting, no un LLM generalista.
- No se indica capacidad multilingüe ni manejo de texto.

## Casos de uso

- Forecasting de demanda a corta distancia en el borde: desplegar `bfp4-packed` en una chip Blackhole p300c con 10,5 ms de mediana permite recalcular predicciones de 24 pasos casi en tiempo real sobre series de sensores o ventas.
- Predicción de consumo eléctrico en gateways industriales: el consumo de 29,5-33,0 W y la carga de 0,3 s permiten ejecutar el modelo en hardware embebido junto a la telemetría.
- Planificación de capacidad en redes: usar el modo batch-32 (37,7 ms) para predecir 32 series simultáneas en funciones de mantenimiento predictivo.
- Monitorización de infraestructura: alertas tempranas sobre métricas (CPU, latencia, tráfico) mediante predicciones con cuantiles y MASE de 1,6969-1,7580 en AirPassengers.
- Investigación de técnicas de cuantización BFP: el repositorio permite comparar `bfloat4_b` frente a `bfloat8_b` en la misma infraestructura, con diferencias medibles de precisión (MAE 50,23 frente a 48,49).
- Integración en pipelines de datos mediante `tensix-runner forecast` sobre ficheros CSV, útil para validaciones offline y reproducibilidad experimental.
- Evaluación de hardware alternativo a GPU en equipos de bajo consumo energético, comparando potencia y latencia frente a despliegues CUDA.

## Benchmarks y rendimiento

Resultados medidos en una Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) sobre AirPassengers (`120 -> 24` horizonte) con `tensix-runner forecast`:

| Carpeta | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Potencia (W) | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 10,5 | 11,1 | 37,7 | 50,23 | 1,7580 | 29,5 | 0,3 |
| `bfp8-packed/` | 11,6 | 12,0 | 37,2 | 48,49 | 1,6969 | 33,0 | 0,3 |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K no aplican a un modelo de forecasting). Tampoco hay comparación frente al modelo base en FP16.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole y Wormhole según las menciones de la model card). No está pensado para GPU convencional.
- VRAM estimada: no disponible; el tamaño del repo es de 0,1 GB y las carpetas pesan 60,14 MiB (`bfp4-packed`) y 66,14 MiB (`bfp8-packed`), lo que sugiere un consumo de memoria pequeño, aunque no se especifica.
- GPU recomendadas: no aplica; el modelo no se exporta para CUDA. No se proporcionan recomendaciones de GPU.
- Cabe en GPU de consumo: el formato empaquetado no es directamente ejecutable en GPU convencional; se requiere `tensix-runner` y chip Tensix.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior; descarga con `hf download Xylolabs/chronos-3-mini-Tenstorrent-Tensix --include "bfp4-packed/*"`; ejecución con `tensix-runner forecast <carpeta> --input FILE.csv --horizon 24`.
- Latencia y throughput: mediana 10,5-11,6 ms, media 11,1-12,0 ms y batch-32 37,2-37,7 ms en Blackhole p300c; carga de 0,3 s.
- Consumo energético: 29,5 W (`bfp4-packed`) y 33,0 W (`bfp8-packed`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AirPassengers, 120->24) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/chronos-3-mini-Tenstorrent-Tensix` (`bfp4-packed`) | No disponible | No disponible | MAE 50,23; MASE 1,7580 | Apache 2.0 | HF, 0 descargas, 0 likes |
| `Xylolabs/chronos-3-mini-Tenstorrent-Tensix` (`bfp8-packed`) | No disponible | No disponible | MAE 48,49; MASE 1,6969 | Apache 2.0 | HF, 0 descargas, 0 likes |
| `amazon/chronos-3-mini` | No disponible | No disponible | No disponible en la información | Apache 2.0 | HF |

No hay más alternativas comparables documentadas en la información proporcionada; no se dispone de datos del modelo base en FP16 ni de otros modelos de forecasting de tamaño equivalente.

## Limitaciones y advertencias

- La información sobre arquitectura, parámetros y contexto es muy limitada; cualquier decisión de producción debe complementarse con las especificaciones de `amazon/chronos-3-mini`.
- El formato de pesos empaquetado (`tensix_pack.json`, `quant4.json`) solo es utilizable con `tensix-runner` v0.2.0 o posterior; no es portable a `llama.cpp`, vLLM, Ollama ni TGI.
- La cuantización `bfloat4_b` introduce pérdida de precisión medible (MAE 50,23 frente a 48,49 en `bfp8-packed`), por lo que conviene validar la calidad en cada dominio.
- El modelo no es multilingüe ni maneja texto; limitar su uso a forecasting de series temporales.
- No se dispone de información sobre sesgos, riesgo de alucinación en el ámbito de predicción ni restricciones específicas más allá de Apache 2.0.
- La cuantización se calibró con series sintéticas (`chronos3-synthetic-v1`) generadas por el exportador, no con datos reales del usuario final; puede haber un sesgo de dominio.
- El repositorio tiene 0 descargas y 0 likes y el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se han publicado benchmarks fuera de AirPassengers; el horizonte y los resultados pueden variar sustancialmente en otras series.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-mini
- Modelo base (revisión referenciada): https://huggingface.co/amazon/chronos-3-mini/tree/5cb6b99d5bc3d8c2817dd54045e683835aba4746
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/chronos-3-mini-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
