# paradoxailab/pwm-dyn-v0.6-pems08

## Resumen

PWM-Dyn v0.6 (checkpoint `pems08`) es un modelo de predicción de series temporales espacio-temporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model (modelo 7 de 56 publicados). Su tarea concreta es el pronóstico de los 12 pasos siguientes de tráfico viario sobre el conjunto de datos PEMS08 (distrito 8 de Caltrans en San Bernardino, 170 sensores, julio-agosto de 2016).

Con 316.900 parámetros, es un modelo muy compacto orientado a forecasting de tráfico, no a generación de texto ni a tareas de lenguaje natural. Su relevancia radica en que, según la model card, supera a recortes re-ejecutados de STID, Graph WaveNet y STAEformer en PEMS08, PEMS04, PEMS07, METR-LA y PEMS-BAY, y elimina la entrada de climatología que lastraba la versión v0.4.

El checkpoint se distribuye como un único fichero PyTorch (`.pt`) de aproximadamente 1,3 MB con pesos, configuración de entrenamiento y registros de resultados embebidos, bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la model card; el código está en el repositorio de GitHub) |
| Parámetros totales | 316.900 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (tarea de forecasting: horizonte de 12 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict (`.pt`, 1.298.817 bytes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; solo indica que el código de la arquitectura de esta versión está en el repositorio de GitHub del proyecto y que la configuración de entrenamiento se guarda dentro del propio fichero (`ck['cfg']`). Se trata de un modelo de forecasting espacio-temporal con 316.900 parámetros, entrenado para predecir 12 pasos futuros de tráfico.

El entrenamiento se realizó el 2-3 de noviembre de 2026 en un cuaderno de Kaggle (identificador `d0ba070ac4`, versión 365009705). Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos están documentados en `DATA_SOURCES.md`. Como cambio respecto a la versión anterior, se eliminó la entrada de climatología (que era la causa de la pérdida en v0.4). No se especifican en la información disponible detalles sobre función de pérdida, optimizador, número de épocas ni técnicas de regularización.

## Capacidades

- Pronóstico multi-paso de tráfico: predice los 12 pasos siguientes a partir del histórico de sensores.
- Modelado espacio-temporal sobre grafos de sensores (170 sensores en PEMS08).
- Evaluación mediante MAE en el benchmark ParadoxBench-1.1 Track A.
- Inferencia en CPU o GPU con PyTorch (`torch.load` con `map_location="cpu"`).
- No dispone de capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Predicción de congestión en carreteras: el modelo estima los 12 pasos siguientes de tráfico a partir de los 170 sensores de PEMS08, útil para sistemas de gestión de tráfico que necesitan anticipar atascos con horizonte corto.
- Planificación de semáforos adaptativos: alimentar un controlador de intersecciones con las predicciones de flujo para ajustar tiempos de verde en función del tráfico previsto.
- Enrutamiento dinámico: integrar el pronóstico en un motor de rutas para desviar vehículos antes de que se forme la congestión.
- Investigación en forecasting espacio-temporal: servir como línea base reproducible y ligera (316.900 parámetros) para comparar nuevos modelos en PEMS08, PEMS04, PEMS07, METR-LA y PEMS-BAY.
- Evaluación de benchmarks: usar el checkpoint como referencia en ParadoxBench-1.1 Track A (MAE 14,12 en test con ensamblado de 3 semillas, semillas 100-102; este fichero es la semilla 100).
- Despliegue en dispositivos con recursos limitados: por su tamaño (1,3 MB de pesos), puede ejecutarse en entornos de borde o en CPU sin GPU dedicada.
- Detección de anomalías de tráfico: comparar las predicciones con las observaciones reales para identificar incidentes o comportamientos atípicos.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Notas |
|---|---|---|---|
| ParadoxBench-1.1 Track A (PEMS08) | MAE test | 14,12 | Ensamblado de 3 semillas (100-102); este fichero es la semilla 100 |

La model card afirma que el modelo supera a recortes re-ejecutados de STID, Graph WaveNet y STAEformer en PEMS08, PEMS04, PEMS07, METR-LA y PEMS-BAY, pero no se proporcionan las cifras concretas de esas comparaciones en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; con 316.900 parámetros en precisión completa (float32) los pesos ocupan aproximadamente 1,3 MB, más el estado de activaciones del grafo de 170 sensores.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada. También funciona en CPU.
- Cabe en cualquier GPU consumer, incluida una integrada, y en dispositivos de borde.
- Opciones de despliegue: PyTorch nativo (carga mediante `torch.load`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento en PEMS08 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.6 (pems08) | 316.900 | 12 pasos | MAE 14,12 (ParadoxBench-1.1 Track A, ensamblado 3 semillas) | Apache-2.0 | Hugging Face + GitHub |
| STID | no disponible | no disponible | inferior según la model card (sin cifras) | no disponible | no disponible |
| Graph WaveNet | no disponible | no disponible | inferior según la model card (sin cifras) | no disponible | no disponible |
| STAEformer | no disponible | no disponible | inferior según la model card (sin cifras) | no disponible | no disponible |

Los datos de los modelos comparables no están detallados en la información proporcionada; las afirmaciones de superioridad proceden únicamente de la model card.

## Limitaciones y advertencias

- El modelo está especializado en PEMS08 (tráfico del distrito 8 de Caltrans, 170 sensores, julio-agosto de 2016); su generalización a otras redes viarias o periodos no está garantizada.
- No se incluyen los datos de entrenamiento en el repositorio; la reproducibilidad depende de las fuentes externas documentadas en `DATA_SOURCES.md`.
- La arquitectura no se describe en la model card; para entenderla o modificarla hay que acudir al repositorio de GitHub.
- El resultado de MAE 14,12 corresponde a un ensamblado de 3 semillas; el fichero publicado es solo la semilla 100, por lo que el rendimiento individual puede diferir del reportado.
- No es un modelo de lenguaje: no soporta texto, visión, tool calling ni agentes.
- Riesgo de deriva temporal: al entrenarse sobre datos de 2016, el rendimiento en datos actuales de tráfico puede degradarse.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; no se han identificado restricciones adicionales en la información disponible.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes, lo que indica que el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.6-pems08
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- Conferencia v0.6: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.6-conference/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Serie completa en Hugging Face: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Modelo anterior: https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.4.1-pems04
- Modelo siguiente: https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.6-pems04
- Sitio del laboratorio: https://paradoxailab.com
