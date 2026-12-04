# NIATphysicalAI/smolvla_openarm_marker_drawer_3cam

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Este repositorio concreto, `NIATphysicalAI/smolvla_openarm_marker_drawer_3cam`, es un ajuste fino del modelo base `lerobot/smolvla_base` realizado por NIATphysicalAI sobre el robot bimanual OpenArm, con tres camaras de entrada.

El modelo resuelve una tarea concreta de manipulacion: coger un rotulador (negro o blanco) y colocarlo en el cajon superior o inferior de un mueble. Se entrena mediante aprendizaje por imitacion a partir de 204 episodios y 84.561 fotogramas grabados a 30 FPS, y se ejecuta con la libreria LeRobot version 0.7.1.

Su relevancia radica en que demuestra el flujo completo de ajuste fino de politicas VLA sobre hardware asequible: el modelo base esta pensado para desplegarse en hardware de consumo, y este ajuste ilustra como especializar una politica generalista en una tarea de pick-and-place con multiples variantes mediante un dataset pequeno y bien definido. El checkpoint contiene 450.046.176 parametros y ocupa 0,9 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, SmolVLA (paper arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | openarm_bimanual |
| Camaras de entrada | head_right, wrist_left, wrist_right (3 x 3 x 256 x 256) |
| Estado de observacion | vector de 6 dimensiones |
| Salida de accion | vector de 16 dimensiones |
| Tamano del repositorio | 0,9 GB |
| Version de LeRobot | 0.7.1 |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de vision-lenguaje-accion que combina un codificador visual, un codificador de lenguaje y un cabezal de acciones para producir comandos motores directamente a partir de imagenes e instrucciones textuales. El modelo base esta disenado para ser compacto y eficiente, de modo que pueda ejecutarse en hardware de consumo, manteniendo un rendimiento competitivo frente a VLA de mayor tamano. Este repositorio es un ajuste fino supervisado del modelo base sobre un dataset propio de manipulacion bimanual.

El ajuste fino se realizo durante 30.000 pasos con tamano de lote 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. El dataset `NIATphysicalAI/openarm_marker_drawer_3cam` contiene 204 episodios y 84.561 fotogramas a 30 FPS, con cuatro tareas definidas: coger el rotulador negro o blanco y colocarlo en el cajon superior o inferior. La politica consume tres flujos de imagen de 256x256 (cabecera derecha y munecas izquierda y derecha) junto con un vector de estado de 6 dimensiones, y emite un vector de accion de 16 dimensiones. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, RLHF/DPO) en la informacion disponible.

## Capacidades

- Control robotico de manipulacion bimanual: genera acciones de 16 dimensiones para el robot OpenArm a partir de observaciones visuales y de estado.
- Percepcion multi-camara: integra tres vistas simultaneas (cabecera y dos munecas) para localizar objetos y guiar el agarre.
- Seguimiento de instrucciones en lenguaje natural: ejecuta tareas descritas textualmente, como "Pick the black marker and place it in the top drawer".
- Discriminacion de objetos y destinos: distingue entre rotulador negro y blanco, y entre cajon superior e inferior.
- Aprendizaje por imitacion: la politica se ha entrenado a partir de demostraciones humanas teleoperadas.
- Despliegue en hardware de consumo: el modelo base esta disenado para ejecutarse en equipos asequibles.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni capacidades de audio o vision generalista fuera del ambito robotico.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la secuencia de coger un rotulador y depositarlo en un cajon concreto, util para prototipos de investigacion en robotica de manipulacion.
- Validacion de pipelines de aprendizaje por imitacion: sirve como referencia reproducible del flujo `lerobot-train` y `lerobot-rollout` para equipos que quieran especializar SmolVLA en sus propias tareas.
- Demostracion de manipulacion bimanual con vision multi-camara: las tres vistas permiten evaluar como afecta la percepcion distribuida a la precision del agarre y la colocacion.
- Benchmark interno de hardware OpenArm: al ser un ajuste fino sobre un robot concreto, permite medir repetibilidad y tasa de exito de la plataforma antes de escalar a tareas mas complejas.
- Base para ajustes finos adicionales: el checkpoint puede reutilizarse como punto de partida para tareas de clasificacion y deposito de objetos en entornos controlados.
- Educacion y formacion en robotica: el modelo y su dataset asociado permiten ilustrar el ciclo completo de grabacion de datos, entrenamiento y despliegue de una politica VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros, la inferencia en precision completa requeriria del orden de 1,8 GB solo para pesos, mas memoria para activaciones y buffers de imagen.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base SmolVLA esta disenado para hardware de consumo.
- Compatibilidad con GPU de consumo: el modelo base esta pensado para desplegarse en hardware asequible, aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de dispositivo CUDA en entrenamiento (`--policy.device=cuda`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| smolvla_openarm_marker_drawer_3cam | 450.046.176 | no disponible | Apache 2.0 | Hugging Face (LeRobot) | Ajuste fino para OpenArm bimanual, tarea de rotuladores y cajones |
| lerobot/smolvla_base | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo base generalista del que deriva este checkpoint |
| Otros VLA de referencia (p. ej. OpenVLA, pi0) | no disponible en esta ficha | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: la politica solo se ha entrenado para cuatro tareas concretas (rotulador negro o blanco en cajon superior o inferior) sobre un robot OpenArm concreto; no generaliza a otros objetos, entornos o plataformas sin reentrenamiento.
- Sin evaluacion publicada: no hay tasas de exito ni resultados en robot real, por lo que se desconoce su robustez fuera del dataset de entrenamiento.
- Dependencia de la configuracion de camaras: los nombres e indices de camara deben coincidir exactamente con las claves de observacion del entrenamiento (`head_right`, `wrist_left`, `wrist_right`); cualquier cambio de montaje o calibracion puede degradar el rendimiento.
- Riesgo de sobreajuste al entorno de grabacion: cambios de iluminacion, posicion de objetos o distractores no estan cubiertos por el dataset y pueden provocar fallos.
- Sesgos no documentados: no se han publicado analisis de sesgos, y al ser un modelo robotico el riesgo principal es de fallo fisico, no de generacion de texto.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Idiomas: las instrucciones de tarea estan en ingles; no se documenta soporte multilingue.
- Version de LeRobot: el modelo se entreno con la version 0.7.1; versiones distintas pueden presentar incompatibilidades de API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NIATphysicalAI/smolvla_openarm_marker_drawer_3cam
- Dataset de entrenamiento: https://huggingface.co/datasets/NIATphysicalAI/openarm_marker_drawer_3cam
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rapida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=NIATphysicalAI/openarm_marker_drawer_3cam
