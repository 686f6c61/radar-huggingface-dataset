# pgodlews/neve-gb-power

## Resumen

Névé GB Power es un conjunto de cuatro modelos de regresión tabular basados en histogram gradient boosting (implementados con scikit-learn) que predicen los precios mayoristas horarios de la electricidad en Gran Bretaña (mercado N2EX) con un corte de información fijado a las 09:00 hora del Reino Unido del día anterior. Lo desarrolla el usuario pgodlews y se publica en Hugging Face bajo licencia CC BY 4.0, con pesos portables en JSON, un scorer en Python y el pipeline de entrenamiento completo.

El problema que resuelve es el day-ahead price forecasting: anticipar el precio horario de la subasta del día siguiente usando únicamente información disponible antes del corte. La contribución principal es cuantificar el valor añadido de las previsiones meteorológicas: según la model card, añadir las previsiones meteorológicas de Névé redujo el MAE un 19,3 % frente a usar solo el historial de precios y el calendario en los ocho primeros meses de 2026.

Es relevante porque demuestra que modelos pequeños de gradient boosting, con pesos exportables a JSON y sin dependencias de GPU, pueden igualar o superar enfoques más complejos en un dominio tan sensible como la previsión de precios eléctricos, y porque publica una evaluación honesta de sus fallos (picos de escasez y precios negativos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Histogram gradient boosting (scikit-learn), 160 árboles por modelo, 4 variantes (system, neve, combined, calendar) |
| Parametros totales | No disponible (pesos en JSON con árboles de decisión; no se reporta número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada tabular con features horarias) |
| Tipos de cuantizacion | No disponible (pesos JSON portables; no se documentan cuantizaciones) |
| Idiomas soportados | en (inglés; documentación y features en inglés) |
| Licencia | CC BY 4.0 para pesos y documentación; MIT para el código |
| Formato de pesos | JSON portable (nombres de features, intercepto, reglas de división y valores de hoja) |

## Arquitectura y entrenamiento

Los cuatro modelos son histogram gradient-boosted regressors de scikit-learn con 160 árboles cada uno. Predicen el residuo respecto a una referencia de precio rolling, que el scorer vuelve a sumar a la predicción. Cada variante se diferencia en el conjunto de features de entrada: `system.json` usa previsiones de viento y demanda, su diferencia y cambios diarios; `neve.json` usa estimaciones de generación eólica y solar y temperatura de previsiones meteorológicas regionales; `combined.json` combina ambos; y `calendar.json` actúa como referencia sin features externas.

El entrenamiento cubre la ventana de 2025 (del 2 de enero al 31 de diciembre, 8.736 horas) con objetivo horario N2EX y métricas MAE y RMSE en GBP/MWh. La construcción de features está en `model.py` y el pipeline reproducible en `forecast.py`, que descarga datos públicos, elimina precios objetivo y de subastas posteriores, y aplica el corte de las 09:00 hora de Londres del día anterior. La flota modelada es un mapa fijo de 741 proyectos eólicos y 1.323 solares operativos antes de 2025.

## Capacidades

- Predicción de precios mayoristas horarios de electricidad para el mercado day-ahead N2EX de Gran Bretaña.
- Regresión tabular con features de calendario, historial de precios, previsiones de viento y demanda, y previsiones meteorológicas regionales (viento, solar, temperatura).
- Manejo de features derivadas: diferencia entre previsiones, cambios diarios y capacidad de sitio.
- Exportación de pesos a JSON portable, ejecutable con Python y sin GPU.
- Scorer independiente (`trees.py`) que evalúa un ejemplo sintético de features y devuelve 90,93 GBP/MWh.
- Replay histórico de curvas mediante `forecast.py` con fecha de entrega N2EX.
- No dispone de generación de texto, tool calling, agentes, visión ni capacidades multilingües.

## Casos de uso

- Previsión day-ahead para comercializadoras: integrar `system.json` en un pipeline que, a las 09:00 hora de Londres, genere la curva horaria de precios del día siguiente para decidir ofertas de compra y venta en la subasta N2EX.
- Valoración de activos renovables: usar `neve.json` para estimar ingresos horarios de parques eólicos y solares a partir de previsiones meteorológicas regionales y temperatura.
- Gestión de cartera de trading intradía: combinar `combined.json` con el historial de precios para ajustar posiciones antes del cierre de la subasta, aprovechando que el modelo captura el valle del mediodía.
- Análisis de escenarios de red: comparar las cuatro variantes (`system`, `neve`, `combined`, `calendar`) para cuantificar el impacto de distintas fuentes de datos en el error de previsión antes de invertir en feeds de pago.
- Investigación académica reproducible: reentrenar el pipeline con la ventana 2025 y evaluar sobre 2026 para estudiar el efecto de las previsiones meteorológicas en el error de previsión, con código MIT y pesos CC BY 4.0.
- Sistemas de alerta de precios negativos o picos: usar el modelo como señal complementaria, con cautela, dado que identificó solo 5 de 72 horas de precio negativo y subestima los picos de escasez.
- Backtesting de estrategias de cobertura: generar curvas históricas con `forecast.py` para simular decisiones de cobertura con la información disponible en cada corte de las 09:00.

## Benchmarks y rendimiento

Evaluación sobre 5.831 horas de enero a agosto de 2026, con entrenamiento en 2025 (8.736 horas). Errores en GBP/MWh, menor es mejor.

| Inputs | MAE | RMSE |
|---|---:|---:|
| Hora equivalente de ayer | 18,95 | 30,86 |
| Calendario e historial de precios | 17,07 | 25,49 |
| Añadir meteorología Névé y capacidad de sitio | 13,77 | 21,30 |
| Añadir previsiones de sistema a calendario y precios | **11,25** | **17,21** |
| Combinar todas las entradas | 11,54 | 17,30 |

En una ventana adicional de 2.425 horas (1 de septiembre a 10 de diciembre de 2026), el MAE del modelo de sistema subió a 26,88 GBP/MWh frente a 33,86 de la hora equivalente de ayer. El modelo de sistema tuvo un error medio de −3,63 GBP/MWh e identificó solo 5 de 72 horas de precio negativo. A las 19:00 hora del Reino Unido, el precio medio liquidado fue de 129,74 GBP/MWh y la previsión media del sistema de 120,06 GBP/MWh (diferencia de 9,67 GBP/MWh). En 258 días de menor volatilidad, el MAE fue de 11,51 GBP/MWh frente a 18,28 de ayer; en los otros 86 días, de 28,84 frente a 38,45. En las 539 horas con precios superiores a 200 GBP/MWh, la hora equivalente de ayer rindió mejor (41,27 frente a 44,50 GBP/MWh).

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia es en CPU con Python y los ficheros JSON de pesos.
- GPU recomendadas: ninguna; no se requiere GPU.
- Cabe en cualquier equipo consumer: el scorer solo necesita Python y el JSON correspondiente.
- Despliegue: ejecución directa con `trees.py` (ejemplo sintético) o `forecast.py` (replay histórico con Python 3.12 y `requirements.txt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La model card solo compara las cuatro variantes internas (`system`, `neve`, `combined`, `calendar`) y la línea base de repetir el precio de la hora equivalente del día anterior.

| Modelo | Entradas | MAE (ene-ago 2026) | Licencia |
|---|---|---:|---|
| Névé GB Power system | Previsiones de viento y demanda, diferencia y cambios diarios | 11,25 | CC BY 4.0 |
| Névé GB Power combined | Sistema + meteorología Névé | 11,54 | CC BY 4.0 |
| Névé GB Power neve | Meteorología Névé y capacidad de sitio | 13,77 | CC BY 4.0 |
| Névé GB Power calendar | Solo calendario e historial de precios | 17,07 | CC BY 4.0 |
| Hora equivalente de ayer | Precio de la misma hora del día anterior | 18,95 | No aplica |

## Limitaciones y advertencias

- El modelo apunta a la mediana condicional y tiende a subestimar los picos de escasez; en horas con precios superiores a 200 GBP/MWh rinde peor que repetir el precio de ayer.
- Identificó solo 5 de 72 horas de precio negativo; no es fiable para detectar precios negativos.
- El error se degrada en el periodo posterior: el MAE del modelo de sistema pasó de 11,25 a 26,88 GBP/MWh entre las dos ventanas de evaluación.
- Las variantes meteorológicas solo se evaluaron en la primera ventana (enero-agosto 2026).
- Los datasets de entrada tienen periodos de retención rolling y pueden revisarse; las fechas nuevas requieren inputs publicados suficientes.
- El umbral de 100 GBP/MWh usado para separar días volátiles se eligió tras la evaluación y el rango no se conoce en el momento de la previsión.
- Licencia CC BY 4.0 para pesos y documentación: permite uso comercial con atribución; el código es MIT.
- Solo documentación en inglés y orientado al mercado N2EX de Gran Bretaña; no es transferible sin reentrenamiento a otros mercados.
- Tamaño del repositorio reportado como 0.0 GB y 0 descargas en el momento de la consulta; el proyecto es reciente y de baja adopción.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/neve-gb-power
- Pesos: https://huggingface.co/pgodlews/neve-gb-power/tree/main/weights
- Dataset: pgodlews/neve-era5 (referenciado en la model card)
- Créditos de fuentes: ./SOURCES.md (en el repositorio)
- Licencia de pesos y documentación: ./LICENSE (CC BY 4.0)
- Licencia de código: ./LICENSE-CODE (MIT)
- Reproducción de entrenamiento: sección "Reproduce training" de la model card y script `forecast.py`
