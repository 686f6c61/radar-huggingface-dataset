# OneScience-Group/FuXi

## Resumen

FuXi es un modelo fundacional de prediccion meteorologica global desarrollado por la Universidad de Fudan junto con otras instituciones, presentado en el paper "FuXi: A cascade machine learning forecasting system for 15-day global weather forecast" (arXiv:2306.12873). Se trata del primer sistema de extremo a extremo basado en aprendizaje automatico capaz de realizar asimilacion de datos (DA) y prediccion ciclica de forma autonoma, cubriendo horizontes de hasta 15 dias.

El modelo se entrena mediante una cascada de tres etapas secuenciales (short, medium, long), donde la salida de inferencia de cada etapa alimenta el entrenamiento de la siguiente. Su entrada de entrenamiento principal es el reanalisis ERA5, y el repositorio de OneScience-Group constituye una reproduccion del paper original empaquetada como paquete de modelo ejecutable con scripts de entrenamiento e inferencia.

Esta ficha corresponde a la publicacion en Hugging Face del paquete de codigo y pesos de OneScience-Group. Es relevante para investigadores en ciencias de la Tierra y AI4S que quieran reproducir, validar o reentrenar el sistema FuXi sobre datos ERA5, incluyendo soporte para aceleradores GPU y DCU (ROCm/DTK).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de tres etapas de modelos de aprendizaje automatico (short, medium, long); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana temporal de prediccion de hasta 15 dias) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (documentacion y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch en carpeta `weights/` (anunciados, pendientes de subida en el momento de la model card) |

## Arquitectura y entrenamiento

FuXi se estructura como un sistema en cascada de tres etapas: short, medium y long. Cada etapa se entrena de forma secuencial e imperativa, de modo que los resultados de inferencia de una etapa se utilizan como entrada para la siguiente. El flujo obligatorio es: entrenamiento short, inferencia short, entrenamiento medium, inferencia medium, entrenamiento long e inferencia long. Esta organizacion permite extender progresivamente el horizonte de prediccion hasta los 15 dias.

El entrenamiento se realiza sobre datos de reanalisis ERA5 en formato HDF5, con pesos entrenados sobre 39 anos de reanalisis ERA5 (segun indica la model card, los archivos de pesos se subiran proximamente). El repositorio incluye scripts especificos (`train_short.py`, `train_medium.py`, `train_long.py`, `inference.py`, `result.py`) y soporte para entrenamiento multi-GPU mediante `torchrun`. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en el sentido habitual a un modelo meteorologico). La innovacion principal declarada es ser el primer framework de extremo a extremo capaz de realizar asimilacion de datos y prediccion ciclica de forma autonoma.

## Capacidades

- Prediccion meteorologica global a corto, medio y largo plazo (hasta 15 dias) mediante cascada de tres etapas.
- Asimilacion de datos (DA) integrada en el propio framework de extremo a extremo.
- Prediccion ciclica: la salida de cada etapa alimenta la siguiente.
- Entrenamiento e inferencia reproducibles sobre datos ERA5 en formato HDF5.
- Soporte de entrenamiento multi-GPU y multi-nodo mediante `torchrun`.
- Soporte de aceleradores DCU (ROCm/DTK 25.04.2 o superior) ademas de GPU.
- Verificacion rapida con datos sinteticos para validar carga de datos, entrenamiento, inferencia y visualizacion de resultados.
- Ejecucion en entorno online OneCode y como paquete independiente en ModelScope.
- Capacidades multilingues limitadas a documentacion en ingles y chino (no es un modelo generativo de lenguaje).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Reproduccion de investigacion en prediccion meteorologica: investigadores pueden reentrenar las tres etapas de FuXi sobre ERA5 HDF5 para replicar los resultados del paper y comparar con el sistema original.
- Prediccion operativa a medio plazo: desplegar las tres etapas en cascada para generar pronosticos globales de hasta 15 dias, usando la salida de cada etapa como entrada de la siguiente.
- Asimilacion de datos meteorologicos: emplear el framework para integrar observaciones en el estado inicial del modelo antes de lanzar la prediccion ciclica.
- Validacion local rapida: usar datos sinteticos incluidos para verificar que el pipeline de carga de datos, entrenamiento, inferencia y visualizacion funciona antes de escalar a datos reales.
- Entrenamiento distribuido en clusters: lanzar entrenamiento multi-GPU o multi-nodo con `torchrun` para acelerar el ajuste de cada etapa sobre grandes volumenes de ERA5.
- Despliegue en infraestructura DCU: ejecutar entrenamiento e inferencia en aceleradores DCU con DTK 25.04.2 o superior, util en entornos con hardware nacional o no NVIDIA.
- Docencia y formacion en AI4S: utilizar el paquete y los scripts como ejemplo practico de un sistema de aprendizaje automatico cientifico de extremo a extremo para ciencias de la Tierra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas de metricas (RMSE, ACC u otras) frente a modelos como GraphCast, Pangu-Weather o el sistema operativo IFS del ECMWF. El paper referenciado (arXiv:2306.12873) es la fuente donde deben consultarse los resultados originales.

## Requisitos de hardware

- Se recomienda GPU o DCU para entrenamiento e inferencia; la CPU solo es adecuada para importacion y verificacion de conectividad a pequena escala.
- Entrenamiento multi-GPU soportado via `torchrun --nproc_per_node=8` (ejemplo con 8 procesos por nodo).
- Soporte de aceleradores DCU con DTK 25.04.2 o superior (o la version recomendada por OneScience para el cluster).
- Entorno Python 3.11 con `onescience[earth-gpu]` o `onescience[earth-dcu]` instalado desde el indice de OneScience.
- VRAM estimada: no disponible en la informacion proporcionada.
- GPU concretas recomendadas: no disponible.
- Opciones de despliegue: scripts Python nativos (`train_short.py`, `inference.py`, `result.py`), `torchrun` para distribuido, entorno online OneCode y paquete en ModelScope. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Desarrollador | Parametros | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FuXi | Fudan University y colaboradores | no disponible | 15 dias | Apache 2.0 | Hugging Face (OneScience-Group), ModelScope, OneCode |
| GraphCast | Google DeepMind | no disponible en esta ficha | 10 dias (referencia) | no disponible en esta ficha | no disponible en esta ficha |
| Pangu-Weather | Huawei Cloud | no disponible en esta ficha | 7 dias (referencia) | no disponible en esta ficha | no disponible en esta ficha |
| IFS (ECMWF) | ECMWF | no aplica (fisico) | 15 dias (referencia) | no disponible en esta ficha | no disponible en esta ficha |

No se dispone en la informacion proporcionada de datos verificados de parametros, contexto o rendimiento de los modelos alternativos, por lo que la comparativa cuantitativa no esta disponible. Se recomienda consultar el paper de FuXi y las publicaciones de GraphCast y Pangu-Weather para una comparacion rigurosa.

## Limitaciones y advertencias

- La model card indica que los archivos de pesos entrenados sobre 39 anos de ERA5 "se subiran proximamente"; en el momento de la publicacion puede que no esten disponibles en el repositorio.
- El dataset ERA5 incluido en el repositorio es solo una porcion del dataset completo por limites de tamano; el entrenamiento completo requiere descargar el dataset completo.
- Las tres etapas deben ejecutarse en orden estricto; no es posible saltarse etapas ni reordenarlas.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes conversacionales.
- El rendimiento depende criticamente de la calidad y disponibilidad del reanalisis ERA5; sesgos en ERA5 pueden propagarse al modelo.
- Riesgo de deriva en predicciones de largo plazo inherente a los sistemas de prediccion ciclica; no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio es una reproduccion del paper original; conviene revisar los terminos del paper y de los datos ERA5 (Copernicus) antes de uso operativo.
- El soporte de DCU requiere DTK 25.04.2 o superior; versiones inferiores pueden no funcionar.
- No se han publicado en la model card metricas de sesgo, alucinacion (no aplicable) ni evaluacion de robustez frente a eventos extremos.
- La documentacion esta en ingles y chino; no hay version en castellano.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/OneScience-Group/FuXi
- Paper FuXi (arXiv): https://arxiv.org/abs/2306.12873
- Dataset ERA5 en Hugging Face: https://huggingface.co/datasets/OneScience-Group/ERA5
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno online OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
