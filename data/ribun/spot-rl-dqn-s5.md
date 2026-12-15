# RiBun/spot-rl-dqn-s5

## Resumen

`RiBun/spot-rl-dqn-s5` es un agente de aprendizaje por refuerzo profundo (Deep Q-Network) desarrollado por el usuario RiBun para gestionar flotas de instancias EC2 (spot y on-demand) en AWS. No es un modelo de lenguaje: es un controlador de decision que cada 15 minutos observa precios spot, riesgo de interrupcion y la cola de trabajos de un sistema CI, y elige una de 121 acciones sobre 15 pools (5 tipos de instancia x 3 zonas de disponibilidad en `ap-southeast-1`). Su relevancia practica esta en FinOps: en simulacion reduce el coste semanal de la flota un 56,8-57 % frente a un autoscaler solo on-demand manteniendo un SLA del 96,1-98,8 %.

La red es un dueling Double DQN con 232.074 parametros, entrada de 254 floats normalizados a `[0, 1]` y salida de 121 Q-values. Se distribuye en ONNX (inferencia) y safetensors + codigo PyTorch, bajo licencia MIT, con un controlador en Go asociado que lo integra con las APIs de AWS y la cola de Jenkins. Todo el entrenamiento se realizo en un simulador propio (trazas sinteticas de precio spot y carga de trabajo sintetica), lo que condiciona fuertemente su traslado a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Poolwise dueling Double DQN (red neuronal fully-connected, no transformer) |
| Parametros totales | 232.074 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observacion de 254 floats y decision cada 15 min) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), safetensors (`model.safetensors`) + `modeling_spot_rl.py` |

## Arquitectura y entrenamiento

El modelo es una red Q con estructura dueling Double DQN, orientada a un espacio de acciones discreto de 121 elementos: 8 operaciones de pool (`PROVISION_SPOT`, `PROVISION_ONDEMAND`, `RELEASE_SPOT`, `RELEASE_ONDEMAND`, `CONVERT_TO_ONDEMAND`, `CONVERT_TO_SPOT`, `REBALANCE_SPOT`, `RESERVE_CAPACITY`) multiplicadas por 15 pools, mas la accion `HOLD` (indice 120). La observacion tiene 254 dimensiones: 59 features globales (los 3 pools mas baratos, resumenes por AZ y tipo de instancia, tamano de flota, trabajos pendientes/en ejecucion, preaviso de trabajos a 2 horas, hora, dia, progreso del episodio, precio spot medio, riesgo de interrupcion, ratio spot, tasa de coste, salud de SLA, ratio de presupuesto, tendencia de carga, tasa reciente de interrupciones y riesgo de SLA) y 13 features por pool (`price_ratio`, `interrupt`, `sps`, `price_cv`, `spot_count`, `od_count`, `cooldown`, `cpu_util`, `vcpus`, `od_price`, `az_a`, `az_b`, `az_c`).

El entrenamiento se realizo exclusivamente en el simulador SpotOrchestrator, con trazas sinteticas de precio spot y carga sintetica, y con una mascara de acciones que bloquea decisiones invalidas segun reglas (pool lleno, ausencia de trabajos durante 3 o mas pasos, saturacion de capacidad, liberacion por debajo de los vCPU de los trabajos en ejecucion, etc.). No se documentan en la informacion disponible el numero de tokens, el uso de RLHF/DPO (no aplica), el algoritmo exacto de exploracion ni el presupuesto de entrenamiento.

## Capacidades

- Decision de politica sobre 121 acciones discretas en un espacio de 15 pools de instancias (5 tipos x 3 AZ).
- Gestion combinada de capacidad spot y on-demand: aprovisionar, liberar, convertir entre modalidades, rebalancear y reservar.
- Uso de mascara de acciones obligatoria: los Q-values de acciones bloqueadas no son validos y deben enmascararse antes del `argmax`.
- Observacion de 254 flotantes normalizados a `[0, 1]`, con especificacion completa en `obs_spec.json`.
- Inferencia en ONNX Runtime (Python y Go) y en PyTorch.
- Integracion con un controlador en Go que construye el estado desde APIs de AWS (spot price history, EC2, CloudWatch) y la cola de Jenkins, aplica la mascara y un guard de seguridad, y soporta modo shadow.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Gestion de flotas CI/CD sobre AWS EC2: el controlador construye el estado cada 15 minutos con precios spot, riesgo de interrupcion y cola de Jenkins, y el agente elige aprovisionar, liberar o convertir capacidad; la ventana de decision encaja con la granularidad tipica de un autoscaler de builds.
- Reduccion de coste en FinOps: en simulacion el modelo reduce el coste semanal de 378,9 a 163,5 USD frente a un autoscaler solo on-demand, por lo que es adecuado para escenarios con carga variable y tolerancia a interrupciones spot.
- Modo shadow para validacion en produccion: el controlador permite registrar las decisiones del agente sin aplicarlas, lo que permite comparar su politica con la del autoscaler actual antes de activarla.
- Rebalanceo entre zonas de disponibilidad: las acciones `REBALANCE_SPOT` y la observacion por AZ permiten desplazar capacidad hacia zonas con menor riesgo de interrupcion o mejor precio.
- Mezcla spot/on-demand con SLA objetivo: las acciones `CONVERT_TO_ONDEMAND` y `CONVERT_TO_SPOT` permiten migrar capacidad segun la salud de SLA y el riesgo de interrupcion observados.
- Reserva de capacidad en picos previsibles: la feature de preaviso de trabajos a 2 horas y la accion `RESERVE_CAPACITY` permiten anticipar capacidad antes de subidas de carga.
- Investigacion en RL aplicado a cloud: el modelo y el simulador sirven como referencia reproducible para experimentar con dueling Double DQN en entornos de orquestacion con interrupciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el simulador SpotOrchestrator, 30 episodios x 4 escenarios:

| Escenario | mean_reward | Coste medio flota (USD/semana) | SLA medio (%) | Ahorro vs autoscaler on-demand (%) |
|---|---|---|---|---|
| Realistic interruptions | -213,31 +/- 45,61 | 163,5 | 98,8 | 56,8 |
| Stress (~1 reclaim/instancia/dia) | -313,62 +/- 56,65 | 163,0 | 96,1 | 57,0 |

Datos adicionales de la model card: frente a un autoscaler heuristico spot, el modelo es ligeramente mas barato (163,5 frente a 168,2 USD/semana) y con mejor peor caso de SLA (96,4 % frente a 94,3 %). No se han publicado resultados de benchmarks en la informacion disponible mas alla de estos datos del simulador.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; con 232.074 parametros el modelo ocupa del orden de unos pocos MB en float32, por lo que cabe en CPU sin GPU dedicada.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para inferencia cada 15 minutos.
- Cabe en consumer GPU: si, en cualquier GPU consumer, aunque es innecesaria.
- Opciones de despliegue: ONNX Runtime (Python y Go), PyTorch; el controlador de referencia en Go carga `model.onnx` con ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de la red, la inferencia es de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RiBun/spot-rl-dqn-s5 | 232.074 | no aplica (obs. 254 floats) | 56,8-57 % ahorro, SLA 96,1-98,8 % (simulador) | MIT | Hugging Face + controlador Go |
| Autoscaler heuristico spot (referencia del autor) | no disponible | no aplica | 168,2 USD/semana, peor SLA 94,3 % | no disponible | no disponible |
| Autoscaler on-demand (referencia del autor) | no disponible | no aplica | 378,9 USD/semana | no disponible | no disponible |

No se dispone de otros modelos comparables de RL para orquestacion de flotas spot en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulador con precios spot y carga sinteticos; el traslado a produccion no esta validado y puede degradarse.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Requiere usar la mascara de acciones en inferencia; los Q-values de acciones bloqueadas no tienen significado y un `argmax` sin mascara puede elegir acciones invalidas.
- La region y los pools estan fijados en la observacion (5 tipos de instancia x 3 AZ en `ap-southeast-1`); cambiar de region o de catalogo de instancias requiere reentrenar o adaptar el estado.
- El controlador de referencia depende de APIs de AWS y de Jenkins; integrarlo con otros orquestadores exige trabajo adicional.
- No hay datos de sesgos, alucinacion ni multilingueismo porque no es un modelo linguistico; los riesgos son de politica: decisiones suboptimas ante regimenes de precio no vistos durante el entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor recomienda revisar las secciones de evaluacion y limitaciones antes de confiar en el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/RiBun/spot-rl-dqn-s5
- Controlador en Go: https://github.com/RibunLoc/NT549.Q21_spot-rl-controller
- Ejemplo ONNX incluido en el repo: `examples/example_onnx.py`
- Especificacion de observacion: `obs_spec.json` (en el repo de Hugging Face)
