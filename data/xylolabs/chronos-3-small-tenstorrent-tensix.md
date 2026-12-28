# Xylolabs/chronos-3-small-Tenstorrent-Tensix

## Resumen

Xylolabs/chronos-3-small-Tenstorrent-Tensix es una exportación cuantizada en formato de bloques (block-floating-point) del modelo de predicción de series temporales amazon/chronos-3-small, preparada por Xylolabs para ejecutarse sobre aceleradores Tensix de Tenstorrent (Blackhole y Wormhole). El modelo base es un modelo de forecasting de series temporales de Amazon, y esta versión redistribuye sus pesos en mosaicos (tiles) específicos de TT-NN, con precisiones bfloat4_b y bfloat8_b, para su uso con el runtime tensix-runner.

La relevancia radica en que permite ejecutar un modelo de forecasting en hardware de inferencia alternativo a GPU (NPU de Tenstorrent), con un tamaño de repositorio de aproximadamente 0,3 GB y manifiestos de cuantización que reducen la huella de memoria respecto al modelo base en FP16. El pipeline declarado es time-series-forecasting y la licencia es Apache 2.0, heredada del modelo base.

No se dispone de información sobre la arquitectura interna detallada, el número de parámetros ni la longitud de contexto en la información proporcionada; la model card se centra en el proceso de exportación, cuantización y rendimiento en hardware Tenstorrent.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: amazon/chronos-3-small) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | block-floating-point: bfloat4_b y bfloat8_b (encoder attn en bfloat8_b; FFN en bfloat4_b/bfloat8_b; cabeza de cuantiles en bfloat8_b; resto en bf16) |
| Idiomas soportados | no disponible (tarea numérica de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con mosaicos Tensix (tensix_pack.json, quant4.json); empaquetados en bfp4-packed/ y bfp8-packed/ |

Tamaños de exportación: BFP4 = 168,89 MiB; BFP8 = 195,75 MiB. Tamaño del repositorio: 0,3 GB.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención o número de capas). El modelo base es amazon/chronos-3-small, almacenado en FP16, y esta exportación lo transforma en formato de bloques de punto flotante compatible con TT-NN: las matrices cuantizadas se guardan como mosaicos Tensix y se desempaquetan a bf16 mediante tensix_bfp.packed del proyecto tensix-bfp-gptq.

El proceso de cuantización emplea GPTQ con calibración sobre series sintéticas generadas por el exportador (receta chronos3-synthetic-v1, licencia CC0-1.0). En la variante BFP4, la atención del encoder usa bfloat8_b, el FFN usa bfloat4_b (con el bloque final en bfloat8_b), la cabeza de cuantiles usa bfloat8_b y el resto permanece en bf16. En la variante BFP8, atención y FFN del encoder usan bfloat8_b, mientras que la cabeza de cuantiles y el resto quedan en bf16. Los cambios respecto al modelo base se documentan en el archivo NOTICE. No se dispone de datos sobre el corpus de entrenamiento original, número de tokens ni técnicas de ajuste (RLHF/DPO).

## Capacidades

- Predicción de series temporales (time-series forecasting) con horizonte configurable; el ejemplo de la model card usa horizonte 24.
- Entrada en CSV con columna `value` obligatoria y columna opcional `series_id` para múltiples series.
- Predicción por cuantiles (quantile head), según la descripción de la cabeza de cuantiles.
- Procesamiento por lotes (se reporta rendimiento con batch-32).
- Ejecución en NPU Tenstorrent Tensix mediante tensix-runner v0.4.0 o posterior.
- No se documentan capacidades de generación de texto, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Pronóstico de demanda en retail y logística: el modelo genera predicciones con cuantiles a partir de CSV históricos, lo que permite planificar inventario con intervalos de incertidumbre; el tamaño reducido (168,89 MiB en BFP4) facilita despliegues en hardware Tenstorrent de borde.
- Predicción de carga en infraestructura: series de métricas (CPU, tráfico, energía) con horizonte de 24 pasos se procesan en lotes de 32 en 72,7 ms (BFP4) sobre un chip Blackhole p300c, adecuado para bucles de control casi en tiempo real.
- Monitorización industrial: sensores de planta con columnas `value` y `series_id` para múltiples sensores; la latencia mediana de 17,1 ms (BFP4) permite detección temprana de desviaciones.
- Planificación energética: forecasting de consumo o generación renovable a corto plazo con cuantiles para gestión de riesgos, usando BFP8 si se prioriza precisión (MASE 0,7642 frente a 0,8393 en BFP4).
- Evaluación en entornos con restricciones de GPU: sustitución de GPU por NPU Tenstorrent en pipelines de inferencia donde no hay disponibilidad de CUDA, con consumo medido de 32,7–37,0 W.
- Prototipado de pipelines de forecasting en CSV: el comando `tensix-runner forecast ... --input FILE.csv --horizon 24` permite validar rápidamente el modelo sobre datos propios antes de integrarlo.

## Benchmarks y rendimiento

Mediciones en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, ttnn 0.83.0) sobre AirPassengers (120 -> 24) con tensix-runner forecast:

| Carpeta | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Potencia (W) | Carga (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 17,1 | 18,6 | 72,7 | 23,98 | 0,8393 | 37,0 | 1,3 |
| BFP8 (`bfp8-packed/`) | 18,2 | 18,9 | 74,0 | 21,84 | 0,7642 | 32,7 | 1,3 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. La primera ejecución compila los kernels y tarda más.

## Requisitos de hardware

- NPU Tenstorrent Tensix (Blackhole p300c o compatible con tensix-runner v0.4.0 o posterior); no se indica compatibilidad con Wormhole más allá de la mención en la model card.
- Memoria: el repositorio ocupa 0,3 GB; las carpetas pesan 168,89 MiB (BFP4) y 195,75 MiB (BFP8).
- No cabe en GPU consumer ni en GPU convencionales en este formato: los pesos están empaquetados como mosaicos Tensix y requieren el runtime tensix-runner.
- Despliegue: tensix-runner (comando `tensix-runner forecast`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 17,1 ms y 18,2 ms por petición (BFP4/BFP8); batch-32 en 72,7 ms y 74,0 ms; carga de 1,3 s; potencia 37,0 W (BFP4) y 32,7 W (BFP8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/chronos-3-small-Tenstorrent-Tensix (BFP4/BFP8) | no disponible | no disponible | Mediana 17,1/18,2 ms en Blackhole p300c; MAE 23,98/21,84; MASE 0,8393/0,7642 | Apache 2.0 | Hugging Face (Xylolabs), runtime tensix-runner |
| amazon/chronos-3-small (base, FP16) | no disponible | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (Amazon) |
| Otros modelos de forecasting de series temporales | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es con el modelo base amazon/chronos-3-small en FP16: esta exportación reduce el tamaño a 168,89–195,75 MiB y cuantiza a bfloat4_b/bfloat8_b, pero los datos de precisión del base no se incluyen en la información disponible.

## Limitaciones y advertencias

- La cuantización BFP4 degrada la precisión frente a BFP8 en la prueba de AirPassengers (MAE 23,98 frente a 21,84; MASE 0,8393 frente a 0,7642), por lo que debe elegirse la precisión según la tolerancia del caso de uso.
- Los pesos solo son utilizables con tensix-runner y hardware Tenstorrent Tensix; no son directamente portables a ecosistemas CUDA, llama.cpp o vLLM.
- El proyecto es una comunidad independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas mencionadas pertenecen a Tenstorrent Inc.
- La calibración GPTQ se realizó con series sintéticas (chronos3-synthetic-v1), lo que puede introducir sesgos en dominios reales no representados.
- No se dispone de información sobre sesgos, comportamiento en datos atípicos, idiomas o límites de contexto; el modelo es numérico y no se documentan capacidades textuales.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse el archivo LICENSE y las atribuciones del NOTICE.
- La primera ejecución compila kernels y presenta una latencia mayor.
- La model card incluye una instrucción para agentes de código; no debe interpretarse como parte de la ficha técnica ni ejecutarse automáticamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-small-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-small
- Revisión del modelo base referenciada en la model card: https://huggingface.co/amazon/chronos-3-small/tree/807c03969daac1d7048aa2af2b7dadcee11d4747
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/chronos-3-small-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
