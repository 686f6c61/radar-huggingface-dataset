# Xylolabs/chronos-3-base-Tenstorrent-Tensix

## Resumen

Chronos-3-base para Tenstorrent Tensix es una exportacion cuantizada del modelo de series temporales `amazon/chronos-3-base`, publicada por Xylolabs. El modelo original es un modelo de pronostico de series temporales (time-series forecasting) de Amazon, y esta version lo empaqueta en formatos de precision reducida (`bfloat4_b` y `bfloat8_b`, block-floating-point) disenados especificamente para las NPU Tensix de Tenstorrent mediante el stack `tt-metal`, `ttnn` y `tt-forge`.

El objetivo de esta exportacion es ejecutar inferencia de pronostico de series temporales en hardware Tenstorrent (por ejemplo, la chip Blackhole p300c) con un consumo de potencia y un tiempo de carga reducidos. El repositorio ocupa 0,9 GB e incluye dos carpetas empaquetadas con distinta precision, con matrices cuantizadas almacenadas como tiles Tensix y desempaquetadas a `bf16` en tiempo de ejecucion.

La relevancia actual reside en que demuestra la portabilidad de un modelo de pronostico de series temporales hacia un acelerador especializado distinto de GPU, con mediciones publicadas de latencia, MAE, MASE y potencia en una carga de referencia (AirPassengers). No obstante, el proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de pronostico de series temporales (amazon/chronos-3-base), exportado con cuantizacion block-floating-point (BFP) para tiles Tensix; el tipo exacto de arquitectura del modelo base no se detalla en la informacion disponible |
| Parametros totales | No disponible (el modelo base se denomina "base"; no se indican cifras de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en los benchmarks se usa ventana de entrada 120 y horizonte 24 sobre AirPassengers) |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block-floating-point); encoder attn y FFN en BFP, quantile head y resto en bf16 |
| Idiomas soportados | No disponibles (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` y tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`), desempaquetados a bf16 con `tensix_bfp.packed` |

## Arquitectura y entrenamiento

Esta version hereda la arquitectura de `amazon/chronos-3-base` (almacenado en FP16) y aplica sobre ella un proceso de cuantizacion post-entrenamiento de tipo GPTQ con formato block-floating-point. Las matrices cuantizadas se almacenan como tiles nativos de TT-NN Tensix y se desempaquetan a `bf16` en tiempo de ejecucion. Se ofrecen dos configuraciones: `bfp4-packed` (encoder attn en `bfloat8_b`, FFN en `bfloat4_b`, quantile head y resto en `bf16`) y `bfp8-packed` (encoder attn y FFN en `bfloat8_b`, quantile head y resto en `bf16`).

La calibracion para GPTQ se realizo con series sinteticas generadas por el exportador (receta `chronos3-synthetic-v1`, bajo licencia CC0-1.0). No se detalla el numero de tokens de entrenamiento, la composicion del dataset del modelo base, ni si hubo RLHF/DPO o otras fases de entrenamiento; esa informacion no esta disponible en la documentacion proporcionada. El paquete requiere `tensix-runner` v0.2.0 o superior para su ejecucion.

## Capacidades

- Pronostico de series temporales (pipeline `time-series-forecasting`): genera predicciones futuras de horizonte configurable (en los benchmarks se usa horizonte 24).
- Soporte de prediccion probabilistica mediante quantile head (cabeza de cuantiles).
- Entrada en formato CSV con columna `value` y columna opcional `series_id`, lo que permite pronosticar multiples series en un mismo fichero.
- Inferencia por lotes: se reportan tiempos con batch de 32 series.
- Ejecucion optimizada para NPU Tenstorrent Tensix con precision block-floating-point.
- No dispone de capacidad de generacion de texto, codigo, vision, audio ni tool calling; es un modelo especializado en series temporales.

## Casos de uso

- Pronostico de demanda de negocio: usar `tensix-runner forecast` sobre series historicas de ventas en CSV y obtener pronosticos a horizonte 24 para planificacion de inventario, aprovechando la salida de cuantiles para estimar escenarios pesimista y optimista.
- Monitorizacion de infraestructura: procesar series de metricas (latencia, CPU, red) en lote (batch 32) con baja latencia (del orden de 155 ms para 32 series en bfp4 en Blackhole p300c) para anticipar saturaciones.
- Prevision de carga energetica: ejecutar el modelo en una plataforma con NPU de bajo consumo (33-36,5 W medidos) para pronosticar curvas de consumo en dispositivos o nodos con restricciones termicas y de potencia.
- Investigacion acadêmica en series temporales: evaluar el impacto de la cuantizacion BFP4/BFP8 frente al modelo base en FP16 usando metricas como MAE y MASE sobre conjuntos de referencia como AirPassengers.
- Integracion en pipelines embebidos o de borde: desplegar el pronostico en hardware Tenstorrent Wormhole o Blackhole embebido, reduciendo la dependencia de GPU y el tiempo de arranque (tiempo de carga medido de 5,1-5,3 s).
- Prototipado rapido con el Model Zoo de Xylolabs: seguir la guia de ejecucion y el runner para comparar configuraciones `bfp4-packed` y `bfp8-packed` en la misma tarea y elegir el compromiso precision/rendimiento adecuado.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`), tarea AirPassengers con ventana de entrada 120 y horizonte 24, ejecutando `tensix-runner forecast`:

| Carpeta | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Potencia (W) | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 24,4 | 24,9 | 155,5 | 31,65 | 1,1075 | 36,5 | 5,3 |
| `bfp8-packed/` | 26,4 | 26,7 | 155,1 | 33,95 | 1,1883 | 33,0 | 5,1 |

No se han publicado en la informacion disponible resultados de benchmarks de este modelo frente a MMLU, HumanEval, GSM8K u otros estandares de LLM, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole, Wormhole), con `tt-metal`, `ttnn` 0.83.0 y `tt-forge`; se han publicado mediciones en una chip Blackhole p300c dentro de TT-QuietBox 2.
- Software requerido: `tensix-runner` v0.2.0 o superior, y utilidades de `tensix-bfp-gptq` para desempaquetar los tiles a `bf16`.
- Tamano en disco: 447,08 MiB para `bfp4-packed` y 543,08 MiB para `bfp8-packed` (repositorio total de 0,9 GB).
- VRAM en GPU: no disponible; este formato esta pensado para NPU Tensix, no para GPU convencional. No se documenta ejecucion en CUDA.
- Encaje en GPU de consumo: no disponible para este formato. La ejecucion del modelo base `amazon/chronos-3-base` en GPU no esta documentada en la informacion proporcionada.
- Consumo y latencia medidos: 33,0-36,5 W y 24,4-26,7 ms por serie (o 155,1-155,5 ms para batch 32) en Blackhole p300c.
- Opciones de despliegue: `tensix-runner` (comando `tensix-runner forecast`), descarga via `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.

## Comparativa con modelos similares

| Modelo | Precision / formato | Hardware objetivo | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/chronos-3-base-Tenstorrent-Tensix | BFP4/BFP8 empaquetado Tensix | NPU Tenstorrent Tensix | No disponible (ventana 120 en benchmarks) | MAE 31,65 / MASE 1,1075 (bfp4) en AirPassengers; 24,4 ms mediana | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| amazon/chronos-3-base | FP16 | No especificado en la informacion disponible | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (modelo base) |

No se dispone en la informacion proporcionada de datos detallados de modelos comparables adicionales (por ejemplo, otras variantes de Chronos u otros modelos de pronostico de series temporales) para completar la comparativa con parametros, contexto y rendimiento verificables.

## Limitaciones y advertencias

- Dependencia estricta del stack Tenstorrent: requiere `tensix-runner` v0.2.0+ y las herramientas de `tensix-bfp-gptq`; no se documenta uso fuera de NPU Tensix.
- Proyecto comunitario independiente: la model card declara explicitamente que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Calibracion GPTQ con datos sinteticos (`chronos3-synthetic-v1`), lo que puede no representar la distribucion de series reales de un dominio concreto y afectar a la precision en produccion.
- Degradacion de precision esperada por cuantizacion a 4 y 8 bits: los propios benchmarks muestran diferencias de MAE (31,65 en bfp4 frente a 33,95 en bfp8) y MASE (1,1075 frente a 1,1883), por lo que conviene validar sobre datos propios.
- Riesgo de alucinacion en series temporales: como cualquier modelo de pronostico probabilistico, puede producir extrapolaciones poco fiables fuera del rango de valores o patrones vistos en los datos de calibracion.
- Ambito limitado: solo pronostico de series temporales; no genera texto, no soporta tool calling, agentes ni capacidades multilingues.
- Contexto: no se documenta la longitud maxima de ventana; los benchmarks usan ventana de 120 y horizonte 24, y no se garantiza el rendimiento con ventanas mayores.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` en el repositorio para conocer los cambios respecto al modelo base.
- Sin adopcion ni validacion de la comunidad hasta la fecha: el repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia externa de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/chronos-3-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-base
- Revision del modelo base referenciada en la model card: https://huggingface.co/amazon/chronos-3-base/tree/82143e8cca0640097599f53020829e66423e1f20
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/chronos-3-base-tenstorrent-tensix/
