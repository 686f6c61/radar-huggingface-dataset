# qaz1029/FX-Trading

## Resumen

FX-Trading es un repositorio de Hugging Face publicado por el usuario qaz1029 que aloja checkpoints, artefactos de evaluación y registros de un pipeline de investigación de aprendizaje profundo orientado a trading de divisas (forex). No se trata de un modelo único, sino de una colección de pesos entrenados con PyTorch (CUDA) para tres flujos de trabajo: clasificación direccional del siguiente intervalo, predicción multi-horizonte de velas (retornos logarítmicos por vela) y una plataforma de investigación multi-timeframe basada en un transformer.

El componente más destacado es `MultiTimeframeTransformer`, un encoder transformer pre-LN de 3 capas con tokenizador de parches cross-timeframe, 7 MLPs expertos agrupados por dominio con gating softmax aprendido, cabezas cuantílicas por timeframe (P10/P50/P90), cabeza de dirección de ancla y una cabeza opcional de triple-barrera TP/SL. El repositorio ocupa aproximadamente 0,3 GB e incluye checkpoints para configuraciones de 5 segundos, 1 minuto y multi-par.

Es relevante ahora porque ejemplifica el creciente uso de arquitecturas transformer y MoE ligeras aplicadas a series temporales financieras de alta frecuencia, con evaluación held-out y artefactos reproducibles, aunque su alcance es estrictamente académico y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-LN (3 capas) con tokenizador de parches cross-timeframe, 7 MLPs expertos con gating softmax, cabezas cuantílicas y de dirección; también incluye variantes logit, MLP, LSTM y TCN para clasificación direccional |
| Parametros totales | no disponible |
| Parametros activos | no disponible (gating tipo MoE sobre 7 expertos, sin cifra publicada) |
| Longitud de contexto | no disponible (lookback de 60 y 64 velas en algunas variantes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo opera sobre datos numéricos de series temporales) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`best.pt` / `last.pt`) con `model_kwargs` embebidos |

## Arquitectura y entrenamiento

El modelo principal, `MultiTimeframeTransformer`, es un encoder transformer de 3 capas con normalización pre-LN. Procesa múltiples marcos temporales (5s, 10s, 30s, 1m, 5m, 10m, 15m, 30m, 1h, 4h, 1d) mediante un tokenizador de parches cross-timeframe. Sobre la representación resultante aplica 7 MLPs expertos agrupados por dominio con gating softmax aprendido, y produce salidas a través de cabezas cuantílicas (P10/P50/P90) por timeframe, una cabeza de dirección de ancla y una cabeza opcional de triple-barrera TP/SL para operaciones.

El repositorio también incluye variantes más sencillas para clasificación direccional (`logit`, `mlp`, `lstm`, `tcn`, `transformer`) y para predicción multi-horizonte de las próximas 100 velas como trayectoria de retornos logarítmicos por vela. No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El entrenamiento es GPU-only con PyTorch y CUDA.

## Capacidades

- Clasificación direccional del siguiente intervalo de precio (variantes logit, MLP, LSTM, TCN y transformer).
- Predicción multi-horizonte de las próximas 100 velas como trayectoria de retornos logarítmicos por vela.
- Predicción cuantílica (P10/P50/P90) por timeframe para estimar incertidumbre.
- Modelado multi-timeframe simultáneo (de 5 segundos a 1 día).
- Cabeza opcional de triple-barrera TP/SL para simulación de operaciones.
- Gating tipo MoE con 7 expertos agrupados por dominio.
- No se documentan capacidades de generación de texto, visión, audio, tool calling ni agentes.

## Casos de uso

- Investigación académica en predicción de series temporales financieras: el modelo permite reproducir experimentos de clasificación direccional y forecasting multi-horizonte con checkpoints y artefactos de evaluación incluidos.
- Backtesting de estrategias de trading algorítmico: la cabeza de triple-barrera TP/SL y las curvas de equity en `artifacts/` permiten evaluar el rendimiento simulado de una estrategia sobre datos held-out.
- Estimación de incertidumbre en predicciones de precio: las cabezas cuantílicas P10/P50/P90 ofrecen intervalos de confianza por timeframe, útiles para dimensionar riesgo en modelos de decisión.
- Análisis multi-timeframe en mesas de estudio: el tokenizador cross-timeframe permite combinar señales de 5 segundos a 1 día en una sola representación, útil para investigación de confluencias entre marcos.
- Benchmarking de arquitecturas para series temporales: las variantes logit, MLP, LSTM, TCN y transformer permiten comparar familias de modelos bajo el mismo pipeline y métricas.
- Prototipado de sistemas de alertas: la clasificación direccional del siguiente intervalo puede integrarse en un sistema de señales para estudio, siempre con validación adicional antes de cualquier uso real.
- Docencia y formación en ML aplicado a finanzas: el repositorio sirve como ejemplo reproducible de pipeline completo (entrenamiento, evaluación, artefactos) para cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye tablas resumen (`summary.csv`, `summary.md`, `forecast_summary.csv`, `forecast_summary.md`) y artefactos de evaluación, pero sus valores concretos no están presentes en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB, por lo que los checkpoints individuales son ligeros y previsiblemente caben en GPU consumer, aunque no se publica la cifra exacta.
- GPU recomendadas: no disponible; el pipeline requiere CUDA según la model card.
- Compatibilidad con GPU consumer: probable por el tamaño del repositorio (0,3 GB), pero no confirmada en la información disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante los scripts del repositorio GitHub (`step3_test.py`) con PyTorch y CUDA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (transformer multi-timeframe para forex) con datos verificables de parámetros, contexto o rendimiento. La búsqueda web solo devuelve una referencia genérica a un trabajo de reinforcement learning para FX trading (Dai, Wang et al.), sin datos comparativos utilizables.

## Limitaciones y advertencias

- Licencia no disponible: no se especifican términos de uso, lo que impide confirmar si el uso comercial está permitido.
- El propio autor declara que el repositorio es solo para investigación académica y que nada constituye asesoramiento financiero o de trading.
- Riesgo de sobreajuste y de rendimiento degradado fuera de las condiciones de mercado del conjunto de entrenamiento; no se documentan validaciones externas.
- No se publican métricas de rendimiento ni benchmarks, lo que impide evaluar su calidad de forma independiente.
- El modelo opera sobre datos numéricos; la etiqueta de idioma "en" es administrativa y no implica capacidades lingüísticas.
- No se documentan sesgos, límites de contexto explícitos ni restricciones de uso en producción.
- Cualquier uso en trading real conlleva riesgo financiero significativo y requiere validación independiente; el repositorio no está diseñado ni verificado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/qaz1029/FX-Trading
- GitHub (codebase): https://github.com/Sharar12/FX-Trading
- README del GitHub: https://github.com/Sharar12/FX-Trading#readme
- Referencia web: Reinforcement Learning for FX trading (Yuqin Dai, Chris Wang, Iris et al.) — enlace no verificable en la información proporcionada.
