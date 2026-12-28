# Remy0903/smolvla_franka_cup_stacking_v3_all

## Resumen

Remy0903/smolvla_franka_cup_stacking_v3_all es un ajuste fino de SmolVLA (lerobot/smolvla_base), un modelo de vision-lenguaje-accion (VLA) para control robótico, especializado en la tarea de apilar vasos con un brazo Franka Panda en el simulador Isaac Sim. Lo publica el usuario Remy0903 dentro del ecosistema LeRobot de Hugging Face y se entrena sobre 400 demostraciones generadas por script del dataset Remy0903/franka_cup_stacking_v3_all.

El modelo consume dos cámaras (frontal y de muñeca, 640x480), 9 posiciones articulares y una instrucción en lenguaje natural, y produce 7 objetivos absolutos de articulación más el estado del gripper. Con 450.046.176 parámetros (unos 0,9 GB en safetensors), es lo bastante pequeño para ejecutarse en GPU de consumo y para desplegarse en bucles de control robótico en tiempo real.

Su relevancia es acotada pero concreta: demuestra un flujo completo de ajuste fino de un VLA con SmolVLA y LeRobot para una tarea de manipulación simulada, con una evaluación reproducible (50/50 de éxito en la evaluación pública del curso con horizonte de 25 acciones por inferencia). No es un modelo generalista: está entrenado y validado únicamente para esa tarea y ese simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en SmolVLA; arquitectura interna del backbone no detallada en la informacion disponible |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponibles (recibe instrucciones en lenguaje natural, pero no se lista cobertura idiomatica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

Datos adicionales relevantes: tamano del repositorio 0,9 GB; pipeline `robotics`; modelo base `lerobot/smolvla_base`; creado y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

El modelo sigue el paradigma VLA de SmolVLA: un componente de vision-lenguaje que codifica las observaciones de camara y la instruccion, acoplado a una cabeza de politica que emite acciones motrices. En este ajuste fino, la parte de vision-lenguaje se mantiene congelada y solo se entrena el modulo de politica, lo que reduce el coste computacional y el riesgo de sobreajuste con solo 400 demostraciones.

Entradas: camara frontal y camara de muñeca a 640x480, 9 posiciones articulares y una instruccion. Salida: 7 objetivos absolutos de articulacion mas el gripper. El entrenamiento se realizo en Isaac Sim sobre 400 demostraciones generadas por script, con 40.000 pasos, batch size 64, semilla 1000, tasa de aprendizaje 1e-4 con decaimiento hasta 2.5e-6. No se documentan datos de RLHF/DPO (no aplican a este tipo de modelo) ni innovaciones tecnicas adicionales mas alla de la propia arquitectura SmolVLA.

## Capacidades

- Generacion de acciones de control robotico: 7 objetivos absolutos de articulacion mas gripper, a partir de observaciones multimodales.
- Fusion de vision y lenguaje: procesa dos vistas de camara (frontal y muñeca) e instrucciones en lenguaje natural para condicionar la politica.
- Manipulacion simulada: apilado de vasos con un brazo Franka Panda en Isaac Sim.
- Inferencia con horizonte de accion configurable: la evaluacion recomienda 25 acciones por inferencia; el autor probo 8, 16 y 25.
- Tool calling / function calling: no disponible (no es un modelo de texto conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; la ejecucion es por bucle de control.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan modo thinking, vision adicional ni audio.

## Casos de uso

- Ejecucion de la tarea de apilado de vasos en simulacion: usar el modelo con `scripts/rollout.py` del curso y `--policy_action_horizon=25` para reproducir la evaluacion publicada (50/50 de exito con semilla 42 y rango de vasos +/-10 cm). Es adecuado porque el modelo fue ajustado exactamente para esta tarea y este entorno.
- Evaluacion de pipelines de ajuste fino VLA: sirve como referencia reproducible para quien quiera replicar el flujo de entrenamiento (400 demostraciones, 40.000 pasos, backbone congelado) con SmolVLA y LeRobot.
- Generacion de datos de validacion para politicas de manipulacion: integrar el modelo como baseline en un banco de pruebas de Isaac Sim para comparar politicas propias bajo las mismas condiciones (rango de vasos, semillas, horizonte de accion).
- Investigacion en transferencia sim-a-real: el modelo puede servir de punto de partida para estudiar la brecha de dominio entre Isaac Sim y un Franka fisico, aunque no se documentan pruebas en hardware real.
- Benchmark de inferencia en GPU de consumo: con 450 millones de parametros y 0,9 GB en safetensors, es util para medir latencia de politicas VLA en tarjetas de gama media (por ejemplo, una RTX 4090) antes de escalar a modelos mayores.
- Pruebas de horizonte de accion: el autor midio el efecto del horizonte (8, 16 y 25 acciones por inferencia) con exito creciente (82/100, 99/100 y 100/100). Es un caso practico de calibracion de hiperparametros de despliegue.

## Benchmarks y rendimiento

Resultados publicados por el autor en simulacion (tarea de apilado de vasos):

| Evaluacion | Acciones por inferencia | Exito |
|---|---|---|
| Evaluacion publica del curso, vasos +/-10 cm, semilla 42 | 25 | 50/50 |
| Evaluacion propia, vasos +/-13 cm, semilla 11 | 25 | 96/100 |
| Fichero de evaluacion publico, semilla 7 (empleado para elegir el ajuste) | 8 | 82/100 |
| Fichero de evaluacion publico, semilla 7 (empleado para elegir el ajuste) | 16 | 99/100 |
| Fichero de evaluacion publico, semilla 7 (empleado para elegir el ajuste) | 25 | 100/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors (0,9 GB) el peso en precision de 16 bits ronda 0,9 GB y en 32 bits unos 1,8 GB, mas overhead de activaciones y de las dos camaras a 640x480 (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no se indican; por tamano, cualquier GPU con al menos 4-8 GB de VRAM deberia poder ejecutarlo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060/4070/4090, aunque no hay datos publicados de latencia.
- Opciones de despliegue: libreria `lerobot`, con el script `scripts/rollout.py` del curso; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de politica robotica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Remy0903/smolvla_franka_cup_stacking_v3_all | 450.046.176 | no disponible | Apilado de vasos Franka en Isaac Sim | no disponible | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| lerobot/smolvla_base (modelo base) | no disponible | no disponible | VLA general para manipulacion | no disponible | Hugging Face |
| Otras alternativas VLA de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Criterio de exito laxo: un episodio cuenta como exitoso en cuanto el vaso azul queda colocado, normalmente antes de que el gripper suelte; la estabilidad tras soltar no se evalua.
- Rango de generalizacion limitado: el rango de +/-13 cm evaluado coincide con el rango de entrenamiento; no hay evidencia de comportamiento fuera de ese margen.
- Entrenamiento unico: un solo entrenamiento y una sola semilla de entrenamiento, sin estudio de varianza.
- Configuracion por defecto no validada: `config.json` conserva el valor por defecto de SmolVLA (50 acciones por inferencia), que el autor indica no haber probado; la configuracion recomendada es 25.
- Entorno acotado: solo se evalua en simulacion (Isaac Sim); no hay pruebas en robot real.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar con el autor.
- Idiomas no disponibles: aunque acepta instrucciones en lenguaje natural, no se documenta cobertura ni calidad multilingue.
- Sesgos conocidos y riesgo de alucinacion: no se documentan; en un modelo de politica motriz el riesgo se manifiesta como acciones erroneas, no como texto inventado.
- Descargas y likes nulos en la fecha de consulta: el modelo es muy reciente y sin validacion externa de la comunidad.

## Enlaces

- [Hugging Face: Remy0903/smolvla_franka_cup_stacking_v3_all](https://huggingface.co/Remy0903/smolvla_franka_cup_stacking_v3_all)
- [Dataset: Remy0903/franka_cup_stacking_v3_all](https://huggingface.co/datasets/Remy0903/franka_cup_stacking_v3_all)
- [Modelo base: lerobot/smolvla_base](https://huggingface.co/lerobot/smolvla_base)
- No se encontraron otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
