# Xylolabs/chronos-3-tiny-Tenstorrent-Tensix

## Resumen

Chronos-3-tiny en formato Tenstorrent Tensix es una exportación cuantizada de `amazon/chronos-3-tiny`, un modelo de predicción de series temporales de Amazon, adaptada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (arquitectura Tensix, chips Blackhole y Wormhole). El modelo resuelve el problema del pronóstico univariante y multivariante de series temporales mediante un pipeline de `time-series-forecasting`, tomando como entrada un CSV con una columna `value` y una columna opcional `series_id`, y devolviendo un horizonte de predicción configurable.

La aportación de esta variante no es algorítmica sino de despliegue: los pesos originales en FP16 se han reempaquetado en mosaicos Tensix con precisión de bloque flotante (`bfloat4_b` y `bfloat8_b`) mediante una receta de GPTQ con series sintéticas, lo que reduce el artefacto a entre 35 y 37 MiB y permite inferencia de baja latencia (en torno a 9-10 ms medianos por petición) con un consumo medido de aproximadamente 27-30 W en un chip Blackhole p300c.

Es relevante ahora porque demuestra que modelos de forecasting de la familia Chronos pueden salir del ecosistema GPU y ejecutarse en hardware NPU alternativo con requisitos de memoria mínimos, algo útil para despliegues en el borde, entornos industriales o plataformas con restricciones energéticas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado del repo es 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente indexados o que el proyecto es muy reciente (creado el 6 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de series temporales de la familia Chronos; la model card solo detalla el empaquetado Tensix y no la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (en los ejemplos se usa una ventana de entrada de 120 pasos y un horizonte de 24) |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point en mosaicos Tensix); cabezal de cuantiles y resto en `bf16` |
| Idiomas soportados | no disponibles (tarea numérica de series temporales, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como mosaicos TT-NN Tensix (`tensix_pack.json`, `quant4.json`), desempaquetables a `bf16` mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `amazon/chronos-3-tiny`; únicamente documenta el proceso de adaptación. Según la información disponible, el modelo original está almacenado en FP16 y se ha cuantizado mediante GPTQ con una receta de calibración basada en series sintéticas generadas por el propio exportador (`chronos3-synthetic-v1`, licencia CC0-1.0). Los cambios respecto al modelo base se detallan en el fichero `NOTICE` del repositorio.

El empaquetado divide el modelo en dos variantes: `bfp4-packed/`, donde la atención del encoder usa `bfloat8_b` y la FFN usa `bfloat4_b`, con el cabezal de cuantiles y el resto en `bf16` (35,16 MiB); y `bfp8-packed/`, donde tanto atención como FFN usan `bfloat8_b` (37,41 MiB). Las matrices cuantizadas se almacenan como mosaicos Tensix y se desempaquetan a `bf16` en tiempo de carga con la librería `tensix_bfp.packed` del proyecto `tensix-bfp-gptq`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de forecasting y no de lenguaje.

## Capacidades

- Predicción de series temporales univariantes y multivariantes: la entrada es un CSV con columna `value` y, opcionalmente, `series_id` para agrupar múltiples series.
- Pronóstico con horizonte configurable: el comando `tensix-runner forecast` acepta `--horizon` (24 en los ejemplos publicados).
- Salida probabilística mediante cabezal de cuantiles (el cabezal de cuantiles se mantiene en `bf16` en ambas variantes).
- Ejecución nativa en NPU Tenstorrent Tensix mediante `tt-metal`, `ttnn` y `tt-forge`.
- Dos niveles de precisión seleccionables por carpeta (`bfp4-packed` y `bfp8-packed`) para intercambiar tamaño y fidelidad numérica.
- No se documentan capacidades de generación de texto, código, matemáticas simbólicas, visión, audio, tool calling ni razonamiento agéntico; la tarea declarada en el pipeline es exclusivamente `time-series-forecasting`.

## Casos de uso

- Pronóstico de demanda en retail y logística: el modelo toma el histórico de ventas por `series_id` y un horizonte de 24 pasos para planificación de inventario semanal, aprovechando el bajo consumo energético (27,4 W medidos) para despliegues en tienda o almacén.
- Monitorización y mantenimiento predictivo industrial: con una ventana de entrada de 120 medidas de sensores (vibración, temperatura, corriente) se generan pronósticos de 24 pasos para detectar desviaciones antes de que se materialice una avería.
- Gestión de recursos en entornos de borde con NPU: el artefacto de 35-37 MiB cabe holgadamente en memoria y se carga en 0,1 s según las cifras publicadas, lo que permite arranques rápidos en dispositivos con presupuesto térmico y energético reducido.
- Pronóstico de demanda energética en microredes: la inferencia por lotes (batch 32 en 29,7-31,9 ms) encaja con la actualización horaria o de cuarto de hora de curvas de consumo de muchos contadores.
- Investigación en cuantización de bajo rango para NPU: el repositorio sirve como referencia reproducible de GPTQ con calibración sintética y de empaquetado de mosaicos Tensix para modelos numéricos, útil para quien quiera portar otros modelos de forecasting al hardware de Tenstorrent.
- Evaluación comparativa de precisiones `bfloat4_b` frente a `bfloat8_b`: con las métricas publicadas (MAE 34,41 frente a 42,75 en AirPassengers) se puede decidir empíricamente qué variante usar según el margen de error tolerable por aplicación.
- Integración en pipelines de CI/CD de modelos de forecasting: el comando documentado (`hf download` seguido de `tensix-runner forecast`) permite automatizar la descarga y ejecución para validación de regresiones numéricas en cada versión de `tensix-runner`.

## Benchmarks y rendimiento

Datos medidos por el autor en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) sobre el dataset AirPassengers con ventana de 120 pasos y horizonte 24, usando `tensix-runner forecast`:

| Carpeta | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Potencia (W) | Carga (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `bfp4-packed/` | 9,3 | 9,8 | 31,9 | 34,41 | 1,2044 | 27,4 | 0,1 |
| `bfp8-packed/` | 9,8 | 10,5 | 29,7 | 42,75 | 1,4960 | 29,6 | 0,1 |

No se han publicado resultados de benchmarks sobre otros conjuntos de datos ni comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- El destino de ejecución es una NPU Tenstorrent con arquitectura Tensix (Blackhole o Wormhole), no GPU NVIDIA/AMD. Los benchmarks se han tomado en un Blackhole p300c dentro de un TT-QuietBox 2.
- Memoria ocupada por el artefacto: 35,16 MiB (`bfp4-packed`) y 37,41 MiB (`bfp8-packed`), más el estado en `bf16` resultante del desempaquetado durante la carga. No se publica la VRAM ni el presupuesto de memoria de dispositivo exacto necesarios.
- Requiere `tensix-runner` v0.2.0 o superior, más el stack `tt-metal`/`ttnn`/`tt-forge` (probado con `ttnn 0.83.0`).
- No se documenta compatibilidad con CUDA, llama.cpp, Ollama, vLLM ni TGI; los pesos están empaquetados en formato Tensix propietario y requieren empaquetado desde el modelo base para otro tipo de hardware.
- Latencia y throughput publicados: mediana de 9,3 ms (bfp4) y 9,8 ms (bfp8) por pronóstico individual; 31,9 ms y 29,7 ms respectivamente para un lote de 32; carga de 0,1 s; consumo de 27,4 W y 29,6 W.
- El despliegue recomendado se documenta en la guía de Model Zoo de Xylolabs y en el repositorio `XylolabsInc/tensix-runner`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/chronos-3-tiny-Tenstorrent-Tensix | no disponible | no disponible (ejemplos con ventana 120) | `bfloat4_b`/`bfloat8_b` en mosaic Tensix + `bf16` en cabezal | Apache 2.0 | Hugging Face (0 descargas, 0 likes a la fecha de consulta), requiere `tensix-runner` >= 0.2.0 |
| amazon/chronos-3-tiny (modelo base) | no disponible | no disponible | FP16 | Apache 2.0 | Hugging Face, referencia en la model card |
| Otros modelos de forecasting de la familia Chronos | no disponible | no disponible | no disponible | Apache 2.0 en el base | no disponible |

No se dispone de datos suficientes para comparar el modelo con alternativas de la misma categoría (por ejemplo, Chronos-Bolt u otros modelos de forecasting open source), ya que la model card solo referencia al modelo base y no incluye métricas de terceros. La única comparación cuantitativa documentada es la del propio modelo frente a sí mismo en sus dos variantes de precisión.

## Limitaciones y advertencias

- El repositorio reporta 0 descargas y 0 likes y un tamaño de repo de 0.0 GB, lo que apunta a que los artefactos pueden no estar disponibles públicamente o a un despliegue muy reciente; conviene verificar la disponibilidad real antes de integrar.
- Requiere hardware específico de Tenstorrent y la librería `tensix-runner` v0.2.0 o superior; no es un modelo portable a GPU o CPU sin reprocesar el modelo base.
- Los resultados de calidad se han medido únicamente en AirPassengers, un conjunto pequeño y muy conocido; no hay evidencia publicada de rendimiento en otros dominios, series multivariantes complejas o datos con estacionalidades atípicas.
- La variante `bfp4-packed` muestra un MAE de 34,41 frente a 42,75 de `bfp8-packed` en el experimento publicado, pero al tratarse de una única serie y una única ejecución no hay garantía de que esa ventaja se mantenga en otros dominios; la comparativa de precisión debe validarse en datos propios.
- La calibración GPTQ usa series sintéticas (`chronos3-synthetic-v1`), no datos reales; es posible una deriva de cuantización en distribuciones muy alejadas de las sintéticas.
- Riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero sí de pronósticos plausiblemente incorrectos: el modelo de forecasting siempre genera una salida numérica, incluso cuando la serie de entrada es ruido o no sigue un patrón modelizable.
- Al no haber componente de lenguaje, no existe soporte multilingüe ni interpretabilidad textual de las predicciones.
- La model card aclara que es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar avisos de licencia y el fichero `NOTICE` con los cambios respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/chronos-3-tiny-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-tiny
- Revisión concreta del modelo base referenciada: https://huggingface.co/amazon/chronos-3-tiny/tree/2e83f1493447bff4ff28c9e810298afca3d52273
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/chronos-3-tiny-tenstorrent-tensix/
- Runner de ejecución: https://github.com/XylolabsInc/tensix-runner
- Librería de empaquetado BFP/GPTQ para Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
