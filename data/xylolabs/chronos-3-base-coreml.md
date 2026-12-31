# Xylolabs/chronos-3-base-CoreML

## Resumen

Xylolabs/chronos-3-base-CoreML es una conversion a Core ML en precision int8 del modelo de prediccion de series temporales amazon/chronos-3-base, empaquetada especificamente para ejecutarse en el Neural Engine deApple. Se trata de un modelo de forecasting zero-shot: predice valores futuros de una serie sin necesidad de entrenamiento adicional, trabajando con hasta 8 series relacionadas a la vez, valores futuros conocidos (precios, festivos) y horizontes de hasta 1.024 pasos.

El modelo base es de Amazon y esta distribuido bajo licencia Apache-2.0. La conversion de Xylolabs (repo de 0,4 GB) anade cuantizacion int8 y compilacion para Core ML, con un script de inferencia y benchmarks propios que comparan la precision frente al modelo original en FP32. Es relevante para desarrolladores que quieren inferencia de series temporales en local en hardware Apple sin depender de frameworks de servidor.

La ficha se publico el 28 de diciembre de 2026 y se actualizo el 29 de diciembre de 2026, con 22 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es amazon/chronos-3-base; la ficha no detalla la arquitectura interna) |
| Parametros totales | No disponible (el paquete Core ML ocupa 449 MB en int8) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | Hasta 8.192 puntos de historia; horizonte de hasta 1.024 pasos; hasta 8 series relacionadas simultaneas |
| Tipos de cuantizacion | int8 (Core ML); original en FP32 |
| Idiomas soportados | No disponible (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete .mlpackage; 449 MB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base amazon/chronos-3-base, ni el numero de parametros, ni los datos de entrenamiento. La ficha de Xylolabs se limita a describir el proceso de conversion: empaquetado en Core ML con cuantizacion int8, compilacion para Apple Neural Engine y un wrapper en Python (`Chronos3()`) que reproduce el comportamiento del original.

Una innovacion destacable de la implementacion es el promediado simetrico: igual que el original, el wrapper ejecuta dos pasadas y promedia el resultado para reducir varianza; el parametro `symmetric_averaging=False` reduce a la mitad el tiempo de inferencia. Ademas, cada tamano de entrada nuevo se compila una sola vez (entre 5 y 47 segundos) y las llamadas posteriores reutilizan el grafo compilado (1,4 segundos por llamada tras el arranque inicial de 33 segundos).

## Capacidades

- Forecasting zero-shot de series temporales sin entrenamiento previo sobre la serie.
- Prediccion de hasta 8 series relacionadas de forma conjunta, aprovechando correlaciones entre ellas.
- Aceptacion de valores futuros conocidos (precios, festivos, calendarios) como variables auxiliares.
- Horizontal de prediccion de hasta 1.024 pasos hacia adelante.
- Salida de 103 cuantiles (del 0,1% al 99,9%) mediante la API en Python.
- Manejo de celdas vacias como valores faltantes.
- Uso de hasta 8.192 puntos de historial por serie.
- Ejecucion en Apple Neural Engine, con fallback a CPU y GPU.
- No soporta: steering con texto, ni prediccion directa de sumas, maximos o minimos (requiere el modelo original).

## Casos de uso

- Prediccion de ventas diarias o semanales en macOS local: el modelo toma un CSV con columnas numericas y devuelve cuantiles 10/50/90 para 30 dias vista, sin salir del portatil. Adecuado para analistas que no quieren exportar datos a un servicio en la nube.
- Gestion de inventario en retail con series relacionadas: aprovecha el soporte de hasta 8 series simultaneas (por ejemplo, SKUs de una misma categoria) para que el modelo comparta patrones y reduzca el error frente a predecirlas por separado.
- Planificacion de demanda con festivos conocidos: el soporte de valores futuros permite pasar el calendario de festivos o cambios de precio como columnas auxiliares, mejorando la prediccion en fechas atipicas.
- Monitorizacion de metricas de infraestructura: con ventanas de historial de hasta 8.192 puntos y latencias de 28-136 ms en Neural Engine, es viable predecir picos de CPU, memoria o latencia en tiempo casi real en un Mac.
- Prediccion financiera de precios con horizontes de 720 pasos (30 dias horarios): los benchmarks propios reportan que en 5 conjuntos horarios con 720 pasos la cuantil loss es un 0,04% menor que el original en FP32, lo que respalda su uso para datos horarios.
- Investigacion y prototipado en dispositivos Apple: el wrapper Python y el script `forecast.py` permiten integrar el modelo en cuadernos de analisis sin infraestructura de servidor.
- Embedding en aplicaciones nativas macOS/iOS: el formato Core ML esta disenado para integrarse en apps de la plataforma, por lo que sirve para predicciones on-device con privacidad por diseno.

## Benchmarks y rendimiento

Precision frente al original en FP32 (una pasada, intervalos de confianza al 95%; menor es mejor):

| Test | Forecasts | Quantile loss | MASE |
|---|---:|---:|---:|
| 14 conjuntos, hasta 2.048 puntos de historial | 2.670 | +0,28% [+0,01%, +0,56%] | +0,18% [+0,08%, +0,29%] |
| 14 conjuntos, hasta 8.192 puntos de historial | 2.670 | +0,42% [+0,06%, +0,76%] | +0,23% [+0,12%, +0,33%] |
| ETT, 7 series en una llamada | 280 | +0,10% [+0,01%, +0,20%] | +0,09% [-0,00%, +0,18%] |
| 5 conjuntos horarios, 720 pasos | 162 | -0,04% [-0,19%, +0,11%] | -0,23% [-0,46%, -0,03%] |

Velocidad (mediana de una llamada en Apple M4; series de hasta 1.024 puntos se reescalan primero):

| Llamada | Neural Engine | CPU | GPU |
|---|---:|---:|---:|
| 1 serie, 512 puntos, 48 pasos | **62 ms** | 167 ms | 192 ms |
| 1 serie, 2.048 puntos, 48 pasos | **28 ms** | 93 ms | 112 ms |
| 1 serie, 8.192 puntos, 48 pasos | **136 ms** | 306 ms | 349 ms |
| 7 series, 7.168 puntos, 720 pasos | **1,6 s** | 3,3 s | 5,6 s |

Notas de la model card: en M4 con datos horarios, MASE empeora un 2,7% en Neural Engine y un 0,9% en GPU; la GPU es la mejor opcion cuando las series derivan mucho mas alla del cambio diario. chronos-2-CoreML es unas seis veces mas rapido para una serie de 2.048 puntos, pero su quantile loss es un 8% mayor en los 14 conjuntos.

## Requisitos de hardware

- Apple silicon con macOS 15 o posterior (requisito explicito de la model card).
- Apple Neural Engine para maximo rendimiento; tambien funciona en CPU y GPU del Mac.
- Paquete de 449 MB en int8; el repo completo ocupa 0,4 GB.
- No esta pensado para GPUs NVIDIA ni para despliegue en servidor Linux; es una conversion especifica para el ecosistema Core ML.
- Arranque inicial: 33 segundos; llamadas posteriores: 1,4 segundos (compilacion por tamano de entrada de 5 a 47 segundos).
- Despliegue: coremltools y huggingface_hub (script `forecast.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: ver tabla de velocidad en la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Formato | Precision vs downstream | Velocidad (1 serie, 2.048 pts) | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/chronos-3-base-CoreML | Core ML int8 | Referencia (base) | 28 ms en Neural Engine M4 | Apache-2.0 | Hasta 8 series, 8.192 puntos, 1.024 pasos |
| Xylolabs/chronos-2-CoreML | Core ML | +8% quantile loss en 14 conjuntos | ~6x mas rapido | No disponible | Version anterior |
| amazon/chronos-3-base | Original (FP32) | Baseline FP32 | No disponible en la informacion | Apache-2.0 | Soporta steering con texto y prediccion de sumas/max/min |

## Limitaciones y advertencias

- La precision int8 introduce degradacion medible: hasta +0,42% de quantile loss y +0,23% de MASE en ventanas de 8.192 puntos; en datos horarios MASE empeora hasta un 2,7% en Neural Engine.
- No soporta steering con texto ni prediccion de sumas, maximos o minimos; estas funciones requieren el modelo original amazon/chronos-3-base.
- Requiere macOS 15 o posterior y Apple silicon; no es portable a otros entornos sin recompilar.
- Las filas del CSV deben estar ordenadas y espaciadas uniformemente en el tiempo; no se documenta tolerancia a irregularidades.
- La model card no documenta arquitectura, parametros totales ni composicion del entrenamiento, lo que limita la evaluacion tecnica en profundidad.
- Riesgo de alucinacion no documentado para modelos de series temporales; la incertidumbre se expresa mediante cuantiles.
- Licencia Apache-2.0 permite uso comercial, pero debe revisarse el fichero NOTICE y LICENSE del repo.
- El modelo es reciente (publicado el 28 de diciembre de 2026) y tiene muy poca adopcion (22 descargas), por lo que falta validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-base-CoreML
- Modelo base: https://huggingface.co/amazon/chronos-3-base
- Version anterior: https://huggingface.co/Xylolabs/chronos-2-CoreML
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/chronos-3-base-coreml/
- Benchmarks detallados: BENCHMARKS.md (en el repositorio)
- Licencia: LICENSE y NOTICE (en el repositorio)
- Repositorio de asset de marca: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
