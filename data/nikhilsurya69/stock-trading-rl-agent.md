# Nikhilsurya69/stock-trading-rl-agent

## Resumen

Stock Trading RL Agent es un agente de aprendizaje por refuerzo desarrollado por el usuario Nikhilsurya69 para la toma de decisiones de trading algorítmico sobre acciones del sector FAANG. El modelo emplea el algoritmo Proximal Policy Optimization (PPO) implementado sobre la librería Stable-Baselines3, con una política basada en perceptrón multicapa (MLP) que procesa indicadores técnicos y el estado de la cartera. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un agente de control entrenado para emitir señales de compra, venta o mantenimiento con dimensionamiento de posición continuo.

El agente se entrenó durante 500.000 pasos sobre datos históricos de cinco años (intervalo diario) de AAPL, MSFT, GOOGL, AMZN y TSLA, usando una ventana de observación de 60 días e indicadores técnicos como SMA, EMA, RSI, MACD y bandas de Bollinger. El espacio de acciones es híbrido: una acción discreta de tres valores (Hold, Buy, Sell) combinada con un tamaño de posición continuo en el rango [0,1].

Su relevancia es limitada en el ecosistema actual: el repositorio tiene 0 descargas y 0 likes, el tamaño del repo es de 0.0 GB y la model card presenta resultados internos no verificados con incoherencias notables (por ejemplo, un drawdown superior al 100%). Debe interpretarse como un proyecto experimental o de demostración, no como un sistema listo para producción financiera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PPO (Proximal Policy Optimization) con política MLP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 60 días (lookback_window) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (se carga con `PPO.load("best_model.zip")`, formato nativo de Stable-Baselines3) |

## Arquitectura y entrenamiento

El agente sigue el algoritmo PPO, un método de policy gradient con clipping de la ratio de probabilidad que estabiliza el entrenamiento. La red de política es un perceptrón multicapa que mapea observaciones (indicadores técnicos de cada acción más el estado de la cartera) a un espacio de acciones híbrido: una salida discreta de tres clases (Hold, Buy, Sell) y una salida continua de dimensionamiento de posición en [0,1]. La configuración de entrenamiento reportada incluye 500.000 timesteps, batch size de 64, learning rate de 0.0003, 10 épocas por actualización, gamma de 0.99, evaluación cada 1.000 pasos con 5 episodios y semilla fija de 42.

El entorno de entrenamiento parte de un balance inicial de 10.000 unidades monetarias, coste de transacción del 0,1% y tamaño máximo de posición de 1.0, con recompensa basada en retorno y ajuste por riesgo. Los datos provienen de Yahoo Finance (5 años, intervalo diario) para los cinco tickers mencionados. Las observaciones incluyen indicadores de tendencia (SMA 20/50, EMA 12/26), momentum (RSI, MACD, señal MACD, histograma MACD), volatilidad (bandas de Bollinger superior, inferior y %B), precios OHLCV y variables de cartera (balance, posición, patrimonio neto, retornos). No se documenta ningún proceso de RLHF, DPO ni innovación técnica adicional más allá del uso estándar de PPO.

## Capacidades

- Emisión de decisiones de trading discretas: Hold, Buy o Sell.
- Dimensionamiento continuo de posición como fracción del capital disponible en el rango [0,1].
- Procesamiento de indicadores técnicos de tendencia, momentum y volatilidad sobre una ventana de 60 días.
- Integración del estado de la cartera (balance, posición, patrimonio neto y retornos) en la observación.
- Gestión de costes de transacción del 0,1% y ajuste por riesgo en la función de recompensa.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Backtesting de estrategias de trading: el agente puede cargarse con `PPO.load` y evaluarse sobre series históricas de las cinco acciones FAANG para comparar su política frente a estrategias de referencia como buy-and-hold.
- Prototipado de investigación en finanzas cuantitativas: sirve como punto de partida reproducible (semilla 42, hiperparámetros documentados) para experimentar con variaciones de PPO, recompensas o espacios de acciones.
- Docencia y demostración de RL aplicado a finanzas: el repositorio incluye clases de preparación de datos y entorno, lo que facilita explicar el ciclo completo observación-acción-recompensa en un caso realista.
- Generación de señales de trading en simulación: el agente produce señales Hold/Buy/Sell con tamaño de posición que pueden registrarse y analizarse offline antes de cualquier consideración de uso real.
- Investigación sobre dimensionamiento de posición: el espacio de acción híbrido permite estudiar cómo el agente asigna fracciones de capital según la volatilidad observada.
- Comparación de políticas entre activos: la model card reporta métricas por ticker, lo que permite analizar el comportamiento del agente en activos de distinta volatilidad (por ejemplo, TSLA frente a MSFT).
- Integración en pipelines de experimentación con TensorBoard: el entrenamiento registra métricas que pueden monitorizarse para iterar sobre el diseño del entorno.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Accion | Retorno total | Sharpe ratio | Max drawdown | Win rate |
|---|---|---|---|---|
| MSFT | 7.243,44% | 0,56 | 164,60% | 52,11% |
| AMZN | 162,87% | 0,74 | 187,11% | 6,72% |
| TSLA | 109,91% | -0,22 | 145,29% | 44,76% |
| AAPL | -74,02% | 0,65 | 157,07% | 7,01% |
| GOOGL | 0,00% | 0,00 | 0,00% | 0,00% |

Métricas destacadas por el autor: mejor retorno total en AMZN (162,87%), mejor Sharpe en AMZN (0,74), mejor max drawdown en TSLA (145,29%) y mejor win rate en MSFT (52,11%). No se han publicado resultados de benchmarks verificados ni comparaciones con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política MLP de tamaño reducido, la inferencia es viable en CPU sin requisitos significativos de memoria.
- GPU recomendadas: no se requieren; cualquier CPU moderna es suficiente para cargar y ejecutar `PPO.load` con `model.predict`.
- Cabe en consumer GPU: sí, aunque no es necesario; el cuello de botella es la descarga de datos de Yahoo Finance, no el cómputo.
- Opciones de despliegue: Stable-Baselines3 en Python (carga mediante `PPO.load("best_model.zip")`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Algoritmo | Espacio de acciones | Datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stock Trading RL Agent (Nikhilsurya69) | PPO + MLP | Híbrido (3 discretas + continuo) | FAANG, 5 años diario | MIT | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Resultados no verificados: todas las métricas de la model card están marcadas como `verified: false` y presentan incoherencias graves (un max drawdown del 145% o 187% es matemáticamente imposible en una cartera long-only sin apalancamiento).
- Sobreajuste probable: el retorno del 7.243% en MSFT junto con un Sharpe de 0,56 y un drawdown del 164,60% sugiere memorización del periodo de entrenamiento más que una política generalizable.
- Sesgo de supervivencia y de selección: el entrenamiento usa únicamente cinco acciones FAANG de gran capitalización en un periodo histórico concreto, sin validación fuera de muestra documentada.
- Sin validación walk-forward: no se describe separación train/test ni validación temporal, lo que impide evaluar la robustez de la política.
- Riesgo financiero real: el modelo no debe usarse para operar con capital real; no hay evidencia de generalización a regímenes de mercado distintos del periodo de entrenamiento.
- Idiomas y contexto: no aplica soporte multilingüe ni de contexto largo; la ventana de 60 días es fija.
- Licencia MIT: permite uso comercial y modificación, pero la ausencia de garantías es total; el autor no ofrece ninguna responsabilidad sobre pérdidas financieras.
- Repositorio sin mantenimiento aparente: 0 descargas, 0 likes, tamaño de repo de 0.0 GB y sin actualizaciones desde su creación, lo que sugiere que los artefactos pueden no estar disponibles o completos.
- Ausencia de documentación sobre el formato exacto de los pesos y del scaler, lo que complica la reproducibilidad fuera del código del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nikhilsurya69/stock-trading-rl-agent
- Paper de PPO (referencia citada en los tags): https://arxiv.org/abs/1707.06347
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Documentación de Stable-Baselines3: https://stable-baselines3.readthedocs.io/
- Yahoo Finance (fuente de datos): https://finance.yahoo.com/
- TensorBoard: https://www.tensorflow.org/tensorboard
