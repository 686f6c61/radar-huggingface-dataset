# paradoxailab/pwm-dyn-v0.7-pems07

## Resumen

PWM-Dyn v0.7 (variante PEMS07) es un modelo de prediccion de series temporales espacio-temporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model, concretamente el modelo numero 16 de los 56 publicados. Su tarea especifica es predecir los siguientes 12 pasos de trafico viario en la red de sensores de Caltrans PeMS District 7 (Los Angeles, 883 sensores), con especial enfasis en escenarios de caida o averia de sensores.

El modelo es extremadamente compacto: 408.356 parametros, lo que lo situa en la categoria de modelos ligeros para forecasting tabular/secuencial, no en la de grandes modelos de lenguaje. Se distribuye como un unico checkpoint de PyTorch de 1,66 MB, con pesos y metadatos de configuracion embebidos en el propio archivo. La version v0.7 introduce entrenamiento especifico para fallos reales de sensores (outage training) y un mecanismo de fallback base, con mejoras reportadas de entre el 11% y el 22% en error bajo averias reales respecto a v0.6, a costa de un ligero empeoramiento del 0,4-1,8% en condiciones limpias.

Su relevancia radica en que aborda un problema practico poco cubierto: los modelos de prediccion de trafico suelen evaluarse en condiciones ideales, pero en produccion los sensores fallan constantemente. La licencia Apache-2.0 y el tamano reducido lo hacen desplegable en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint PyTorch; codigo en repositorio GitHub del autor) |
| Parametros totales | 408.356 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (horizonte de prediccion: 12 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt, 1.666.241 bytes, SHA-256 `3f30210048de85defb9bf6027f815a9907f55c951761937da49fb0de7cc793a2`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; indica que el codigo de arquitectura de esta version se encuentra en el repositorio de GitHub de ParadoxAI Lab y que la configuracion de entrenamiento esta almacenada en el propio checkpoint bajo la clave `cfg`. No se especifica si se trata de un transformer, una red recurrente, un modelo convolucional o una arquitectura hibrida, ni el numero de capas, dimensiones ocultas o mecanismos de atencion.

Los datos de entrenamiento proceden de PEMS07 (Caltrans PeMS District 7, Los Angeles, 883 sensores). El modelo fue entrenado el 4 de noviembre de 2026 en un notebook de Kaggle (version 365414722, commit b0f6a08) y publicado el 17 de noviembre de 2026. La innovacion principal de la version v0.7 es el entrenamiento con averias reales de sensores (outage training) combinado con una base de fallback: segun el autor, esto reduce el error en condiciones de averia real entre un 11% y un 22% frente a v0.6 en cinco redes, mientras que en condiciones limpias el error aumenta entre un 0,4% y un 1,8%. No se informa de tecnicas de RLHF, DPO ni decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Prediccion de series temporales espacio-temporales: genera los 12 pasos siguientes de trafico viario a partir del historial de la red de sensores.
- Robustez ante averias de sensores: entrenado especificamente para mantener precision cuando faltan datos de sensores reales (Track G de ParadoxBench-1.2).
- Mecanismo de fallback base para gestionar entradas incompletas o degradadas.
- Inferencia sobre datos numericos de 883 sensores de la red PeMS District 7.
- Soporte de ensemble: los resultados reportados corresponden a un ensemble de 3 semillas; este archivo concreto es la semilla 200.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Prediccion de trafico en tiempo real en autopistas de Los Angeles: el modelo genera los proximos 12 pasos de ocupacion y flujo a partir del historial de los 883 sensores de PeMS District 7, con un coste computacional minimo (408.356 parametros) que permite ejecutarlo en el borde o en servidores modestos.
- Gestion de incidencias con sensores caidos: gracias al entrenamiento con averias reales y al fallback base, el modelo sigue produciendo predicciones utiles cuando parte de los sensores dejan de reportar, un escenario habitual en despliegues de campo.
- Planificacion de rutas y sistemas de navegacion: las predicciones a 12 pasos alimentan motores de enrutamiento que ajustan estimaciones de tiempo de llegada segun la evolucion prevista del trafico.
- Sistemas de alerta temprana de congestion: al predecir la evolucion del flujo en la red, permite activar avisos antes de que se materialice un atasco, con la ventaja de que el modelo cabe en cualquier entorno de inferencia.
- Investigacion en forecasting espacio-temporal: el checkpoint incluye metadatos, configuracion y registros de resultados, lo que facilita la reproducibilidad y la comparacion con otros modelos de la serie Paradox World Model.
- Evaluacion de robustez en benchmarks: el modelo sirve como referencia para medir el impacto de averias de sensores en modelos de prediccion de trafico, dado que reporta resultados separados para condiciones limpias y con averias reales (Track G).
- Despliegue en dispositivos con recursos limitados: con 1,66 MB de pesos y 408.356 parametros, es viable en microcontroladores, gateways de trafico o entornos sin GPU.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ParadoxBench-1.2 (test, condiciones limpias) | MAE | 19,78 | Ensemble de 3 semillas; este archivo es la semilla 200 |
| ParadoxBench-1.2 (Track G, averias reales) | MAE | 25,01 | Ensemble de 3 semillas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de forecasting de series temporales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 1,66 MB y el modelo tiene 408.356 parametros, por lo que cabe holgadamente en CPU y en cualquier GPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (RTX 4090, RTX 3060, etc.) o incluso CPU es suficiente. No hay recomendaciones especificas en la informacion disponible.
- Cabe en GPU consumer: si, en cualquier modelo, e incluso en dispositivos sin GPU.
- Opciones de despliegue: PyTorch nativo (carga mediante `torch.load` y `hf_hub_download`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.7 PEMS07 | 408.356 | 12 pasos de prediccion | MAE 19,78 limpio / 25,01 con averias | Apache-2.0 | Hugging Face |
| PWM-Dyn v0.6 (version anterior) | no disponible | no disponible | Mejor en limpio (+0,4-1,8% de error en v0.7); peor en averias (-11 a -22% en v0.7) | Apache-2.0 | Hugging Face (referenciado en la model card) |
| Otros modelos de la serie Paradox World Model (56 publicados) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos externos comparables (por ejemplo, modelos de trafico como Graph WaveNet, STGCN o DCRNN) en la informacion proporcionada, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- El modelo esta especializado en la red PeMS07 (District 7 de Los Angeles, 883 sensores); su uso en otras redes requeriria reentrenamiento o adaptacion, aunque el autor reporta mejoras en cinco redes.
- El horizonte de prediccion es de solo 12 pasos; no se especifica la resolucion temporal (por ejemplo, intervalos de 5 minutos) en la informacion disponible.
- Los resultados reportados corresponden a un ensemble de 3 semillas, pero el archivo distribuido es una unica semilla (la 200), por lo que el rendimiento individual puede diferir del reportado en el ensemble.
- No se detalla la arquitectura ni la configuracion de entrenamiento en la model card; es necesario consultar el repositorio de GitHub para reproducir el modelo.
- Los datos de entrenamiento no se incluyen en el repositorio; solo se enlazan sus fuentes y terminos en DATA_SOURCES.md.
- No se informa de sesgos conocidos, riesgo de alucinacion (no aplica a un modelo numerico) ni limitaciones de idioma (no aplica).
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero se recomienda revisar CITATION.cff para atribucion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.7-pems07
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- README de la version: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.7-realworld/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#15): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-pems03
- Modelo siguiente (#17): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-metr-la
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
