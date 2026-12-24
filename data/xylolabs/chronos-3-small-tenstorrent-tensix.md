# Xylolabs/chronos-3-small-Tenstorrent-Tensix

## Resumen

`Xylolabs/chronos-3-small-Tenstorrent-Tensix` es una exportación cuantizada de `amazon/chronos-3-small`, un modelo de predicción de series temporales, adaptada específicamente para las NPU Tensix de Tenstorrent mediante el formato de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se distribuye en dos variantes empaquetadas en tiles de TT-NN: `bfp4-packed` (168,89 MiB) y `bfp8-packed` (195,75 MiB).

El modelo resuelve el problema de ejecutar forecasting de series temporales sobre aceleradores Tenstorrent (Blackhole, Wormhole) sin pasar por GPU convencional, con un consumo medido de entre 32,7 W y 37,0 W en una única chip Blackhole p300c. La relevancia radica en que se trata de una de las pocas adaptaciones publicadas de Chronos 3 a NPUs, con artefactos listos para ejecutar con `tensix-runner` v0.2.0 o superior.

El repositorio ocupa 0,3 GB, no registra descargas ni likes en el momento de la consulta (creado el 6 de diciembre de 2026) y mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder con cabeza de cuantiles (arquitectura heredada de `amazon/chronos-3-small`; el detalle interno no está publicado en la model card) |
| Parametros totales | No disponible (el modelo base se almacena en FP16; el repo pesa 0,3 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (los benchmarks usan ventanas de entrada de 120 pasos y horizontes de 24) |
| Tipos de cuantizacion | `bfloat4_b` (FFN) y `bfloat8_b` (atención del encoder, bloque final y cabeza de cuantiles), con el resto en `bf16`; formato block-floating-point empaquetado en tiles Tensix (`tensix_pack.json`, `quant4.json`); GPTQ con calibración sintética |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles TT-NN; se desempaquetan a `bf16` con `tensix_bfp.packed` de `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La ficha no detalla la arquitectura interna del modelo base más allá de la nomenclatura de la exportación, que identifica un encoder con bloques de atención y FFN, un bloque final y una cabeza de cuantiles (`quantile head`). La cuantización aplicada es GPTQ con calibración sobre series sintéticas generadas por el propio exportador (receta `chronos3-synthetic-v1`, licencia CC0-1.0), y toda la aritmética cuantizada emplea block-floating-point en el formato nativo de Tensix: `bfloat8_b` en la atención y el bloque final, y `bfloat4_b` en las FFN en la variante `bfp4-packed`.

El modelo base `amazon/chronos-3-small` se distribuye en FP16; las modificaciones respecto a él están documentadas en el archivo `NOTICE`. No se indican en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset original, ni si hubo etapas de ajuste por preferencias (RLHF/DPO), por lo que esos extremos quedan sin especificar.

## Capacidades

- Predicción de series temporales univariadas y multivariadas (el CSV de entrada admite una columna `value` y una columna opcional `series_id` para agrupar varias series).
- Generación de predicciones cuantílicas probabilísticas mediante la cabeza de cuantiles, lo que permite intervalos de confianza además de la mediana.
- Soporte de varios horizontes de predicción (los benchmarks documentan horizontes de 24 pasos a partir de ventanas de 120).
- Procesamiento por lotes: soporta batch de tamaño 32 en la Blackhole p300c con latencia medida.
- Inferencia en NPU Tensix mediante `tensix-runner` (flujo de línea de comandos `tensix-runner forecast`).
- Ejecución en dos perfiles de precisión (BFP4 y BFP8) que intercambian latencia, consumo y precisión de error.
- No tiene capacidades de visión, audio, tool calling ni generación de texto libre: su dominio está restringido a forecasting numérico.

## Casos de uso

- Predicción de demanda y planificación de inventario: con un CSV de histórico por `series_id` y horizontes de 24 pasos, el modelo genera pronósticos cuantílicos para decidir stocks de seguridad. El rendimiento por lotes (72,7 ms para batch 32 en BFP4) permite recalcular catálogos completos de referencias en pocos segundos.
- Monitorización de telemetría industrial: series de sensores de una máquina o planta pueden agruparse por `series_id` y predecirse en el mismo lote, con detección de anomalías a partir de la desviación respecto al intervalo cuantílico predicho.
- Forecasting energético en infraestructura de borde: el consumo medido de 32,7–37,0 W por chip permite ejecutar el modelo junto a la electrónica de control en un TT-QuietBox 2 sin recurrir a GPUs dedicadas.
- Estimación de carga y previsión de tráfico en servicios: predicciones a corto plazo (horizonte 24) para autoescalado y enrutamiento, aprovechando la latencia mediana de 17–18 ms por inferencia individual.
- Prototipos sobre hardware Tenstorrent: el repositorio sirve como referencia de despliegue de Chronos 3 en NPU Tensix con dos niveles de cuantización, útil para equipos que evalúan Wormhole o Blackhole para cargas de inferencia numérica.
- Investigación en cuantización BFP para time series: los artefactos permiten reproducir y comparar el error introducido por BFP4 frente a BFP8 (MAE 23,98 frente a 21,84 en AirPassengers) en condiciones reales de ejecución en silicio.
- Integración en pipelines financieros de previsión de costes y tesorería: las series de ingresos y gastos se procesan por lotes y alimentan modelos de tesorería basados en intervalos cuantílicos.

## Benchmarks y rendimiento

Resultados medidos en una chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) sobre el dataset AirPassengers, con ventana de entrada 120 y horizonte 24, ejecutando `tensix-runner forecast`:

| Carpeta | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Consumo (W) | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 17,1 | 18,6 | 72,7 | 23,98 | 0,8393 | 37,0 | 1,3 |
| `bfp8-packed/` | 18,2 | 18,9 | 74,0 | 21,84 | 0,7642 | 32,7 | 1,3 |

No se han publicado resultado de benchmarks frente a modelos comparables en la información disponible.

## Requisitos de hardware

- NPU Tenstorrent Tensix (Blackhole o Wormhole); los benchmarks publicados se midieron en una única chip Blackhole p300c sobre un TT-QuietBox 2 con `ttnn 0.83.0`.
- No está pensado para GPU convencional: es una exportación empaquetada en tiles Tensix que requiere software específico para desempaquetar y ejecutar.
- Software mínimo: `tensix-runner` v0.2.0 o superior, además de `tensix-bfp-gptq` para desempaquetar los pesos a `bf16`.
- Memoria: el repositorio completo ocupa 0,3 GB; `bfp4-packed` pesa 168,89 MiB y `bfp8-packed` 195,75 MiB, por lo que la huella es reducida y no se publica un requisito de VRAM/DRAM específico.
- Consumo medido: 37,0 W en BFP4 y 32,7 W en BFP8 durante la prueba sobre AirPassengers.
- Tiempo de carga: 1,3 s en ambos perfiles.
- Throughput observado: un batch de 32 tarda 72,7 ms (BFP4) y 74,0 ms (BFP8), unas 440 series/segundo aproximadamente en BFP4 según esos datos.
- No se ofrecen instrucciones de despliegue con vLLM, llama.cpp, Ollama ni TGI en la información disponible; el único flujo documentado es `tensix-runner`.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno de ejecución | Contexto / ventana | Licencia | Última actualización | Disponible |
|---|---|---|---|---|---|---|
| `Xylolabs/chronos-3-small-Tenstorrent-Tensix` | Exportación cuantizada BFP4/BFP8 de Chronos 3 small | NPU Tensix (tenstix-runner) | No disponible (benchmarks con 120→24) | Apache 2.0 | 2026-12-23 | Sí, en Hugging Face |
| `amazon/chronos-3-small` | Modelo base en FP16 | GPU/CPU convencional | No disponible en esta ficha | Apache 2.0 | No disponible | Sí, en Hugging Face |
| Otros modelos de forecasting de series temporales | No disponibles en la información proporcionada | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación cuantitativa con alternativas no puede realizarse con los datos suministrados.

## Limitaciones y advertencias

- El rendimiento publicado se limita a una única serie (AirPassengers) y a un horizonte fijo de 24 pasos; no hay evidencia de generalización a otros dominios ni a horizontes más largos.
- La cuantización BFP4 degrada la precisión frente a BFP8 en la prueba publicada (MAE 23,98 frente a 21,84; MASE 0,8393 frente a 0,7642), aunque reduce el tamaño y la latencia.
- La calibración GPTQ se hizo con series sintéticas propias del exportador, no con datos reales del usuario final, lo que puede introducir sesgos en la distribución de los pesos cuantizados.
- El proyecto es comunitario e independiente; no está afiliado ni respaldado por Tenstorrent Inc., cuyas marcas aparecen con fines de identificación.
- No hay información sobre el rendimiento del modelo base frente a alternativas, ni sobre sesgos, alucinación o cobertura de idiomas (en un modelo numérico estos conceptos se traducen en sesgos hacia patrones presentes en los datos de entrenamiento original).
- La ejecución depende de versiones concretas de software (`tensix-runner` ≥ v0.2.0, `ttnn` 0.83.0 en las pruebas), por lo que cambios de versión pueden romper la compatibilidad de los tiles empaquetados.
- La licencia es Apache 2.0, lo que permite uso comercial, pero los archivos de producción deben conservar los avisos de licencia y el `NOTICE` del repositorio.
- El repo no registra descargas ni likes en el momento de la consulta, por lo que la madurez de comunidad es baja y el soporte puede ser limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/chronos-3-small-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-small
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/chronos-3-small-tenstorrent-tensix/
- Logo de Xylolabs (dark): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup-dark.svg
- Logo de Xylolabs (light): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
