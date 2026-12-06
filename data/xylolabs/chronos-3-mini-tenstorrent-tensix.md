# Xylolabs/chronos-3-mini-Tenstorrent-Tensix

## Resumen

chronos-3-mini-Tenstorrent-Tensix es una version cuantizada del modelo de series temporales amazon/chronos-3-mini, adaptada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo original de Amazon resuelve el problema de la previsión (forecasting) de series temporales mediante un modelo de fundacion preentrenado, y esta variante lo hace desplegable en hardware de Tenstorrent usando formatos de coma flotante por bloques (block floating point, BFP) propios de la plataforma tt-metal.

La cuantizacion se realiza mediante GPTQ sobre rejillas BFP4 y BFP8, con calibracion sobre series sinteticas generadas por el exportador. Se ofrecen dos carpetas de pesos: `bfp4/`, donde las proyecciones de atencion del encoder se guardan en bfloat8_b y las proyecciones feed-forward en bfloat4_b, y `bfp8/`, donde ambas se guardan en bfloat8_b. La cabeza de cuantiles y el resto de tensores permanecen en bf16. El repositorio ocupa aproximadamente 0,1 GB.

El interes de esta ficha radica en que es un ejemplo concreto de portado de un modelo de forecasting a un backend no convencional (NPU Tensix), con validacion numerica publicada (PCC superior a 0,99 en cuantiles sobre Blackhole simulado) y licencia Apache 2.0 heredada del modelo base. Es relevante para equipos que evaluan inferencia de series temporales en hardware de Tenstorrent en lugar de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de fundacion para series temporales basado en transformer encoder (arquitectura del base amazon/chronos-3-mini); detalles finos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) sobre rejillas block floating point; GPTQ para calibracion |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp8/, con quant4.json) |

## Arquitectura y entrenamiento

El modelo base amazon/chronos-3-mini es un modelo de fundacion para forecasting de series temporales; esta variante conserva su arquitectura (encoder con bloques de atencion y feed-forward, mas una cabeza de cuantiles que produce 103 cuantiles por prediccion) y solo modifica la representacion numerica de los pesos. La cuantizacion aplica GPTQ sobre rejillas block floating point: en `bfp4/` las proyecciones de atencion del encoder van en bfloat8_b y las feed-forward en bfloat4_b; en `bfp8/` ambas van en bfloat8_b. La cabeza de cuantiles y el resto de tensores se convierten de FP16 a bf16.

El proceso de calibracion GPTQ usa series sinteticas generadas por el exportador (receta `chronos3-synthetic-v1`, licencia CC0-1.0). No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si hubo RLHF o DPO, ya que se trata de una adaptacion de pesos y no de un reentrenamiento.

## Capacidades

- Prevision de series temporales (time-series forecasting) con horizonte configurable mediante el parametro `--horizon`.
- Salida probabilistica: genera 103 cuantiles por paso de prediccion, lo que permite intervalos de confianza y estimaciones de mediana.
- Entrada en CSV con columna `value` y columna opcional `series_id` para multiples series.
- Ejecucion sobre NPU Tenstorrent Tensix mediante el runner tensix-runner y el stack tt-metal/ttnn.
- Dos variantes de precision (bfp4 y bfp8) para balancear fidelidad numerica y uso de recursos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues; es un modelo especializado en series temporales.

## Casos de uso

- Prevision de demanda en retail: alimentar series historicas de ventas por SKU como CSV con `series_id` y obtener cuantiles de demanda futura para planificacion de stock, aprovechando la salida probabilistica para gestionar incertidumbre.
- Planificacion de capacidad en infraestructura: predecir carga de CPU, red o energia a partir de series historicas y usar los intervalos de cuantiles para dimensionar recursos con margen de seguridad.
- Forecasting financiero de series de precios o volumenes: generar distribuciones predictivas en lugar de un unico punto, util para analisis de riesgo; la licencia Apache 2.0 facilita su integracion en productos.
- Monitorizacion industrial y mantenimiento predictivo: predecir la evolucion de sensores (temperatura, vibracion) y detectar desviaciones respecto al intervalo esperado.
- Despliegue en hardware Tenstorrent: escenarios donde se quiere inferencia de series temporales en NPUs Tensix (por ejemplo, entornos con requisitos de eficiencia energetica) usando tensix-runner sobre las carpetas bfp4 o bfp8.
- Evaluacion comparativa de cuantizacion: usar las dos carpetas para medir el impacto de BFP4 frente a BFP8 en la calidad de la prevision antes de fijar una configuracion en produccion.
- Prototipado de pipelines de forecasting en CPU: aunque el objetivo es Tensix, el runner permite validar el flujo CSV-a-cuantiles con datos propios antes de pasar a hardware.

## Benchmarks y rendimiento

La model card no publica metricas de error de forecasting (MASE, sMAPE, etc.) frente al modelo base. Solo se documentan comprobaciones de fidelidad numerica:

| Comprobacion | Resultado |
|---|---|
| Lectura de matrices en rejilla (bfp4 y bfp8, host y DRAM) | Exacta |
| PCC bloques encoder 0 y 5, bfp4, Blackhole simulado (ttsim) vs base en CPU | 0,999986 y 0,999980 |
| PCC de los 103 cuantiles y la mediana del forecast, bfp4 | Superior a 0,99 |
| Comprobacion de rejilla bfp8 | Solo verificacion de rejilla |

No se han publicado resultados de benchmarks de calidad predictiva en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica directamente; el modelo esta pensado para NPU Tensix. El repositorio pesa unos 0,1 GB y cada carpeta ocupa 88,62 MiB.
- Hardware objetivo: Tenstorrent Blackhole (validado mediante simulador ttsim v1.16.0); no se confirma soporte en otras generaciones Tensix.
- CPU: se usa x86_64 como referencia para las comprobaciones de capas.
- No se indica compatibilidad con GPU consumer (RTX 4090, etc.) ni con CUDA.
- Despliegue: tensix-runner (comando `tensix-runner forecast ...`), stack tt-metal/ttnn/tt-forge.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/chronos-3-mini-Tenstorrent-Tensix | no disponible | no disponible | NPU Tenstorrent Tensix | Apache 2.0 | Hugging Face |
| amazon/chronos-3-mini (base) | no disponible | no disponible | CPU/GPU convencional | Apache 2.0 | Hugging Face |
| Otras variantes cuantizadas de chronos-3-mini | no disponible | no disponible | segun backend | Apache 2.0 (heredada) | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en series temporales; no es un modelo de lenguaje y no debe usarse para generacion de texto, codigo ni tareas conversacionales.
- La validacion numerica de bfp4 se limita a bloques 0 y 5 del encoder y a hardware Blackhole simulado (ttsim); no hay validacion en silicio real documentada.
- La carpeta bfp8 solo cuenta con comprobacion de rejilla, sin comparacion de capas frente al modelo base.
- La calibracion GPTQ usa series sinteticas, lo que puede no representar la distribucion de datos reales del usuario; conviene validar el error de forecasting con datos propios.
- No se publican metricas de calidad predictiva (MASE, sMAPE, WQL) ni comparacion con el modelo base en tareas reales.
- Dependencia de un runner y stack especificos (tensix-runner, tt-metal); no es portable a vLLM, llama.cpp u Ollama.
- Licencia Apache 2.0 permite uso comercial, pero se deben conservar los ficheros LICENSE y NOTICE de cada carpeta.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de predicciones erroneas fuera del dominio de calibracion; usar los cuantiles para cuantificar incertidumbre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/chronos-3-mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-mini
- Codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/4316383
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/chronos-3-mini-Tenstorrent-Tensix/blob/main/LICENSE
