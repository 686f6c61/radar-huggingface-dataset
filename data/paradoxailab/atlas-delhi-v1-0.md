# paradoxailab/atlas-delhi-v1.0

## Resumen

Atlas-Delhi v1.0 es un modelo de predicción de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 34 de 56 publicados. Su tarea concreta es la predicción de las próximas 24 horas de concentración de PM2.5 en estaciones de monitorización de calidad del aire en Delhi, entrenado con datos de 39 estaciones continuas de la red CPCB (Central Pollution Control Board) obtenidos del conjunto "Delhi Hourly Air Quality Reports" de OpenCity.

Con apenas 967.632 parámetros, es un modelo extremadamente compacto orientado a un problema de nicho: forecasting espacio-temporal de contaminación atmosférica en una región concreta. La arquitectura Atlas combina estado de estación aprendido, atención sobre geometría, pasos latentes y un decodificador de cuantiles. Su relevancia radica en que demuestra un enfoque de modelos pequeños y especializados para predicción medioambiental, aunque sus resultados publicados quedan por detrás de alternativas genéricas como TimesFM 2.5 (MAE de 33,42/29,07 frente a 30,83 en estaciones no vistas, una diferencia del 8,4 %).

El modelo se distribuye como un único checkpoint de PyTorch de aproximadamente 4 MB bajo licencia Apache-2.0, con el código de arquitectura disponible en un repositorio de GitHub del propio laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Atlas (estado de estacion aprendido, atencion sobre geometria, pasos latentes, decodificador de cuantiles) |
| Parametros totales | 967.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt, checkpoint con claves `meta`, `weights`, `results`, `cfg`) |

## Arquitectura y entrenamiento

Atlas-Delhi v1.0 implementa la arquitectura Atlas, descrita en la model card como una combinacion de estado de estacion aprendido, atención sobre la geometría de las estaciones, pasos latentes y un decodificador de cuantiles. Está pensada para modelar series espacio-temporales: cada estación tiene un estado latente que se actualiza con la información de sus vecinas según su posición geográfica, y la salida se produce en forma de cuantiles, lo que permite obtener intervalos de predicción además de la estimación puntual.

El entrenamiento se realizó el 12 de noviembre de 2026 en Kaggle (run "atlas-delhi v2"), con datos horarios de calidad del aire de 39 estaciones continuas de la red CPCB en Delhi procedentes del conjunto "Delhi Hourly Air Quality Reports" de OpenCity. La model card no detalla el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables en un modelo de forecasting). Los datos de entrenamiento no se distribuyen; sus fuentes y términos se documentan en el archivo DATA_SOURCES.md del repositorio. La configuración de entrenamiento queda guardada en el propio checkpoint bajo la clave `cfg`.

## Capacidades

- Predicción de las próximas 24 horas de PM2.5 en estaciones de calidad del aire de Delhi.
- Modelado espacio-temporal con estado de estación aprendido y atención sobre la geometría de las estaciones.
- Generación de predicciones por cuantiles mediante el decodificador de cuantiles, lo que permite estimar incertidumbre.
- Evaluación tanto en estaciones vistas durante el entrenamiento como en estaciones no vistas (capacidad de generalización espacial).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo; es exclusivamente un modelo numérico de series temporales.

## Casos de uso

- Predicción operativa de calidad del aire en Delhi: el modelo genera las próximas 24 horas de PM2.5 para cada estación, lo que permite a gestores ambientales anticipar episodios de contaminación y activar alertas sanitarias con un día de antelación.
- Sistemas de alerta temprana para salud pública: integrado en un panel de control que consume las predicciones cuantílicas para emitir avisos cuando el percentil alto supera umbrales de riesgo para población sensible.
- Planificación de actividad al aire libre: aplicaciones ciudadanas que consultan la predicción a 24 horas para recomendar ventanas horarias con menor exposición a PM2.5 en función de la estación más cercana.
- Investigación en modelos compactos de forecasting: con menos de un millón de parámetros y 4 MB de checkpoint, sirve como línea base reproducible para estudiar arquitecturas espacio-temporales pequeñas frente a modelos fundacionales de series temporales.
- Evaluación de generalización espacial: al reportar MAE separado para estaciones vistas (33,42) y no vistas (29,07), permite estudiar cómo transfiere un modelo entre ubicaciones de una misma red de sensores.
- Integración en pipelines de datos medioambientales: el checkpoint de PyTorch se carga con `torch.load` y expone pesos, configuración y resultados en un solo archivo, lo que facilita su incorporación a flujos de ingesta y predicción por lotes.
- Análisis retrospectivo de episodios de contaminación: comparar las predicciones a 24 horas con las mediciones reales para diagnosticar sesgos del modelo en episodios extremos.

## Benchmarks y rendimiento

| Modelo | MAE estaciones vistas | MAE estaciones no vistas | Notas |
|---|---|---|---|
| Atlas-Delhi v1.0 | 33,42 | 29,07 | Media de 3 semillas; resultado registrado por el autor |
| TimesFM 2.5 | no disponible | 30,83 | Referencia citada en la model card; Atlas pierde por un 8,4 % |

La model card indica que el resultado se registra como "reported" y que el modelo pierde frente a TimesFM 2.5 en estaciones no vistas (30,83 frente a 29,07, diferencia del 8,4 %). No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 3.994.789 bytes (aproximadamente 4 MB) y el modelo tiene 967.632 parámetros, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU NVIDIA (incluidas GTX/RTX de gama baja) o incluso ejecución en CPU es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo, y también en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (MAE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Atlas-Delhi v1.0 | Forecasting espacio-temporal especializado en PM2.5 en Delhi | 967.632 | no disponible | 33,42 / 29,07 | Apache-2.0 | Hugging Face (paradoxailab/atlas-delhi-v1.0) |
| TimesFM 2.5 | Modelo fundacional de series temporales | no disponible | no disponible | 30,83 (estaciones no vistas) | no disponible | citado en la model card |
| Atlas-Delhi v1.1 | Versión siguiente de la misma familia | no disponible | no disponible | no disponible | no disponible | Hugging Face (PARADOXAIlabs/atlas-delhi-v1.1) |

No se dispone de datos suficientes para comparar con otros modelos especializados en calidad del aire. La única comparación numérica publicada es frente a TimesFM 2.5.

## Limitaciones y advertencias

- Rendimiento inferior a TimesFM 2.5 en estaciones no vistas (8,4 % peor en MAE), por lo que no es la mejor opción para generalizar a ubicaciones nuevas.
- Dominio muy restringido: solo predice PM2.5 en estaciones de Delhi; no es transferible sin reentrenamiento a otros contaminantes, regiones o tareas.
- Los datos de entrenamiento no se distribuyen, lo que dificulta la reproducibilidad completa del entrenamiento.
- El resultado se marca como "reported" por el autor y no consta una evaluación independiente.
- No hay información sobre sesgos, comportamiento en episodios extremos ni calibración de los intervalos cuantílicos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende de datos de terceros (CPCB/OpenCity) cuyos términos se documentan aparte en DATA_SOURCES.md y deben revisarse antes de un uso productivo.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La model card no especifica longitud de contexto ni ventana de entrada, dato crítico para integrar el modelo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-delhi-v1.0
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro de la arquitectura Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie de modelos: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior de la serie: https://huggingface.co/PARADOXAIlabs/pwm-f-encoder-v2.1
- Modelo siguiente de la serie: https://huggingface.co/PARADOXAIlabs/atlas-delhi-v1.1
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del laboratorio: https://paradoxailab.com
