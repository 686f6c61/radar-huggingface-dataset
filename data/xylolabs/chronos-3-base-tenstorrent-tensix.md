# Xylolabs/chronos-3-base-Tenstorrent-Tensix

## Resumen

Chronos-3-base para Tenstorrent Tensix es un export cuantizado de `amazon/chronos-3-base`, un modelo especializado en prediccion de series temporales, empaquetado por Xylolabs para ejecutarse en NPUs Tenstorrent (Tensix) mediante `tt-metal`, `ttnn` y `tt-forge`. El objetivo es doble: reducir el peso del modelo original en FP16 y adaptarlo al formato nativo de tiles de Tensix, de modo que pueda desplegarse en hardware Blackhole y Wormhole.

El export se distribuye en dos variantes: BFP4, donde la atencion del encoder usa `bfloat8_b` y las capas FFN usan `bfloat4_b` (447,08 MiB), y BFP8, con atencion y FFN en `bfloat8_b` (543,08 MiB). En ambos casos, la cabeza de cuantiles y el resto de modulos se mantienen en `bf16`. Los pesos cuantizados se almacenan como tiles TT-NN (`tensix_pack.json`, `quant4.json`) y se desempaquetan a `bf16` con `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`.

Es relevante porque ofrece una via concreta para llevar un modelo de forecasting cuantizado a aceleradores Tenstorrent con metricas medidas en un Blackhole p300c: 24,4 ms de mediana por prediccion con BFP4 y 36,5 W de consumo en el escenario AirPassengers (`120 -> 24`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de serie temporal basado en encoder Transformer (derivado de `amazon/chronos-3-base`, detalles internos del modelo base no disponibles en la informacion proporcionada); export cuantizado para tiles Tensix |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el benchmark reportado usa ventana de entrada de 120 puntos y horizonte de 24) |
| Tipos de cuantizacion | BFP4: atencion del encoder `bfloat8_b`, FFN `bfloat4_b`, cabeza de cuantiles y resto `bf16`; BFP8: atencion y FFN del encoder `bfloat8_b`, cabeza de cuantiles y resto `bf16`; GPTQ para calibracion |
| Idiomas soportados | no aplica / no disponibles (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles TT-NN empaquetados (`tensix_pack.json`, `quant4.json`), desempaquetables a `bf16`; repositorio con `safetensors` en tags, tamaño total 0,9 GB |

## Arquitectura y entrenamiento

El modelo parte de `amazon/chronos-3-base` (revision `82143e8cca0640097599f53020829e66423e1f20`), almacenado en FP16, y Xylolabs redistribuye sus matrices cuantizadas en tiles nativos de Tenstorrent Tensix. La atencion del encoder y las capas FFN se almacenan en formatos block-floating-point (`bfloat8_b` y `bfloat4_b`), mientras que la cabeza de cuantiles y el resto de componentes permanecen en `bf16`. El desempaquetado se realiza con `tensix_bfp.packed` del proyecto `tensix-bfp-gptq`.

La cuantizacion se calibra con series sinteticas generadas por el propio exportador bajo la receta `chronos3-synthetic-v1` (licencia CC0-1.0), empleando GPTQ. No se dispone de informacion sobre el corpus de entrenamiento original del modelo base, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Las modificaciones respecto al modelo base se documentan en el fichero `NOTICE` del repositorio.

## Capacidades

- Prediccion de series temporales (`pipeline_tag: time-series-forecasting`) con salida probabilistica mediante cabeza de cuantiles.
- Forecasting multi-horizonte: el ejemplo de la model card usa ventana de 120 puntos y horizonte de 24.
- Procesamiento por lotes: benchmark con Batch-32 reportado en la propia ficha.
- Entrada en CSV con columna `value` obligatoria y columna opcional `series_id` para multiples series.
- Ejecucion en NPUs Tenstorrent Tensix (Blackhole, Wormhole) mediante `tensix-runner` v0.4.0 o superior.
- Dos niveles de precision intercambiables (BFP4 y BFP8) para ajustar memoria y errores de prediccion.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes, vision ni audio.

## Casos de uso

- Prediccion de demanda en retail: ejecutar `tensix-runner forecast` sobre CSV con columna `series_id` para predecir las proximas 24 horas o dias de cada SKU, aprovechando el bajo consumo medido (36,5 W con BFP4) para despliegues en tienda o en el borde.
- Monitorizacion industrial en el borde: desplegar la variante BFP4 (447 MiB) en un equipo con NPU Tenstorrent para predecir telemetria de sensores con latencias de mediana de 24,4 ms, adecuadas para alertas en tiempo real.
- Planificacion energetica y de red: usar la salida por cuantiles para estimar intervalos de confianza en la prevision de carga y gestionar picos con decisiones basadas en riesgo, no solo en media.
- Investigacion sobre cuantizacion en NPUs: comparar BFP4 frente a BFP8 empleando las metricas MAE y MASE publicadas (31,65 / 1,1075 frente a 33,95 / 1,1883) como linea base reproducible en un Blackhole p300c.
- Prototipado con agentes de codigo: la model card incluye un prompt listo para que un agente descargue el modelo y ejecute la ruta "Slowstart for humans", util en pipelines internos de evaluacion.
- Integracion en pipelines de prevision por lotes: el rendimiento Batch-32 (~155 ms en ambas variantes) permite procesar conjuntos medianos de series en una sola llamada sin salir del acelerador.
- Evaluacion de coste total de propiedad: medir consumo (36,5 W BFP4, 33,0 W BFP8) y tiempo de carga (~5,3 s y ~5,1 s) para decidir el despliegue en clústeres Tenstorrent frente a GPU convencionales.

## Benchmarks y rendimiento

Medidos en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`) sobre AirPassengers (`120 -> 24`) con `tensix-runner forecast`:

| Variante | Mediana (ms) | Media (ms) | Batch-32 (ms) | MAE | MASE | Consumo (W) | Carga (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs BFP4 (`bfp4-packed/`) | 24,4 | 24,9 | 155,5 | 31,65 | 1,1075 | 36,5 | 5,3 |
| Xylolabs BFP8 (`bfp8-packed/`) | 26,4 | 26,7 | 155,1 | 33,95 | 1,1883 | 33,0 | 5,1 |

No se han publicado resultados de benchmarks del modelo base `amazon/chronos-3-base` en la informacion disponible para comparar directamente.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole y Wormhole); el benchmark se midio en un Blackhole p300c.
- VRAM: no aplica VRAM de GPU; el export ocupa 447,08 MiB (BFP4) o 543,08 MiB (BFP8) en disco, con el repositorio completo en 0,9 GB.
- No cabe en GPU consumer por diseno: los pesos estan empaquetados como tiles TT-NN y requieren `tensix-runner` v0.4.0 o superior para desempaquetar a `bf16`.
- Opciones de despliegue: `tensix-runner` (`tensix-runner forecast ... --input FILE.csv --horizon 24`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 24,4 ms de mediana (BFP4) y 26,4 ms (BFP8) en una prediccion `120 -> 24`; Batch-32 en ~155 ms en ambas variantes.
- Consumo: 36,5 W (BFP4) y 33,0 W (BFP8) medidos en el Blackhole p300c.
- Tiempo de carga: 5,3 s (BFP4) y 5,1 s (BFP8); la primera ejecucion compila los kernels y tarda mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs chronos-3-base-Tenstorrent-Tensix (BFP4) | no disponible | 120 -> 24 en benchmark | MAE 31,65; MASE 1,1075; 24,4 ms mediana; 36,5 W | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| Xylolabs chronos-3-base-Tenstorrent-Tensix (BFP8) | no disponible | 120 -> 24 en benchmark | MAE 33,95; MASE 1,1883; 26,4 ms mediana; 33,0 W | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| amazon/chronos-3-base (FP16) | no disponible | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de forecasting comparables (por ejemplo, variantes de Chronos, TimesFM o Moirai) en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos estan empaquetados como tiles TT-NN: no son cargables directamente con bibliotecas estandar de PyTorch o safetensors sin pasar por `tensix-runner` o `tensix_bfp.packed`.
- Dependencia de version: se requiere `tensix-runner` v0.4.0 o superior; versiones anteriores pueden no interpretar `tensix_pack.json` ni `quant4.json`.
- La primera ejecucion compila kernels y tarda mas que las posteriores, algo a tener en cuenta en despliegues con arranques frecuentes.
- La cuantizacion BFP4 introduce mayor error que BFP8 en el benchmark publicado (MAE 31,65 frente a 33,95 y MASE 1,1075 frente a 1,1883; en ambos casos BFP4 es numericamente mejor en ese escenario, pero los datos solo cubren AirPassengers con `120 -> 24` y no garantizan el comportamiento en otras series).
- La calibracion GPTQ usa series sinteticas (`chronos3-synthetic-v1`), no datos reales del dominio del usuario, por lo que puede haber deriva en dominios muy distintos.
- No hay informacion sobre sesgos, alucinacion, idiomas ni robustez fuera de la tarea de forecasting numerico.
- El proyecto es una iniciativa comunitaria independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El modelo base debe consultarse para conocer limitaciones de contexto y calidad del forecasting original, no detalladas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/chronos-3-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-base
- Revision del modelo base citada: https://huggingface.co/amazon/chronos-3-base/tree/82143e8cca0640097599f53020829e66423e1f20
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/chronos-3-base-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
