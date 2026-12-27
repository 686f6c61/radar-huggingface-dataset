# thepaul/nanocast-40m-olbersdorf

## Resumen

NanoCast-40M Olbersdorf es un ajuste fino del modelo base udgamlabs/NanoCast-40M, desarrollado por el usuario thepaul, orientado a la predicción meteorológica (time-series forecasting) para la localidad de Olbersdorf, Sajonia (50.873° N, 14.77° E). El modelo genera pronósticos a 10 días en pasos de 6 horas y combina una fase de ajuste con mayor peso en Europa Central con un paso posterior de corrección local que traduce el pronóstico a los valores registrados en la estación DWD de Bertsdorf-Hörnitz, situada a 3,4 km.

El modelo se distribuye en formato ONNX, ocupa 0,2 GB en el repositorio y se ejecuta mediante el comando `python -m olbersdorf.forecast` del repositorio del proyecto. Su relevancia radica en que ofrece predicciones locales de temperatura, viento, humedad y precipitación con errores notoriamente inferiores a la climatología ("el tiempo habitual para la fecha") a lo largo de los plazos de 1 a 10 días, con una licencia Apache-2.0 permisiva para uso comercial.

Los datos de validación proceden de las previsiones iniciadas entre el 1 de enero de 2022 y el 31 de diciembre de 2022 (730 inicios), un periodo no utilizado ni en entrenamiento ni en selección de hiperparámetros, lo que refuerza la credibilidad de las métricas reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base NanoCast-40M, orientado a series temporales meteorológicas) |
| Parametros totales | ~40 M (según denominación NanoCast-40M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribución en ONNX; se desconoce si existen variantes cuantizadas) |
| Idiomas soportados | No aplica / no disponible (modelo numérico de series temporales, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base udgamlabs/NanoCast-40M en la información disponible; se sabe que es un modelo de 40 millones de parámetros para predicción de series temporales y que el ajuste se ha realizado con mayor peso sobre Europa Central. El modelo recibe análisis de ERA5 a 1,5° (WeatherBench 2) y produce pronósticos a 10 días en pasos de 6 horas de variables superficiales y de altura.

Los datos de entrenamiento del ajuste fino provienen de ERA5 a 1,5° (WeatherBench 2) con partición temporal: entrenamiento del 1 de enero de 2010 al 31 de diciembre de 2020 y validación del 1 de enero de 2021 al 31 de diciembre de 2021. Adicionalmente, el paso de corrección local se calibra con observaciones horarias de la estación DWD 02252 (Bertsdorf-Hörnitz, 271 m). No se reporta el uso de RLHF, DPO ni técnicas de refuerzo, dado que no es un modelo de lenguaje.

## Capacidades

- Pronóstico meteorológico local a 10 días en pasos de 6 horas para Olbersdorf y sus alrededores.
- Predicción de temperatura (2 m, 850 hPa), temperatura máxima y mínima a 6 h, velocidad del viento a 10 m y racha máxima, humedad relativa, precipitación a 6 h y probabilidad de lluvia (evaluada con Brier score).
- Corrección estadística local mediante un paso adicional que adapta la salida del modelo a las medidas de la estación DWD cercana.
- Evaluación sobre rejilla global y sobre Europa Central (500 hPa geopotencial, presión a nivel del mar, temperatura y viento).
- Salida encapsulada en ONNX para despliegue ligero.
- No soporta tool calling, agentes ni capacidades multilingües: el modelo trabaja sobre variables numéricas meteorológicas, no sobre texto.

## Casos de uso

- Predicción meteorológica local en aplicaciones agrícolas: el modelo proporciona pronósticos a 10 días de temperatura, humedad y precipitación para una parcela cercana a Olbersdorf, con errores de RMSE en temperatura de entre 1,6 y 3,9 °C según el horizonte, útiles para planificar riegos y tratamientos.
- Planificación energética y de calefacción residencial: los pronósticos de temperatura a 6 h y la corrección local permiten estimar la demanda térmica con antelación de hasta una semana, superando claramente a la climatología (RMSE de 3,9 a 4 °C frente a 1,6-3,9 °C).
- Gestión de infraestructuras expuestas al viento: el modelo predice velocidad y rachas máximas (RMSE de 0,86 a 1,39 m/s con el paso local frente a 1,43 m/s de la climatología), apto para alertas operativas de grúas, líneas eléctricas o instalaciones de montaña.
- Investigación meteorológica regional: el modelo ajustado con énfasis en Europa Central permite realizar estudios de sensibilidad y comparación de pronósticos sobre rejilla a 1,5° utilizando ERA5 como referencia.
- Integración en sistemas de apoyo a la decisión con modelos ONNX: el tamaño de 0,2 GB y el formato ONNX permiten desplegar el modelo en entornos edge o servidores modestos para generar pronósticos periódicos mediante el comando `python -m olbersdorf.forecast`.
- Validación y benchmarking de modelos de predicción meteorológica sub­estacionales: las métricas reportadas sobre 730 inicios de 2022 permiten reproducir evaluaciones y comparar con otros modelos de la familia NanoCast o con predicciones basadas en GFS.

## Benchmarks y rendimiento

RMSE en la estación cercana a Olbersdorf (promedio por día de pronóstico; menor es mejor):

| Variable | Variante | Día 1 | Día 3 | Día 5 | Día 7 | Día 10 |
|---|---|---|---|---|---|---|
| Temperatura (°C) | NanoCast original + paso local | 1,64 | 1,92 | 2,41 | 3,03 | 3,86 |
| Temperatura (°C) | Ajustado + paso local | 1,61 | 1,88 | 2,42 | 3,11 | 3,89 |
| Temperatura (°C) | Climatología | 3,96 | 3,98 | 3,98 | 4,00 | 4,02 |
| Máxima 6 h (°C) | Ajustado + paso local | 1,48 | 1,76 | 2,27 | 2,97 | 3,80 |
| Mínima 6 h (°C) | Ajustado + paso local | 1,66 | 1,93 | 2,42 | 3,08 | 3,81 |
| Viento (m/s) | Ajustado + paso local | 0,857 | 0,928 | 1,08 | 1,19 | 1,39 |
| Viento (m/s) | Climatología | 1,43 | 1,43 | 1,43 | 1,43 | 1,43 |
| Racha máxima 6 h (m/s) | Ajustado + paso local | 1,75 | 1,91 | 2,33 | 2,62 | 3,08 |
| Humedad relativa (%) | Ajustado + paso local | 8,33 | 9,11 | 10,7 | 11,9 | 13,1 |
| Lluvia 6 h (mm) | Ajustado + paso local | 1,64 | 1,69 | 1,82 | 1,88 | 1,92 |
| Probabilidad de lluvia (Brier) | Ajustado + paso local | 0,0852 | 0,104 | 0,128 | 0,146 | 0,166 |
| Probabilidad de lluvia (Brier) | Climatología | 0,165 | 0,165 | 0,165 | 0,165 | 0,165 |

En rejilla de 1,5° frente a ERA5 (RMSE, original → ajustado):

| Área | Variable | Día 1 | Día 3 | Día 5 | Día 7 | Día 10 |
|---|---|---|---|---|---|---|
| Europa Central | Temperatura 2 m (°C) | 0,9935 → 0,9438 | 1,357 → 1,299 | 1,899 → 1,899 | 2,68 → 2,774 | 3,633 → 3,754 |
| Europa Central | Temperatura 850 hPa (°C) | 0,8089 → 0,7713 | 1,295 → 1,238 | 2,174 → 2,186 | 3,306 → 3,419 | 4,605 → 4,721 |
| Europa Central | Geopotencial 500 hPa (m²/s²) | 67,48 → 65,08 | 211 → 208,5 | 455,4 → 454,6 | 739,6 → 746,4 | 1126 → 1154 |
| Europa Central | Presión nivel del mar (Pa) | 70,67 → 67,37 | 185,7 → 184,4 | 389,3 → 386,7 | 629,8 → 647 | 891,6 → 922,4 |
| Europa Central | Viento 10 m (m/s) | 0,8776 → 0,8306 | 1,233 → 1,194 | 1,691 → 1,686 | 2,046 → 2,097 | 2,388 → 2,472 |
| Global | Temperatura 2 m (°C) | 0,808 → 0,7928 | 1,135 → 1,116 | 1,567 → 1,564 | 2,078 → 2,099 | 2,742 → 2,75 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. El modelo tiene 40 M de parámetros (unos 160 MB en fp32); el repositorio pesa 0,2 GB en ONNX, por lo que es desplegable en CPU y en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100), así como CPU moderna. El formato ONNX permite ejecución en CPU sin penalización significativa para un modelo de este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU actual y en hardware embebido (Raspberry Pi 4/5 con ONNX Runtime).
- Opciones de despliegue: ONNX Runtime (principal); el comando del proyecto `python -m olbersdorf.forecast`; se puede integrar con FastAPI o servicios de inferencia personalizados. No se documenta soporte con vLLM, llama.cpp ni Ollama (no aplica a un modelo numérico no-GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thepaul/nanocast-40m-olbersdorf | ~40 M | No disponible | ONNX | Apache-2.0 | Hugging Face, 0 descargas |
| udgamlabs/NanoCast-40M | ~40 M | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Modelos WeatherBench 2 (p. ej. Pangu-Weather, GraphCast) | 64 M – 100 M+ | No aplica | Varios | No disponible en esta ficha | Repositorios públicos |

El modelo ajustado mejora al NanoCast base en horizontes cortos (días 1-3) y en Europa Central, mientras que en horizontes largos (días 7-10) el ajuste puede empeorar ligeramente algunas variables respecto al modelo base. La información disponible no permite comparar con modelos externos de predicción meteorológica de forma cuantitativa.

## Limitaciones y advertencias

- Las puntuaciones se han calculado con pronósticos iniciados desde ERA5; los pronósticos en vivo parten del análisis GFS de NOAA, que no ha sido evaluado en esta ficha y puede degradar las métricas.
- A partir de aproximadamente una semana, el pronóstico es poco mejor que la climatología ("el tiempo habitual para la fecha").
- No es apto para avisos meteorológicos oficiales ni para decisiones de seguridad; el autor recomienda usar los servicios del DWD para esos fines.
- Modelo altamente especializado en Olbersdorf y alrededores: su uso en otras geografías no está respaldado por las métricas reportadas.
- El ajuste fino mejora los días 1-3 pero empeora ligeramente los horizontes largos (días 7-10) en varias variables (por ejemplo, temperatura 2 m en Europa Central pasa de 2,68 a 2,774 °C en el día 7).
- No es un modelo de lenguaje: no procesa texto, no admite instrucciones en lenguaje natural ni es multilingüe.
- La licencia Apache-2.0 permite uso comercial; el modelo contiene información modificada del Copernicus Climate Change Service y datos de DWD bajo CC BY 4.0, por lo que debe mantenerse la atribución correspondiente.
- Modelo con 0 descargas y 0 likes en el momento de redactar la ficha; falta validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thepaul/nanocast-40m-olbersdorf
- Modelo base: https://huggingface.co/udgamlabs/NanoCast-40M
- WeatherBench 2 (dataset ERA5 a 1,5°): https://weatherbench2.readthedocs.io/ (referencia del autor a ERA5 de WeatherBench 2; el enlace directo no está en la información proporcionada)
- DWD (estación 02252, Bertsdorf-Hörnitz): https://www.dwd.de/ (datos bajo CC BY 4.0; el enlace específico no está en la información proporcionada)
- Repositorio del proyecto (comando `python -m olbersdorf.forecast`): no disponible en la información proporcionada.
