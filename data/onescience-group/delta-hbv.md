# OneScience-Group/Delta-HBV

## Resumen

Delta-HBV es un modelo hidrologico diferenciable e informado por la fisica, con conservacion de masa y aprendizaje dinamico de parametros. Fue propuesto por la Pennsylvania State University y KAUST, y este repositorio de Hugging Face (OneScience-Group/Delta-HBV) es una reproduccion de ingenieria independiente de las especificaciones publicas descritas en el articulo asociado (HESS, 2023). No es un modelo de lenguaje: es un modelo cientifico para simulacion hidrologica de cuencas.

La arquitectura combina una red LSTM que actua como controlador con 16 componentes HBV ejecutados en paralelo, generando parametros beta y gamma dinamicos. Se entrena con forzamiento diario de CAMELS, 35 atributos de cuenca y series de caudal observado. El objetivo es doble: evaluar el rendimiento en cuencas sin aforo (ungauged basins) mediante validacion espacialmente retenida, y valorar la preservacion de tendencias historicas de caudal anual y de crecidas/estiajes.

Es relevante ahora porque aborda un problema abierto en hidrologia: la extrapolacion a regiones sin datos y la evaluacion de impactos del cambio climatico. Al integrar fisica diferenciable con aprendizaje automatico, permite gradientes a traves de un modelo conceptual, algo que los modelos puramente fisicos o puramente caja negra no ofrecen. El repositorio no incluye pesos preentrenados; se distribuye como codigo de entrenamiento e inferencia reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hbrida: LSTM controlador + 16 componentes HBV paralelos (fisica diferenciable) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (series temporales diarias; ventana de inferencia de 730 dias) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y codigo) |
| Licencia | apache-2.0 (repositorio); articulo original CC BY 4.0 |
| Formato de pesos | no disponible (no se incluyen pesos en `weight/`) |

## Arquitectura y entrenamiento

El modelo es un hibrido fisico-diferenciable. Un LSTM procesa el forzamiento diario (precipitacion, temperatura y variables meteorologicas de CAMELS) junto con 35 atributos estaticos de cuenca, y emite parametros que alimentan 16 componentes HBV ejecutados en paralelo. Ademas, el LSTM genera los parametros beta y gamma de forma dinamica, lo que permite adaptar el comportamiento del modelo conceptual a cada cuenca y condicion. La formulacion conserva masa y es diferenciable de extremo a extremo, de modo que el entrenamiento se realiza por descenso de gradiente sobre la serie de caudal observado.

El entrenamiento utiliza forzamiento diario de CAMELS y caudal observado, con una fase de calentamiento (warm-up) de 365 dias antes de optimizar el caudal. La inferencia produce secuencias finitas de 730 dias de caudal y evapotranspiracion, y la evaluacion reporta NSE, RMSE de ET y error de tendencia. No se especifican en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO (no procede en este dominio). El repositorio no incluye checkpoint preentrenado; el articulo no publica uno directamente cargable.

## Capacidades

- Simulacion de caudal diario en cuencas con y sin aforo.
- Prediccion de evapotranspiracion (ET) junto con el caudal.
- Extrapolacion espacial a regiones contiguas retenidas (evaluacion de cuencas no aforadas).
- Evaluacion de preservacion de tendencias historicas: tendencias anuales y de caudales altos/bajos.
- Aprendizaje de parametros fisicos dinamicos (beta y gamma) condicionados por la cuenca y el tiempo.
- Entrenamiento multi-GPU mediante `torchrun` y ejecucion en CPU para configuracion de prueba (smoke).
- Generacion de datos sinteticos de prueba (`scripts/fake_data.py`) para validar el pipeline.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo cientifico de dominio especifico.

## Casos de uso

- Hidrologia de cuencas sin aforo: el modelo permite estimar caudal en cuencas sin estaciones de medida entrenando con cuencas vecinas y evaluando con validacion espacialmente retenida, gracias a su capacidad de extrapolacion basada en atributos de cuenca.
- Prediccion de variables fisicas: genera simultaneamente caudal y evapotranspiracion, util para balances hidricos y estudios de recursos hidricos.
- Evaluacion de tendencias historicas: permite comprobar si el modelo preserva tendencias anuales y de caudales extremos, relevante para estudios de cambio climatico.
- Reproduccion de experimentos cientificos: el repositorio incluye scripts de datos, entrenamiento, inferencia y metricas para replicar el articulo y validar resultados.
- Formacion e investigacion: sirve como base para cursos y trabajos sobre modelos fisicos diferenciables e hibridos LSTM-HBV.
- Integracion en pipelines de investigacion con GPU/DCU: el soporte de `torchrun` permite entrenamiento multiproceso en entornos de calculo cientifico.
- Prototipado con datos sinteticos: `fake_data.py` permite validar el flujo completo antes de disponer de datos CAMELS reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion reporta NSE, RMSE de ET y error de tendencia, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada: no disponible (no se publican el numero de parametros ni el consumo de memoria).
- GPU recomendadas: no disponible; la model card indica usar GPU o DCU cuando esten disponibles.
- CPU: soporta la configuracion de prueba por defecto (smoke).
- Despliegue: scripts de PyTorch (`scripts/train.py`, `scripts/inference.py`); entrenamiento multi-GPU con `torchrun --standalone --nproc_per_node=2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Pesos publicados |
|---|---|---|---|---|---|
| Delta-HBV | Hibrido LSTM + HBV diferenciable | no disponible | no disponible (ventana 730 dias) | apache-2.0 | No |
| HBV clasico | Conceptual fisico | no aplica | no aplica | segun implementacion | no disponible |
| LSTM puro (hidrologia) | Caja negra | no disponible | no disponible | segun implementacion | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No incluye pesos preentrenados: `weight/` esta vacio y el articulo no ofrece un checkpoint directamente cargable; es necesario entrenar desde cero.
- Repositorio de reproduccion independiente: no es la implementacion oficial de los autores.
- Dominio muy especifico (hidrologia); no es un modelo de lenguaje ni de proposito general.
- Depende de datos CAMELS y MODIS, sujetos a sus propias licencias y terminos.
- La evaluacion se limita a las metricas reportadas (NSE, RMSE de ET, error de tendencia); no hay benchmarks publicos en la informacion disponible.
- Riesgo de sesgo por la cobertura geografica de CAMELS; la extrapolacion a cuencas fuera de la distribucion de entrenamiento puede degradarse.
- Licencia apache-2.0 para el repositorio, pero el articulo original es CC BY 4.0 y los datos tienen terminos propios; verificar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/Delta-HBV
- Articulo: https://doi.org/10.5194/hess-27-2357-2023
