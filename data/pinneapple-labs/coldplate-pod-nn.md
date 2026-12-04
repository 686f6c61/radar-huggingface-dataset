# PINNeAPPle-Labs/coldplate-pod-nn

## Resumen

`coldplate_pod_nn` es un modelo subrogado (surrogate model) de física desarrollado por PINNeAPPle-Labs como parte del zoo de modelos PINNeAPPle. Resuelve un problema concreto de ingeniería térmica: predecir el campo de temperatura en el plano medio de una placa fría (cold plate) de doble chip a partir de seis condiciones de operación (dos flujos de calor de chip, dos caudales másicos de entrada y dos temperaturas totales de entrada). La salida es un campo de temperatura sobre 11.110 nodos, más una estimación de incertidumbre derivada de la dispersión entre tres semillas.

Técnicamente es un modelo híbrido de orden reducido: descomposición ortogonal propia (POD) con 4 modos espaciales combinada con un perceptrón multicapa de 6-64-64-32-4 neuronas (activación ReLU, dropout 0,1). Con solo 20.460 parámetros totales, sustituye una simulación CFD completa por una inferencia de aproximadamente 10 milisegundos, lo que lo hace adecuado para exploración de diseño y optimización en bucles donde el coste de la CFD sería prohibitivo.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos subrogados de tamaño mínimo, entrenables en segundos (7,3 s según la model card) y desplegables en CPU, que se integran en flujos de ingeniería asistida. No es un modelo de lenguaje ni un modelo generativo general: es una herramienta de regresión tabular específica de dominio, con validación contra un archivo CFD publicado (Curl & Hu, 2026) y un estado de confianza marcado como REVIEW por el propio zoo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | POD(4 modos) + MLP 6-64-64-32-4 con ReLU y dropout 0,1 |
| Parametros totales | 20.460 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, 6 entradas escalares) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; artefacto adicional en formato NPZ (`pinneapple-coldplate-pod-nn.npz`) |
| Pipeline | tabular-regression |
| Salida | Campo de temperatura sobre 11.110 nodos (`temperature_k`) + desviación entre semillas (`temperature_std_k`) |
| Semillas | 42, 43, 44 (ensemble de 3) |
| Librería | `pinneapple` (instalación vía git) |
| Inferencia alojada | no disponible (`inference: false` en el Hub) |
| Coste de entrenamiento | 7,30 s (según model card) |
| Coste de inferencia | 0,00994 s por consulta (según model card) |

## Arquitectura y entrenamiento

El modelo combina una base reducida de 4 modos POD (descomposición ortogonal propia) que captura la estructura espacial dominante del campo de temperatura en el plano medio, con una red MLP de 6 entradas, dos capas ocultas de 64 neuronas, una de 32 y 4 salidas (los coeficientes de los modos POD). Las entradas son las seis condiciones de operación del caso de doble chip: `chip1_thermal_heat_flux`, `chip2_thermal_heat_flux`, `inlet1_momentum_mass_flow_rate`, `inlet1_thermal_total_temperature`, `inlet2_momentum_mass_flow_rate` e `inlet2_thermal_total_temperature`. La predicción final se reconstruye proyectando los coeficientes sobre los modos POD, y se devuelve también la desviación típica entre las tres semillas como proxy de incertidumbre.

El entrenamiento se realizó sobre el conjunto de datos CFD publicado por Curl & Hu (doi:10.1016/j.aitf.2026.100040), restringido a los casos 1-100 del dataset (el rango de validez declarado). No se especifica en la información disponible el número de tokens (no aplica), la composición exacta del dataset ni si hubo ajuste fino con RLHF/DPO (no procede en un modelo de regresión física). La innovación técnica destacable es la separación entre el operador espacial (POD, lineal y fijo) y el mapeo entrada-coeficientes (MLP, entrenable), que reduce drásticamente el número de parámetros (20.460) y permite entrenar en 7,3 segundos. El paquete `pinneapple` añade comprobaciones de rango de validez y verificaciones físicas en cada consulta, y gestiona la normalización/desnormalización de entradas y salidas.

## Capacidades

- Predicción de campos de temperatura en el plano medio de una placa fría de doble chip a partir de seis condiciones de operación.
- Regresión tabular de alta dimensionalidad de salida (11.110 nodos por consulta).
- Estimación de incertidumbre mediante la dispersión entre tres semillas entrenadas de forma independiente (`temperature_std_k`).
- Comprobación automática de rango de validez: `model.in_range(inputs)` advierte si la consulta cae fuera de las condiciones soportadas (casos 1-100 del dataset de referencia).
- Verificaciones físicas integradas en el flujo de inferencia (el zoo las ejecuta junto con la predicción).
- Inferencia en CPU con latencia de ~10 ms por consulta; no requiere GPU.
- Integración con el zoo PINNeAPPle mediante `pp.zoo.load`, `pp.zoo.validate` y `pp.zoo.evaluate`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un modelo numérico de dominio específico.

## Casos de uso

- **Exploración de diseño térmico de placas frías**: evaluar miles de combinaciones de flujos de calor, caudales y temperaturas de entrada en segundos para identificar configuraciones viables antes de lanzar CFD de alta fidelidad. La latencia de ~10 ms por consulta permite barridos paramétricos densos que serían inviables con simulación directa.
- **Optimización en bucle (design optimization)**: integrar el modelo como función objetivo o restricción en algoritmos de optimización (gradiente, bayesiana, genética) para minimizar la temperatura máxima en el plano medio sujeto a límites de caudal y temperatura de entrada. La salida `temperature_std_k` permite penalizar soluciones con alta incertidumbre.
- **Gemelo digital y monitorización en operación**: usar el modelo como estimador en tiempo real del campo térmico a partir de las condiciones medidas en los puertos de entrada, sustituyendo la instrumentación distribuida por inferencia. Adecuado por su coste computacional mínimo y su capacidad de ejecutarse en CPU.
- **Validación cruzada rápida de simulaciones CFD**: comparar los resultados de una nueva simulación CFD contra la predicción del subrogado para detectar anomalías (errores de malla, condiciones de contorno mal impuestas) antes de invertir tiempo en el post-proceso completo.
- **Generación de datasets sintéticos aumentados**: producir campos de temperatura plausibles en el rango de validez para preentrenar o aumentar otros modelos subrogados de mayor capacidad, con la incertidumbre entre semillas como filtro de calidad.
- **Docencia y prototipado de metodologías POD+MLP**: el modelo sirve como ejemplo reproducible y de bajo coste (7,3 s de entrenamiento) para enseñar o validar pipelines de reducción de orden en ingeniería térmica, con métricas publicadas y referencia CFD verificable.
- **Análisis de sensibilidad**: calcular la influencia de cada una de las seis entradas sobre la temperatura en nodos concretos del plano medio mediante barridos locales, gracias al bajo coste por evaluación.

## Benchmarks y rendimiento

Los datos proceden de la model card y corresponden a la referencia publicada por Curl & Hu (2026) sobre 400 campos de test reservados. La model card advierte que el zoo no recalculó estas métricas (archivo de referencia no incluido en el repositorio).

| Metrica | Valor |
|---|---|
| MAE (global) | 1,448 K |
| RMSE | 1,973 K |
| R² | 0,99815 |
| MAE en pico | 3,196 K |
| MAE dentro de la caja de desarrollo | 1,376 K |
| Casos de test | 400 (70 fuera de la caja de desarrollo, error reportado por separado) |

No se han publicado resultados comparativos con otros modelos subrogados en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: despreciable. Con 20.460 parámetros, los pesos ocupan menos de 100 KB en FP32; cabe en cualquier dispositivo, incluidos microcontroladores.
- **GPU recomendadas**: ninguna necesaria. El modelo está pensado para CPU; una GPU solo aportaría ventajas marginales en barridos masivos.
- **Consumer GPU**: sí, en cualquier GPU (o incluso sin GPU). La inferencia en CPU es de ~10 ms por consulta según la model card.
- **Opciones de despliegue**: la vía oficial es la librería `pinneapple` (`pip install "pinneapple @ git+https://github.com/PINNeAPPle-Labs/PINNeAPPle"`). Existe un grafo ONNX que incluye pre y post-procesado pero no las comprobaciones de validez. No hay soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- **Latencia y throughput**: ~0,00994 s por inferencia (≈100 consultas/s en un solo hilo de CPU, según el dato de la model card). El entrenamiento completo reportado es de 7,3 s.

## Comparativa con modelos similares

No se dispone de información sobre modelos subrogados comparables en la documentación proporcionada. La model card no incluye comparativas con otras arquitecturas POD+MLP, ni con subrogados basados en redes neuronales de grafos, operator learning (DeepONet, FNO) u otros métodos de reducción de orden aplicados al mismo dataset de Curl & Hu.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `coldplate_pod_nn` | 20.460 | no aplica (tabular) | Apache 2.0 | Hugging Face + zoo PINNeAPPle |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Estado de confianza REVIEW**: el propio zoo marca el modelo como REVIEW con cobertura del 0 % (por debajo del mínimo del 60 %). Las métricas de la model card son los valores medidos en el estudio de referencia y el zoo no las recalculó; el archivo CFD de referencia no está incluido en el repositorio.
- **Validez restringida**: solo es válido para los casos 1-100 del dataset publicado. 70 de los 400 casos de test caen fuera de la caja de desarrollo y su error se reporta por separado (MAE dentro de la caja: 1,376 K; global: 1,448 K).
- **Referencia de simulación, no validación experimental**: las predicciones se comparan contra CFD, no contra medidas de laboratorio.
- **Plano medio 2-D, no campo volumétrico**: el modelo no predice la distribución de temperatura en el volumen completo de la placa.
- **Riesgo de extrapolación silenciosa**: fuera del rango de validez las predicciones pueden ser arbitrarias; es imprescindible usar `model.in_range(inputs)` antes de confiar en la salida.
- **Incertidumbre limitada**: la desviación entre tres semillas es un proxy grosero de la incertidumbre real; no captura error sistemático ni sesgo del modelo.
- **Sin inferencia alojada en el Hub**: `inference: false`; el widget de Hugging Face no funciona. Es necesario instalar la librería `pinneapple` desde git, lo que añade una dependencia no versionada en PyPI.
- **Sin soporte multilingüe ni de lenguaje natural**: no es un modelo de texto; cualquier uso fuera de la regresión tabular física es inapropiado.
- **Licencia Apache 2.0**: permite uso comercial, pero el dataset de referencia (Curl & Hu) puede tener sus propias condiciones que conviene verificar antes de redistribuir derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/coldplate-pod-nn
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
- Demo del zoo (Space): https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
- Dataset de referencia (Curl & Hu, 2026): https://doi.org/10.1016/j.aitf.2026.100040
