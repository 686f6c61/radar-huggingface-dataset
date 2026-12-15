# paradoxailab/atlas-scale-10m

## Resumen

Atlas S3 (10M) es un modelo de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de la serie Paradox World Model, concretamente el modelo numero 47 de los 56 publicados. Su tarea es la prediccion de las siguientes 24 horas de concentracion de PM2.5 en estaciones de monitorizacion de calidad del aire en India, a partir de datos de la red CPCB (14 redes, 263 estaciones) procedentes del conjunto de Kaggle "Time Series Air Quality Data of India (2010-2023)".

El modelo tiene 9.949.792 parametros y se distribuye como un unico checkpoint de PyTorch (`50_atlas_scale_10m.pt`, unos 39,8 MB). Segun la propia model card, el resultado registrado en validacion es 9.222, un +1,30 % respecto a la version de 1M de parametros, y el estado declarado es "not adopted": escalar el numero de parametros no mejoro el rendimiento. Es, por tanto, una pieza de un experimento de escalado de parametros (parameter ladder) mas que un modelo destinado a produccion.

Su relevancia es acotada: no es un modelo de lenguaje, no tiene contexto conversacional ni capacidades generativas de texto, y su interes reside en documentar un resultado negativo de escalado en prediccion espaciotemporal de calidad del aire, con codigo de arquitectura y registro de resultados publicados en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codigo en el repositorio de GitHub; configuracion en `ck['cfg']`) |
| Parametros totales | 9.949.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de prediccion de 24 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoint PyTorch `.pt` (`50_atlas_scale_10m.pt`, 39.825.269 bytes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna: indica que el codigo de la arquitectura de esta version esta en el repositorio de GitHub de paradox-world-model y que la configuracion de entrenamiento esta almacenada en el propio fichero de checkpoint bajo la clave `cfg`. No se especifica si se trata de un transformer, un modelo recurrente, una red convolucional o un modelo hibrido. El checkpoint incluye un diccionario con las claves `meta`, `weights`, `results` y `cfg`, lo que permite inspeccionar la configuracion y los registros de entrenamiento tras la carga.

Los datos de entrenamiento son las estaciones de la red CPCB de toda India (14 redes, 263 estaciones) del conjunto de Kaggle "Time Series Air Quality Data of India (2010-2023)". El entrenamiento se realizo el 2026-11-15 en una ejecucion de Kaggle identificada como `atlas-scale10m-s400`, y el modelo se publico el 2026-11-17. No se informa del numero de tokens, de si hubo tecnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo) ni de innovaciones tecnicas concretas. El cambio declarado respecto a la version anterior es unicamente el escalado del numero de parametros, y la conclusion registrada es que mas parametros no ayudaron.

## Capacidades

- Prediccion de series temporales: horizonte de las siguientes 24 horas de PM2.5 en estaciones de monitorizacion.
- Modelado espaciotemporal sobre una red de 263 estaciones distribuidas en 14 redes de India.
- Salida numerica de forecasting; no genera texto ni mantiene conversaciones.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingues (no procesa lenguaje natural).
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Investigacion sobre escalado de parametros en modelos de series temporales: el checkpoint y su registro de resultados permiten reproducir el experimento de la escalera de parametros (1M, 3M, 10M) y analizar por que el aumento de capacidad no mejora la validacion.
- Prediccion de calidad del aire en India a 24 horas: el modelo puede generar pronosticos de PM2.5 por estacion sobre las 263 estaciones de la red CPCB, util como linea base en estudios de contaminacion atmosferica.
- Analisis de modelos espaciotemporales en redes de sensores: sirve para comparar enfoques de modelado conjunto de 14 redes y 263 estaciones frente a modelos por estacion.
- Docencia y reproduccion de experimentos: al incluir `cfg`, `meta` y `results` en el checkpoint, es util para ensenar el flujo completo de entrenamiento, evaluacion y registro de resultados en PyTorch.
- Linea base en sistemas de alerta temprana: aunque su estado es "not adopted", puede emplearse como referencia de rendimiento (validacion 9.222) frente a la cual medir modelos posteriores de la serie, como Atlas W1 con variables meteorologicas.
- Auditoria de resultados negativos: el registro publico de un escalado que no mejora el rendimiento es material util para estudios de eficiencia computacional y politicas de publicacion de resultados no exitosos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion (Atlas S3, 10M) | 9.222 |
| Comparacion con Atlas S2 (3M) | +1,30 % respecto a la version de 1M |
| Estado declarado | not adopted |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no son aplicables a un modelo de forecasting numerico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 39.825.269 bytes (unos 38 MB), por lo que cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo RTX 3060 o superiores) es mas que suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, en cualquier modelo actual, e incluso en CPU.
- Opciones de despliegue: carga directa con `torch.load` y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / horizonte | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Atlas S3 (10M) | 9.949.792 | PM2.5 a 24 h, India | 24 h | Validacion 9.222 | Apache-2.0 | Hugging Face + GitHub |
| Atlas S2 (3M) | no disponible | PM2.5 a 24 h, India | 24 h | no disponible | Apache-2.0 | Hugging Face |
| Atlas W1 (1M + weather) | no disponible | PM2.5 a 24 h con meteorologia | 24 h | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables fuera de la propia serie Atlas; la comparativa se limita a las versiones adyacentes de la serie.

## Limitaciones y advertencias

- El estado declarado es "not adopted": el propio autor no recomienda este modelo para uso operativo.
- El escalado de parametros de 1M a 10M solo aporto un +1,30 % en validacion, lo que sugiere un retorno muy bajo del aumento de capacidad.
- El modelo esta entrenado exclusivamente con datos de India (red CPCB, 263 estaciones) y no se documenta su transferibilidad a otras regiones.
- No se documenta la arquitectura ni la configuracion en la model card; hay que consultar el repositorio de GitHub y la clave `cfg` del checkpoint.
- No se informa de sesgos, riesgo de alucinacion ni limitaciones de contexto en el sentido habitual, al no ser un modelo de lenguaje.
- Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y terminos estan en `DATA_SOURCES.md`.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de documentacion de arquitectura y de evaluacion externa limita su uso en produccion.
- El identificador del modelo aparece como `paradoxailab/atlas-scale-10m` en la ficha de Hugging Face y como `PAROXAIlabs/atlas-scale-10m` en el ejemplo de carga de la model card; conviene verificar el identificador correcto antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-scale-10m
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro de la serie Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Version anterior (Atlas S2, 3M): https://huggingface.co/PARADOXAIlabs/atlas-scale-3m
- Version siguiente (Atlas W1): https://huggingface.co/PARADOXAIlabs/atlas-w1
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
