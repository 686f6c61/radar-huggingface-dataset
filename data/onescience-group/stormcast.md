# OneScience-Group/StormCast

## Resumen

StormCast es un modelo generativo de prediccion meteorologica regional desarrollado originalmente por NVIDIA, aqui distribuido como reproduccion por OneScience-Group. El modelo aborda el nowcasting de alta resolucion de fenomenos convectivos de mesoescala (escala meso-beta), un regimen donde los modelos deterministas convencionales tienen dificultades para representar la estructura de escala fina. La aproximacion combina un modelo de regresion determinista que captura la evolucion de gran escala con un modelo de difusion de residuos condicionado que anade las estructuras finas.

Tecnicamente no es un modelo de lenguaje, sino un modelo de difusion para datos atmosfericos, entrenado sobre reanalisis ERA5 y orientado a pronostico regional. La relevancia actual reside en el creciente interes por los modelos de IA para ciencias de la Tierra y en la disponibilidad de un paquete reproducible con scripts de entrenamiento, inferencia y evaluacion sobre PyTorch.

La ficha se basa exclusivamente en la model card y los metadatos publicados; los pesos entrenados aun no estaban disponibles en el momento de la consulta y no se han publicado resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida en dos etapas: regresion determinista + difusion de residuos condicionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal de pronostico no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (documentacion); los datos son atmosfericos, no linguisticos |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoints PyTorch (.pt); pesos aun no publicados |
| Framework | PyTorch |
| Dataset de entrenamiento | OneScience/ERA5 (reanalisis) |
| Hardware requerido | GPU o DCU reconocida por PyTorch; CPU solo para datos sinteticos y validacion de configuracion |
| Entrenamiento multi-GPU | torchrun con backend NCCL |
| Soporte DCU | si, requiere DTK 25.04.2 o superior |

## Arquitectura y entrenamiento

StormCast emplea un esquema de dos etapas. Primero se entrena un modelo de regresion determinista que predice la evolucion del estado regional condicionado por el contexto meteorologico de gran escala. Despues se entrena un modelo de difusion condicional sobre los residuos, es decir, sobre la diferencia entre la prediccion determinista y el estado real, de modo que el componente generativo se especializa en reconstruir las estructuras de escala fina que el regresor no captura. La inferencia es autorregresiva, aplicando el par de modelos de forma iterada sobre la ventana temporal.

El entrenamiento se realiza sobre reanalisis ERA5 proporcionado por la comunidad OneScience (el repositorio contiene un slice del dataset completo por limites de tamano). La model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo etapas de refinamiento tipo RLHF, algo esperable al no tratarse de un modelo de lenguaje. El pipeline incluye generacion de datos sinteticos para validar el flujo de datos y el programa, sin valor cientifico de pronostico.

## Capacidades

- Pronostico meteorologico regional generativo a alta resolucion, orientado a conveccion de mesoescala.
- Nowcasting de fenomenos convectivos mediante muestreo por difusion, produciendo ensembles implicitos.
- Prediccion determinista de la evolucion de gran escala mediante el modulo de regresion.
- Generacion de estructuras de escala fina mediante el modelo de difusion de residuos condicionado.
- Inferencia autorregresiva sobre multiples pasos temporales.
- Entrenamiento reproducible en una o varias GPU mediante scripts y `torchrun`.
- Generacion de datos sinteticos para validacion del pipeline.
- Evaluacion y visualizacion de resultados de inferencia con guardado de graficos.
- Soporte de ejecucion en GPU y en aceleradores DCU (DTK).
- No dispone de tool calling, capacidades de agente ni procesamiento de lenguaje natural, por no ser su dominio.

## Casos de uso

- Nowcasting de conveccion severa: el modelo genera la evolucion de estructuras de mesoescala a partir de un contexto de gran escala, adecuado para anticipar la organizacion de sistemas convectivos alli donde el determinista se queda en una version suavizada.
- Investigacion en modelos generativos para ciencias de la Tierra: sirve como base reproducible para estudiar como la difusion de residuos mejora la representacion de escala fina frente a un regresor puro.
- Entrenamiento de modelos regionales propios: la estructura en dos etapas permite reentrenar el regresor y el difusor sobre nuevos dominios o reanalisis usando los scripts `train.py --stage regression` y `train.py --stage diffusion`.
- Validacion de pipelines AI4S: el script `fake_data.py` permite verificar carga de datos, entrenamiento, inferencia y visualizacion con datos sinteticos antes de lanzar trabajos costosos en GPU.
- Ensembles meteorologicos: al ser un modelo generativo, multiples muestras producen escenarios alternativos de la evolucion de escala fina, utiles para analisis de incertidumbre.
- Formacion y docencia: el paquete autocontenido con scripts y configuracion en YAML facilita practicas sobre pronostico por IA y difusion condicionada.
- Despliegue en clusters con aceleradores DCU: la integracion con DTK y el soporte NCCL permiten ejecutar entrenamiento multi-GPU en infraestructura no NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de error (RMSE, CRPS, etc.) ni comparaciones numericas con otros modelos, y los pesos entrenados aun no estaban disponibles en el momento de la consulta.

## Requisitos de hardware

- Inferencia y entrenamiento requieren GPU o DCU reconocida por PyTorch; la CPU solo puede generar datos sinteticos y validar configuracion.
- VRAM estimada: no disponible (no se publica el tamano del modelo ni el consumo de memoria).
- GPU recomendadas: no disponible; la model card no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Entrenamiento multi-GPU: soportado mediante `torchrun --nproc_per_node=N` con backend NCCL.
- Aceleradores DCU: requieren DTK 25.04.2 o superior, o la version recomendada por OneScience para el cluster.
- Entorno: Python 3.11 en conda; instalacion de `onescience[earth-gpu]` o `onescience[earth-dcu]` desde el mirror propio.
- Opciones de despliegue: scripts propios (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StormCast (esta ficha) | Regresion + difusion de residuos | Pronostico regional meso-beta | no disponible | apache-2.0 | Pesos aun no publicados; scripts disponibles |
| Modelos deterministas de pronostico por IA (p. ej. GraphCast, FourCastNet) | Redes deterministas de escala global | Pronostico global | no disponible | variable | Publicos |
| Modelos generativos de difusion para tiempo (p. ej. GenCast) | Difusion pura | Pronostico global por ensembles | no disponible | variable | Publicos |

La comparacion numerica con alternativas no esta disponible en la informacion proporcionada; los modelos citados se incluyen solo como categoria de referencia.

## Limitaciones y advertencias

- Los pesos entrenados no estaban publicados en el momento de la consulta; el repositorio incluye el codigo y la configuracion, pero no un modelo listo para usar.
- Es una reproduccion de la metodologia del paper original de NVIDIA, no el modelo oficial publicado por NVIDIA; los resultados pueden diferir.
- El dataset ERA5 incluido es un slice del completo por limites de tamano, por lo que el reentrenamiento con el slice puede no reproducir el rendimiento del paper.
- Los datos sinteticos generados con `fake_data.py` solo validan el flujo del programa y no representan capacidad de pronostico cientifico.
- No hay metricas de evaluacion publicadas en la model card, por lo que no es posible verificar el rendimiento real.
- El modelo esta especializado en un dominio fisico concreto; no es un modelo de lenguaje y no soporta tareas de texto, codigo ni agentes.
- La calidad del pronostico depende criticamente de la disponibilidad y consistencia del contexto de gran escala y del reanalisis de entrada.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia de los datos ERA5 y de las dependencias de OneScience antes de un despliegue en produccion.
- No se detallan sesgos ni riesgos de alucinacion en el sentido linguistico; en su lugar, existe riesgo de generar estructuras fisicamente inconsistentes si el contexto de gran escala es erroneo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/StormCast
- Dataset ERA5 de OneScience: https://huggingface.co/datasets/OneScience-Group/ERA5
- Paper StormCast (arXiv 2408.10958): https://arxiv.org/abs/2408.10958
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode (demo online): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
