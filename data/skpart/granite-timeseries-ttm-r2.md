# skpart/granite-timeseries-ttm-r2

## Resumen

Granite-TimeSeries-TTM-R2 es un modelo fundacional de predicción de series temporales desarrollado por IBM Research dentro de la familia Granite. Pertenece a TinyTimeMixers (TTM), una línea de modelos preentrenados compactos para forecasting multivariante que, con tamaños que parten de 1 millón de parámetros, ofrecen resultados competitivos frente a modelos de miles de millones de parámetros en escenarios zero-shot y few-shot. El paper asociado fue aceptado en NeurIPS 2024.

La versión r2 se entrenó sobre un conjunto de aproximadamente 700 millones de muestras (la r2.1 amplía a unos 1.000 millones), frente a los 250 millones de la r1, lo que se traduce en mejoras de más del 15 % en benchmarks estándar. El modelo está diseñado para casos de forecasting puntual con resoluciones que van de minutos a horas, y la r2.1 añade soporte para resoluciones diarias y semanales.

Su relevancia radica en que permite ejecutar forecasting zero-shot y fine-tuning en una sola GPU o incluso en un portátil, con un peso de 805.280 parámetros en el repositorio, lo que lo hace adecuado para despliegues con recursos muy limitados. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyTimeMixer (TTM), familia de modelos compactos preentrenados para forecasting de series temporales multivariantes |
| Parametros totales | 805.280 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la variante y rama; el nombre de rama codifica la longitud de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | granite-tsfm |
| Pipeline | time-series-forecasting |

## Arquitectura y entrenamiento

TTM se enmarca en la categoría de "focused pre-trained models": en lugar de un único modelo masivo que cubra todos los ajustes de forecasting, se construyen modelos pequeños especializados por configuración de contexto y horizonte de predicción. Cada variante se identifica mediante el esquema de nombres `<context length>-<prediction length>-<frequency prefix tuning indicator>-<pretraining metric>-<release number>`, donde el indicador "ft" señala el uso de frequency prefix tuning (un vector de embedding adicional que codifica la frecuencia de los datos) y "mae" indica preentrenamiento con pérdida de error absoluto medio en lugar de error cuadrático medio.

El preentrenamiento se realizó sobre datos públicos de series temporales con diversas aumentaciones. La r2 usa aproximadamente 700 millones de muestras y la r2.1 alrededor de 1.000 millones, frente a los 250 millones de la r1. No se dispone en la información proporcionada de detalles sobre composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de series temporales multivariantes en modo zero-shot.
- Fine-tuning con solo un 5 % de los datos de entrenamiento para obtener resultados competitivos en forecasting multivariante.
- Forecasting puntual con resoluciones de minutos a horas (por ejemplo, 10 minutos, 15 minutos, 1 hora).
- Soporte de resoluciones diarias y semanales en la versión r2.1.
- Selección automática de variante mediante la utilidad `get_model()` según longitud de contexto y horizonte de predicción.
- Frequency prefix tuning opcional para incorporar la frecuencia de muestreo como señal de entrada.
- No dispone de capacidades de texto, visión, tool calling ni razonamiento multi-paso: es un modelo numérico especializado en series temporales.

## Casos de uso

- Predicción de demanda energética: usar el modelo en modo zero-shot para estimar consumo eléctrico a resolución horaria o de 15 minutos a partir de la ventana de contexto histórica, aprovechando su tamaño reducido para desplegarlo en infraestructura de borde.
- Monitorización de infraestructura TI: predecir métricas de CPU, memoria o latencia a partir de series históricas con resolución de minutos, integrándolo en pipelines de alerta temprana sin necesidad de GPU dedicada.
- Forecasting financiero de alta frecuencia: aplicar el modelo a series de precios o volúmenes con resoluciones de minutos u horas, usando fine-tuning con un 5 % de los datos para adaptarlo al dominio concreto.
- Gestión de inventario y logística: predecir demanda diaria o semanal (con la variante r2.1) a partir de series históricas de ventas, facilitando la planificación de reposición.
- Predicción de tráfico y afluencia: estimar flujos de tráfico o visitantes con resolución horaria, aprovechando el bajo coste computacional para ejecutar múltiples modelos por sensor.
- Fine-tuning en dominios específicos con datos escasos: adaptar el modelo a series industriales o de sensores con pocas muestras gracias a su preentrenamiento sobre cientos de millones de series y a su capacidad few-shot.
- Despliegue en portátil o una sola GPU: ejecutar tareas de forecasting zero-shot e inferencia en entornos con recursos limitados, lo que facilita prototipado y validación rápida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que TTM r2 supera a TTM r1 en más de un 15 % en benchmarks estándar y que TTM supera a modelos de miles de millones de parámetros en varios benchmarks zero-shot y few-shot, pero no se incluyen cifras concretas por benchmark en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 805.280 parámetros el modelo es extremadamente ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: la model card indica que las tareas zero-shot, fine-tuning e inferencia pueden ejecutarse en una sola GPU o en un portátil.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo.
- Opciones de despliegue: librería `granite-tsfm` (PyPI), con utilidades como `get_model()` para seleccionar la variante; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-TimeSeries-TTM-R2 | 805.280 | no disponible (varía por rama) | Supera a TTM r1 en >15 %; competitivo frente a modelos de miles de millones en zero-shot/few-shot | Apache 2.0 | Hugging Face (skpart/granite-timeseries-ttm-r2) |
| Granite-TimeSeries-TTM-R1 | no disponible | no disponible | Base de comparación; r2 lo supera en >15 % | Apache 2.0 | Hugging Face (ibm-granite/granite-timeseries-ttm-r1) |
| Granite-TimeSeries-TTM-R2.1 | no disponible | no disponible | Añade resoluciones diarias y semanales; preentrenado con ~1.000M muestras | Apache 2.0 | Hugging Face (familia ibm-granite) |

No se dispone de datos de otros modelos comparables de forecasting de series temporales en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero el forecasting zero-shot puede producir predicciones poco fiables fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa texto; la longitud de contexto depende de la variante seleccionada y debe consultarse en el nombre de rama. La r2 cubre resoluciones de minutos a horas; las resoluciones diarias y semanales requieren la r2.1.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: la elección entre r1 y r2 depende de la distribución de los datos objetivo, por lo que se recomienda probar ambas variantes. La model card recomienda usar `get_model()` para seleccionar automáticamente la variante adecuada según contexto y horizonte. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor listado es `skpart`, no el espacio oficial de `ibm-granite`.

## Enlaces

- Hugging Face: https://huggingface.co/skpart/granite-timeseries-ttm-r2
- Paper NeurIPS 2024: https://proceedings.neurips.cc/paper_files/paper/2024/hash/874a4d89f2d04b4bcf9a2c19545cf040-Abstract-Conference.html
- Paper ArXiV: https://arxiv.org/pdf/2401.03955.pdf
- Repositorio: https://github.com/ibm-granite/granite-tsfm
- PyPI: https://pypi.org/project/granite-tsfm/
- Arquitectura: https://github.com/ibm-granite/granite-tsfm/tree/main/tsfm_public/models/tinytimemixer
- Time Series Cookbook: https://github.com/ibm-granite-community/granite-timeseries-cookbook
- Notebook de inicio: https://github.com/IBM/tsfm/blob/main/notebooks/hfdemo/ttm_getting_started.ipynb
- Modelo r1: https://huggingface.co/ibm-granite/granite-timeseries-ttm-r1
