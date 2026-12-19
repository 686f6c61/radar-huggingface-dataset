# Tyr10n/agentic-robotics-group33-pa2

## Resumen

`Tyr10n/agentic-robotics-group33-pa2` es un repositorio de Hugging Face que agrupa los checkpoints finales y los datasets de un trabajo academico de aprendizaje por imitacion para navegacion robotica con un robot Magni (asignatura de robotica agentica, Grupo 33: Yuquan Zhao y Mohammed Yusuf Syed). No es un modelo de lenguaje generativo, sino un paquete de politicas de control visual-motoras entrenadas con la libreria LeRobot: por un lado una politica ACT propia (ResNet-18 para imagenes, Conv1d para LiDAR y CVAE, con chunking de acciones K = 20) y, por otro, un ajuste fino de `lerobot/smolvla_base` (variante B con camara frontal, imagen LiDAR cenital y estado [v, w]).

El valor practico del repositorio esta en que publica de forma reproducible los datasets LeRobotDataset `magni_demos` (v1 con 205 episodios y 48 632 frames; v2 con 315 episodios y 72 728 frames), los splits por layout (16 layouts de validacion identicos entre tareas) y los resultados de validacion en lazo cerrado. La politica ACT alcanza un 84,2 % de exito en 38 escenarios (IC 95 %: 70-93 %) y un 80,9 % en 68 escenarios (IC 95 %: 70-88 %); SmolVLA variante B alcanza un 74,2 % en 62 escenarios con multi-objetivo (IC 95 %: 62-83 %).

Es relevante ahora porque documenta un flujo completo de imitacion end-to-end sobre hardware de robot movil de bajo coste, con comparativa entre una politica ligera entrenada desde cero (ACT) y una VLA preentrenada ajustada (SmolVLA), incluyendo el efecto de anadir 110 demostraciones adicionales (mejora de ~9 puntos en ACT, sin mejora significativa en SmolVLA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (ResNet-18 + Conv1d + CVAE, chunk K = 20) y SmolVLA (fine-tune de `lerobot/smolvla_base`, n_action_steps = 10) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (politica de control; ventana de observacion no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors y checkpoints PyTorch (`best.pt`, `pretrained_model/`) |
| Libreria / pipeline | `lerobot`, pipeline `robotics` |
| Tamano del repositorio | 1,1 GB |
| Entradas | Camara frontal, LiDAR (top-down en SmolVLA; tokens Conv1d en ACT), estado [v, w] |
| Salidas | Acciones de navegacion (chunk de 20 en ACT; 10 pasos en SmolVLA) |
| Datasets incluidos | `magni_demos` v1 (205 episodios, 48 632 frames) y v2 (315 episodios, 72 728 frames) |
| Splits | 16 layouts de validacion retenidos, identicos entre tareas |

## Arquitectura y entrenamiento

La politica ACT del repositorio (`task3_act/best.pt`, paso 15 000) es una implementacion propia en `torch.nn` de Action Chunking with Transformers: extrae tokens de imagen con un backbone ResNet-18, tokens de LiDAR con capas Conv1d y modela la multimodalidad de las demostraciones mediante un CVAE. Predice bloques de K = 20 acciones y en ejecucion usa ensamblado temporal con m = 0,01. Se entreno sobre el dataset `magni_demos` v2 (315 episodios, 72 728 frames). El autor indica que anadir 110 demostraciones (de 205 a 315 episodios) mejoro el exito de ~72,1 % a 80,9 % en 68 escenarios.

La politica SmolVLA (`task4_smolvla/pretrained_model/`, checkpoint 020000) parte de `lerobot/smolvla_base` y se ajusta en la variante B, que combina camara frontal, una imagen LiDAR cenital y el estado [v, w], con batch 16 durante 20 000 pasos y `n_action_steps = 10`. Se entreno sobre `magni_demos` v1 (205 episodios, 48 632 frames). El reentrenamiento con v2 alcanzo 67,7 % frente a 74,2 %, diferencia que el autor considera no significativa, por lo que conserva el modelo de v1. No se detallan en la informacion disponible el numero exacto de parametros, la composicion completa de los datasets ni si hubo etapas de RLHF/DPO (no aplicables en este dominio).

## Capacidades

- Navegacion robotica por imitacion en lazo cerrado sobre el robot Magni, con control a partir de vision y LiDAR.
- Fusion multimodal de camara frontal, LiDAR (top-down en SmolVLA; tokens Conv1d en ACT) y estado de velocidad lineal/angular [v, w].
- Prediccion de secuencias de acciones por chunking (K = 20 en ACT, 10 pasos en SmolVLA) con ensamblado temporal para suavizar la ejecucion.
- Generalizacion a layouts de navegacion no vistos: 16 layouts retenidos en validacion.
- Soporte de escenarios multi-objetivo en SmolVLA (62 escenarios evaluados).
- Reentrenamiento reproducible a partir de los datasets LeRobotDataset publicados.
- No dispone de generacion de texto, razonamiento simbolico, codigo, tool calling ni capacidades multilingues: es una politica de control, no un LLM.

## Casos de uso

- Navegacion autonoma de interiores con un robot movil de bajo coste: ACT ofrece un 80,9 % de exito en 68 escenarios con solo camara, LiDAR y estado, adecuado para pasillos y entornos con obstaculos estaticos.
- Investigacion en aprendizaje por imitacion: el repositorio permite reproducir el flujo completo (grabacion de demos, conversion a LeRobotDataset, entrenamiento ACT y SmolVLA, evaluacion en lazo cerrado) y comparar politicas sobre los mismos 16 layouts de validacion.
- Evaluacion de escalado de datos: los datasets v1 y v2 permiten medir el efecto de pasar de 205 a 315 episodios; ACT gana ~9 puntos y SmolVLA no muestra mejora significativa, un resultado util para decidir donde invertir esfuerzo de recogida de datos.
- Prototipado de VLA ajustadas: SmolVLA variante B sirve como linea base para ajustar un modelo visual-lenguaje-accion preentrenado a una plataforma concreta con 20 000 pasos y batch 16.
- Navegacion con multiples objetivos: la evaluacion de SmolVLA incluye 62 escenarios multi-goal, util para tareas de reparto o inspeccion con varios puntos de interes.
- Docencia y formacion en robotica agentica: el repositorio incluye configuraciones, historiales de entrenamiento, curvas y resultados JSON de validacion, lo que facilita su uso como material de practicas.
- Analisis de robustez por layout: al retener los mismos 16 layouts entre tareas, se pueden comparar directamente ACT y SmolVLA bajo condiciones identicas y estimar intervalos de confianza.

## Benchmarks y rendimiento

| Modelo | Metrica | Escenarios | Resultado | IC 95 % |
|---|---|---|---|---|
| ACT (K = 20, v2) | Exito en validacion | 38 | 84,2 % | 70-93 % |
| ACT (K = 20, v2) | Exito en validacion | 68 | 80,9 % | 70-88 % |
| ACT (K = 20, v1) | Exito en validacion | 68 | 72,1 % | no disponible |
| SmolVLA B (ckpt 020000, v1) | Exito en validacion | 62 (incl. multi-goal) | 74,2 % | 62-83 % |
| SmolVLA B (reentrenado con v2) | Exito en validacion | no disponible | 67,7 % | no disponible (no significativa frente a 74,2 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 1,1 GB e incluye dos checkpoints y dos datasets; el checkpoint ACT (`best.pt`) y el directorio `pretrained_model/` de SmolVLA son de tamano modesto, compatibles con GPU de consumo, aunque no se detalla la huella exacta.
- GPU recomendadas: no disponible. Por el tipo de carga (ResNet-18 + transformer de acciones con batch pequeno), es esperable que quepa en GPU de consumo tipo RTX 3090/4090, pero el autor no lo documenta.
- Cabe en GPU de consumo: previsiblemente si, sin dato confirmado.
- Opciones de despliegue: inferencia mediante `scripts/eval_policy.py` de LeRobot; para ACT, `--execution temporal_ensemble:0.01`; para SmolVLA, `--n-action-steps 10`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a politicas de robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACT (este repo, K = 20) | Politica de imitacion propia | no disponible | Chunk K = 20 acciones | 80,9-84,2 % exito | no disponible | Hugging Face (repo publico) |
| SmolVLA B (este repo) | Fine-tune de `lerobot/smolvla_base` | no disponible | n_action_steps = 10 | 74,2 % exito | no disponible | Hugging Face (repo publico) |
| `lerobot/smolvla_base` | VLA preentrenada | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face / LeRobot |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras politicas de navegacion (por ejemplo, variantes de Diffusion Policy o ACT de terceros).

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Modelo especifico de una plataforma (robot Magni) y de un entorno de laboratorio; la transferencia a otro robot o a entornos reales no validados no esta demostrada.
- Evaluacion limitada a 38-68 escenarios y 16 layouts retenidos; los intervalos de confianza son amplios (por ejemplo, 70-93 % en el caso de 38 escenarios).
- El reentrenamiento de SmolVLA con el dataset v2 empeoro el resultado (67,7 % frente a 74,2 %), lo que sugiere sensibilidad al dataset y posible sobreajuste o varianza alta entre ejecuciones.
- No hay informacion sobre sesgos, condiciones de iluminacion, tipos de suelo, velocidades de operacion ni fallos de seguridad del robot.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso simbolico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte documentado mas alla de la model card.
- Los pesos y datasets se publican como material academico; conviene revisar el codigo del repositorio del grupo (`ex2_imitation_learning/`) antes de reutilizarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tyr10n/agentic-robotics-group33-pa2
- Modelo base de SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Libreria LeRobot: https://github.com/huggingface/lerobot
- No se han encontrado en la busqueda web otros enlaces (paper, blog, demo o repositorio del grupo) distintos de los anteriores.
