# PabloJimenezGirardeau/brent-rnn-lstm-gru

## Resumen

El modelo `brent-rnn-lstm-gru` es una colección de tres redes neuronales recurrentes (RNN, LSTM y GRU) entrenadas para predecir el precio del petróleo Brent a tres horizontes temporales: una semana (5 sesiones), tres meses (63 sesiones) y un año (252 sesiones). Lo desarrolla Pablo Jiménez Girardeau como proyecto académico de la asignatura de Aprendizaje Automático de la Universidad Alfonso X el Sabio, y se publica en Hugging Face bajo licencia MIT.

El modelo no predice el precio absoluto, sino la variación logarítmica del precio entre el momento actual y el horizonte objetivo. Se alimenta de siete series diarias (variación del Brent, WTI, cobre, oro, índice del dólar, VIX y logaritmo de la volatilidad del Brent a 21 días) con ventanas de 252 o 20 días según el plazo. Cada plazo dispone de cinco entrenamientos con semillas distintas (42 a 46) y la predicción final es la media de los precios previstos por cada semilla.

La relevancia del proyecto es doble: por un lado, ofrece una implementación reproducible de referencia para forecasting financiero con redes recurrentes; por otro, su model card documenta con rigor que ninguna de las tres redes supera de forma fiable al modelo ingenuo (precio de hoy como predicción del futuro) en 12 años de validación ni en un examen final independiente. El valor práctico real reside en el rango del 80 %, que en el examen final acertó el 79 % a una semana, el 84 % a tres meses y el 89 % a un año.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales recurrentes: LSTM (corto plazo), RNN simple (medio y largo plazo) |
| Parametros totales | 2.968 (corto, LSTM), 4.737 (medio, RNN), 6.376 (largo, RNN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrada de 252 días (corto) y 20 días (medio y largo) |
| Tipos de cuantizacion | No disponible (pesos en precisión de entrenamiento, formato `.pt`) |
| Idiomas soportados | Español (documentación y model card) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`semilla_42.pt` a `semilla_46.pt` por plazo) |
| Pipeline | time-series-forecasting |
| Libreria | PyTorch |
| Variables de entrada | 7 series diarias: Brent, WTI, cobre, oro, índice del dólar, VIX y volatilidad del Brent a 21 días |
| Objetivo | Variación logarítmica del precio a 5, 63 o 252 sesiones |
| Datos de entrenamiento | FRED (EIA, BCE, Fed, Cboe) y Yahoo Finance, 2000 a noviembre de 2026 |
| Fecha de corte de entrenamiento | 3 de noviembre de 2026 |

## Arquitectura y entrenamiento

Cada uno de los tres horizontes emplea una red recurrente independiente seleccionada antes del examen final mediante 12 años de validación año a año (2010-2021). El plazo corto usa una LSTM con 2.968 parámetros y ventana de 252 días; los plazos medio y largo usan una RNN simple con 4.737 y 6.376 parámetros respectivamente y ventana de 20 días. La predicción se formula sobre la variación logarítmica del precio, no sobre el nivel, decisión motivada porque una red entrenada con precios absolutos se equivocaba un 54 % más que el modelo ingenuo a una semana.

El preprocesado incluye recorte y estandarización de las entradas ajustados exclusivamente con datos de entrenamiento (guardados en `escalado.json`). Cada plazo se entrena con cinco semillas (42 a 46) y la inferencia promedia los precios previstos por las cinco. Los plazos corto y medio usan parada temprana; el largo, un número fijo de épocas con todo el conjunto de entrenamiento. No se documenta uso de RLHF, DPO ni técnicas de alineación, algo coherente con una tarea de regresión sobre series temporales.

## Capacidades

- Predicción de la variación logarítmica del precio del Brent a 5, 63 y 252 sesiones.
- Estimación de un rango del 80 % centrado en el precio actual, cuya anchura depende de la volatilidad reciente.
- Procesamiento de series temporales multivariante con 7 variables de entrada (petróleo, metales, divisa y volatilidad).
- Inferencia por ensemble: media de cinco semillas por plazo para reducir varianza.
- Integración con un pipeline reproducible que reconstruye las fichas de entrada igual que en entrenamiento.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto.
- Capacidades multilingües limitadas a documentación en español; el modelo no procesa lenguaje natural.

## Casos de uso

- Referencia académica para forecasting financiero: el repositorio permite reproducir el experimento completo (entrenamiento, validación año a año y examen final) y sirve como material docente para ilustrar la comparación contra un baseline ingenuo.
- Estimación de intervalos de incertidumbre: el rango del 80 % es el componente con mejor rendimiento documentado (79 % a una semana, 84 % a tres meses, 89 % a un año) y puede usarse para dimensionar escenarios de riesgo en análisis exploratorios.
- Análisis de sensibilidad a variables macro: al incluir WTI, cobre, oro, índice del dólar y VIX, el modelo permite estudiar cómo distintas configuraciones de mercado afectan a la predicción del Brent.
- Prototipado de pipelines de series temporales: la estructura de carpetas (`corto/`, `medio/`, `largo/`) con pesos, escalado y ficha de configuración es una plantilla reutilizable para otros activos.
- Docencia sobre evaluación rigurosa: el uso de un examen final reservado (2022-2026) y el test de Diebold-Mariano ilustran prácticas correctas de validación en series temporales.
- Exploración de ensembles con múltiples semillas: el promedio de cinco entrenamientos es un patrón aplicable a modelos recurrentes de bajo coste computacional.
- No es adecuado para trading automatizado ni para asesoramiento financiero, tal como advierte explícitamente el autor.

## Benchmarks y rendimiento

La model card reporta la nota como cociente entre el error medio en dólares del modelo y el del modelo ingenuo (1 = empate; por encima de 1, el modelo se equivoca más).

| Plazo | Red | Nota 2010-2021 (12 años) | Nota examen 2022-2026 | p (Diebold-Mariano) | Conclusión |
|---|---|---|---|---|---|
| 1 semana | LSTM | 0,997 | 1,005 | 0,56 | Sin evidencia de ventaja |
| 3 meses | RNN | 0,994 | 1,094 | 0,13 | Sin evidencia de ventaja |
| 1 año | RNN | 0,941 | 1,198 | 0,26 | Sin evidencia de ventaja |

Rendimiento del rango del 80 % en el examen final: 79 % de acierto a una semana, 84 % a tres meses y 89 % a un año. A una semana el rango es un 7 % más preciso que un rango fijo; a tres meses y a un año, igual. El autor advierte que a un año hay muy pocos movimientos independientes y el dato es orientativo. No se reportan métricas estándar tipo MMLU, HumanEval o GSM8K por no ser aplicables a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los casos (modelos de 2.968 a 6.376 parámetros).
- GPU recomendadas: cualquier GPU, incluida CPU; no se requiere aceleración dedicada.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) y en CPU convencional.
- Opciones de despliegue: PyTorch nativo con el código del repositorio (`oil_price.inference.modelo_final`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.
- Almacenamiento: el repositorio ocupa 0,0 GB según Hugging Face; los pesos son ficheros `.pt` de tamaño reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brent-rnn-lstm-gru | 2.968-6.376 | 20-252 días | Forecasting Brent (variación logarítmica) | MIT | Hugging Face + GitHub |
| Modelo ingenuo (baseline) | 0 | 1 día | Predicción = precio de hoy | No aplica | Referencia interna del proyecto |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos públicos directamente comparables en tamaño, dominio y formulación. La comparación relevante documentada por el autor es contra el baseline ingenuo, que las tres redes no superan de forma estadísticamente significativa.

## Limitaciones y advertencias

- Ninguna de las tres redes supera de forma fiable al modelo ingenuo: en el examen final las notas son 1,005 (corto), 1,094 (medio) y 1,198 (largo), es decir, se equivocan más que predecir el precio de hoy.
- Los p-valores del test de Diebold-Mariano (0,56, 0,13 y 0,26) no permiten rechazar la hipótesis nula de ausencia de ventaja.
- Con datos de mercado no se pueden anticipar choques: el 4/11/2026 el Brent cayó un 14 % en un día y ni las redes ni el ingenuo lo vieron.
- Las redes de 3 meses y 1 año prevén subidas grandes tras caídas con mercado nervioso, patrón que en el examen final resultó contraproducente.
- El rango del 80 % a un año es orientativo por el escaso número de movimientos independientes.
- Los pesos solo funcionan con el código del repositorio, que reconstruye las fichas de entrada exactamente como en entrenamiento; no son utilizables de forma autónoma.
- El repositorio no incluye los datos de entrenamiento (FRED y Yahoo Finance, 2000-2026); deben descargarse por separado.
- Proyecto académico: no es asesoramiento financiero ni recomendación de inversión, y no está pensado como producto financiero.
- No se documentan sesgos sociales ni de idioma por la naturaleza numérica de la tarea; el riesgo principal es de mala interpretación de las predicciones como señales de inversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PabloJimenezGirardeau/brent-rnn-lstm-gru
- Repositorio de código y notebooks: https://github.com/PabloJimenezGirardeau/Caso-Oil-Price
- Web del proyecto con previsión actual: https://pablojimenezgirardeau.github.io/Caso-Oil-Price/
- Fuente de datos FRED: https://fred.stlouisfed.org/
- Fuente de datos Yahoo Finance: https://finance.yahoo.com/
