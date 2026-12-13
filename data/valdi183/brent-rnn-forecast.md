# Valdi183/brent-rnn-forecast

## Resumen

`brent-rnn-forecast` es un modelo de predicción de series temporales desarrollado por Valdi183 (proyecto académico de la asignatura de Aprendizaje automático, UAX) que estima el precio del petróleo Brent a tres horizontes temporales: corto plazo (5 días hábiles), medio plazo (63 días) y largo plazo (252 días). El modelo se compone de un ensemble de 5 redes neuronales recurrentes simples (RNN) de 64 neuronas por capa y 2 capas, entrenadas con pérdida Huber durante 2 épocas.

La entrada es una ventana de 60 días con 16 variables exógenas procedentes de FRED y Yahoo Finance, y la salida es la predicción puntual del precio junto con intervalos de confianza del 80 % calculados por cuantiles empíricos. El modelo fue seleccionado frente a alternativas LSTM y GRU mediante validación cruzada walk-forward, y se ha reentrenado con datos hasta el 11 de noviembre de 2026.

Es relevante por su enfoque práctico y reproducible: publica pesos, preprocesador y metadatos, y reporta métricas honestas frente a un baseline ingenuo (persistencia del último valor), con mejoras moderadas del 1,2 % al 7,3 % según horizonte. No obstante, el repositorio es de tamaño 0,0 GB y no incluye la model card completa en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN simple (64 neuronas × 2 capas), ensemble de 5 miembros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrada de 60 días hábiles (16 variables) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (documentación); el modelo opera sobre series numéricas |
| Licencia | no disponible |
| Formato de pesos | PyTorch `state_dict` (`production_model.pt`), preprocesador en pickle, metadatos en JSON |

## Arquitectura y entrenamiento

El modelo es un ensemble de 5 redes recurrentes simples (no LSTM ni GRU), cada una con 64 unidades ocultas y 2 capas, entrenadas con pérdida Huber durante 2 épocas. La selección de arquitectura se realizó mediante validación cruzada walk-forward comparando con LSTM y GRU, resultando ganadora la RNN simple. La entrada es una ventana deslizante de 60 días hábiles con 16 variables exógenas (series de FRED y Yahoo Finance) y la salida son predicciones a 5, 63 y 252 días hábiles.

El entrenamiento se realizó con datos hasta el 11 de noviembre de 2026 (reentrenamiento del 18 de noviembre de 2026 a las 12:24). Los intervalos de confianza del 80 % se obtienen por cuantiles empíricos de los residuos, no por métodos paramétricos. No se dispone de información sobre el número total de tokens ni sobre la composición exacta del dataset más allá de las fuentes mencionadas.

## Capacidades

- Predicción de series temporales financieras: precio del Brent a 5, 63 y 252 días hábiles.
- Generación de intervalos de predicción del 80 % mediante cuantiles empíricos.
- Procesamiento de ventanas multivariantes de 60 días con 16 variables exógenas.
- Ensemble de 5 miembros para reducir varianza en la predicción.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto libre.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Apoyo a la decisión en tesorería corporativa: estimar el coste de compra de crudo a 5 y 63 días para planificar coberturas o compras anticipadas, usando los intervalos del 80 % como rango de escenarios.
- Análisis de riesgo en carteras de commodities: incorporar la predicción a 252 días como señal complementaria en modelos de exposición al petróleo, con la cautela de que la mejora frente al baseline es del 5,4 %.
- Generación de escenarios para presupuestos anuales: usar el horizonte de 252 días para construir bandas de precios en planificaciones financieras de empresas intensivas en energía.
- Investigación académica y docencia: el repositorio incluye pesos, preprocesador y metadatos, lo que permite reproducir el pipeline y comparar con LSTM/GRU en un caso real.
- Benchmarking de modelos de forecasting: servir como baseline reproducible con métricas MAE/RMSE y comparación explícita frente a persistencia ingenua.
- Integración en dashboards de seguimiento: consumir las predicciones y los intervalos en una web o panel interno (el autor menciona una web en GitHub) para monitorizar desviaciones del precio real frente al previsto.
- Validación de pipelines de datos FRED/Yahoo: el preprocesador ajustado solo con datos de entrenamiento sirve como ejemplo de buenas prácticas para evitar leakage temporal.

## Benchmarks y rendimiento

Evaluación en test (entrenado hasta 2022, evaluado 2023 → 2026):

| Horizonte | MAE ($) | RMSE ($) | RMSE ingenuo ($) | Mejora vs ingenuo |
|---|---:|---:|---:|---:|
| Corto (5 d) | 3,63 | 5,38 | 5,44 | +1,2 % |
| Medio (63 d) | 10,71 | 16,65 | 17,96 | +7,3 % |
| Largo (252 d) | 14,70 | 20,58 | 21,74 | +5,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una RNN de 64×2 capas con ventana de 60×16 cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la mayoría de configuraciones).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU sin problema. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 2 GB de VRAM; incluso en CPU.
- Opciones de despliegue: PyTorch nativo (carga de `state_dict`), exportación a TorchScript u ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño del modelo, la inferencia debería ser del orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brent-rnn-forecast | RNN 64×2, ensemble de 5 | 60 días × 16 variables | MAE 3,63–14,70 $ según horizonte | no disponible | Hugging Face |
| LSTM (referencia del autor) | LSTM | no disponible | peor que RNN en walk-forward según el autor | no disponible | no disponible |
| GRU (referencia del autor) | GRU | no disponible | peor que RNN en walk-forward según el autor | no disponible | no disponible |
| Baseline ingenuo (persistencia) | — | — | RMSE 5,44–21,74 $ | — | — |

No se dispone de datos numéricos de los modelos LSTM y GRU comparados, solo la afirmación cualitativa de que la RNN simple fue seleccionada por validación cruzada walk-forward.

## Limitaciones y advertencias

- Mejora modesta frente al baseline ingenuo: solo +1,2 % en el horizonte corto, lo que cuestiona la utilidad práctica de la predicción a 5 días.
- Entrenamiento con solo 2 épocas: puede indicar infraentrenamiento o una elección deliberada para evitar sobreajuste; no se detalla en la información disponible.
- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor.
- Modelo académico sin validación externa ni publicación revisada por pares.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de extrapolación incorrecta ante regímenes de mercado no vistos en entrenamiento (shocks geopolíticos, crisis).
- Los intervalos del 80 % son empíricos y pueden subestimar la incertidumbre en condiciones extremas.
- Dependencia de las fuentes FRED y Yahoo Finance: cambios en la disponibilidad o definición de las 16 variables pueden degradar el rendimiento.
- El autor declara explícitamente que es una herramienta de apoyo a la decisión y no una recomendación de inversión.
- El repositorio tiene tamaño 0,0 GB según la información de Hugging Face, lo que puede indicar que los ficheros no están efectivamente subidos o que la metadata no se ha actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/Valdi183/brent-rnn-forecast
- GitHub del proyecto (web y pipeline): mencionado en la model card, URL no disponible en la información proporcionada
- FRED (fuente de datos): no disponible en la información proporcionada
- Yahoo Finance (fuente de datos): no disponible en la información proporcionada
