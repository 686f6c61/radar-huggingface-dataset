# Xylolabs/chronos-2-CoreML

## Resumen

chronos-2-CoreML es un paquete de Core ML en cuantizacion int8 del modelo Amazon Chronos-2 (commit `915ec4364a8c`, 121 MB), preparado por Xylolabs para ejecutarse en el Apple Neural Engine. Chronos-2 es un modelo de series temporales de tipo foundation model que realiza pronostico zero-shot, es decir, predice valores futuros sin necesidad de entrenamiento adicional sobre la serie objetivo. El paquete conserva la funcionalidad del original: pronostico de hasta 8 series relacionadas por llamada, incorporacion de valores futuros conocidos como precios o festivos y un horizonte de hasta 1.024 pasos.

La relevancia de esta variante radica en el despliegue local en hardware Apple: gracias a la compilacion Core ML con cuantizacion int8, la inferencia se acelera de forma notable en el Neural Engine, con tiempos medianos de 2,0 ms para una serie de 512 puntos y 48 pasos, y de 236 ms para 7 series de 7.168 puntos y 720 pasos en una Apple M4. El resultado es una opcion orientada a privacidad y sin dependencia de red para prediccion de demanda, series de mercado o telemetria en macOS 15 o superior.

El modelo se publica bajo licencia Apache-2.0, heredada del modelo original de Amazon, y se distribuye mediante la libreria coreml con scripts de ejemplo (incluido `forecast.py`) para pronosticar ficheros CSV desde linea de comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base amazon/chronos-2, convertido a Core ML con cuantizacion int8) |
| Parametros totales | No disponible (tamano de pesos original 121 MB en FP32 segun la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 8.192 puntos de historia para una serie; hasta 7.168 con varias series; horizonte de hasta 1.024 pasos |
| Tipos de cuantizacion | int8 (cuantizacion Core ML del modelo base; el original se distribuye en FP32) |
| Idiomas soportados | No disponible (modelo de series temporales, no de texto; los datos de idioma del repo no aplican) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete `.mlpackage`/Core ML, libreria `coreml`; cuantizacion int8). No se proporcionan pesos en safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna de chronos-2-CoreML: se describe unicamente como una conversion a Core ML en int8 del checkpoint `915ec4364a8c` (121 MB) de amazon/chronos-2, ejecutable en el Apple Neural Engine. La model card identifica el modelo original como un modelo foundation de series temporales capaz de pronosticar zero-shot, admitiendo hasta 8 series relacionadas por llamada, covariables futuras conocidas (precios, festivos) y un horizonte de 1.024 pasos.

El proceso de cuantizacion int8 introduce diferencias minimas frente al original en FP32: sobre 2.670 pronosticos de 14 conjuntos de GIFT-Eval, la perdida de cuantiles aumenta un +0,19% (IC95% [+0,09%, +0,26%]) y el MASE mejora un -0,15% (IC95% [-0,24%, -0,07%]). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Pronostico de series temporales zero-shot sin reentrenamiento sobre la serie objetivo.
- Prediccion conjunta de hasta 8 series relacionadas en una sola llamada.
- Soporte de valores futuros conocidos (covariables): precios, festivos u otras columnas auxiliares.
- Horizonte de prediccion de hasta 1.024 pasos hacia adelante.
- Salida probabilistica: 21 cuantiles del 1% al 99% (la CLI imprime 10%, 50% y 90%).
- Manejo de valores ausentes (celdas vacias) en los datos de entrada.
- Historia de hasta 8.192 puntos para una serie y 7.168 con varias series; recomienda usar solo los ultimos 2.048 puntos para mayor rapidez.
- Ejecucion en Apple Neural Engine, CPU o GPU mediante Core ML, con compilacion cacheada por combinacion de historia, pasos y numero de series.
- No soporta generacion de texto, codigo, vision ni tool calling: es un modelo especializado en forecasting.

## Casos de uso

- Prediccion de ventas y demanda en comercio minorista: se cargaria un CSV con el historico de ventas y variables como promociones o festivos, y el modelo devolveria cuantiles de demanda a 30 dias para planificacion de stock.
- Pronostico de series financieras en puesto de trabajo local: los precios conocidos y calendarios se pasarian como covariables futuras para obtener intervalos de prediccion sin enviar datos sensibles a la nube.
- Monitorizacion de telemetria y metricas de sistemas: con hasta 8 series relacionadas por llamada (CPU, memoria, latencia por servicio) el modelo prodria anticipar saturaciones a corto plazo en un Mac.
- Planificacion energetica y consumo: series horarias de consumo con hasta 720 pasos (30 dias horarios) de horizonte, util para dimensionar cargas o detectar picos.
- Analisis de datos en cuadernos locales de macOS: integracion mediante la clase `Chronos2()(series, steps)` para generar 21 cuantiles en experimentos o informes sin dependencias de red.
- Prototipado de pipelines de IA en el borde (edge): al ejecutarse en el Neural Engine de un M4 con latencias de 2-4 ms por llamada, es adecuado para pruebas de sistemas embebidos en hardware Apple antes de pasar a produccion.
- Comparacion de modelos de forecasting en evaluacion local: permite reproducir conjuntos de GIFT-Eval en Apple Silicon con los mismos datos y cuantiles, aprovechando la ejecucion rapida.

## Benchmarks y rendimiento

Diferencia de precision frente al original en FP32 (menor es mejor), segun la model card y con intervalos de confianza al 95%:

| Prueba | Pronosticos | Perdida de cuantiles | MASE |
|---|---:|---:|---:|
| 14 conjuntos GIFT-Eval, hasta 2.048 puntos de historia | 2.670 | +0,19% [+0,09%, +0,26%] | -0,15% [-0,24%, -0,07%] |
| 14 conjuntos GIFT-Eval, hasta 8.192 puntos de historia | 2.670 | +0,20% [+0,10%, +0,27%] | -0,15% [-0,25%, -0,07%] |
| ETT, 7 series en una llamada | 280 | -0,10% [-0,19%, -0,00%] | -0,06% [-0,13%, +0,01%] |
| 5 conjuntos horarios, 720 pasos de horizonte | 162 | +0,10% [-0,01%, +0,22%] | +0,13% [+0,06%, +0,20%] |

Tiempos medianos por llamada en Apple M4:

| Llamada | Neural Engine | CPU | GPU |
|---|---:|---:|---:|
| 1 serie, 512 puntos, 48 pasos | 2,0 ms | 6,2 ms | 9,9 ms |
| 1 serie, 2.048 puntos, 48 pasos | 4,3 ms | 13,7 ms | 17,6 ms |
| 1 serie, 8.192 puntos, 48 pasos | 23 ms | 47 ms | 54 ms |
| 1 serie, 8.192 puntos, 720 pasos | 27 ms | 53 ms | 60 ms |
| 7 series, 2.048 puntos, 48 pasos | 36 ms | 96 ms | 187 ms |
| 7 series, 7.168 puntos, 720 pasos | 236 ms | 461 ms | 667 ms |

Segun la model card, chronos-3-base-CoreML obtiene un 8% menos de perdida de cuantiles en los 14 conjuntos GIFT-Eval con 2.048 puntos de historia, pero tarda unas seis veces mas.

## Requisitos de hardware

- Ejecucion nativa en Apple Silicon (macOS 15 o superior); tamano del repo 0,1 GB (pesos int8 de 121 MB en el original).
- Unidades de ejecucion: Apple Neural Engine (recomendado, el mas rapido), CPU o GPU via Core ML.
- VRAM/memoria unificada estimada: no disponible de forma explicita; por el tamano del modelo (121 MB de pesos) cabe holgadamente en cualquier Mac con Apple Silicon.
- No es compatible con GPU CUDA (A100, H100, RTX 4090) ni con despliegues vLLM, llama.cpp, Ollama o TGI.
- Latencia medida en Apple M4: 2,0 ms (Neural Engine) para 1 serie de 512 puntos y 48 pasos; 236 ms para 7 series de 7.168 puntos y 720 pasos.
- Sobrecoste de compilacion: primera ejecucion de 6 segundos; ejecuciones posteriores de 0,4 segundos por combinacion de historia, pasos y numero de series (compilaciones de 2 a 8 segundos por combinacion nueva).
- Throughput: no disponible como cifra explicita de predicciones por segundo; se deduce de los tiempos medianos por llamada.

## Comparativa con modelos similares

| Modelo | Formato y cuantizacion | Historia maxima | Horizonte | Precision relativa | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Xylolabs chronos-2-CoreML (este) | Core ML int8 | 8.192 puntos (7.168 con varias series) | 1.024 pasos | Referencia frente a FP32: +0,19% perdida de cuantiles | Apache-2.0 | Apple Silicon (Neural Engine, CPU, GPU) |
| amazon/chronos-2 (original) | Pesos originales (FP32, 121 MB) | No disponible en la informacion | No disponible en la informacion | Linea base FP32 | Apache-2.0 | No disponible en la informacion |
| Xylolabs chronos-3-base-CoreML | Core ML | No disponible en la informacion | No disponible en la informacion | 8% menos de perdida de cuantiles en 14 conjuntos GIFT-Eval; unas 6x mas lento | No disponible en la informacion | Apple Silicon |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en forecasting de series temporales: no genera texto, codigo ni responde a instrucciones.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no es directamente aplicable a la generacion de texto, pero los pronosticos pueden desviarse; conviene usar los intervalos de cuantiles (21 cuantiles del 1% al 99%) para cuantificar la incertidumbre.
- Requisitos de los datos: las filas deben estar ordenadas y espaciadas de forma uniforme en el tiempo; las celdas vacias se tratan como valores ausentes.
- Historia maxima limitada a 8.192 puntos (7.168 con varias series); las series mas largas requieren truncado.
- Requiere Apple Silicon con macOS 15 o posterior; no funciona en CUDA ni en entornos Linux/Windows.
- Licencia Apache-2.0: permite uso comercial con atribucion y manteniendo el aviso de licencia y el fichero NOTICE.
- La primera ejecucion por combinacion de parametros tiene sobrecoste de compilacion (2 a 8 segundos por combinacion nueva), a considerar en servicios con muchas configuraciones distintas.
- No se han publicado datos de sesgo, datos de entrenamiento ni evaluaciones fuera de los conjuntos mencionados.

## Enlaces

- https://huggingface.co/Xylolabs/chronos-2-CoreML
- https://huggingface.co/amazon/chronos-2
- https://modelzoo.xylolabs.com/m/chronos-2-coreml/
- https://huggingface.co/Xylolabs/chronos-3-base-CoreML
- https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup-dark.svg
