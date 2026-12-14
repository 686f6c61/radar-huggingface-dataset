# paradoxailab/atlas-5k-v2c

## Resumen

Atlas-5K v2c es un modelo de predicción espacio-temporal de series temporales meteorológicas desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model (modelo número 54 de 56 publicados). Su tarea concreta es predecir las próximas 24 horas de cinco variables meteorológicas —temperatura, punto de rocío, dirección del viento, velocidad del viento y presión a nivel del mar— en estaciones meteorológicas distribuidas por todo el mundo.

El modelo es extremadamente compacto: 968.672 parámetros, lo que lo sitúa en la categoría de modelos ligeros entrenables y desplegables en CPU. Se entrenó sobre el conjunto WEATHER-5K (ICML 2026), que abarca 5.672 estaciones meteorológicas con datos horarios entre 2014 y 2023. La versión v2c introduce dos cambios respecto a la v1: vecindarios de 32 estaciones por nodo y 150.000 pasos de entrenamiento, lo que se tradujo en una mejora del 3,93 % en la métrica de validación E.

Su relevancia radica en que ofrece predicción probabilística (tres cuantiles por variable) con un coste computacional mínimo y licencia Apache-2.0, y sirve como punto de partida de una escalera de modelos crecientes (v2a, v2c, 10M, 25M) que el laboratorio documenta como "grown into" en lugar de reentrenados desde cero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal espacio-temporal para forecasting (clase `Atlas` del repositorio paradox-world-model); detalles internos de capas no disponibles |
| Parámetros totales | 968.672 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de predicción de 24 horas sobre vecindarios de 32 estaciones) |
| Tipos de cuantización | No disponible; el checkpoint se distribuye en precisión completa PyTorch |
| Idiomas soportados | No aplica (modelo numérico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch `.pt` (state dict + metadatos) |

## Arquitectura y entrenamiento

La arquitectura se implementa en la clase `Atlas` del repositorio GitHub de ParadoxAI Lab. El modelo recibe entradas `yc`, `mc`, `uc`, `uf`, `geo` y `static` (variables condicionantes, máscaras, entradas futuras, geografía y estáticos de estación) y devuelve `q` con forma `[batch, 32 estaciones, 24 horas, 5 variables, 3 cuantiles]`, donde el cuantil mediano (`q[..., 1]`) constituye el pronóstico puntual. Es, por tanto, un modelo de forecasting probabilístico con salida en cuantiles.

El entrenamiento se realizó el 17 de noviembre de 2026 en Kaggle (run `atlas-w5k-v2c`) durante 150.000 pasos sobre WEATHER-5K, con vecindarios de 32 estaciones. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo numérico de predicción. La innovación metodológica destacada por el laboratorio es el enfoque de "Grow, Don't Restart" descrito en el preprint `Atlas5K_growth_preprint.pdf`: las versiones posteriores (#58 de 10M y #59 de 25M) se obtienen haciendo crecer el modelo desde esta versión en lugar de reentrenar desde cero.

## Capacidades

- Predicción de las próximas 24 horas de temperatura, punto de rocío, dirección del viento, velocidad del viento y presión a nivel del mar en estaciones meteorológicas.
- Salida probabilística mediante tres cuantiles por variable y horizonte temporal, lo que permite intervalos de confianza además del pronóstico puntual.
- Modelado espacio-temporal: procesa vecindarios de 32 estaciones simultáneamente, capturando correlaciones espaciales entre estaciones cercanas.
- Condicionamiento en variables estáticas y geográficas de cada estación (`geo`, `static`).
- No dispone de generación de texto, razonamiento lingüístico, visión, tool calling ni capacidades de agente; es un modelo puramente numérico de forecasting.

## Casos de uso

- Predicción meteorológica operativa a corta distancia: el modelo genera pronósticos horarios a 24 horas para las cinco variables en 32 estaciones vecinas simultáneamente, útil para servicios meteorológicos que necesiten un modelo ligero de respaldo o de comparación.
- Relleno de huecos en series históricas: dado que acepta máscaras (`mc`) y entradas futuras (`uf`), puede emplearse para imputar observaciones faltantes en registros horarios de estaciones.
- Control de calidad de sensores: comparar las predicciones del modelo con las observaciones reales permite detectar estaciones que se desvían sistemáticamente y flaggear sensores defectuosos.
- Investigación en modelos de mundo físico: el modelo forma parte de la serie Paradox World Model y sirve como baseline reproducible y de bajo coste para experimentos de forecasting espacio-temporal.
- Despliegue en dispositivos con recursos limitados: con 968.672 parámetros y un checkpoint de 3,9 MB, puede ejecutarse en CPU en entornos edge o en estaciones remotas sin GPU.
- Predicción probabilística para planificación: los tres cuantiles de salida permiten alimentar sistemas de gestión de riesgo (por ejemplo, umbrales de viento o temperatura) con intervalos de incertidumbre en lugar de valores únicos.
- Estudio de escalado de modelos meteorológicos: al existir versiones crecientes (#58 de 10M y #59 de 25M) derivadas de esta, permite analizar la relación entre tamaño y error de predicción.

## Benchmarks y rendimiento

Resultados registrados por el autor en la model card (test de 2023):

| Métrica | Valor |
|---|---|
| Validación E | 0,28140 (−3,93 % frente a v1) |
| Test MAE temperatura (T) | 1,474 |
| Test MAE punto de rocío (Td) | 1,520 |
| Test MAE dirección del viento (WD) | 54,84 |
| Test MAE velocidad del viento (WS) | 1,202 |
| Test MAE presión a nivel del mar (SLP) | 1,533 |

El autor indica que estos valores son inferiores a los de PhysicsFormer en 4 de las 5 variables. No se proporcionan en la información disponible los valores concretos de PhysicsFormer ni de otros modelos comparables, ni las unidades de cada MAE.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa, dado que el checkpoint ocupa 3,9 MB y el modelo tiene menos de un millón de parámetros.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta consumer (GTX, RTX) o de datacenter (A100, H100) es sobrada.
- Cabe en cualquier GPU consumer y en dispositivos edge.
- Opciones de despliegue: PyTorch nativo (carga mediante `torch.load` y la clase `Atlas` del repositorio GitHub). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atlas-5K v2c | 968.672 | Forecasting meteorológico 24 h, 5 variables | Apache-2.0 | Hugging Face + GitHub |
| Atlas-5K v2a (#56) | No disponible | Misma tarea (versión anterior) | Apache-2.0 | Hugging Face |
| Atlas-5K 10M (#58) | 10M | Misma tarea (versión crecida) | Apache-2.0 | Hugging Face |
| Atlas-5K 25M (#59) | 25M | Misma tarea (versión crecida) | Apache-2.0 | Hugging Face |
| PhysicsFormer | No disponible | Forecasting meteorológico (referencia del autor) | No disponible | No disponible |

El autor reporta que Atlas-5K v2c supera a PhysicsFormer en 4 de 5 variables del test de 2023, pero no se detallan los valores de PhysicsFormer ni sus características en la información disponible. Para otras alternativas de forecasting espacio-temporal (GraphCast, Pangu-Weather, FourCastNet) no hay datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente numérico: no procesa texto ni imágenes; cualquier uso fuera de forecasting de series temporales meteorológicas requiere adaptación.
- Los datos de entrenamiento (WEATHER-5K) no se incluyen en el repositorio; sus fuentes y términos están en `DATA_SOURCES.md`, por lo que la reproducibilidad del entrenamiento depende de esos términos.
- El checkpoint se carga con `weights_only=False`, lo que implica ejecutar código potencialmente no seguro si el archivo no es de confianza; conviene verificar el SHA-256 publicado.
- Requiere clonar el repositorio GitHub para construir la clase `Atlas`; no es un modelo autocontenido en Hugging Face.
- El alcance es de 24 horas y 5 variables en vecindarios de 32 estaciones; no se documenta generalización a otros horizontes, variables o resoluciones.
- No se documentan sesgos, tasas de alucinación ni evaluación fuera del conjunto de test de 2023; el modelo es de forecasting determinista-probabilístico, por lo que el riesgo relevante es el error de predicción, no la alucinación.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni compromiso de mantenimiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-5k-v2c
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- README del proyecto Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie de modelos: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Preprint "Grow, Don't Restart": https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/paper4/Atlas5K_growth_preprint.pdf
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Versión anterior (#56 Atlas-5K v2a): https://huggingface.co/PARADOXAIlabs/atlas-5k-v2a
- Versión siguiente (#58 Atlas-5K 10M): https://huggingface.co/PARADOXAIlabs/atlas-5k-10m
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del laboratorio: https://paradoxailab.com
