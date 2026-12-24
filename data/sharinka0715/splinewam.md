# sharinka0715/splinewam

## Resumen

SplineWAM es un modelo de accion y mundo (world-action model) para robotica de manipulacion, publicado por el autor de Hugging Face `sharinka0715` y presentado en ICLR 2027 con el titulo "SplineWAM: Adaptive Action Horizons for World Action Models via B-Spline Representations". El modelo predice trayectorias de accion representadas mediante curvas B-spline de tolerancia adaptable, lo que permite variar el horizonte de accion (numero de pasos ejecutados por llamada) en funcion del tramo de la trayectoria, en lugar de fijar un horizonte constante.

Se distribuyen dos checkpoints preentrenados y autocontenidos: `splinewam_libero`, evaluado en LIBERO y en LIBERO-Plus zero-shot con un presupuesto de filas H = 12 y una tasa de exito del 74,5 %; y `splinewam_robocasa`, evaluado en las 24 tareas de cocina de RoboCasa con H = 20 y una tasa de exito del 73,5 %. El repositorio ocupa 24,1 GB y se libera bajo licencia Apache-2.0.

Su relevancia radica en que reduce el numero de llamadas al modelo por episodio (26,2 en LIBERO-Plus y 16,3 en RoboCasa) al comprimir la accion en splines, lo que afecta directamente a la latencia de control en bucle cerrado. La arquitectura se apoya en los backbones Wan2.2 / FastWAM, segun indica la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model sobre backbones Wan2.2 / FastWAM (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.pt`, sin variantes GGUF ni AWQ publicadas) |
| Idiomas soportados | no disponible (modelo de control robotico, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) dentro de `checkpoints/weights/`, con `config.yaml` y `dataset_stats.json` por directorio |

## Arquitectura y entrenamiento

SplineWAM es un world-action model orientado a la prediccion de acciones de manipulacion. La innovacion central es la representacion de la trayectoria de accion mediante B-splines con una tolerancia de ajuste configurable: `0.01` (ratio ~1,5) en el checkpoint de LIBERO y `0.08` (ratio ~1,5) en el de RoboCasa. Esta parametrizacion define un horizonte de accion adaptativo, de modo que el modelo ejecuta un numero variable de pasos por inferencia (presupuesto de filas H = 12 en LIBERO-Plus y H = 20 en RoboCasa) dependiendo de la geometria de la trayectoria.

El codigo de evaluacion expone el parametro `--exec-bsp-steps`, que fija cuantos pasos de la spline se ejecutan por llamada al policy client. Los checkpoints incorporan estadisticas de normalizacion propias (`dataset_stats.json`), lo que permite evaluar sin recalcularlas sobre el dataset de destino. No se dispone de informacion sobre el numero de tokens o trayectorias de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO. La model card indica que los pesos derivan de los backbones Wan2.2 y FastWAM y que la licencia Apache-2.0 se mantiene por coherencia con esos componentes.

## Capacidades

- Prediccion de acciones de manipulacion robotica en entornos simulados de tipo LIBERO y RoboCasa.
- Representacion de trayectorias mediante B-splines con tolerancia de ajuste configurable y horizonte de accion adaptativo.
- Evaluacion zero-shot en LIBERO-Plus, segun la tabla de resultados publicada por el autor.
- Ejecucion por presupuesto de filas (`exec-bsp-steps`), que controla cuantos pasos se despliegan por llamada al modelo.
- Integracion cliente-servidor mediante `experiments/fastwam_model_client.py` con workers de simulacion (`simulation/run.py`).
- Soporte de configuracion de retardo (`--min-delay`, `--max-delay`) para evaluar el efecto de la latencia en el bucle cerrado.
- No se documentan capacidades de generacion de texto, vision general, tool calling, agentes conversacionales ni multilingue.

## Casos de uso

- Control de manipulacion en brazos roboticos simulados: el modelo sirve como politica que traduce observaciones del entorno en comandos de accion, ejecutando H pasos por llamada gracias a la representacion B-spline, lo que reduce la frecuencia de inferencia necesaria.
- Evaluacion comparativa de politicas en LIBERO-Plus: el checkpoint `splinewam_libero` permite reproducir la tasa de exito del 74,5 % zero-shot como linea base frente a otras politicas de manipulacion.
- Benchmarking en tareas de cocina con RoboCasa: el checkpoint `splinewam_robocasa` cubre las 24 tareas de cocina de la suite y sirve para medir generalizacion en entornos con objetos y disposiciones variables.
- Investigacion sobre horizontes de accion adaptativos: el parametro de tolerancia de ajuste (`0.01` frente a `0.08`) y el presupuesto `exec-bsp-steps` permiten estudiar el compromiso entre precision de trayectoria y numero de llamadas por episodio.
- Estudio de latencia en control en tiempo real: los parametros `--min-delay` y `--max-delay` del cliente permiten simular retardos de comunicacion y medir su impacto en la tasa de exito.
- Generacion de trayectorias suaves para posprocesado: al estar parametrizadas como B-splines, las salidas del modelo pueden remuestrearse o suavizarse antes de enviarse al controlador de bajo nivel.

## Benchmarks y rendimiento

| Checkpoint | Benchmark | Tolerancia de ajuste | Presupuesto H | Tasa de exito | Llamadas por episodio |
|---|---|---|---|---|---|
| `splinewam_libero` | LIBERO / LIBERO-Plus (zero-shot) | `0.01` (ratio ~1,5) | 12 | 74,5 % (LIBERO-Plus) | 26,2 |
| `splinewam_robocasa` | RoboCasa (24 tareas de cocina) | `0.08` (ratio ~1,5) | 20 | 73,5 % | 16,3 |

No se han publicado en la informacion disponible resultados adicionales (por ejemplo, desglose por tarea, ablaciones de tolerancia ni comparativas numericas frente a otras politicas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 24,1 GB en total, pero reparte dos checkpoints independientes y no se detalla el tamano de cada uno ni el consumo en ejecucion.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado es un policy client en Python (`experiments/fastwam_model_client.py`) conectado a workers de simulacion (`simulation/run.py`) mediante un puerto (`--model-port 5558`) y un fichero con la direccion maestra. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como medidas absolutas; si se publica el numero de llamadas por episodio (26,2 en LIBERO-Plus y 16,3 en RoboCasa), que es una proxy directa de la carga de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye alternativas comparables con parametros, contexto, rendimiento y licencia para contrastar frente a SplineWAM.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: en un world-action model el fallo se manifiesta como trayectorias erroneas o inseguras, no como texto inventado; la model card no reporta analisis de fallos.
- Ambito de aplicacion restringido: los checkpoints estan especializados en LIBERO / LIBERO-Plus y RoboCasa (24 tareas de cocina); no hay evidencia de transferencia a robots fisicos ni a otras suites.
- Sin datos de entrenamiento publicados: no se conoce el volumen de trayectorias, la composicion del dataset ni el procedimiento de optimizacion, lo que dificulta evaluar la cobertura de dominios.
- Licencia: Apache-2.0, permisiva para uso comercial, pero heredada de los backbones Wan2.2 / FastWAM; conviene verificar las condiciones de esos componentes antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion independiente de la comunidad sobre los checkpoints.
- Formato de pesos en `.pt` sin cuantizaciones publicadas: el despliegue en hardware limitado exigiria conversion propia y no documentada.
- La evaluacion depende de infraestructura de simulacion externa (workers y fichero de direccion maestra); no es un pipeline de inferencia autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sharinka0715/splinewam
- Paper (arXiv:2609.39873): https://arxiv.org/abs/2609.39873
- Pagina del proyecto: https://splinewam.github.io/
- Codigo: https://github.com/splinewam/splinewam
