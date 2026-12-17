# yanshi-robotics/so101-ppo-cn2-direct-grasp-v2-20261203

## Resumen

`so101-ppo-cn2-direct-grasp-v2-20261203` es un controlador de aprendizaje por refuerzo (PPO) publicado por Yanshi Robotics para el brazo robotico open source SO-101 en una tarea muy concreta: sujetar una pala de ping-pong de goma de la marca YINHE CN-2 CS y mantener el equilibrio de una pelota sobre ella, incluyendo colocacion controlada y amortiguacion de rebotes. No es un modelo de lenguaje ni un modelo fundacional: es un actor PPO con contrato de observacion de 34 dimensiones y accion de 5 deltas articulares, empaquetado en un checkpoint PyTorch de unos 595 KB.

El repositorio (0,4 GB en total) agrupa el checkpoint canonico `controller_v2.pt`, dos mapeadores de vision monoculares (un polinomio cuadratico de 14 parametros y un estimador MLP de 40k parametros) y los ficheros de evaluacion y auditoria del proyecto Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real. Su relevancia ahora es que documenta una cadena completa sim2real (MuJoCo, LeRobot, SO-101) con metricas de evaluacion a ciegas por episodios, algo poco habitual en repositorios de robotica de refuerzo de este tamano.

La version V2.1 se presenta como una mejora sobre V2 centrada en el put-down con rebote real y en la amortiguacion de caidas verticales de 15 a 100 mm, manteniendo sin regresion el rendimiento del put-down canonico (184/200, 92,0 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor PPO (MLP) sobre observacion de 34 dimensiones y accion de 5 deltas articulares; mapeadores de vision monoculares separados (polinomio cuadratico de 14 parametros y MLP de 3 fotogramas) |
| Parametros totales | No disponible de forma explicita; checkpoint `controller_v2.pt` de ~595 KB y estimador `estimator_v2.pt` de ~163 KB (40k parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y JSON para el mapeador polinomico |

## Arquitectura y entrenamiento

El componente principal es un actor PPO que mapea una observacion de 34 dimensiones a una accion de 5 deltas articulares para el brazo SO-101. Segun la model card, la version V2.1 parte de un calentamiento sobre un entrenamiento V2 de 30,72 millones de pasos y anade 9,22 millones de pasos de drop-catch ejecutados en Colab con GPU L4, con el objetivo de amortiguar rebotes y gestionar caidas verticales. El repositorio conserva los artefactos historicos de entrenamiento en los directorios `ppo/`, `vision_models/`, `eval_200ep/` y `drop_catch_v2_1/`.

La percepcion se resuelve con dos mapeadores monoculares alternativos: `poly2_mapper.json`, un polinomio cuadratico normalizado de 14 parametros pensado para latencia cero, y `estimator_v2.pt`, un MLP de 40k parametros que consume 3 fotogramas. La evaluacion se realiza en simulacion MuJoCo con dominio aleatorizado (`DR=0.5`), coeficientes de restitucion entre 0,60 y 0,75, y una latencia simulada de `lat=2` y `lat=3` (100 ms). El proyecto incluye un arnes interactivo web (STANDBY / SIM / REAL) y comandos `uv` para descargar y verificar pesos con SHA-256 mediante `MANIFEST.json`.

## Capacidades

- Control de equilibrio de una pelota de ping-pong sobre una pala sujeta por el brazo SO-101 en simulacion MuJoCo.
- Put-down controlado con contacto de 3 mm y amortiguacion de rebote real (`e≈0,60`).
- Gestion de caidas verticales de 15 a 60 mm y, con el estimador MLP, de 15 a 100 mm.
- Percepcion monocular de la pelota mediante mapeador polinomico (latencia cero) o estimador MLP de 3 fotogramas.
- Ejecucion en bucle cerrado con latencia de hasta 100 ms (`lat=3`).
- Integracion con el ecosistema LeRobot y el arnes interactivo del proyecto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Banco de pruebas sim2real para manipulacion: el controlador permite validar en MuJoCo la politica antes de transferirla al SO-101 fisico de 5 V, usando el arnes interactivo en modo SIM y comparando con el modo REAL.
- Investigacion en aprendizaje por refuerzo aplicado a robotica: sirve como referencia reproducible de un pipeline PPO con dominio aleatorizado, latencia simulada y evaluacion a ciegas de 200 episodios por protocolo.
- Desarrollo de percepcion monocular de bajo coste: el mapeador polinomico de 14 parametros y el MLP de 3 fotogramas permiten comparar dos enfoques de estimacion de posicion de pelota con camara unica.
- Tareas de equilibrio dinamico y amortiguacion de impactos: los protocolos de drop-catch con `e≈0,70–0,75` son utiles para estudiar estrategias de damping en robots de bajo coste.
- Educacion y divulgacion en robotica open source: el proyecto Lets-Build-Robots-S1 documenta la construccion y el entrenamiento paso a paso, con checkpoints y metricas versionadas.
- Evaluacion de robustez frente a latencia: los resultados con `lat=3` (100 ms) permiten analizar la degradacion de la politica en condiciones de comunicacion realistas.
- Integracion en pipelines de investigacion con LeRobot: los artefactos se descargan y verifican mediante `so101-download-weights`, lo que facilita la reproducibilidad en laboratorio.

## Benchmarks y rendimiento

Evaluacion offline en simulacion MuJoCo a ciegas (200 episodios por protocolo, `DR=0.5`, mapeador `Poly2` salvo indicacion):

| Protocolo | V2 previo | V2.1 canonico | Observacion fisica |
|---|---:|---:|---|
| Put-down canonico (3 mm, damping por defecto, 200 ep) | 184/200 (92,0 %) | 184/200 (92,0 %) | Sin regresion; con `lat=3` (100 ms) se mantiene en 92,0 % |
| Put-down con rebote real (3 mm, `e≈0,60`, 200 ep) | 179/200 (89,5 %) | 183/200 (91,5 %) | Rebote pico medio 0,0 mm, 0,00 % de clipping de muneca |
| Caida vertical baja (15–60 mm, `e≈0,70`, 200 ep) | No disponible | 159/200 (79,5 %) | Rebote pico medio 3,5 mm, 100 % estabilizado en los ultimos 3 s |
| Caida vertical amplia con `Poly2` (15–100 mm, `e≈0,75`, 200 ep) | 126/200 (63,0 %) | 138/200 (69,0 %) | Con `lat=3` sube de 48,0 % a 66,0 % (+18 pp) |
| Caida vertical amplia con `MLP EstimatorV2` (15–100 mm, `e≈0,75`, 200 ep) | No disponible | 149/200 (74,5 %) | 0,00 % de clipping de muneca, rebote pico medio 7,5 mm |
| Arnés interactivo, 24 casos (3–100 mm, `e≈0,68`, `lat=2`, 0°/+3°, `Poly2`) | 8/24 (33,3 %) con FSM heredada | 19/24 (79,2 %) | Nivel 3–100 mm: 12/12 (100 %); 3–40 mm: 12/12 (100 %); 100 % estabilizado |

Nota de la model card: estas metricas corresponden a evaluaciones offline en MuJoCo con agarre fijado y al sandbox interactivo; la aceptacion fisica real con el SO-101 de 5 V (20 ejecuciones) la realiza el operador por separado.

## Requisitos de hardware

- Inferencia del controlador: el checkpoint `controller_v2.pt` ocupa ~595 KB y el estimador de vision ~163 KB, por lo que la politica cabe en CPU; no se publican requisitos de VRAM especificos.
- GPU recomendadas: no disponibles para inferencia; el entrenamiento V2.1 se realizo en Colab con GPU L4 segun la model card.
- GPU de consumo: no se indica compatibilidad con RTX 4090 u otras; el cuello de botella es la simulacion MuJoCo y la latencia del lazo de control, no el modelo.
- Despliegue: proyecto Python con `uv` (`uv sync`, `uv run so101-download-weights --verify`, `uv run so101-balance-harness`); arnes web en `http://127.0.0.1:8180` con modos STANDBY, SIM y REAL. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la evaluacion cubre latencias simuladas de `lat=2` y `lat=3` (100 ms); no se publican cifras de throughput ni de frecuencia de control en hardware real.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables de la misma categoria (controladores RL para el brazo SO-101 en tareas de equilibrio de ping-pong). Los unicos puntos de comparacion internos son las versiones previas del propio proyecto:

| Version | Put-down canonico | Put-down con rebote | Caida amplia `Poly2` | Arnés 24 casos |
|---|---:|---:|---:|---:|
| V2 | 184/200 (92,0 %) | 179/200 (89,5 %) | 126/200 (63,0 %) | 8/24 (33,3 %) |
| V2.1 | 184/200 (92,0 %) | 183/200 (91,5 %) | 138/200 (69,0 %) | 19/24 (79,2 %) |

## Limitaciones y advertencias

- Ambito muy restringido: el controlador esta entrenado para una tarea concreta (equilibrio de pelota de ping-pong con pala YINHE CN-2 CS sujeta por un SO-101) y no generaliza a otras tareas de manipulacion.
- Metricas solo en simulacion: los resultados de la model card son evaluaciones offline en MuJoCo con agarre fijado y sandbox interactivo; la validacion fisica real con el SO-101 de 5 V (20 ejecuciones) queda pendiente y la realiza el operador.
- Dependencia de la calibracion de vision: el rendimiento depende del mapeador monocular (`Poly2` o `MLP EstimatorV2`) y de las condiciones de iluminacion y camara; no se documentan pruebas fuera de las condiciones del banco.
- Sensibilidad a la latencia: con `lat=3` (100 ms) el rendimiento cae de forma notable en caidas amplias (del 69,0 % al 66,0 % en `Poly2`, y del 63,0 % al 48,0 % en V2), lo que exige controlar el lazo de comunicacion en hardware real.
- Sin datos de sesgo, alucinacion ni multilingueismo: no aplican por no ser un modelo de lenguaje, pero tampoco se documentan analisis de robustez fuera de los protocolos citados.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el proyecto no ofrece soporte ni mantenimiento formal.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/yanshi-robotics/so101-ppo-cn2-direct-grasp-v2-20261203
- Repositorio del proyecto: https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101-PingPong-RL-Sim2Real
- Perfil del autor en Hugging Face: https://huggingface.co/yanshi-robotics
