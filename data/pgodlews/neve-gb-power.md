# pgodlews/neve-gb-power

## Resumen

Névé GB Power System V2 es un modelo de regresión tabular basado en gradient boosting que pronostica los precios mayoristas horarios de la electricidad en Gran Bretaña para el siguiente día de subasta de N2EX. Lo desarrolla el usuario pgodlews y se publica bajo licencia CC-BY-4.0 en Hugging Face, con pesos en formato JSON y un script de inferencia que descarga los datos públicos de NESO y Elexon.

El modelo resuelve un problema concreto del sector energético británico: predecir el precio horario del mercado diario con un corte fijo a las 09:00 hora del Reino Unido del día anterior, utilizando únicamente precios de subastas pasadas y previsiones de viento y demanda ya publicadas en ese momento. La versión V2 se entrenó con 34.974 horas de datos de 2022 a 2025 y reduce el error absoluto medio un 19,5% frente a la V1 en una ventana de prueba posterior (septiembre a 10 de diciembre de 2026).

Es relevante para desarrolladores e investigadores en energía y series temporales porque demuestra cómo un modelo de gradient boosting bien diseñado con ingeniería de características puede competir con enfoques más complejos en un problema estacional y sensible a eventos extremos, incluyendo precios negativos y picos por encima de 200 GBP/MWh.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre características tabulares (árboles de decisión) |
| Parámetros totales | No disponible (no se publica número de parámetros ni de árboles) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (regresión tabular sobre ventanas de hasta 9 días de subastas previas) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (código y documentación; el modelo no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | JSON (archivo `weights/system_v2.json`) |
| Librería de ejecución | scikit-learn (Python 3.12) |
| Pipeline | `tabular-regression` |
| Tarea | Pronóstico horario del precio diario de GB a las 09:00 UK, formato `gb-hgb-relative-v2` |

## Arquitectura y entrenamiento

El modelo es un regresor tabular de gradient boosting que predice el precio horario del mercado diario británico. La salida se expresa en el formato `gb-hgb-relative-v2`, que devuelve el nivel de precio reciente multiplicado por uno más la predicción del árbol, incluyendo el intercepto. El scorer en JSON utiliza únicamente la biblioteca estándar de Python para el mapeo de características ingenierizadas.

El entrenamiento utiliza 34.974 horas de datos de 2022 a 2025, excluyendo 90 horas con entradas incompletas de viento o demanda. Las características se construyen exclusivamente con información disponible en el corte de las 09:00 UK del día anterior: precios de subastas pasadas y previsiones de viento y demanda publicadas por NESO y Elexon. El script de inferencia excluye explícitamente los precios del día objetivo y posteriores antes de construir las características, y marca los lags de precio ausentes. V2 requiere pronósticos completos de viento y demanda en al menos 8 de los 9 días de subasta que terminan en el día objetivo; en caso contrario, el script devuelve solo V1 e indica el motivo.

No se ha publicado información sobre uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo coherente con un modelo de regresión tabular.

## Capacidades

- Pronóstico horario del precio diario de electricidad en GB para el siguiente día de subasta N2EX.
- Generación de predicciones condicionadas a previsiones de viento y demanda con corte fijo a las 09:00 UK.
- Detección de eventos extremos: precios negativos (por debajo de 0 GBP/MWh) y precios superiores a 200 GBP/MWh, con umbrales aplicados tanto a predicciones como a precios liquidados.
- Manejo de lags de precio reciente con validación explícita de datos faltantes.
- Salida comparativa con la hora equivalente del día anterior.
- Compatibilidad con el sistema V1 (pesos y nombres de archivo originales sin cambios).
- Script de seguimiento (`track.py`) para puntuar cada día publicado desde el 11 de diciembre con el mismo criterio.
- Caché de pronósticos por día con corte fijo y de la descarga de precios durante 15 minutos en el directorio `inference/`.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre: es un modelo estrictamente de regresión numérica.

## Casos de uso

- Gestión de cartera de compraventa en el mercado diario: el modelo pronostica el precio horario del siguiente día de subasta con el corte de las 09:00 UK, lo que permite a un comercializador construir una curva de precios esperados antes del cierre de la subasta y decidir posiciones de compra o venta.
- Programación de activos flexibles: un operador de baterías o de demanda gestionable puede usar las predicciones horarias para planificar ciclos de carga y descarga, aprovechando la detección mejorada de horas con precio negativo (43 horas detectadas por V2 frente a 5 en V1 sobre 95 reales).
- Alertas de precios extremos: con una tasa de detección de 420 de 539 horas por encima de 200 GBP/MWh y 109 falsas alarmas, el modelo sirve para activar avisos operativos en salas de control y en sistemas de gestión de riesgo.
- Investigación en series temporales energéticas: el repositorio incluye scripts reproducibles (`forecast_v2.py`, `track.py`) y pesos en JSON, lo que facilita comparar gradient boosting frente a modelos más complejos en un problema real con estacionalidad y eventos extremos.
- Validación de pipelines de datos meteorológicos: el requisito de pronósticos completos de viento y demanda en al menos 8 de los 9 días de subasta previos convierte al modelo en una prueba útil para auditar la calidad y disponibilidad de las fuentes NESO y Elexon.
- Evaluación de estrategias de cobertura: el error medio por hora y por día (MAE de 21,64 GBP/MWh en la ventana de prueba posterior) permite dimensionar márgenes de cobertura y comparar contra la referencia trivial de repetir el precio de ayer (33,86 GBP/MWh en esa misma ventana).
- Desarrollo de experimentos con red solar: la model card documenta una sección específica de experimentos con red solar, útil para investigadores que quieran extender las características de entrada más allá de viento y demanda.

## Benchmarks y rendimiento

Los datos siguientes provienen del model-index declarado por el autor (no verificados). Corresponden a la tarea "Hourly GB day-ahead price forecast, 09:00 UK cutoff" sobre precios diarios N2EX de GB.

| Ventana | Horas | Precio de ayer | Sistema V1 | Sistema V2 | MAE (GBP/MWh) | RMSE (GBP/MWh) |
|---|---:|---:|---:|---:|---:|---:|
| Ene–Ago 2026 (desarrollo) | 5.831 | 18,95 | 11,25 | 9,69 | 9,69 | 15,12 |
| 1 Sep–10 Dic 2026 (prueba posterior) | 2.425 | 33,86 | 26,88 | 21,64 | 21,64 | 33,80 |
| Ambos periodos | 8.256 | 23,33 | 15,84 | 13,20 | no disponible | 22,30 |

Notas del autor sobre estos resultados:

- V2 tuvo menor error diario en 70 de los 101 días de la ventana de prueba posterior.
- El intervalo de confianza del 95% para la reducción del error diario medio fue de 2,73 a 7,95 GBP/MWh, estimado con 10.000 remuestreos emparejados en bloques de siete días.
- La ventana de septiembre a 10 de diciembre no es una prueba ciega: se usó para evaluar V1 y V2 se diseñó tras estudiar los errores de V1 en ella.
- Abril fue la única excepción mensual: la MAE subió de 12,14 a 12,95 GBP/MWh.
- El error medio con signo pasó de −5,51 a −7,17 GBP/MWh: V2 infravalora más el mercado en promedio aunque reduzca el error absoluto.
- En los seis días elegibles del 11 al 18 de diciembre, V2 obtuvo una MAE de 12,22 GBP/MWh frente a 14,30 de V1, pero repetir el precio de ayer dio 12,08 GBP/MWh, mejor que ambos. V2 superó a V1 en solo dos de los seis días.

Detección de eventos extremos sobre 344 días:

| Evento | Horas reales | Detectadas V1 | Detectadas V2 | Falsas alarmas V1 | Falsas alarmas V2 |
|---|---:|---:|---:|---:|---:|
| Por debajo de 0 GBP/MWh | 95 | 5 | 43 | 0 | 34 |
| Por encima de 200 GBP/MWh | 539 | 271 | 420 | 104 | 109 |

V2 redujo la MAE un 15% en oscilaciones pequeñas, un 18% en oscilaciones grandes, un 56% en precios negativos y un 30% cuando los precios superaron 200 GBP/MWh. Aun así, dejó de detectar 52 horas negativas.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es 0,0 GB y los pesos se distribuyen como un archivo JSON de un modelo de gradient boosting, por lo que la inferencia es típicamente ejecutable en CPU.
- GPU recomendadas: no aplica de forma específica; el pipeline descrito en la model card ejecuta en Python 3.12 con scikit-learn sin requisitos de aceleración GPU.
- Cabe en GPU de consumo: no disponible como requisito, pero el tamaño reducido del repositorio sugiere que la inferencia es viable en CPU y, por extensión, en cualquier GPU de consumo.
- Opciones de despliegue: descarga mediante `hf download pgodlews/neve-gb-power`, entorno virtual Python 3.12, `pip install -r requirements.txt` y ejecución de `forecast_v2.py`. El scorer JSON solo usa la biblioteca estándar de Python. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita. El script cachea los pronósticos de corte fijo por día y la descarga de precios durante 15 minutos en el directorio `inference/`, lo que reduce el coste de ejecuciones repetidas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados con la misma tarea y el mismo corte de 09:00 UK en la información proporcionada. La única referencia interna es el Sistema V1 del mismo autor, con MAE de 11,25 GBP/MWh en desarrollo y 26,88 GBP/MWh en la ventana de prueba posterior, frente a 9,69 y 21,64 GBP/MWh de V2.

| Modelo | Tarea | MAE desarrollo (GBP/MWh) | MAE prueba posterior (GBP/MWh) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Névé GB Power System V1 | Precio horario GB, corte 09:00 UK | 11,25 | 26,88 | CC-BY-4.0 | Pesos originales en el mismo repositorio |
| Névé GB Power System V2 | Precio horario GB, corte 09:00 UK | 9,69 | 21,64 | CC-BY-4.0 | Pesos en `weights/system_v2.json` |
| Repetir precio de ayer (referencia trivial) | Precio horario GB, corte 09:00 UK | 18,95 | 33,86 | No aplica | No aplica |
| Otros modelos de pronóstico de precios GB | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La ventana de septiembre a 10 de diciembre de 2026 no es una prueba ciega: se usó para evaluar V1 y V2 se diseñó tras analizar los errores de V1 en esa ventana. Los primeros datos realmente no vistos son los días desde el 11 de diciembre.
- En los seis días elegibles del 11 al 18 de diciembre, V2 (MAE 12,22 GBP/MWh) no superó a la referencia trivial de repetir el precio de ayer (12,08 GBP/MWh) y solo ganó a V1 en dos de los seis días. Seis días son insuficientes para extraer conclusiones, pero la señal inicial no es favorable.
- Sesgo direccional: el error medio con signo empeoró de −5,51 a −7,17 GBP/MWh; el modelo infravalora el mercado en promedio.
- Dependencia de datos: requiere pronósticos completos de viento y demanda en al menos 8 de los 9 días de subasta previos; si faltan, el script solo devuelve V1. El 12 de diciembre faltó en la descarga de NESO y eso excluyó también el 13 de diciembre por falta de subasta previa.
- Rendimiento irregular por meses: abril de 2026 empeoró con V2 (MAE de 12,14 a 12,95 GBP/MWh).
- Detección de eventos negativos limitada: V2 detectó 43 de 95 horas negativas con 34 falsas alarmas, y todavía pasa por alto 52 horas negativas.
- El umbral de 100 GBP/MWh de rango diario usado en el gráfico de eventos es una división exploratoria basada en precios realizados, desconocidos en el corte; un día de precios altos puede tener un rango pequeño.
- Las cifras de detección de eventos y las métricas no establecen beneficios de trading ni ahorros para hogares.
- Requiere usar el scorer actualizado con V2 (formato `gb-hgb-relative-v2`); el scorer antiguo aplicaría una transformación incorrecta.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene verificar los créditos y fuentes documentados en `SOURCES.md`.
- Soporte exclusivo de inglés en la documentación; el modelo no procesa texto y no tiene capacidades multilingües ni de generación.
- Los resultados de benchmarks del model-index figuran como no verificados por un tercero.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/neve-gb-power
- Pesos V2: https://huggingface.co/pgodlews/neve-gb-power/resolve/main/weights/system_v2.json
- Directorio de pesos: https://huggingface.co/pgodlews/neve-gb-power/tree/main/weights
- Créditos y fuentes: https://huggingface.co/pgodlews/neve-gb-power/blob/main/SOURCES.md
- Dataset asociado: https://huggingface.co/datasets/pgodlews/neve-era5
- Script de pronóstico: `forecast_v2.py` en el repositorio
- Script de seguimiento: `track.py` en el repositorio
- Scorer: `trees.py` en el repositorio
