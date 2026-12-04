# YYYyanYYY/blueflow-vla-pi05-real-grasp-v1

## Resumen

BlueFlow VLA `real-grasp-v1` es un modelo de vision-lenguaje-accion (VLA) afinado sobre OpenPI $\pi_{0.5}$ para controlar el brazo derecho de 7 grados de libertad de un robot humanoide Unitree G1 equipado con una mano BrainCo Revo2. Lo desarrolla el usuario YYYyanYYY dentro del proyecto BlueFlow, y resuelve una tarea muy concreta: agarrar una botella de te verde a partir de la instruccion en lenguaje natural "Pick up the green tea bottle". El modelo combina un LoRA sobre la politica base con un modulo Action Expert, y se entrena a partir de un modelo previo de simulacion (`blueflow-vla-pi05-gemini-final`) mediante SFT sobre 10 trayectorias reales capturadas en el robot.

La relevancia de esta ficha es que documenta el salto de simulacion a robot real en un VLA pequeno y desplegable: el error medio absoluto (MAE) del brazo en el holdout real `episode_05` baja de 0.2905 rad a 0.0345 rad, una mejora de 8.4x, y la tasa de apertura antes del cierre alcanza el 98.87%. El repositorio ocupa 8.7 GB y se distribuye con licencia Apache 2.0, lo que facilita su reutilizacion y auditoria.

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto multimodal ni los idiomas soportados; la model card se centra en la receta de entrenamiento y en las metricas de validacion en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en OpenPI $\pi_{0.5}$ (LoRA + Action Expert) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `full_weights.pt`, sin variantes GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`actor/model_state_dict/full_weights.pt`) |
| Entradas | RGB cabeza 1920x1080 y muneca 1280x720, reescaladas a 400x300 con letterbox |
| Salidas | Acciones articulares del brazo derecho (7-DOF) y estado de la mano |
| Frecuencia de control | 30 Hz (remuestreo 1.5x) |
| Hardware de entrenamiento | RTX 4090 |

## Arquitectura y entrenamiento

El modelo parte de OpenPI $\pi_{0.5}$, una politica VLA que combina un backbone de vision-lenguaje con un modulo Action Expert encargado de generar las acciones motoras. Sobre esa base se aplica un LoRA y se afina el Action Expert de forma conjunta, de modo que el modelo conserva el conocimiento del backbone y aprende la dinamica especifica del brazo derecho del Unitree G1 con mano BrainCo Revo2.

El entrenamiento usa 10 trayectorias reales de captura RGB y telemetria, con `episode_05` reservado como holdout interno y los episodios `01..04` y `06..10` para entrenamiento. El preprocesado sincroniza las camaras de cabeza y muneca en el reloj comun del robot, elimina fotogramas negros iniciales y esperas de API u operador, y conserva la secuencia `ready -> approach -> close (0.8 s) -> clearance_lift -> hold (1.5 s)`. El schedule consta de 120 pasos mixtos (85% real, 15% `Photo50` con `f >= 60`, learning rate de 8e-6 a 2e-6) y 30 pasos de pulido pre-cierre (90% real, learning rate de 3.5e-6 a 1e-6), con `flip_st7_prob = 0.45` para que la politica sea robusta tanto al umbral de apertura real (< 0.15) como al umbral heredado de contacto con botella (< 0.5). La velocidad maxima de comando queda limitada a 0.476 rad/s.

## Capacidades

- Generacion de acciones de agarre condicionadas por instruccion en lenguaje natural ("Pick up the green tea bottle").
- Control del brazo derecho de 7-DOF del Unitree G1 y coordinacion con la mano BrainCo Revo2.
- Percepcion visual multimodal a partir de camara de cabeza y camara de muneca.
- Ejecucion de una secuencia motora completa: aproximacion, cierre de pinza, elevacion y mantenimiento.
- Robustez ante distintos umbrales de apertura/cierre de la mano mediante el entrenamiento con `flip_st7_prob`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision general, audio ni thinking mode.

## Casos de uso

- Agarre de objetos en laboratorio: el modelo ejecuta la secuencia de recogida de una botella de te verde sobre el G1 real, con 98.87% de apertura correcta antes del cierre en el holdout, lo que lo hace adecuado para validar pipelines de manipulacion antes de escalar a mas objetos.
- Base para fine-tuning de nuevas tareas: al ser un LoRA sobre $\pi_{0.5}$ con licencia Apache 2.0, sirve como punto de partida para reentrenar el Action Expert con nuevas trayectorias reales sin partir del modelo base completo.
- Despliegue en robot real con hardware de consumo: entrenado en una RTX 4090 y con pesos PyTorch, permite reproducir el pipeline de inferencia en estaciones de trabajo con GPU consumer.
- Evaluacion de politicas VLA: las metricas de MAE por fase (inicial, elevacion, cierre) y las tasas de retencion post-cierre permiten usar el modelo como referencia en comparativas de sim-a-real.
- Integracion en brazos roboticos de investigación: el control a 30 Hz con velocidad maxima de 0.476 rad/s encaja en bucles de control de bajo nivel supervisados.
- Auditoria de seguridad en manipulacion: los checksums SHA256 publicados (`deployment.yaml`, `norm_stats.json`, `full_weights.pt`) permiten verificar la integridad de los artefactos antes de desplegarlos en un robot fisico.

## Benchmarks y rendimiento

| Metrica | `gemini-final` (pre-SFT) | `real-grasp-v1` (post-SFT) |
|---|---:|---:|
| MAE denso del brazo, holdout real `episode_05` | 0.2905 rad | 0.0345 rad (8.4x menor) |
| MAE del chunk inicial (`f0`), holdout real | 0.5564 rad | 0.0595 rad (9.4x menor) |
| MAE de elevacion, holdout real | 0.2277 rad | 0.0258 rad |
| Tasa de apertura pre-cierre (`<= close_at - 30`) | no disponible | 98.87% (0 cierres prematuros en prefijo-10) |
| Retencion de cierre post-cierre (`state[7]=1`) | 5.0% | 94.91% |
| Captura fallida estatica `000.npz`, codo min / pico de velocidad | -0.8919 rad / 196.62 deg/s | +0.4922 rad / 49.52 deg/s |
| Holdout sim `Photo50` (`f >= 60`), MAE cierre / elevacion | 0.0060 / 0.0105 rad | 0.0093 / 0.0139 rad (96.44% acierto de pinza) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 8.7 GB y el entrenamiento se realizo en una RTX 4090, por lo que la inferencia es viable en GPUs consumer de gama alta con suficiente memoria.
- GPU recomendadas: RTX 4090 (usada en entrenamiento), A100 o H100 para despliegues con mayor paralelismo.
- Cabe en GPU consumer: si, al menos en RTX 4090 segun el hardware de entrenamiento declarado; no se detalla el consumo exacto en inferencia.
- Opciones de despliegue: scripts de despliegue del repositorio `BlueFlow-Project/blueflow-vla` (rama `feat/pi05-grasp-deployment`, carpeta `deployment`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: control a 30 Hz; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlueFlow VLA `real-grasp-v1` | no disponible | no disponible | MAE brazo 0.0345 rad en holdout real | Apache 2.0 | Hugging Face (repo 8.7 GB) |
| `blueflow-vla-pi05-gemini-final` (modelo base) | no disponible | no disponible | MAE brazo 0.2905 rad en holdout real | no disponible | Hugging Face |
| OpenPI $\pi_{0.5}$ (politica base) | no disponible | no disponible | no disponible | no disponible | OpenPI |

## Limitaciones y advertencias

- Modelo especializado en una unica tarea (agarre de botella de te verde) sobre un unico robot (Unitree G1, brazo derecho 7-DOF con mano BrainCo Revo2); no es un VLA de proposito general.
- Entrenado con solo 10 trayectorias reales, lo que limita la generalizacion a variaciones de objeto, iluminacion, posicion o configuracion del robot.
- El holdout es un unico episodio (`episode_05`), por lo que las metricas publicadas tienen baja cobertura estadistica.
- Riesgo de alucinacion motora: no se documentan salvaguardas explicitas ante comandos fuera de distribucion ni limites de seguridad a nivel de politica.
- No se dispone de informacion sobre sesgos, idiomas soportados ni robustez multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de OpenPI $\pi_{0.5}$ y de la cadena de herramientas del proyecto; conviene revisar las licencias de las dependencias antes de produccion.
- Requiere verificacion de integridad mediante `SHA256SUMS` antes de desplegar en un robot fisico.

## Enlaces

- Hugging Face: https://huggingface.co/YYYyanYYY/blueflow-vla-pi05-real-grasp-v1
- Modelo base de simulacion: https://huggingface.co/YYYyanYYY/blueflow-vla-pi05-gemini-final
- Repositorio de codigo y despliegue: https://github.com/BlueFlow-Project/blueflow-vla/tree/feat/pi05-grasp-deployment/deployment
- OpenPI (politica base $\pi_{0.5}$): no disponible en la informacion proporcionada
