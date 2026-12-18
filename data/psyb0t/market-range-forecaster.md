# psyb0t/market-range-forecaster

## Resumen

`market-range-forecaster` es un modelo de regresión tabular desarrollado por el usuario psyb0t que predice el rango de movimiento del precio de un mercado financiero (divisas, índices, oro) en tres horizontes temporales: la próxima hora, las próximas 4 horas y el próximo día. A diferencia de los modelos de forecasting direccional, no predice hacia dónde irá el precio, sino cuánto se moverá, lo que lo hace útil para dimensionar stops, objetivos y tamaños de posición según la volatilidad esperada.

Técnicamente no es una red neuronal: el modelo es un único fichero ONNX que contiene árboles LightGBM entrenados mediante regresión cuantílica sobre barras de 15 minutos. Para cada ventana devuelve dos valores: un rango probable (mediana o media geométrica del rango absoluto) y un límite del percentil 90 (el rango que no se supera aproximadamente 9 de cada 10 veces). Requiere 28 características calculadas a partir de barras de 15 minutos, horarias y diarias, y devuelve las salidas normalizadas en unidades de ATR(14) de 15 minutos.

Su relevancia radica en que ocupa un nicho poco cubierto: modelos de volatilidad ligeros, desplegables con solo ONNX Runtime, sin GPU, orientados a la gestión de riesgo y no a la generación de señales de entrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conjunto de árboles LightGBM exportado a ONNX (regresión cuantílica tabular) |
| Parámetros totales | No disponible (modelo basado en árboles, sin parámetros neuronales) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; usa 28 características calculadas sobre barras históricas (15 min, 1 h, 1 día) |
| Tipos de cuantización | No disponible; el artefacto es un fichero ONNX de árboles LightGBM |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | WTFPL |
| Formato de pesos | ONNX (`market-range-forecaster.onnx`) |

## Arquitectura y entrenamiento

El modelo es un ensemble de árboles de decisión LightGBM entrenado para regresión cuantílica sobre características tabulares derivadas de series temporales de precios. La entrada son 28 características calculadas por el código del repositorio (`features.py`) a partir de barras de 15 minutos, horarias y diarias, que incluyen el ATR(14) de Wilder y otras medidas de volatilidad. La salida son 6 valores en float32: para cada uno de los tres horizontes (hora, 4 horas, día) se emiten una estimación de rango probable y un cuantil 0,9.

El entrenamiento se realizó sobre barras de 15 minutos de seis mercados procedentes de tres brókeres, con los últimos 12 meses reservados como conjunto de test. Los objetivos de rango probable se ajustaron de forma distinta según el horizonte: mediana para hora y 4 horas (minimizando error absoluto del logaritmo del rango) y media geométrica para el día (minimizando error cuadrático). El límite del cuantil 0,9 se calibró sobre filas apartadas. No se dispone de información sobre el número exacto de filas de entrenamiento, la composición detallada del dataset ni el proceso de validación cruzada.

## Capacidades

- Predicción del rango de precio (distancia entre máximo y mínimo) para los próximos 4, 16 y 96 barras de 15 minutos (1 hora, 4 horas y 1 día).
- Estimación de un límite superior de rango al percentil 90, calibrado para que el rango real quede por debajo aproximadamente el 90 % de las veces.
- Normalización de salidas en unidades de ATR(14) de 15 minutos, lo que facilita convertir a distancia de precio multiplicando por el ATR actual.
- Manejo de tres marcos temporales de entrada (barras de 15 minutos, horarias y diarias) con gestión de zonas horarias mediante el parámetro `clock`.
- No predice dirección del precio ni genera señales de entrada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- Distribución como fichero ONNX ejecutable con ONNX Runtime, sin necesidad de GPU.

## Casos de uso

- Dimensionamiento de stops y objetivos: el rango probable y el límite del percentil 90 permiten situar un stop a una distancia coherente con la volatilidad esperada en la próxima hora o día, reduciendo el riesgo de saltos por ruido.
- Cálculo del tamaño de posición: ajustar el tamaño de la posición en función del rango esperado para mantener un riesgo constante por operación, usando el límite del percentil 90 como escenario adverso.
- Filtro de régimen de volatilidad: decidir si las próximas horas parecen tranquilas o agitadas antes de operar, evitando entrar en momentos de baja liquidez o alta volatilidad inesperada.
- Gestión de riesgo en carteras multi-mercado: aplicar el mismo modelo a divisas, índices y oro (los mercados con los que se entrenó) para estimar exposición agregada en distintos horizontes.
- Backtesting de estrategias de volatilidad: integrar las predicciones en un pipeline histórico para evaluar si los stops y tamaños de posición basados en el modelo mejoran el rendimiento frente a reglas fijas.
- Alertas operativas: monitorizar en tiempo real si el rango realizado supera el límite del percentil 90, lo que puede indicar un régimen de volatilidad anómalo.
- Investigación en forecasting de volatilidad: servir como línea base ligera frente a modelos HAR-D u otros modelos econométricos, dado que el propio autor compara contra HAR-D.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre los últimos 12 meses reservados como test, con barras de 15 minutos de seis mercados de tres brókeres (dataset no publicado):

| Métrica | Horizonte | Valor |
|---|---|---|
| Reducción de error frente a HAR-D | Próxima hora | 2,88 % |
| Cobertura del límite (ventanas por debajo del límite) | Próxima hora | 89,74 % |
| Reducción de error frente a HAR-D | Próximas 4 horas | 2,69 % |
| Cobertura del límite | Próximas 4 horas | 89,91 % |
| Reducción de error frente a HAR-D | Próximo día | 1,65 % |
| Cobertura del límite | Próximo día | 90,55 % |

El autor indica además que el rango real superó el rango probable el 50 %, 50 % y 46 % de las veces para hora, 4 horas y día respectivamente, con variación entre mercados del 39 % al 55 % en el horizonte diario. No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es un fichero ONNX de árboles LightGBM ejecutable en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo, incluidos portátiles y contenedores Docker de recursos limitados.
- Opciones de despliegue: ONNX Runtime (Python), imagen Docker oficial del repositorio (`psyb0t/market-range-forecaster`) y la librería Python `market-range-forecaster` instalable desde GitHub.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un ensemble de árboles sobre 28 características, la inferencia es del orden de milisegundos por barra en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en la misma ficha. El único punto de referencia mencionado por el autor es el modelo econométrico HAR-D, frente al cual el modelo reduce el error entre un 1,65 % y un 2,88 % según el horizonte, pero no se proporcionan especificaciones detalladas de HAR-D ni de otras alternativas.

| Modelo | Tipo | Horizontes | Licencia | Disponibilidad |
|---|---|---|---|---|
| market-range-forecaster | LightGBM en ONNX | 1 h, 4 h, 1 día | WTFPL | Hugging Face y GitHub |
| HAR-D | Modelo econométrico de volatilidad | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No predice la dirección del precio; usarlo como señal de entrada sería un error de uso.
- El dataset de entrenamiento no está publicado (seis mercados de tres brókeres), lo que impide reproducir el entrenamiento y evaluar sesgos por mercado o bróker.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`).
- El modelo está entrenado para divisas, índices y oro; su comportamiento en otros activos (acciones individuales, criptomonedas, materias primas distintas del oro) no está documentado.
- Requiere reproducir exactamente las 28 características de `features.py`; cualquier discrepancia en el cálculo invalida las predicciones.
- La gestión de zonas horarias (`clock`) es crítica: un reloj mal configurado puede provocar que el modelo construya barras diarias incorrectas o use datos desalineados.
- La cobertura del límite del percentil 90 varía entre mercados (39 % a 55 % de superación del rango probable en el horizonte diario), lo que indica calibración heterogénea según el activo.
- No es asesoramiento financiero; el autor lo indica explícitamente.
- La licencia WTFPL permite uso comercial sin restricciones, pero no ofrece garantías ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psyb0t/market-range-forecaster
- Repositorio GitHub: https://github.com/psyb0t/market-range-forecaster
- Documentación: https://psyb0t.github.io/market-range-forecaster/
- Documentación de ficheros de entrada y reloj: https://psyb0t.github.io/market-range-forecaster/input-files/#the-clock
- Código de características: https://github.com/psyb0t/market-range-forecaster/blob/main/src/market_range_forecaster/features.py
