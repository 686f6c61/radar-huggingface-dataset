# Sungah/omx_1024_jihyeok_act

## Resumen

OMX 상자 → 흰 바구니 · ACT 실행 번들 es un paquete de politicas de robotica entrenado con el algoritmo ACT (Action Chunking Transformer) sobre el framework LeRobot. Lo desarrolla el usuario Sungah y resuelve una tarea manipulativa muy concreta: senalar una caja y depositarla dentro de una cesta blanca con un brazo robotico OMX. El repositorio no contiene un modelo de lenguaje, sino un conjunto de checkpoints de control motor junto con los scripts necesarios para ejecutar inferencia en el PC de campo conectado al robot.

La relevancia es practica y acotada: demuestra el flujo completo de LeRobot 0.6.1 para entrenar desde cero una politica visomotora con dos camaras (vista superior y muneca) a 640x480 y 30 fps, a partir de entre 10 y 15 demostraciones teleoperadas. Incluye seis checkpoints con distintos regimenes de entrenamiento, incluido uno que anade la corriente del gripper como septima dimension de estado.

El modelo es de escala reducida (repo de 1,3 GB, backbone ResNet18 preentrenado en ImageNet) y esta pensado para inferencia en CPU, con latencias de 0,6 a 1,0 segundos por prediccion en 8 nucleos. No se han publicado tasas de exito en robot real ni evaluaciones con demostraciones no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) sobre LeRobot 0.6.1; encoder visual ResNet18 preentrenado en ImageNet |
| Parametros totales | no disponible (repo de 1,3 GB con seis checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion de 2 camaras 640x480 + estado de 6 o 7 dimensiones por paso, a 30 fps |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer que predice trozos de acciones (action chunks) a partir de observaciones visuales y de estado propioceptivo. En este caso la entrada combina dos flujos de camara (`top` y `wrist`, 640x480) con el estado articular de 6 articulaciones; la variante `act_grip_ep20` anade la corriente del gripper (`Present_Current` en mA) como septima dimension. El entrenamiento se hizo desde cero salvo el encoder ResNet18, con batch 16 y 674 pasos por epoch sobre 10 demostraciones iniciales, ampliadas despues a 15. El checkpoint `act_ep20_ft15` parte de `act_ep20` y se afina 5 epochs adicionales (893 pasos por epoch, lr 1e-5) con las 15 demostraciones; `act_grip_ep20` se entrena desde cero 20 epochs (17.865 pasos) con la entrada de corriente.

Los checkpoints publicados son `act_ep05` (3.371 pasos), `act_ep10` (6.742), `act_ep15` (10.113), `act_ep20` (13.484), `act_ep20_ft15` (13.484 + 4.466) y `act_grip_ep20` (17.865). El paquete incorpora utilidades de despliegue: ejecucion con o sin Docker, script de rollout, ensamblado temporal k-step (`ENSEMBLE_K`/`ENSEMBLE_M`) para suavizar predicciones solapadas, un limite de seguridad `MAX_RELATIVE_TARGET` (10 unidades por paso por defecto) y deteccion automatica del tipo de robot (`omx_follower` para 6 dimensiones, `omx_follower_grip` para 7).

## Capacidades

- Manipulacion visomotora de una tarea unica: senalar una caja y colocarla dentro de una cesta blanca.
- Control a partir de dos camaras simultaneas (vista superior y muneca) y estado articular de 6 ejes.
- Variante con realimentacion de corriente del gripper para mejorar el control de agarre.
- Prediccion de secuencias de accion (action chunking) con ejecucion de N pasos por inferencia (`N_ACTION_STEPS`, 50 por defecto).
- Ensamblado temporal opcional de predicciones solapadas para trayectorias mas suaves.
- Inferencia en CPU o GPU (`DEVICE=cpu` o `cuda`) con scripts listos para el PC de campo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el checkpoint `act_ep20_ft15` ejecuta la secuencia de senalar la caja y soltarla en la cesta con las dos camaras calibradas, adecuado para prototipos de manipulacion con pocas demostraciones.
- Banco de pruebas de LeRobot: el bundle sirve para validar el pipeline completo (descarga, calibracion, busqueda de puerto y camaras, rollout) antes de escalar a tareas propias.
- Comparacion de regimenes de entrenamiento: los seis checkpoints permiten medir en el mismo montaje si mas epochs o el afinado con 15 demostraciones mejoran la tasa de exito, tal como recomienda el autor.
- Control de agarre con realimentacion de corriente: `act_grip_ep20` usa la corriente del gripper como senal adicional, util en objetos de rigidez variable donde la posicion articular sola no basta.
- Despliegue en hardware de bajo coste: con inferencia en CPU (0,6-1,0 s por prediccion en 8 nucleos) el sistema funciona sin GPU dedicada, apropiado para estaciones de laboratorio o aulas.
- Investigacion en imitacion con datos escasos: con 10-15 demostraciones y sobreajuste documentado, es un caso de estudio controlado sobre el efecto del numero de demos y de epochs.
- Integracion en flujos Dockerizados: el `Dockerfile` incluido (lerobot 0.6.1, torch CPU) permite reproducir el entorno en maquinas limpias sin instalar dependencias manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que todas las demostraciones se usaron para entrenamiento, que no se evaluo con demostraciones no vistas y que la tasa de exito en robot real aun no se ha medido. Solo se documenta el rendimiento de inferencia: aproximadamente 0,6-1,0 segundos por prediccion en CPU de 8 nucleos, con recomendacion de `N_ACTION_STEPS=50` en CPU y de reducir a unos 10 pasos en GPU.

## Requisitos de hardware

- VRAM estimada: no disponible; el autor disena el flujo para CPU y no publica requisitos de VRAM. Con un backbone ResNet18 y seis checkpoints de ~1,3 GB en total, la huella por checkpoint es reducida.
- GPU recomendadas: no se especifican modelos concretos; se indica que con GPU NVIDIA se puede usar `DEVICE=cuda` y reducir `N_ACTION_STEPS` para ganar reactividad. El ensamblado temporal recomienda GPU.
- GPU de consumo: no hay datos publicados sobre que tarjetas concretas lo ejecutan; el diseno prioriza CPU.
- Opciones de despliegue: scripts propios `run.sh` (Docker) y `run_native.sh` (LeRobot instalado, version 0.6 o superior recomendada), mas `omx_rollout.py`, `infer.sh` y `fix_model_config.py` para compatibilidad con LeRobot 0.4-0.5.
- Latencia y throughput: 0,6-1,0 s por prediccion en CPU de 8 nucleos; sin cifras de throughput en GPU.
- Perifericos: puerto serie del robot (`/dev/ttyACM0` por defecto) y dos camaras USB (`/dev/video0` y `/dev/video2` por defecto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sungah/omx_1024_jihyeok_act | no disponible | 2 camaras 640x480 + 6/7 dims de estado a 30 fps | Pick-and-place OMX con ACT | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Otros checkpoints ACT en LeRobot Hub | no disponible | variable segun dataset | Manipulacion diversa | variable | Publicos en el Hub de LeRobot |
| Politicas de imitacion tipo Diffusion Policy | no disponible | variable | Manipulacion con difusion | variable | Repositorios de investigacion |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada; la comparacion se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de tarea unica: solo esta entrenado para la secuencia caja-cesta blanca con el robot OMX; no generaliza a otras tareas ni objetos.
- Sin evaluacion: no hay tasa de exito medida en robot real ni validacion con demostraciones no vistas, ya que todas se usaron en entrenamiento.
- Sobreajuste probable: el autor advierte que con pocos datos, mas epochs puede empeorar el rendimiento; recomienda comparar checkpoints en el robot.
- Sensibilidad al entorno: la posicion y angulo de camaras, la iluminacion y la colocacion de caja y cesta deben reproducir las condiciones de grabacion.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de acciones erroneas o inseguras; se recomienda `MAX_RELATIVE_TARGET=10` y tener el corte de energia a mano.
- Dependencia de version: requiere LeRobot 0.6.1 (0.6 o superior recomendado); hay un script de compatibilidad para 0.4-0.5, pero no se garantiza el resto de versiones.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje y no debe usarse para tareas de NLP.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el usuario asume el riesgo en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion externa disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sungah/omx_1024_jihyeok_act
- Dataset de entrenamiento: https://huggingface.co/datasets/Sungah/omx_1024_test_jihyeok_success
- LeRobot (framework): https://github.com/huggingface/lerobot
