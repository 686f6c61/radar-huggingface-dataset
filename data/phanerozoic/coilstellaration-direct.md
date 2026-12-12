# phanerozoic/coilstellaration-direct

## Resumen

Coilstellaration-direct es una colección de cuatro redes neuronales en formato ONNX desarrolladas por el usuario phanerozoic para resolver el benchmark Coilstellaration, una tarea de diseño inverso en el ámbito de la fusión nuclear por confinamiento magnético. El problema consiste en, dada una frontera de plasma definida por coeficientes de Fourier y cuatro objetivos de ingeniería, predecir los coeficientes de Fourier y las corrientes de un conjunto de bobinas de un stellarator en una sola pasada forward, sin bucles de optimización iterativa. Esto lo diferencia de los enfoques tradicionales, que requieren optimización numérica iterativa y son computacionalmente costosos.

El modelo se distribuye como grafos ONNX de aproximadamente 0,1 GB en total y sigue el contrato de interfaz definido por el benchmark, con entradas `boundary_r_cos`, `boundary_z_sin`, `requirement_metrics`, `n_field_periods` y `n_coils_per_half_period`, y salidas `coil_x_n`, `coil_y_n`, `coil_z_n` y `currents`. Existen dos variantes de arquitectura (una red directa y otra con red correctora) y dos variantes de cobertura geométrica (formas fijas de 3 periodos y 5 bobinas, o cualquiera de las 17 formas del dataset).

Es relevante porque demuestra que un perceptrón multicapa residual puede aproximar la solución de un problema de diseño de bobinas de stellarator con suficiente calidad para ser útil como inicialización o como aproximación rápida, reduciendo el coste de un paso de optimización que tradicionalmente exige simulaciones magnetohidrodinámicas y evaluaciones de campo. No obstante, se trata de un modelo de nicho, sin benchmarks publicados en la información disponible y sin métricas de rendimiento verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa residual (red directa) y perceptrón multicapa residual con red correctora en cascada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de tamaño fijo: matriz [5, 9] y vector [4]) |
| Tipos de cuantizacion | no disponible (pesos en float32 en los grafos ONNX) |
| Idiomas soportados | no aplica (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (cuatro ficheros: `model.onnx`, `corrected.onnx`, `variable.onnx`, `corrected_variable.onnx`) |

## Arquitectura y entrenamiento

Cada fichero contiene una red de tipo perceptrón multicapa residual que mapea directamente los coeficientes de Fourier de la frontera del plasma (`boundary_r_cos` y `boundary_z_sin`, matrices float32 de [5, 9]) junto con los cuatro objetivos de ingeniería (`requirement_metrics`, vector float32 de [4]) y los parámetros geométricos (`n_field_periods` y `n_coils_per_half_period`, escalares int64) a los coeficientes de Fourier de las bobinas (`coil_x_n`, `coil_y_n`, `coil_z_n`, tensores float32 de [n_coils, 15] en orden de Fourier 7 con disposición `[sin(7) .. sin(1), const, cos(1) .. cos(7)]`) y a las corrientes en amperios (`currents`, vector float32 de [n_coils]). Las variantes `corrected.onnx` y `corrected_variable.onnx` añaden una segunda red correctora que lee el error de campo y los márgenes de holgura de la solución de la primera red (y, en la variante variable, también el gradiente de las penalizaciones de los requisitos) y devuelve una corrección sobre el conjunto de bobinas.

El entrenamiento se realizó sobre el split de entrenamiento del dataset proxima-fusion/coilstellaration, con los cuatro requisitos del benchmark calculados sobre las propias salidas del modelo mediante un modelo diferenciable de las métricas. Se aumentaron los datos mezclando fronteras de pares de fronteras de entrenamiento junto a las propias del split, y se reservó una vigésima parte de las fronteras de entrenamiento para selección de modelo. El split de evaluación del benchmark no se leyó durante el desarrollo. No se especifica el número de tokens ni el volumen exacto del dataset, ni si hubo RLHF o DPO (no aplica en un modelo numérico). La innovación destacable es la predicción directa en una sola pasada forward sin bucle iterativo, con una red correctora opcional que refina la solución.

## Capacidades

- Predicción directa de conjuntos de bobinas de stellarator a partir de una frontera de plasma y cuatro objetivos de ingeniería, en una sola pasada forward.
- Generación de coeficientes de Fourier de bobinas (orden 7) y corrientes en amperios para cada bobina.
- Soporte de formas fijas (3 periodos de campo, 5 bobinas por medio periodo) en `model.onnx` y `corrected.onnx`.
- Soporte de cualquiera de las 17 formas del dataset en `variable.onnx` y `corrected_variable.onnx`, incluyendo distintos números de periodos de campo y de bobinas por medio periodo.
- Refinamiento opcional mediante red correctora que lee error de campo, holguras y (en la variante variable) gradientes de penalizaciones.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades de texto, visión o audio; es un modelo puramente numérico.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Inicialización rápida de optimizadores de bobinas: usar `variable.onnx` para generar un conjunto de bobinas inicial en una sola pasada y pasarlo como punto de partida a un optimizador iterativo de campo magnético, reduciendo el número de iteraciones necesarias.
- Exploración de espacio de diseño en tiempo real: evaluar miles de combinaciones de frontera de plasma y objetivos de ingeniería con `model.onnx` para filtrar regiones prometedoras antes de lanzar simulaciones costosas.
- Prototipado de interfaces interactivas: integrar el grafo ONNX en una aplicación web o notebook que permita a un ingeniero variar los cuatro requisitos y ver una propuesta de bobinas al instante, gracias a la latencia de una sola pasada forward.
- Refinamiento de soluciones con la red correctora: usar `corrected_variable.onnx` cuando se disponga de un conjunto de bobinas preliminar y se quiera reducir el error de campo y mejorar holguras sin ejecutar un optimizador completo.
- Generación de datasets sintéticos: producir pares frontera-bobina para aumentar datos de entrenamiento de otros modelos o para validar pipelines de evaluación del benchmark Coilstellaration.
- Estudio de sensibilidad de requisitos: variar sistemáticamente `requirement_metrics` y observar cómo cambian los coeficientes y corrientes de las bobinas, útil para análisis de robustez de diseño.
- Despliegue en entornos con recursos limitados: al ser un grafo ONNX de unos 0,1 GB y sin dependencias de GPU especializadas, puede ejecutarse en CPU con onnxruntime en estaciones de trabajo de ingeniería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,1 GB, por lo que la huella en memoria es muy reducida (del orden de cientos de MB incluyendo el runtime de ONNX).
- GPU recomendadas: no se especifican; cualquier GPU con soporte de onnxruntime (por ejemplo, RTX 4090, A100, H100) puede ejecutar el grafo, aunque por el tamaño del modelo no es necesario hardware de gama alta.
- Cabe en GPU de consumo: sí, con toda probabilidad, en cualquier GPU consumer con al menos 1 GB de VRAM libre; también en CPU.
- Opciones de despliegue: onnxruntime (CPU o GPU), ONNX Runtime Web, integración en Python mediante `onnxruntime.InferenceSession`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; al ser una sola pasada forward de una MLP residual pequeña, se espera latencia de milisegundos en CPU y sub-milisegundo en GPU, pero no hay datos publicados.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros modelos de predicción directa de bobinas de stellarator comparables en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo de nicho: solo aplica al problema de diseño de bobinas de stellarator del benchmark Coilstellaration; no es un modelo de lenguaje ni tiene capacidades generales.
- Sin benchmarks publicados: no hay métricas verificables de calidad de las soluciones generadas (error de campo, holguras, cumplimiento de requisitos) en la información disponible.
- Cobertura geométrica limitada: `model.onnx` y `corrected.onnx` solo funcionan con 3 periodos de campo y 5 bobinas por medio periodo; el resto de formas requiere las variantes `variable`.
- Riesgo de soluciones no físicamente válidas: al ser una predicción directa sin bucle de optimización, las bobinas generadas pueden violar restricciones de ingeniería no capturadas por el modelo de métricas diferenciable usado en entrenamiento.
- Dependencia del modelo diferenciable de métricas: la calidad del entrenamiento está ligada a la fidelidad de ese modelo respecto a la simulación real.
- Sin datos de sesgo, alucinación o multilingüismo aplicables (no es un modelo lingüístico).
- Licencia MIT: permite uso comercial y modificación, pero se recomienda citar el origen y verificar la licencia del dataset proxima-fusion/coilstellaration, que puede tener términos propios.
- No se ha leído el split de evaluación del benchmark, por lo que no hay garantía de generalización fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phanerozoic/coilstellaration-direct
- Benchmark Coilstellaration (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/proxima-fusion/coilstellaration
