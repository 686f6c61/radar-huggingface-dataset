# Sec365/sec365-snn-forecast

## Resumen

Sec365 SNN-Forecast es una red neuronal de pulsos (spiking neural network, SNN) convolucional de 413.450 parámetros desarrollada por Sec365 que predice la trayectoria futura de un objeto a partir exclusivamente de eventos de una cámara neuromórfica (DVS). El modelo recibe 8 fotogramas de eventos de 2×64×64 (que representan 32 fotogramas de histórico) y regresa la posición del objeto en los horizontes +4, +8, +12, +16 y +20 fotogramas. Está implementado desde cero en PyTorch puro, sin dependencias de frameworks neuromórficos externos.

La relevancia del modelo es doble. Por un lado, demuestra que una SNN pequeña puede aprender dinámica física (gravedad, rebote y reflexión) a partir de eventos ON/OFF simulados, superando ampliamente a la extrapolación lineal a partir del horizonte +8. Por otro, explora el paradigma de las cámaras de eventos para predicción de trayectorias con bajo coste computacional, un área de interés creciente en robótica, vehículos autónomos y visión neuromórfica.

El repositorio incluye además un segundo modelo experimental (`SeqForecastSNN`, 10.762 parámetros) orientado a tráfico real, que aplica una corrección sobre la extrapolación lineal a partir de secuencias de centroides extraídos por un tracker. Los resultados en vídeo real son modestos y solo superan a la línea base en el horizonte más largo. La licencia es Apache-2.0 y el modelo se distribuye únicamente como checkpoints PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SNN convolucional con neuronas LIF (Leaky Integrate-and-Fire), 3 convoluciones + capa densa de 128 |
| Parametros totales | 413.450 (modelo sintético); 10.762 (modelo de vídeo real) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 fotogramas de histórico agrupados en 8 fotogramas de eventos (16 pasos de tiempo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt, en (etiquetas de la model card; la tarea es numérica, no lingüística) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt): `checkpoints/forecast_snn.pt` y `checkpoints/forecast_real.pt` |

## Arquitectura y entrenamiento

La arquitectura del modelo principal es una SNN convolucional que procesa eventos DVS en dos canales (ON/OFF) sobre una rejilla de 64×64. Cada fotograma de eventos se introduce en dos pasos de tiempo, totalizando 16 pasos temporales. La red aplica tres convoluciones con neuronas LIF seguidas de una capa densa de 128 unidades también con LIF; la salida acumula potencial de membrana para producir las cinco posiciones futuras (x, y). La dinámica del movimiento se conserva en el potencial de membrana entre pasos, sin recurrencia explícita ni ventanas de contexto largas.

El entrenamiento es 100% sintético: un simulador balístico genera trayectorias con gravedad, rebote y reflexión, que se convierten en eventos ON/OFF mediante un simulador de cámara DVS. No se reporta el número de tokens ni de trayectorias de entrenamiento, ni el uso de RLHF/DPO (no aplica a esta tarea). El script de entrenamiento mide el test con semillas 0–399 que también están en entrenamiento; la model card reporta que con semillas nuevas (100000+) el error es prácticamente idéntico (7,65 px frente a 7,67 px). El modelo secundario `SeqForecastSNN` se entrena con aproximadamente 340 trayectorias extraídas de vídeo real mediante un tracker, y predice una corrección sobre la extrapolación lineal a partir de los últimos 16 centroides (desplazamientos normalizados por velocidad más posición absoluta).

## Capacidades

- Predicción de trayectoria a partir de eventos DVS: regresa la posición (x, y) del objeto en cinco horizontes (+4, +8, +12, +16, +20 fotogramas).
- Aprendizaje implícito de dinámica física: gravedad, rebote y reflexión en escenarios balísticos sintéticos.
- Procesamiento de eventos neuromórficos: entrada en dos canales ON/OFF sobre rejilla de 64×64.
- Modelo secundario de corrección sobre extrapolación lineal para secuencias de centroides en vídeo real.
- Inferencia de bajo coste: 413K parámetros, sin RNN ni ventanas de contexto largas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de generación de texto (la tarea es numérica).
- No incluye visión convencional, audio ni modo thinking.

## Casos de uso

- Predicción de trayectorias balísticas en entornos simulados: el modelo estima la posición futura de un objeto con física simple (gravedad y rebote) a partir de eventos DVS, útil para validar algoritmos de seguimiento neuromórfico antes de desplegarlos en hardware real.
- Investigación en visión neuromórfica: sirve como referencia reproducible (código y checkpoints incluidos) para comparar SNN frente a extrapolación lineal en tareas de forecasting con cámaras de eventos.
- Prototipado de seguimiento de objetos con cámaras DVS: dado que solo consume eventos ON/OFF, encaja en pipelines de bajo consumo energético orientados a sensores neuromórficos.
- Análisis de tráfico con cámara fija (experimental): el modelo `SeqForecastSNN` puede aplicarse sobre trayectorias extraídas por un tracker para corregir predicciones a largo plazo (+20 fotogramas), aunque empeora los horizontes cortos.
- Docencia y divulgación: el repositorio incluye simulador balístico, simulador DVS, scripts de entrenamiento y demo que genera un vídeo comparativo, lo que facilita explicar SNN y event cameras de forma práctica.
- Benchmark de referencia para nuevas arquitecturas: al estar implementado en PyTorch puro y con licencia Apache-2.0, puede servir como baseline en publicaciones sobre predicción de trayectorias con SNN.
- Generación de datos sintéticos de eventos: el simulador `src/sim.py` y `src/events.py` puede reutilizarse para crear datasets de entrenamiento en otros proyectos de visión neuromórfica.

## Benchmarks y rendimiento

Datos sintéticos: 1.000 trayectorias nuevas (semillas no vistas en entrenamiento), error en píxeles sobre rejilla de 64×64.

| Horizonte | SNN (solo eventos) | Extrapolación lineal* | Parado en última posición* |
|---|---|---|---|
| +4 fotogramas | 6,5 | 6,2 | 8,4 |
| +8 | 7,7 | 13,8 | 13,5 |
| +12 | 7,7 | 21,8 | 17,5 |
| +16 | 8,0 | 29,6 | 20,5 |
| +20 | 8,4 | 37,0 | 22,8 |
| Media | 7,7 | 21,7 | 16,5 |

\* Las dos referencias reciben la posición real del objeto, información que la SNN no tiene.

Vídeo real (experimental): vídeo `c02` (también presente en entrenamiento), error en píxeles sobre fotograma de 320×240.

| Horizonte | Solo extrapolación lineal | Lineal + corrección SNN |
|---|---|---|
| +4 | 10,3 | 12,6 |
| +8 | 17,8 | 21,6 |
| +12 | 25,7 | 32,7 |
| +16 | 34,1 | 41,2 |
| +20 | 80,2 | 44,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que la tarea no es lingüística.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo sintético (413K parámetros) y muy por debajo de 100 MB para el modelo de vídeo real (10.762 parámetros).
- GPU recomendadas: cualquier GPU con soporte CUDA; el modelo cabe holgadamente en tarjetas de gama baja (GTX 1650, RTX 3050) e incluso en CPU para inferencia puntual.
- Cabe en cualquier GPU de consumo actual; también es viable en Raspberry Pi o hardware embebido para el modelo de 10.762 parámetros, aunque no se reportan mediciones en dichas plataformas.
- Opciones de despliegue: PyTorch nativo (scripts `src/demo.py` y `src/demo_real.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a esta tarea).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 SNN-Forecast | 413.450 (sintético); 10.762 (real) | 8 fotogramas de eventos 2×64×64 (32 de histórico) | 7,7 px de error medio en sintético; mejora solo en +20 en vídeo real | Apache-2.0 | Hugging Face |
| Extrapolación lineal (baseline) | 0 | Posiciones reales | 21,7 px de error medio en sintético | no aplica | Implementación trivial |
| Modelo parado en última posición (baseline) | 0 | Posición real | 16,5 px de error medio en sintético | no aplica | Implementación trivial |

No se dispone de información sobre otros modelos SNN comparables de predicción de trayectorias con eventos DVS en la documentación proporcionada; la comparativa se limita a las líneas base incluidas por el autor.

## Limitaciones y advertencias

- El resultado principal es sintético: un único objeto, fondo limpio, física simple y rejilla de 64×64; no se ha validado en escenarios reales complejos.
- En vídeo real, la SNN solo supera a la extrapolación lineal en el horizonte +20 fotogramas y empeora en +4, +8, +12 y +16.
- El entrenamiento en vídeo real usa pocas trayectorias (aproximadamente 340) y el test emplea un vídeo que también formó parte del entrenamiento, por lo que las métricas reales están sesgadas al alza.
- La cámara DVS es simulada a partir de vídeo convencional; no se emplean eventos de hardware neuromórfico real.
- Los vídeos de tráfico originales no se redistribuyen; el usuario debe aportar vídeos de cámara fija con derechos de uso.
- No se reportan análisis de sesgos, riesgo de alucinación ni evaluaciones de robustez fuera de la distribución sintética.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no está validado para producción en robótica, automoción ni seguridad crítica.
- El modelo no es lingüístico: las etiquetas de idioma (pt, en) de la model card no implican capacidades de generación de texto.
- No se proporcionan datos sobre cuantización, por lo que el despliegue en hardware embebido requeriría trabajo adicional de conversión.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-snn-forecast
- Repositorio de código: incluido en el propio repositorio de Hugging Face (carpetas `src/`, `checkpoints/`, `eval_real.py`)
- Demo: `demo/forecast.gif` dentro del repositorio
- Paper: no disponible
- Blog: no disponible
- Otros enlaces: no disponibles en la información proporcionada
