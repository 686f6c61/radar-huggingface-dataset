# paradoxailab/pwm-dyn-v0.6-pems07

## Resumen

PWM-Dyn v0.6 (identificador `paradoxailab/pwm-dyn-v0.6-pems07`) es un modelo de prediccion de series temporales espaciotemporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model. Concretamente, es el modelo numero 10 de los 56 publicados de la serie (numeros 01-59) y pertenece a la familia PWM-Dyn, orientada a la prediccion de trafico. El checkpoint incluido en este repositorio esta entrenado sobre el conjunto de datos PEMS07 (Caltrans PeMS District 7, Los Angeles; 883 sensores) y su tarea concreta es predecir los siguientes 12 pasos de trafico.

El modelo es extremadamente compacto: 408.164 parametros totales, con un unico fichero de pesos PyTorch de 1.659.009 bytes. La version v0.6 introduce un cambio respecto a versiones anteriores: se elimino la entrada de climatologia (que segun la model card era la causa de las perdidas de la v0.4). Segun el autor, esta version supera a la v0.3 en PEMS08 y PEMS04, y obtiene los mejores resultados en PEMS04, PEMS07, METR-LA y PEMS-BAY frente a re-ejecuciones de STID, Graph WaveNet y STAEformer.

Su relevancia radica en que propone un modelo de prediccion de trafico de muy bajo coste computacional, con licencia Apache-2.0 y pesos abiertos, lo que facilita su reproduccion y despliegue en entornos con recursos limitados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo aparece como 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de prediccion espaciotemporal; codigo en el repositorio de GitHub del autor) |
| Parametros totales | 408.164 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de prediccion: 12 pasos siguientes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, state dict dentro de un checkpoint con claves `meta`, `weights`, `results`, `cfg`) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo; indica que el codigo de la arquitectura de esta version esta en el repositorio de GitHub de ParadoxAI Lab (`paradox-world-model`) y que la configuracion de entrenamiento se almacena dentro del propio fichero de checkpoint en la clave `cfg`. Por los tags y la descripcion se trata de un modelo de prediccion espaciotemporal para trafico, entrenado sobre PEMS07 (883 sensores de Caltrans PeMS District 7, Los Angeles).

El entrenamiento se realizo el 3 de noviembre de 2026 en un cuaderno de Kaggle (identificador `d0ba070ac4`, version 365009705, fechas 2 y 3 de noviembre de 2026) y el modelo se publico el 17 de noviembre de 2026. El cambio principal de la v0.6 respecto a versiones previas es la eliminacion de la entrada de climatologia, que segun el autor provocaba las perdidas de la v0.4. No se dispone de informacion sobre el numero de tokens o pasos de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO (no aplicables a este tipo de modelo). Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y terminos estan en `DATA_SOURCES.md` del repositorio de GitHub.

## Capacidades

- Prediccion de trafico a 12 pasos siguientes sobre la red de sensores de PEMS07 (883 sensores).
- Modelado espaciotemporal: combina informacion espacial de la red de sensores con la evolucion temporal de las series.
- Prediccion de series temporales en general (pipeline declarado: `time-series-forecasting`).
- Evaluacion mediante la metrica MAE en ParadoxBench-1.1 Track A (resultado registrado: 19.56 con un ensemble de 3 semillas, semillas frescas 100-102; este fichero corresponde a la semilla 100).
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes; es un modelo numerico de series temporales.
- No hay soporte multilingue ni modo de razonamiento (thinking mode).

## Casos de uso

- Prediccion de trafico a corto plazo en Los Angeles: el modelo genera los 12 pasos siguientes de ocupacion o flujo a partir del historico de los 883 sensores de PEMS07, util para sistemas de gestion de trafico que necesitan anticipar congestiones con un horizonte corto.
- Integracion en sistemas de senalizacion adaptativa: al predecir la evolucion del trafico en los proximos pasos, permite ajustar tiempos de semaforo o carriles reversibles en funcion de la demanda prevista.
- Investigacion academica en prediccion espaciotemporal: al ser un modelo de 408.164 parametros con pesos abiertos y licencia Apache-2.0, sirve como linea base reproducible para comparar frente a STID, Graph WaveNet o STAEformer.
- Despliegue en entornos con recursos muy limitados: el checkpoint ocupa 1.659.009 bytes, por lo que puede ejecutarse en CPU o en GPU de gama baja para prototipos y validaciones rapidas.
- Evaluacion en ParadoxBench-1.1 Track A: el modelo esta preparado para ser evaluado en el benchmark del autor, con resultados registrados por semilla y ensemble de 3 semillas.
- Prediccion de series temporales en otros conjuntos de la misma familia: el autor reporta resultados en PEMS08, PEMS04, METR-LA y PEMS-BAY con la misma version v0.6, lo que permite reutilizar la arquitectura en redes de sensores de otras ciudades.
- Analisis de sensibilidad y ablation: al estar la configuracion de entrenamiento en `ck['cfg']` y los registros en `ck['results']`, es util para estudiar el efecto de eliminar la entrada de climatologia frente a versiones anteriores.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es el resultado registrado en ParadoxBench-1.1 Track A (test MAE):

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ParadoxBench-1.1 Track A | MAE (test) | 19.56 | Ensemble de 3 semillas (100-102); este fichero es la semilla 100 |

La model card afirma que la v0.6 supera a la v0.3 en PEMS08 y PEMS04, y que obtiene los mejores resultados en PEMS04, PEMS07, METR-LA y PEMS-BAY frente a re-ejecuciones de STID, Graph WaveNet y STAEformer, pero no se proporcionan en la informacion disponible las cifras concretas de esas comparaciones ni de los benchmarks individuales por conjunto de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 408.164 parametros y un checkpoint de 1.659.009 bytes, el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente, y tambien es viable la ejecucion en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna y en GPUs integradas.
- Opciones de despliegue: el checkpoint se carga con PyTorch (`torch.load`) y `huggingface_hub.hf_hub_download`; el codigo de arquitectura esta en el repositorio de GitHub del autor. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de series temporales de este tamano).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card menciona comparaciones frente a STID, Graph WaveNet y STAEformer en PEMS04, PEMS07, METR-LA y PEMS-BAY, pero no incluye los valores numericos de esos modelos en la informacion disponible. La tabla siguiente recoge unicamente lo que se puede afirmar con los datos proporcionados:

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.6 (PEMS07) | 408.164 | 12 pasos de prediccion | MAE 19.56 en ParadoxBench-1.1 Track A (ensemble 3 semillas) | Apache-2.0 | Pesos en Hugging Face; codigo en GitHub |
| STID | no disponible | no disponible | no disponible (el autor reporta que v0.6 es mejor en PEMS04, PEMS07, METR-LA y PEMS-BAY) | no disponible | no disponible |
| Graph WaveNet | no disponible | no disponible | no disponible (el autor reporta que v0.6 es mejor en PEMS04, PEMS07, METR-LA y PEMS-BAY) | no disponible | no disponible |
| STAEformer | no disponible | no disponible | no disponible (el autor reporta que v0.6 es mejor en PEMS04, PEMS07, METR-LA y PEMS-BAY) | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al estar entrenado sobre PEMS07 (District 7 de Los Angeles), su comportamiento fuera de esa red de sensores o en condiciones de trafico muy distintas no esta documentado.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de entrenamiento; no se documentan intervalos de confianza ni calibracion.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni idiomas; su horizonte de prediccion es de 12 pasos y no se especifica la resolucion temporal ni la ventana de entrada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; los datos de entrenamiento no se incluyen y sus terminos estan en `DATA_SOURCES.md`, por lo que el uso de los datos subyacentes puede estar sujeto a condiciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; la arquitectura no esta descrita en la model card y debe consultarse el repositorio de GitHub; el resultado MAE 19.56 corresponde a un ensemble de 3 semillas y este fichero es solo la semilla 100, por lo que el rendimiento individual puede diferir del reportado; la model card indica que el estado es "reported" y no se incluyen los datos de entrenamiento.
- Posible discrepancia de identificador: la model card usa `PARADOXAIlabs` en las rutas de descarga y enlaces, mientras que el ID del repositorio en Hugging Face es `paradoxailab/pwm-dyn-v0.6-pems07`; conviene verificar el identificador correcto antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.6-pems07
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- Conferencia v0.6: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.6-conference/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#09): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.6-pems03
- Modelo siguiente (#11): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.6-metr-la
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
