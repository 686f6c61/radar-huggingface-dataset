# psyb0t/market-range-forecaster

## Resumen

`market-range-forecaster` es un modelo de regresión tabular publicado por el desarrollador psyb0t en Hugging Face, orientado a la previsión de volatilidad en mercados financieros. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un ensamblado LightGBM exportado a formato ONNX que predice, cada 15 minutos, el rango de movimiento esperado del precio (distancia entre máximo y mínimo) para los horizontes de una hora, cuatro horas y un día. El modelo no predice dirección, solo amplitud del movimiento, expresada en unidades de ATR (average true range).

La relevancia práctica del modelo reside en su enfoque: sustituye reglas fijas de dimensionamiento de stops y objetivos por una estimación condicional de volatilidad futura, con intervalos de confianza calibrados (un límite superior que debe cumplirse aproximadamente 9 de cada 10 veces). Está entrenado y evaluado sobre oro, dos índices bursátiles estadounidenses y tres pares de divisas.

El repositorio es de tamaño prácticamente nulo (0.0 GB según Hugging Face), lo que es coherente con un único archivo ONNX de un modelo de árboles potenciados. La licencia es WTFPL. No se dispone de información sobre idiomas porque el modelo no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de árboles potenciados (LightGBM) exportado a ONNX; regresión tabular con salida cuantílica |
| Parametros totales | no disponible (modelo de árboles; el concepto de parámetros no aplica directamente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; consume ventanas de barras históricas: más de 3000 barras de 15 minutos, 1000 barras horarias y 1000 barras diarias |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | WTFPL |
| Formato de pesos | ONNX (archivo único) |

## Arquitectura y entrenamiento

El modelo es un ensamblado LightGBM orientado a regresión tabular con salidas cuantílicas, exportado a ONNX para inferencia portable sobre CPU. Consume barras OHLCV (open, high, low, close, tick_volume) de tres temporalidades alineadas —15 minutos, 1 hora y 1 día— y produce, para cada uno de los tres horizontes (1 hora, 4 horas, 1 día), una estimación de rango probable y un límite superior que debe respetarse aproximadamente el 90 % de las veces. La salida se expresa en ATR, normalizando así el rango respecto a la volatilidad típica del momento.

El autor documenta un proceso de validación walk-forward por años: para cada año entre 2020 y 2025, el modelo se entrena solo con años anteriores y se compara contra HAR-D, una extensión propia del modelo HAR (Heterogeneous AutoRegressive), referencia estándar en previsión de volatilidad. El diseño se selecciona anualmente puntuando varias configuraciones sobre los años previos desde 2017; según el autor, todos los años seleccionaron los mismos diseños publicados. Se advierte explícitamente de una limitación metodológica: la lista de diseños candidatos proviene de experimentos anteriores del propio autor y una versión previa con errores fue evaluada sobre los últimos 12 meses del conjunto de datos.

## Capacidades

- Previsión de rango de precio (amplitud máxima-mínima) a tres horizontes: 1 hora, 4 horas y 1 día.
- Estimación de intervalo con límite calibrado al 90 % (el rango real queda por debajo del límite en aproximadamente 9 de cada 10 casos).
- Salida expresada en ATR, lo que permite comparar entre instrumentos con escalas de precio distintas.
- Adaptación intradía: los rangos previstos se estrechan en horas de baja actividad y se amplían antes de franjas habitualmente volátiles, a diferencia de un múltiplo fijo de ATR.
- Inferencia sobre CPU sin GPU, mediante ONNX Runtime desde Python o cualquier lenguaje con runtime ONNX.
- Consumo de datos OHLCV de tres temporalidades; no requiere features derivadas manualmente.
- No predice dirección del precio, no genera texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Dimensionamiento dinámico de stops y objetivos: el operador o sistema usa el rango previsto y el límite al 90 % para fijar distancias de stop-loss y take-profit proporcionales a la volatilidad esperada, en lugar de aplicar múltiplos fijos de ATR que reaccionan tarde.
- Gestión de riesgo en carteras intradía: el módulo de riesgo consume el límite superior del rango para calcular el peor movimiento razonable en las próximas 4 horas y ajustar el tamaño de posición en consecuencia.
- Filtro de entrada en estrategias algorítmicas: el sistema descarta señales cuando el rango previsto es demasiado estrecho para cubrir costes de transacción y spread, o demasiado amplio para el perfil de riesgo configurado.
- Planificación de ventanas operativas: dado que el modelo distingue franjas horarias activas de horas muertas, un bot puede concentrar la actividad en las ventanas con volatilidad prevista suficiente.
- Backtesting con costes realistas: el rango previsto puede alimentar simulaciones que modelan slippage y spread de forma condicional a la volatilidad, mejorando la fidelidad del backtest frente a supuestos estáticos.
- Alertas de régimen de volatilidad: integrado en un panel de monitorización, el modelo señala cuándo la volatilidad esperada se desvía de la reciente, útil para operadores discrecionales que ajustan exposición.
- Previsión multi-horizonte para planificación de coberturas: el horizonte diario permite estimar el rango probable de la jornada y decidir coberturas o reducciones de exposición antes de la apertura.

## Benchmarks y rendimiento

El autor reporta comparaciones contra HAR-D en validación walk-forward anual (2020-2025), con entrenamiento solo sobre años anteriores:

| Horizonte | Mejora del error típico frente a HAR-D (rango entre años) |
|---|---|
| Próxima hora | 1,7 % a 2,4 % menor |
| Próximas 4 horas | 1,0 % a 1,8 % menor |
| Próximo día | 0,1 % a 4,8 % menor |

Cobertura del límite al 90 %: entre el 86 % y el 93 % según año y ventana. En los últimos 12 meses, sobre todos los mercados, el límite se cumplió el 94 % de las veces en una prueba más laxa (movimiento en una sola dirección frente al rango completo). No se publican resultados de benchmarks estándar de machine learning (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es un archivo ONNX de árboles que se ejecuta íntegramente en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. El cuello de botella es la preparación de features (agregación de barras), no la inferencia.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y dispositivos edge.
- Despliegue: ONNX Runtime (Python, C++, C#, Java, JavaScript), con integración directa en pipelines de datos; no requiere vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (ensamblado de árboles sobre features tabulares), se espera latencia de milisegundos en CPU, aunque el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Horizontes | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| market-range-forecaster (psyb0t) | LightGBM sobre ONNX, regresión cuantílica | 1 h, 4 h, 1 día | Barras OHLCV 15 m, 1 h, 1 día | WTFPL | Hugging Face |
| HAR-D (referencia del autor) | Modelo econométrico de volatilidad | Configurable | Retornos agregados | No disponible | No disponible como artefacto |
| GARCH(1,1) | Modelo econométrico clásico | Configurable | Serie de retornos | Implementaciones abiertas (p. ej. arch en Python) | Amplia |
| Modelos de volatilidad con LSTM/Transformer | Redes neuronales | Configurable | Series temporales | Variable | Repositorios de investigación |

La comparación cuantitativa publicada se limita a HAR-D; no se ofrecen datos frente a GARCH ni frente a aproximaciones con redes neuronales. No se dispone de información sobre otros modelos tabulares de previsión de rango directamente comparables.

## Limitaciones y advertencias

- No predice dirección: solo amplitud del movimiento; cualquier uso que asuma dirección es un error de interpretación.
- Margen de mejora pequeño frente a HAR-D (0,1 % a 4,8 %), lo que limita el beneficio en producción y exige validación propia antes de confiar en él.
- Sesgo metodológico declarado por el autor: la lista de diseños candidatos proviene de experimentos previos y una versión con errores fue evaluada sobre los últimos 12 meses, lo que puede inflar ligeramente las métricas reportadas.
- Dependencia del reloj del servidor: el modelo espera un desfase concreto (hora de Nueva York + 7), habitual en brókers MetaTrader; un desfase distinto degrada las predicciones sin aviso.
- Requiere datos alineados de tres temporalidades y solo barras cerradas; incluir la barra en formación introduce errores.
- Entrenado sobre oro, dos índices estadounidenses y tres pares de divisas; el comportamiento en otros instrumentos (cripto, materias primas distintas, acciones individuales) no está validado.
- El propio autor lo describe como "no es una estrategia y no es asesoramiento financiero"; no debe desplegarse como sistema de trading autónomo sin capa de validación y control de riesgo.
- Licencia WTFPL: permisiva al extremo, sin garantías; no hay soporte ni mantenimiento declarado, y el repositorio registra cero descargas y cero likes en el momento de la consulta.
- Riesgo de sobreajuste a regímenes de volatilidad concretos del período 2017-2025; cambios estructurales de mercado pueden invalidar la calibración del límite al 90 %.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psyb0t/market-range-forecaster
- Perfil del autor: https://huggingface.co/psyb0t
- Documentación de ONNX Runtime: https://onnxruntime.ai/
- LightGBM: https://lightgbm.readthedocs.io/
- Paquete MetaTrader 5 para Python: https://pypi.org/project/MetaTrader5/
- Referencia del modelo HAR (literatura de volatilidad): no disponible como enlace concreto en la información proporcionada.
