# Tyr10n/agentic-robotics-group33-pa2

## Resumen

Agentic Robotics PA2 – Group 33 es un repositorio de artefactos de aprendizaje por imitacion para navegacion robotica, publicado por Yuquan Zhao y Mohammed Yusuf Syed (Grupo 33) en el contexto de la asignatura Programming Assignment 2. No se trata de un modelo de lenguaje generativo, sino de un paquete que contiene un dataset LeRobotDataset (`magni_demos`, 205 episodios y 48 632 fotogramas) junto con dos politicas entrenadas para el robot Magni: una implementacion propia de ACT (Action Chunking Transformer) con tamano de chunk K = 20 y un ajuste fino de SmolVLA sobre la variante B (camara frontal, imagen cenital de LiDAR y estado [v, w]).

El interes del artefacto es practico y comparativo: ofrece dos enfoques de imitacion (ACT clasico con CVAE y ResNet-18 frente a SmolVLA, un modelo vision-lenguaje-accion) evaluados sobre el mismo conjunto de escenarios retenidos, con resultados de exito del 73,7 % y 74,2 % respectivamente. Esto permite reproducir la comparacion y reutilizar los checkpoints como linea base en tareas de navegacion con multiples objetivos.

El repositorio ocupa aproximadamente 1,0 GB y se distribuye en formato safetensors y checkpoints PyTorch (`best.pt`, `pretrained_model/`), con la libreria LeRobot como dependencia principal. No se especifican licencia, idiomas ni parametros totales en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (ResNet-18 + Conv1d + CVAE, chunk K = 20) y SmolVLA (variante B) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto; ventana de observacion por chunk de 20 acciones en ACT y `n_action_steps` = 10 en SmolVLA) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoint PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y checkpoint PyTorch (`best.pt`, `pretrained_model/`) |

## Arquitectura y entrenamiento

La politica ACT del repositorio es una implementacion propia en `torch.nn` que combina tokens de imagen extraidos con ResNet-18, tokens de LiDAR procesados con convoluciones 1D y un modulo CVAE para modelar la variabilidad de las demostraciones. Se entrena con chunk size K = 20 y se ejecuta en bucle cerrado con ensamblado temporal y parametro m = 0.01 segun `configs/act.yaml`. El dataset subyacente es un LeRobotDataset fusionado (`magni_demos`) con 205 episodios y 48 632 fotogramas, dividido en `train` y `train_multi`, con un `splits.json` que define una separacion por layouts (val_fraction 0,15, semilla 0).

La segunda politica parte de `lerobot/smolvla_base` y se ajusta durante 20 000 pasos con batch 16 sobre la variante B, que concatena camara frontal, imagen cenital de LiDAR y estado [v, w]; el checkpoint final es el 020000. La evaluacion se realiza con `n_action_steps` = 10. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en este dominio).

## Capacidades

- Navegacion robotica por imitacion: genera comandos de velocidad lineal y angular [v, w] a partir de observaciones visuales y de LiDAR.
- Procesamiento multimodal de bajo nivel: fusiona imagen RGB frontal con una representacion cenital del LiDAR.
- Prediccion por chunks de acciones: ACT emite 20 acciones por inferencia; SmolVLA emite 10 pasos de accion.
- Generalizacion a layouts no vistos: ambos checkpoints se evaluan sobre escenarios retenidos por layout.
- Soporte de multiples objetivos: el conjunto de validacion de SmolVLA incluye escenarios multi-goal (62 escenarios).
- Ejecucion en bucle cerrado con ensamblado temporal (ACT).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.

## Casos de uso

- Linea base para navegacion en interiores: reutilizar `task3_act/best.pt` como referencia de exito (~73 %) al comparar nuevas politicas sobre el mismo conjunto de escenarios retenidos.
- Investigacion en imitacion con vision-lenguaje-accion: el checkpoint de SmolVLA permite estudiar el ajuste fino de un VLA preentrenado a un robot concreto con solo 20 000 pasos y batch 16.
- Reentrenamiento con nuevos datos: el LeRobotDataset `magni_demos` (205 episodios, 48 632 fotogramas) sirve como corpus listo para entrenar variantes de ACT o SmolVLA.
- Validacion de pipelines de evaluacion: los scripts `eval_policy.py` y los ficheros `eval_val_*.json` permiten reproducir la metrica de exito en bucle cerrado sobre layouts retenidos.
- Estudio de fusion sensorial: la variante B (camara + LiDAR cenital + estado) permite analizar la contribucion de cada modalidad al exito de navegacion.
- Docencia y reproduccion de practicas: el repositorio esta estructurado por tareas (dataset, task3_act, task4_smolvla) y es directamente reutilizable en asignaturas de robotica y aprendizaje por imitacion.
- Despliegue en el robot Magni: los checkpoints pueden ejecutarse en el hardware objetivo mediante LeRobot, siempre que se replique la configuracion de observaciones de la variante B.

## Benchmarks y rendimiento

| Modelo | Metrica | Escenarios | Resultado |
|---|---|---|---|
| ACT (K = 20, ensamblado temporal m = 0,01) | Exito en validacion (layouts retenidos) | 38 | 73,7 % |
| ACT (K = 20, ensamblado temporal m = 0,01) | Exito en validacion (layouts retenidos) | 68 | 72,1 % |
| SmolVLA variante B (checkpoint 020000, `n_action_steps` = 10) | Exito en validacion (layouts retenidos, incluye multi-goal) | 62 | 74,2 % (IC 95 %: 62–83 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 1,0 GB, por lo que los checkpoints individuales son manejables en GPU de consumo.
- GPU recomendadas: no disponibles en la informacion; por la arquitectura (ResNet-18 y un VLA pequeno) es razonable esperar ejecucion en GPU de gama media, pero no se confirma.
- Compatibilidad con GPU de consumo: probable para ACT por su tamano, no confirmada para SmolVLA.
- Opciones de despliegue: LeRobot (libreria declarada) mediante `scripts/eval_policy.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este dominio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Exito reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este repo, K = 20) | no disponible | chunk de 20 acciones | 72,1–73,7 % | no disponible | Hugging Face (Tyr10n/agentic-robotics-group33-pa2) |
| SmolVLA variante B (este repo) | no disponible | 10 pasos de accion | 74,2 % | no disponible | Hugging Face (Tyr10n/agentic-robotics-group33-pa2) |
| `lerobot/smolvla_base` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto es un trabajo academico (Programming Assignment 2) sin licencia declarada; el uso comercial queda sin regularizar y requiere contactar con los autores.
- Los resultados de exito (72–74 %) proceden de un unico conjunto de validacion por layouts; el intervalo de confianza del 62–83 % para SmolVLA indica una incertidumbre considerable.
- El modelo esta especializado en el robot Magni y en su configuracion sensorial concreta; no es transferible sin reentrenamiento.
- No hay informacion sobre sesgos, robustez ante condiciones de iluminacion o entornos no representados en el dataset.
- Riesgo de fallo en escenarios fuera de distribucion (layouts, obstaculos o dinamicas no vistas), inherente al aprendizaje por imitacion.
- No se documentan limitaciones de idioma porque el modelo no procesa lenguaje natural.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no cuenta con validacion externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tyr10n/agentic-robotics-group33-pa2
- Modelo base de SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Libreria LeRobot: https://github.com/huggingface/lerobot
- No se han encontrado en la informacion disponible enlaces a papers, blogs, demos ni al repositorio de codigo del grupo (`ex2_imitation_learning/`).
