# Xylolabs/chronos-2-CoreML

## Resumen

Chronos-2-CoreML es una conversión a Core ML en cuantización int8 del modelo de series temporales `amazon/chronos-2`, empaquetada por Xylolabs para ejecutarse en Apple Neural Engine. Con un tamaño de 121 MB, permite predecir series temporales sin entrenamiento específico sobre ellas, trabajando con hasta 8 series relacionadas de forma simultánea, valores futuros conocidos (como precios o festivos) y horizontes de hasta 1.024 pasos.

El paquete está pensado para el ecosistema Apple: se ejecuta en macOS 15 o posterior sobre Apple silicon, con un `forecast.py` de descarga y uso directo, y con compilación inicial en Core ML. La inferencia sobre Neural Engine en un Apple M4 completa una llamada de 1 serie, 512 puntos y 48 pasos en 2,0 ms, y una de 7 series, 7,168 puntos y 720 pasos en 236 ms.

Es relevante porque facilita el despliegue local en hardware Apple de un modelo de forecasting de Amazon, con licencia Apache-2.0 y una degradación de precisión cuantificada frente al original en FP32 (del orden de +0,19 % en quantile loss y -0,15 % en MASE en las pruebas publicadas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: amazon/chronos-2; empaquetado Core ML int8 para Neural Engine) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica / no disponible |
| Longitud de contexto | hasta 8.192 puntos de historia (7.168 cuando se usan varias series) |
| Tipos de cuantización | int8 (Core ML) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete `.mlpackage`/`.mlmodel`; tamaño de 121 MB) |

## Arquitectura y entrenamiento

La model card de este paquete no aporta detalles de la arquitectura interna del modelo base `amazon/chronos-2` (parámetros, número de capas, mecanismo de atención o tipo de transformer, datos de entrenamiento, número de tokens ni proceso de ajuste como RLHF o DPO). Todos esos datos constan como no disponibles en la información proporcionada. El paquete de Xylolabs es una conversión cuantizada a int8 del modelo base, identificada con el commit `915ec4364a8c`, con un tamaño resultante de 121 MB y orientada al Apple Neural Engine.

Sobre el proceso de conversión, la model card documenta que el paquete mantiene una precisión muy cercana al original en FP32 sobre los mismos pronósticos: ligeras variaciones en quantile loss y MASE (del orden de ±0,2 % en el conjunto de pruebas de GIFT-Eval), con intervalos de confianza del 95 % detallados por conjunto en `BENCHMARKS.md`. La ejecución en Neural Engine varía en función de la combinación de historia, número de pasos y número de series, y Core ML compila cada combinación nueva una sola vez (entre 2 y 8 segundos).

## Capacidades

- Pronóstico de series temporales sin entrenamiento específico sobre los datos del usuario.
- Predicción de hasta 8 series relacionadas en una sola llamada.
- Soporte de valores futuros conocidos (por ejemplo, precios planeados o festivos).
- Horizontes de hasta 1.024 pasos hacia adelante.
- Devolución de cuantiles: `forecast.py` imprime los cuantiles 10 %, 50 % y 90 %; la API Python `Chronos2()(series, steps)` devuelve los 21 cuantiles de 1 % a 99 %.
- Gestión de valores ausentes: una celda vacía se interpreta como valor faltante.
- Ejecución en Apple Neural Engine, CPU y GPU dentro del ecosistema Core ML.
- No dispone de capacidades de texto, visión, audio, tool calling ni agentes (no aplica a este modelo).
- Capacidades multilingües: no disponible (modelo numérico).

## Casos de uso

- **Previsión de ventas en comercio electrónico**: usar `forecast.py sales.csv 30` para proyectar las próximas 30 filas de un CSV de ventas, obteniendo cuantiles 10/50/90 para planificar stock con bandas de incertidumbre. El modelo aprovecha hasta 8 series relacionadas a la vez (por ejemplo, ventas por tienda o categoría).
- **Planificación de producción y logística**: predecir demanda agregada a horizonte de hasta 1.024 pasos usando columnas auxiliares como precios futuros o días festivos conocidos, gracias al soporte de valores futuros conocidos.
- **Monitorización de métricas de infraestructura**: alimentar series de latencia, uso de CPU o tráfico con hasta 8.192 puntos de historia para anticipar picos y disparar alertas a partir de los cuantiles altos (90 % o 95 %).
- **Predicción de consumo energético**: usar las 7 series de ETT mencionadas en la model card y horizontes de 720 pasos para prever consumo horario, un caso validado en las pruebas publicadas de GIFT-Eval.
- **Despliegue local en apps macOS de Apple silicon**: integrar el paquete Core ML directamente en una aplicación macOS 15+ para forecasting en el dispositivo, sin conectividad ni servicios externos, con latencias de 2,0 ms a 236 ms según el caso.
- **Evaluación rápida de modelos de forecasting por desarrolladores**: descargar repo y script con `hf download Xylolabs/chronos-2-CoreML forecast.py --local-dir .` y comparar predicciones frente a otros modelos sobre un CSV propio con series ordenadas y espaciadas de forma uniforme.
- **Análisis financiero en el dispositivo**: usar series de precios históricos junto a valores futuros conocidos (por ejemplo, calendario de dividendos o eventos) para proyectar indicadores, con los 21 cuantiles para análisis de riesgo.

## Benchmarks y rendimiento

Precisión frente al original en FP32 (menor es mejor; intervalo de confianza del 95 %):

| Test | Pronósticos | Quantile loss | MASE |
|---|---:|---:|---:|
| 14 conjuntos, hasta 2.048 puntos de historia | 2.670 | +0,19 % [+0,09 %, +0,26 %] | -0,15 % [-0,24 %, -0,07 %] |
| 14 conjuntos, hasta 8.192 puntos de historia | 2.670 | +0,20 % [+0,10 %, +0,27 %] | -0,15 % [-0,25 %, -0,07 %] |
| ETT, 7 series en una llamada | 280 | -0,10 % [-0,19 %, -0,00 %] | -0,06 % [-0,13 %, +0,01 %] |
| 5 conjuntos horarios, 720 pasos | 162 | +0,10 % [-0,01 %, +0,22 %] | +0,13 % [+0,06 %, +0,20 %] |
| ETT, 7 series en una llamada, 720 pasos | 42 | +0,02 % [-0,05 %, +0,09 %] | +0,11 % [+0,03 %, +0,20 %] |

Velocidad (mediana por llamada en Apple M4):

| Llamada | Neural Engine | CPU | GPU |
|---|---:|---:|---:|
| 1 serie, 512 puntos, 48 pasos | 2,0 ms | 6,2 ms | 9,9 ms |
| 1 serie, 2.048 puntos, 48 pasos | 4,3 ms | 13,7 ms | 17,6 ms |
| 1 serie, 8.192 puntos, 48 pasos | 23 ms | 47 ms | 54 ms |
| 1 serie, 8.192 puntos, 720 pasos | 27 ms | 53 ms | 60 ms |
| 7 series, 2.048 puntos, 48 pasos | 36 ms | 96 ms | 187 ms |
| 7 series, 7.168 puntos, 720 pasos | 236 ms | 461 ms | 667 ms |

Los conjuntos de pruebas proceden de GIFT-Eval y se ejecutaron en el Neural Engine de un Apple M4. El desglose por conjunto está en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- Hardware mínimo: Apple silicon con macOS 15 o posterior (requisito documentado para Core ML y Neural Engine).
- Tamaño del paquete: 121 MB en int8; el repositorio completo ocupa 0,1 GB.
- VRAM/memoria: no se especifica un requisito de memoria; al ejecutarse en Apple silicon comparte memoria unificada con el sistema.
- Aceleración: Neural Engine (opción más rápida según las tablas), CPU y GPU.
- No aplica a GPU NVIDIA como A100, H100 o RTX 4090: el paquete está en formato Core ML y no hay indicación de compatibilidad con CUDA.
- Tiempos de arranque: la primera puesta en marcha tarda 6 segundos por compilación de Core ML; las siguientes, 0,4 segundos. Cada combinación nueva de historia, pasos y número de series se compila una vez, en 2 a 8 segundos.
- Despliegue: mediante `coremltools` y el script `forecast.py` (instalación con `pip install -U coremltools numpy huggingface_hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que son herramientas para modelos de lenguaje y no aplican a este formato.

## Comparativa con modelos similares

No se dispone de datos en la información proporcionada sobre modelos alternativos de forecasting en Core ML o aplicaciones equivalentes. El único punto de comparación documentado es el modelo base `amazon/chronos-2` en FP32, frente al cual este paquete presenta las variaciones de precisión de la tabla anterior.

## Limitaciones y advertencias

- Las filas del CSV deben estar en orden y estar espaciadas de forma uniforme en el tiempo; no se admiten series irregulares.
- Tope de contexto: hasta 8.192 puntos de historia, reducido a 7.168 cuando se procesan varias series.
- Límite de 8 series relacionadas por llamada y de 1.024 pasos de horizonte hacia adelante.
- La compilación de Core ML añade latencia a cada combinación nueva de parámetros (de 2 a 8 segundos); conviene fijar las configuraciones antes de medir latencias en producción.
- La cuantización int8 introduce pequeños cambios de precisión frente al FP32 (hasta +0,20 % de quantile loss en las pruebas publicadas); para aplicaciones sensibles conviene validar sobre datos propios.
- No se documentan sesgos de datos ni comportamiento en idiomas (es un modelo numérico).
- Licencia Apache-2.0 con ficheros `LICENSE` y `NOTICE`: se debe revisar el `NOTICE` para cumplir los requisitos de atribución.
- Riesgo de alucinación: no aplica en el sentido de texto generativo, pero como cualquier modelo de forecasting, sus predicciones son probabilísticas y no deben usarse como aseguramiento de resultados sin validación.
- Que el modelo no entrene sobre los datos no garantiza generalización a series con patrones muy distintos de los de los conjuntos de GIFT-Eval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/chronos-2-CoreML
- Modelo base: https://huggingface.co/amazon/chronos-2
- Repositorio del autor (referenciado en la model card para los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
- Licencia: `LICENSE` y `NOTICE` en el repositorio del modelo
