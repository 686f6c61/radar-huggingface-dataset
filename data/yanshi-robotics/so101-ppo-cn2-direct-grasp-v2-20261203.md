# yanshi-robotics/so101-ppo-cn2-direct-grasp-v2-20261203

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de artefactos de aprendizaje por refuerzo (RL) para el control de un robot manipulador SO-101 de bajo coste en una tarea de equilibrio de pelota de ping-pong sobre raqueta. Lo desarrolla Yanshi Robotics como parte del proyecto abierto Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real (temporada 1, episodios 29 a 36) y se publica como controlador "canónico congelado" junto con mapeadores de visión monoculares.

El nucleo del paquete es `controller_v2.pt`, un actor PPO entrenado durante 30,72 millones de pasos en una GPU Colab L4 que mapea una observacion de 34 dimensiones a cinco objetivos delta de brazo. Se complementa con dos alternativas de percepcion visual: un mapeador cuadratico normalizado de 14 parametros (`poly2_mapper.json`, latencia cero) y un estimador MLP de 3 fotogramas y 40.000 parametros (`estimator_v2.pt`).

Es relevante ahora porque documenta un flujo completo de sim2real para robotica de bajo coste con evaluacion ciega por pares y checksums SHA-256 canonicos, lo que facilita la reproducibilidad. El repositorio pesa 0,1 GB y la licencia es Apache 2.0. No es un modelo generativo: no procesa lenguaje ni imagenes en el sentido de los LLM, sino que produce acciones de control a partir de observaciones de estado o de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor PPO (red neuronal para control de robot); estimador MLP de 3 fotogramas; mapeador cuadratico monocular |
| Parametros totales | No disponible de forma agregada; `controller_v2.pt` ~595 KB, `estimator_v2.pt` ~40.000 parametros (~163 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (observacion de 34 dimensiones por paso; estimador usa 3 fotogramas) |
| Tipos de cuantizacion | No disponible (pesos PyTorch nativos) |
| Idiomas soportados | No aplica (modelo de control robotico, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y JSON para el mapeador |

## Arquitectura y entrenamiento

El controlador principal es un actor de PPO entrenado con 30,72 millones de pasos en una GPU Colab L4 bajo el identificador `cn2_v2_seed1`. Recibe una observacion de 34 dimensiones y emite cinco objetivos delta para el brazo del SO-101, en la tarea de equilibrio de pelota de ping-pong sobre raqueta con agarre directo de la goma "YINHE CN-2 CS". El entrenamiento se realiza en MuJoCo con un entorno de simulacion (`ClampedEnv`) y un pipeline de aleatorizacion de dominio (DR) con niveles nominal (DR=0.0), realista (DR=0.5) y extremo (DR=1.0), orientado a transferencia sim2real.

La capa de percepcion ofrece dos vias. La principal es un mapeador cuadratico normalizado de 14 parametros (`poly2_mapper.json`) que transforma observaciones monoculares de goma roja en estimaciones sin latencia. La secundaria es un estimador MLP de 40.000 parametros que consume 3 fotogramas (`estimator_v2.pt`). El paquete incluye un manifiesto con checksums SHA-256 (`MANIFEST.json`) y resultados de evaluacion ciega por pares (`paired_clamped_eval.json`, `blind_eval_summary.json`), lo que aporta trazabilidad al release.

## Capacidades

- Control de equilibrio de pelota de ping-pong sobre raqueta con un brazo SO-101 mediante politicas PPO.
- Agarre directo de la goma de la raqueta ("YINHE CN-2 CS") como parte de la tarea.
- Percepcion monocular de la pelota mediante mapeador cuadratico (latencia cero) o estimador MLP de 3 fotogramas.
- Robustez a aleatorizacion de dominio: evaluacion a niveles DR=0.0, DR=0.5 y DR=1.0.
- Despliegue en simulacion (MuJoCo) y en hardware real a traves del arnes web STANDBY / SIM / REAL.
- Verificacion de integridad de pesos mediante checksums SHA-256 canonicos.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni capacidades multilingues; es un controlador robotico especializado.

## Casos de uso

- Equilibrio de pelota en robot SO-101 real: el controlador `controller_v2.pt` se carga en el arnes `so101-balance-harness` y emite objetivos delta de brazo a partir de observaciones de estado para mantener la pelota sobre la raqueta.
- Investigacion en sim2real: el paquete permite reproducir el pipeline de entrenamiento PPO en MuJoCo y evaluar la transferencia a hardware con los niveles de aleatorizacion de dominio documentados.
- Benchmarking de percepcion monocular: comparar `poly2_mapper.json` (latencia cero) frente a `estimator_v2.pt` (MLP de 3 fotogramas) en terminos de error de posicion y tasa de exito, usando `paired_clamped_eval.json`.
- Docencia y divulgacion en robotica de bajo coste: el proyecto Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real sirve como caso practico de RL aplicado a un brazo economico con flujo completo de entrenamiento, evaluacion y despliegue.
- Validacion de integridad de releases: el `MANIFEST.json` con checksums SHA-256 permite verificar que los pesos descargados coinciden con la version canonica antes de desplegarlos en produccion o laboratorio.
- Prototipado de controladores alternativos: el repositorio conserva artefactos historicos en `ppo/`, `vision_models/` y `eval_200ep/`, utiles para comparar etapas de entrenamiento o iterar sobre nuevas politicas.

## Benchmarks y rendimiento

Evaluacion ciega offline en simulacion MuJoCo (`ClampedEnv`, 200 episodios por configuracion):

| Politica / modo de vision | DR=0.0 (nominal) | DR=0.5 (realista) | DR=1.0 (extremo) | Error a DR=0.5 / recorte de muneca |
|---|---:|---:|---:|---|
| Estado oracle | 100,0 % | 100,0 % | 93,0 % | — / 0,00 % |
| Monocular `Poly2Mapper` (por defecto) | 100,0 % (1,75 mm) | 92,0 % (184/200) | 65,5 % | 5,11 mm / 0,00 % |
| Monocular `EstimatorV2` (MLP 3 fotogramas) | 100,0 % (3,61 mm) | 92,0 % (184/200) | 65,0 % | 4,31 mm / 0,00 % |

Nota del autor: estas metricas son benchmarks offline en simulacion con agarre clampado; la aceptacion fisica en el SO-101 de 5 V (20 ejecuciones reales) la realiza el operador por separado.

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos son muy pequenos (`controller_v2.pt` ~595 KB, `estimator_v2.pt` ~163 KB), por lo que la inferencia cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: el entrenamiento se realizo en una GPU Colab L4; para inferencia basta una GPU integrada o cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior).
- Cabe en GPU consumer: si, con margen amplio; tambien es viable en CPU para el controlador y el mapeador.
- Opciones de despliegue: el repositorio proporciona el arnes web `so101-balance-harness` (http://127.0.0.1:8180) con modos STANDBY / SIM / REAL, gestionado con `uv`. No se documentan opciones vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma numerica; el mapeador `Poly2Mapper` se describe como de latencia cero por su naturaleza algebraica, mientras que el estimador MLP anade el coste de procesar 3 fotogramas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros controladores RL comparables para el SO-101 ni metricas de terceros en la misma tarea.

## Limitaciones y advertencias

- Es un controlador especializado en una unica tarea (equilibrio de pelota con agarre directo de goma "YINHE CN-2 CS"); no generaliza a otras tareas ni objetos sin reentrenamiento.
- Las metricas publicadas son de simulacion offline (`ClampedEnv`); la validacion en hardware real la realiza el operador y no se incluye en la model card.
- El rendimiento cae de forma notable en el regimen extremo (DR=1.0): 65,5 % con `Poly2Mapper` y 65,0 % con `EstimatorV2`, frente al 100 % del estado oracle a DR=0.0.
- El error de posicion a DR=0.5 ronda 4-5 mm, lo que puede ser limitante en tareas de mayor precision.
- No procesa lenguaje ni imagenes generales; no debe evaluarse con benchmarks de LLM (MMLU, HumanEval, GSM8K).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las dependencias del proyecto (MuJoCo, LeRobot) y las condiciones del hardware SO-101.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/yanshi-robotics/so101-ppo-cn2-direct-grasp-v2-20261203
- Repositorio del proyecto: https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real
- Artifactos en el repo: `controller_v2.pt`, `poly2_mapper.json`, `estimator_v2.pt`, `MANIFEST.json`, `paired_clamped_eval.json`, `blind_eval_summary.json`
- Directorios historicos: `ppo/`, `vision_models/`, `eval_200ep/`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
