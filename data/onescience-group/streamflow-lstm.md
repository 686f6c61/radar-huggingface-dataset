# OneScience-Group/Streamflow-LSTM

## Resumen

Streamflow-LSTM es una reproduccion de ingenieria del metodo de prediccion de caudal fluvial mediante redes LSTM especificas por estacion de aforo propuesto por Hunt et al. (2022) en *Hydrology and Earth System Sciences*. El modelo, publicado por OneScience-Group, toma secuencias meteorologicas e hidrologicas de seis horas de los siete dias previos (28 pasos temporales con 23 variables cada uno) y genera 40 horizontes de prediccion de seis horas, equivalentes a diez dias, para diez estaciones del oeste de Estados Unidos.

El modelo original fue desarrollado por investigadores de la Universidad de Reading, el ECMWF, la Universidad de Loughborough y el UK Centre for Ecology and Hydrology. La contribucion de este repositorio es una implementacion reproducible en PyTorch del flujo completo de entrenamiento, inferencia y evaluacion, con soporte para entrenamiento multi-GPU mediante `torchrun` y ejecucion en GPUs y aceleradores DCU.

Es relevante porque la hidrologia operativa necesita modelos de prediccion a medio plazo que superen a las lineas base de persistencia y GloFAS, y porque el repositorio hace explicito un protocolo de datos (`10x28x23x40`) que facilita la validacion de ingenieria sin filtrar observaciones futuras en las entradas de prediccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM apilada especifica por estacion (gauge-specific stacked LSTM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 28 pasos temporales de 6 horas (7 dias) con 23 variables por paso |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`); no se distribuyen pesos oficiales |

## Arquitectura y entrenamiento

La arquitectura es una LSTM apilada entrenada de forma independiente para cada una de las diez estaciones. La entrada tiene forma `[B, 28, 23]`: 28 pasos de seis horas que cubren los siete dias previos y 23 variables meteorologicas e hidrologicas por paso, promediadas por cuenca. La salida son 40 pasos de seis horas (diez dias) de caudal en `m3 s-1`. En modo paper se emplean 50 unidades ocultas, 100 miembros de conjunto por estacion con inicializaciones aleatorias y seleccion de los cinco mejores miembros segun NSE de validacion; en modo por defecto se seleccionan los dos mejores.

El entrenamiento usa error cuadratico medio (MSE), optimizador Adam con tasa de aprendizaje 0.001 y dropout de 0.1 por miembro. Los datos del paper combinan ERA5, IFS, GloFAS y USGS para las diez estaciones. El repositorio incluye datos sinteticos deterministas que conservan el protocolo `[B,28,23]` y los 40 horizontes, pero reducen el numero de muestras de entrenamiento, validacion y prediccion. El caudal observado se congela tras el instante de emision en las entradas de prediccion para evitar fuga de observaciones futuras. No se documenta el numero total de tokens ni un proceso de RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Prediccion de caudal fluvial a diez dias con resolucion de seis horas para diez estaciones concretas del oeste de Estados Unidos.
- Aprendizaje temporal independiente por estacion, lo que permite capturar regimenes hidrologicos locales.
- Generacion de conjuntos (ensembles) mediante multiples inicializaciones aleatorias y seleccion por NSE de validacion.
- Promediado de miembros para mejorar la robustez de la prediccion.
- Evaluacion integrada con metricas KGE (incluyendo sus componentes de correlacion, variabilidad y sesgo), NSE y RMSE a horizontes de dos, cinco y ocho dias.
- Comparacion con lineas base de persistencia en el instante de emision y con un proxy sintetico de GloFAS.
- Entrenamiento distribuido multi-GPU y multi-nodo con `torchrun`, consolidando todos los miembros y estaciones en un unico checkpoint.
- Inferencia que valida la version de formato y el orden de las diez estaciones antes de restaurar los miembros.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito; no es un modelo generativo de proposito general.

## Casos de uso

- Prediccion operativa por estacion: generar 40 horizontes de seis horas para una de las diez estaciones cubiertas, usando las 28 observaciones previas de 23 variables; adecuado porque el modelo esta especializado en ese regimen hidrologico concreto.
- Experimentos de conjuntos hidrologicos: lanzar 100 miembros por estacion, seleccionar los cinco mejores por NSE de validacion y promediar sus predicciones para reducir la varianza del pronostico.
- Validacion de ingenieria local: ejecutar el flujo completo con datos sinteticos que respetan el protocolo `10x28x23x40` para verificar que la canalizacion de datos, el entrenamiento y la evaluacion funcionan antes de usar datos reales.
- Integracion en pipelines de investigacion: usar los puntos de entrada de generacion de datos, entrenamiento, inferencia, evaluacion y visualizacion para reproducir el metodo de Hunt et al. y comparar con persistencia y GloFAS.
- Entrenamiento a escala en cluster: distribuir tareas de estacion y miembro con `torchrun` en ocho procesos y consolidar un unico `streamflow_lstm.pt` para su despliegue posterior.
- Evaluacion comparativa de modelos hidrologicos: calcular KGE, NSE y RMSE a dos, cinco y ocho dias y generar la figura comparativa `comparison.png` para informes tecnicos.
- Verificacion en hardware no NVIDIA: ejecutar el flujo en aceleradores DCU con DTK 25.04.2 o superior, util en entornos de computacion cientifica con infraestructura heterogenea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los datos sinteticos del repositorio validan unicamente la ingenieria y no representan el rendimiento del paper. No se proporcionan valores numericos de KGE, NSE ni RMSE para las diez estaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es una LSTM pequena (50 unidades ocultas en modo paper) y probablemente quepa en GPUs de consumo, pero no se documenta una cifra.
- GPU recomendadas: se recomienda GPU o DCU para el conjunto a escala del paper; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por el tamano de la red es plausible, pero no hay datos oficiales.
- CPU: valida para comprobaciones de conectividad con la configuracion de muestra pequena por defecto.
- DCU: requiere DTK 25.04.2 o superior, o la version recomendada por OneScience para el cluster actual.
- Opciones de despliegue: ejecucion directa con los scripts del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Streamflow-LSTM (OneScience-Group) | LSTM apilada por estacion | no disponible | 28 pasos x 23 variables | Apache 2.0 | Repositorio con codigo; sin pesos oficiales |
| Metodo original de Hunt et al. (2022) | LSTM por estacion | no disponible en la informacion | 7 dias previos, 40 horizontes | no disponible | Publicacion cientifica; sin pesos directamente cargables |
| GloFAS (linea base) | Modelo hidrologico global | no aplica | no disponible | no disponible | Servicio operativo; usado como referencia sintetica en el repositorio |
| Persistencia (linea base) | Pronostico naive | no aplica | no disponible | no aplica | Referencia en la evaluacion del repositorio |

No se dispone de datos numericos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye pesos oficiales preentrenados; `weight/` solo contiene una nota de estado. Cualquier checkpoint local no debe presentarse como oficial.
- Los datos incluidos son sinteticos y deterministas; validan la ingenieria, no el rendimiento cientifico del paper.
- El modelo cubre unicamente diez estaciones del oeste de Estados Unidos; no generaliza a otras cuencas sin reentrenamiento.
- La prediccion esta limitada a diez dias y a resolucion de seis horas; no ofrece horizontes mas largos ni resolucion subdiaria.
- Riesgo de fuga de observaciones futuras si no se respeta el congelado del caudal observado tras el instante de emision; el repositorio lo implementa, pero debe verificarse en adaptaciones.
- No hay informacion sobre sesgos, tasas de alucinacion (no aplica a un modelo de regresion) ni evaluacion multilingue.
- La licencia Apache 2.0 permite uso comercial, pero al ser una reproduccion de un metodo publicado conviene revisar los terminos de las fuentes de datos originales (ERA5, IFS, GloFAS, USGS).
- No se documentan requisitos de VRAM, latencia ni throughput, lo que dificulta planificar despliegues en produccion.
- La documentacion esta en ingles y el modelo no procesa lenguaje natural; el campo de idiomas se refiere a la documentacion.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/Streamflow-LSTM
- Paper de referencia (Hunt et al., 2022, HESS): https://doi.org/10.5194/hess-26-5449-2022
- OneCode (entorno de programacion AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
