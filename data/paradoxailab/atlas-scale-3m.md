# paradoxailab/atlas-scale-3m

## Resumen

Atlas S2 (3M) es un modelo de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo numero 46 de 56 publicados y el numero 49 de la numeracion interna de la serie. Resuelve una tarea muy concreta: predecir las siguientes 24 horas de concentracion de PM2.5 en estaciones de monitorizacion de calidad del aire en India.

El modelo tiene 2.950.392 parametros y se entrenó sobre datos de estaciones CPCB de toda India (14 redes, 263 estaciones) procedentes del dataset de Kaggle "Time Series Air Quality Data of India (2010-2023)". Es un modelo de escalado experimental dentro de una escalera de parametros: la version de 3M obtuvo una validacion de 9.139, una mejora del 0,38 % respecto a la version de 1M, pero el autor lo marca explicitamente como "not adopted" (no adoptado) por no superar el criterio de seleccion de la serie.

Su relevancia es limitada y de nicho: no es un modelo de lenguaje ni un modelo fundacional generalista, sino una pieza de una investigacion abierta sobre modelado de mundo (world models) aplicado a forecasting espacio-temporal. Se publica bajo licencia Apache-2.0 con pesos en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el codigo de arquitectura esta en el repositorio de GitHub del autor; la configuracion se guarda en `ck['cfg']`) |
| Parametros totales | 2.950.392 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`49_atlas_scale_3m.pt`, 11.827.269 bytes) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; indica que el codigo de arquitectura de esta version esta en el repositorio de GitHub `paradoxailab/paradox-world-model` y que la configuracion de entrenamiento se almacena dentro del propio checkpoint en la clave `ck['cfg']`. El checkpoint contiene un diccionario con las claves `meta` (nombre, tarea, datos, parametros, resultado y run de origen), `weights` (state dict de PyTorch), `results` (todos los resultados registrados, el texto del record y los logs de entrenamiento) y `cfg`.

El entrenamiento se realizo el 15 de noviembre de 2026 en un run de Kaggle identificado como `atlas-scale3m-s400`. Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y terminos se documentan en `DATA_SOURCES.md` del repositorio de GitHub. La tarea es forecasting espacio-temporal de PM2.5 a 24 horas sobre 263 estaciones de 14 redes CPCB en India. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de series temporales. El cambio respecto a la version anterior de la escalera de parametros (1M) es unicamente el aumento de parametros.

## Capacidades

- Prediccion de las siguientes 24 horas de PM2.5 en estaciones de monitorizacion de calidad del aire en India.
- Modelado espacio-temporal sobre 263 estaciones y 14 redes de la CPCB.
- Inferencia en PyTorch mediante carga directa del checkpoint (`torch.load`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio.
- No se documentan capacidades adicionales fuera del forecasting de PM2.5.

## Casos de uso

- Prediccion horaria de calidad del aire en India: el modelo genera las proximas 24 horas de PM2.5 para estaciones CPCB, util para sistemas de alerta temprana en ciudades con redes de monitorizacion.
- Investigacion en world models espacio-temporales: sirve como punto de la escalera de parametros (1M, 3M, 10M) para estudiar como escala el error de validacion con el tamano del modelo.
- Reproducibilidad de experimentos: el checkpoint incluye `meta`, `results`, `cfg` y logs, lo que permite auditar el run de entrenamiento y comparar con versiones vecinas de la serie.
- Prototipado de pipelines de forecasting ambiental: integrable en un script de PyTorch que cargue el state dict y alimente series historicas de estaciones para generar predicciones a 24 horas.
- Analisis comparativo de redes de monitorizacion: al cubrir 14 redes y 263 estaciones, permite estudiar el comportamiento del modelo por red o region.
- Docencia y formacion en series temporales: modelo pequeno (2,95M parametros) y de carga sencilla en CPU, adecuado para demostrar forecasting espacio-temporal sin infraestructura GPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion (version 3M) | 9.139 |
| Mejora frente a la version de 1M | +0,38 % |
| Estado | not adopted (no adoptado por el autor) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un modelo de series temporales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 11,8 MB en disco y el modelo tiene 2,95M parametros, por lo que cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se requieren; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) desde `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Atlas S2 (3M) | 2.950.392 | Forecasting PM2.5 24 h, India | no disponible | Apache-2.0 | not adopted |
| Atlas S1 (1M) | no disponible (referencia de la escalera) | Forecasting PM2.5 24 h, India | no disponible | Apache-2.0 | version previa de la serie |
| Atlas S3 (10M) | no disponible (referencia de la escalera) | Forecasting PM2.5 24 h, India | no disponible | Apache-2.0 | version siguiente de la serie |

No se dispone de modelos externos comparables en la informacion proporcionada; las unicas alternativas documentadas son las versiones vecinas de la propia serie Paradox World Model.

## Limitaciones y advertencias

- El autor marca el modelo como "not adopted": no supera el criterio de seleccion de la serie pese a la mejora del 0,38 % frente a la version de 1M.
- El modelo esta especializado exclusivamente en PM2.5 en India; no generaliza a otros contaminantes, regiones ni tareas.
- Los datos de entrenamiento no se incluyen en el repositorio, lo que limita la reproducibilidad completa del entrenamiento.
- La arquitectura no se describe en la model card; hay que consultar el repositorio de GitHub para conocerla.
- No hay informacion sobre sesgos, riesgo de alucinacion en el sentido linguistico (no aplica) ni sobre el dominio de validez temporal de las predicciones.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de rendimiento en produccion.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion externa.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-scale-3m
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Record de la version: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Version anterior (#48 Atlas-P): https://huggingface.co/PARADOXAIlabs/atlas-p
- Version siguiente (#50 Atlas S3, 10M): https://huggingface.co/PARADOXAIlabs/atlas-scale-10m
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Web del autor: https://paradoxailab.com
