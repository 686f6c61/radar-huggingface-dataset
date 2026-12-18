# sharinka0715/splinewam

## Resumen

SplineWAM es un modelo de accion-mundo (world-action model) para robotica de manipulacion desarrollado por un equipo academico (Guo, Han, Li, Sun, Li, Wang, Lai, Zhang, Li y Liu) y presentado en ICLR 2027. Su propuesta central es representar las trayectorias de accion mediante curvas B-spline, lo que permite adaptar dinamicamente el horizonte de accion (el numero de pasos que el modelo predice y ejecuta en cada llamada) en lugar de fijar un horizonte constante. El modelo se apoya en los backbones Wan2.2 y FastWAM, y se distribuye como checkpoints preentrenados para dos entornos de simulacion: LIBERO / LIBERO-Plus y RoboCasa.

La relevancia practica del modelo radica en que reduce el numero de llamadas al policy por episodio manteniendo tasas de exito competitivas: con un presupuesto de filas desplegadas de H = 12 en LIBERO-Plus alcanza un 74,5% de exito sincrono con 26,2 llamadas por episodio, y con H = 20 en RoboCasa (24 tareas de cocina) obtiene un 73,5% con 16,3 llamadas por episodio. Ademas, el repositorio incluye soporte para ejecucion asincrona con JP-RTC (real-time chunking), lo que resulta relevante para despliegues reales donde la latencia de inferencia no se puede despreciar.

El modelo se publica bajo licencia Apache-2.0, lo que facilita su uso comercial y su integracion en pipelines de investigacion y produccion. No es un modelo de lenguaje: su dominio es el control de robots manipuladores, por lo que las secciones de esta ficha se adaptan a ese ambito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model sobre backbones Wan2.2 / FastWAM, con representacion de acciones mediante B-splines |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion configurable: H = 12 en LIBERO-Plus, H = 20 en RoboCasa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`checkpoints/weights/*.pt`), acompanado de `config.yaml` y `dataset_stats.json` |

## Arquitectura y entrenamiento

SplineWAM es un world-action model, es decir, un modelo que combina la prediccion del estado futuro del entorno (world model) con la generacion de acciones de control (action model). La innovacion principal es la parametrizacion de las trayectorias de accion como curvas B-spline: en lugar de predecir una secuencia discreta de acciones de longitud fija, el modelo ajusta una curva con una tolerancia de ajuste configurable (0,01 con ratio ~1,5 en LIBERO-Plus; 0,08 con ratio ~1,5 en RoboCasa) y despliega un numero variable de filas de accion (H = 12 y H = 20 respectivamente). Este esquema de horizonte adaptativo permite al modelo ejecutar bloques de accion mas largos cuando la trayectoria es suave y reducir el horizonte cuando se requiere precision.

El modelo se construye sobre los backbones Wan2.2 y FastWAM, y se evalua en dos benchmarks de manipulacion: LIBERO / LIBERO-Plus (incluyendo evaluacion zero-shot en LIBERO-Plus) y RoboCasa con 24 tareas de cocina. El repositorio de codigo asociado (`github.com/splinewam/splinewam`) proporciona el cliente de politica (`experiments/fastwam_model_client.py`) y los workers de simulacion (`simulation/run.py`). No se dispone en la informacion proporcionada de datos sobre el numero de tokens o episodios de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

Una innovacion tecnica destacable es el soporte de ejecucion asincrona mediante JP-RTC (real-time chunking), con parametros como `--rtc-n-hard 4`, `--rtc-n-soft 4` y `--rtc-raw-space-lambda-rel 1e-3`, que permiten solapar la inferencia del modelo con la ejecucion del robot en un rango de retardo (`--min-delay 2 --max-delay 4`). Esto es especialmente relevante para despliegues fisicos donde el tiempo de computo del policy no es despreciable.

## Capacidades

- Control de robots manipuladores en entornos simulados de manipulacion (LIBERO, LIBERO-Plus, RoboCasa).
- Prediccion de trayectorias de accion mediante representaciones B-spline con horizonte adaptativo.
- Evaluacion zero-shot en LIBERO-Plus, lo que indica capacidad de generalizacion a variantes del entorno no vistas durante el entrenamiento.
- Ejecucion sincrona y asincrona: el cliente de politica admite ambos modos, con soporte de real-time chunking (JP-RTC) para el modo asincrono.
- World modeling: prediccion del estado futuro del entorno como parte del proceso de generacion de acciones.
- Soporte multi-tarea en RoboCasa (24 tareas de cocina) con un unico checkpoint por benchmark.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes conversacionales.

## Casos de uso

- Investigacion en manipulacion robotica: el modelo sirve como linea base reproducible para comparar metodos de horizonte adaptativo en LIBERO y RoboCasa, gracias a los checkpoints preentrenados y al codigo de evaluacion publicados.
- Despliegue en simulacion de tareas de cocina: con el checkpoint `splinewam_robocasa` se pueden ejecutar las 24 tareas de RoboCasa con 16,3 llamadas por episodio, lo que reduce el coste computacional frente a politicas que consultan al modelo en cada paso.
- Evaluacion zero-shot en variantes de entorno: el checkpoint `splinewam_libero` permite medir la robustez del modelo en LIBERO-Plus sin reentrenamiento, util para validar generalizacion antes de pasar a un robot real.
- Control en tiempo real con latencia variable: el modo asincrono con JP-RTC (`--min-delay 2 --max-delay 4`) esta pensado para escenarios donde la inferencia del modelo tarda mas que el periodo de control del robot, solapando computo y ejecucion.
- Generacion de trayectorias suaves para robots de bajo coste: la representacion B-spline produce curvas continuas y derivables, adecuadas para controladores que requieren suavidad en las consignas de posicion.
- Benchmarking de world-action models: el modelo y sus scripts de evaluacion permiten comparar arquitecturas alternativas bajo el mismo protocolo (mismo `--exec-bsp-steps`, mismos retardos, mismo presupuesto de llamadas).
- Prototipado de pipelines de investigacion en robotica: el formato de checkpoint autocontenido (`--run-dir` con `config.yaml`, `dataset_stats.json` y pesos `.pt`) simplifica la integracion en experimentos nuevos sin reconfigurar el entorno.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes:

| Checkpoint | Benchmark | Tolerancia de ajuste | Presupuesto desplegado | Tasa de exito sincrona | Llamadas / episodio |
|---|---|---|---|---|---|
| `splinewam_libero/` | LIBERO / LIBERO-Plus (zero-shot) | 0,01 (ratio ~1,5) | H = 12 | 74,5% (LIBERO-Plus) | 26,2 |
| `splinewam_robocasa/` | RoboCasa (24 tareas de cocina) | 0,08 (ratio ~1,5) | H = 20 | 73,5% | 16,3 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos benchmarks, ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no indica el tamano de los checkpoints ni el consumo de memoria.
- GPU recomendadas: no disponible. Al estar construido sobre los backbones Wan2.2 / FastWAM, se recomienda consultar los requisitos de dichos backbones, pero no se especifican en la informacion proporcionada.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el modelo se sirve mediante el cliente de politica del repositorio (`experiments/fastwam_model_client.py`) conectado a workers de simulacion (`simulation/run.py`), con comunicacion por puerto (`--model-port 5558`) y fichero de direccion del maestro (`--master-addr-file`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. El modo asincrono con JP-RTC sugiere que la inferencia puede superar el periodo de control en algunos casos, pero no se dan cifras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria (world-action models con horizonte adaptativo) ni de sus resultados en LIBERO o RoboCasa. Los backbones Wan2.2 y FastWAM se citan como base arquitectonica, pero no se ofrecen metricas comparativas. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Modelo de dominio especifico: solo aplica a control de robots manipuladores en los entornos para los que se publican checkpoints (LIBERO / LIBERO-Plus y RoboCasa). No es un modelo de lenguaje ni de proposito general.
- Evaluacion exclusivamente en simulacion: los resultados reportados (74,5% y 73,5%) corresponden a entornos simulados; no hay evidencia en la informacion disponible de transferencia a robots reales.
- Ausencia de datos de entrenamiento: no se especifican el numero de episodios, la composicion del dataset ni el regimen de entrenamiento, lo que dificulta evaluar sesgos o cobertura de casos limite.
- Riesgo de alucinacion en world modeling: como todo world model, las predicciones del estado futuro pueden divergir del estado real en situaciones fuera de distribucion; el modo asincrono con retardos variables anade riesgo si la prediccion y la ejecucion se desincronizan.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se indica que la licencia es consistente con los backbones subyacentes Wan2.2 / FastWAM; conviene verificar las condiciones de dichos backbones antes de un despliegue comercial.
- Dependencia de infraestructura de evaluacion: el uso del modelo requiere levantar workers de simulacion y un cliente de politica con comunicacion por red, lo que anade complejidad de despliegue frente a un modelo de inferencia directa.
- Repositorio con cero descargas y cero likes en el momento de la consulta: el modelo es muy reciente (creado en diciembre de 2026) y no cuenta aun con validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sharinka0715/splinewam
- Paper (arXiv): https://arxiv.org/abs/2609.39873
- Project page: https://splinewam.github.io/
- Codigo: https://github.com/splinewam/splinewam
