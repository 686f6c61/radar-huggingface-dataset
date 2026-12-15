# paradoxailab/pwm-dyn-v0.6-pems03

## Resumen

PWM-Dyn v0.6 (variante PEMS03) es un modelo de prediccion de series temporales espacio-temporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model, concretamente el modelo numero 9 de 56 publicados (numeracion de serie 01-59). Resuelve el problema de forecasting de trafico a corto plazo: predice los siguientes 12 pasos temporales a partir de datos de 358 sensores de la red Caltrans PeMS District 3 (PEMS03).

Se trata de un modelo pequeno, de 340.964 parametros, entrenado en un notebook de Kaggle y publicado bajo licencia Apache-2.0. Su relevancia radica en que, segun los registros del autor, supera a lineas base establecidas como STID, Graph WaveNet y STAEformer en PEMS04, PEMS07, METR-LA y PEMS-BAY, y obtiene un MAE de 14.34 en el track A de ParadoxBench-1.1 (ensemble de 3 semillas, con esta ficha correspondiente a la semilla 100). El cambio principal de esta version respecto a v0.4 es la eliminacion de la entrada de climatologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo espacio-temporal de prediccion; codigo en repositorio GitHub del autor) |
| Parametros totales | 340.964 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (predice 12 pasos hacia delante) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numerico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`, `torch.load` con `weights_only=False`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna; indica que el codigo de la arquitectura de esta version esta en el repositorio de GitHub del autor y que la configuracion de entrenamiento se almacena dentro del propio fichero (`ck['cfg']`). El modelo pertenece a la familia PWM-Dyn, orientada a prediccion espacio-temporal, y esta especializado en forecasting de trafico sobre la red de 358 sensores de PEMS03 (Caltrans PeMS District 3).

El entrenamiento se realizo el 2-3 de noviembre de 2026 en un notebook de Kaggle (identificador `d0ba070ac4`, version 365009705) y el modelo se publico el 17 de noviembre de 2026. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un modelo de forecasting numerico). El cambio registrado en v0.6 respecto a v0.4 es la eliminacion de la entrada de climatologia, lo que segun el autor mejora los resultados frente a v0.3 en PEMS08 y PEMS04.

## Capacidades

- Prediccion de trafico a corto plazo: genera los siguientes 12 pasos temporales para 358 sensores de PEMS03.
- Forecasting espacio-temporal sobre grafos de sensores (redes de trafico).
- Inferencia en PyTorch: el checkpoint se carga con `torch.load` y expone `meta`, `weights`, `results` y `cfg`.
- Reproducibilidad: el fichero incluye los resultados registrados, el texto del record y los logs de ejecucion.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes; es un modelo puramente numerico de series temporales.

## Casos de uso

- Gestion de trafico en tiempo real: el modelo predice los 12 pasos siguientes de 358 sensores de la red PeMS District 3, lo que permite a los operadores anticipar congestiones y activar medidas de regulacion.
- Sistemas de informacion al conductor: integrado en paneles o apps de navegacion, puede alimentar estimaciones de tiempo de viaje a corto plazo en corredores monitorizados.
- Planificacion de senalizacion adaptativa: los forecasts a 12 pasos sirven como entrada para ajustar ciclos de semaforos en funcion de la demanda prevista.
- Deteccion de anomalias en sensores: comparar la prediccion con la observacion real permite identificar sensores averiados o eventos inusuales en la red.
- Investigacion en forecasting espacio-temporal: al ser un modelo pequeno (340.964 parametros) y con codigo abierto, es util como linea base reproducible para comparar nuevos metodos.
- Evaluacion comparativa con lineas base: los resultados registrados frente a STID, Graph WaveNet y STAEformer permiten usarlo como referencia en estudios de PEMS04, PEMS07, METR-LA y PEMS-BAY.
- Prototipado rapido en entornos con recursos limitados: su tamano reducido permite entrenar y ejecutar experimentos en un portatil o en notebooks de Kaggle.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los siguientes:

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ParadoxBench-1.1 Track A (PEMS03) | MAE | 14.34 | Ensemble de 3 semillas (100-102); este fichero es la semilla 100 |

Segun la model card, el modelo supera a v0.3 en PEMS08 y PEMS04, y es el mejor en PEMS04, PEMS07, METR-LA y PEMS-BAY frente a re-ejecuciones de STID, Graph WaveNet y STAEformer. No se proporcionan las cifras concretas de esas comparaciones en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el checkpoint ocupa 1.391.617 bytes (aproximadamente 1,3 MB) y el modelo tiene 340.964 parametros.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problemas. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU (portatiles, Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: PyTorch nativo (`torch.load`), con descarga via `huggingface_hub`. No se dispone de exportaciones a ONNX, TorchScript ni formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.6 PEMS03 | 340.964 | 12 pasos | MAE 14.34 (ParadoxBench-1.1 Track A) | Apache-2.0 | Hugging Face |
| STID | no disponible | no disponible | Superado por PWM-Dyn v0.6 segun el autor (sin cifras) | no disponible | linea base academica |
| Graph WaveNet | no disponible | no disponible | Superado por PWM-Dyn v0.6 segun el autor (sin cifras) | no disponible | linea base academica |
| STAEformer | no disponible | no disponible | Superado por PWM-Dyn v0.6 segun el autor (sin cifras) | no disponible | linea base academica |

No se dispone de cifras detalladas de parametros, contexto ni rendimiento de las lineas base en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en PEMS03 (358 sensores de Caltrans PeMS District 3); su uso en otras redes requiere reentrenamiento o validacion previa.
- El horizonte de prediccion es fijo de 12 pasos; no se documenta soporte para horizontes mayores.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes, y el tamano reportado es 0.0 GB (aunque el fichero pesa 1,3 MB), lo que sugiere una publicacion muy reciente y sin validacion externa.
- El resultado de MAE 14.34 corresponde a un ensemble de 3 semillas; el fichero publicado es solo la semilla 100, por lo que su rendimiento individual puede diferir.
- No se detalla la arquitectura ni los datos de entrenamiento en la model card; hay que consultar el repositorio de GitHub y DATA_SOURCES.md para reproducir o auditar el modelo.
- Los datos de entrenamiento no se incluyen; sus fuentes y terminos estan en DATA_SOURCES.md.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias.
- No hay informacion sobre sesgos, alucinacion (no aplica en sentido generativo) ni comportamiento fuera de la distribucion de PEMS03.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.6-pems03
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- Documento de la version: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.6-conference/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (PEMS04): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.6-pems04
- Modelo siguiente (PEMS07): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.6-pems07
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Web del autor: https://paradoxailab.com
